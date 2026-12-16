# JEE Main transcription workflow

How past JEE Main papers become GradeGo questions, and how to continue the work at any point.
The state of the work is in `data/tracker/jeemain.csv`; this file is the procedure.

## The idea

The question papers and solutions are PDFs (Resonance, Career Point). Their maths is not usable text,
so each paper is **read from page images and typed as GradeGo questions** (LaTeX maths, figures cropped
from the page), checked automatically, reviewed by a person, then imported into GradeGo.

- **Unit** = one subject of one exam paper, e.g. `2025-01-22-s1-phy` (22 Jan 2025 Shift 1, Physics).
  486 units, 2013–2026. A session does papers one after another (three units each, committed after
  each paper) until its context is getting full; then a fresh session carries on.
- **Source** per unit: Resonance's per-subject PDF (questions, answers, solutions) where it exists,
  otherwise Career Point's whole-paper PDF (all three subjects, with answers and solutions).
  `python -m transcribe.tracker init` chose these from the download manifests.
- **Status** of a unit: `pending → transcribed → reviewed → released → imported` (or `skipped`).

## Folders

```
transcribe/                         the tools (tracker, pages, kit, build, preview, release)
data/raw/jeemain/<year>/<paper>/    source PDFs (not in git; re-download with the crawlers)
data/work/                          rendered page images (not in git; made by transcribe.pages)
data/tracker/jeemain.csv            every unit and its status: what is done and what is pending
data/tracker/review-flags.md        flagged questions left for later review (made by transcribe.flags)
data/transcribed/jeemain/<year>/
    <unit>.py                       the transcript: the questions typed with transcribe.kit
    <unit>/questions.jsonl          built from it, in GradeGo's format
    <unit>/images/                  figures cropped from the pages
    <unit>/preview.md, preview.html the review pages
data/final/pyq-data/jee-main-<year>.jsonl  + images/   reviewed units, ready to import
```

## A transcription session

All commands from the `question-bank` folder, with `.venv/bin/python`.

1. **Where are we:** `python -m transcribe.tracker status`, then `python -m transcribe.tracker next 3`
   (newest papers first). Units marked `transcribed` that need changes come before new work.
2. **Pages:** `python -m transcribe.pages <unit>` renders the PDF and lists each page image with the
   start of its text, which shows where the subject starts in a Career Point paper. Read only the
   subject's pages.
3. **Transcript:** write `data/transcribed/jeemain/<year>/<unit>.py`. Follow
   `data/transcribed/jeemain/2025/2025-01-22-s1-phy.py`: `at(page)` before the questions that start
   on a page, one `q(...)` per question, `paper.save()` at the end. The rules are below.
4. **Build:** `python -m transcribe.build <unit>`. It writes the JSONL, crops the figures, checks the
   format and maths, writes the previews and marks the unit `transcribed`. Fix anything it reports
   and run it again. Open a few cropped figures to see they are complete.
5. **Flags list:** `python -m transcribe.flags` rebuilds `data/tracker/review-flags.md`, the running list of
   every flagged question (NEEDS_REVIEW, DROPPED, BONUS) left for later review. Source typos are corrected in
   the transcript instead of being flagged.
6. **Save the work:** after each paper, commit only the transcription files and push:
   `git add data/tracker data/transcribed transcribe && git commit -m "Transcribe <paper>" && git push`.
   Other work (crawlers for other exams) can be going on in the same folder at the same time, so
   never use `git add -A` or `git commit -a`.

## Transcription rules

Content (from `gradego/docs/question-format.md`, decisions in `PROGRESS.md`):
- Type exactly what the PDF says. Leave out the question number, "Ans.", "Sol.", headers, footers,
  watermarks and ads.
- Every string with LaTeX is a raw string: `r"..."`. Maths inline `\( \)`, display `\[ \]`, never `$`.
  Units as text or `\text{}`; chemistry as `\(\mathrm{H_2SO_4}\)`; vectors `\vec{r}`, unit vectors `\hat{i}`.
- Options in printed order with `opts(...)`: (1)–(4) become A–D. `answer` is a list of labels.
- Numeric questions: no options (`[]`), `answer={"value": 40, "tolerance": 0}`. A range a–b:
  value (a+b)/2, tolerance (b−a)/2.
- Two options accepted for a single-correct question: `["A", "B"]`, still single-correct.
  More than one correct by design: `multi=True`.
- Bonus question (marks to all): `status="BONUS"`. Cancelled: `status="DROPPED"`.
- A paragraph shared by several questions is copied into each of them.
- `chapter` must be a chapter name of that subject in `taxonomy/jee.json` (the build refuses others).
  Pick the chapter of the main idea tested.

Figures:
- `img(no, page, (left, top, right, bottom), "alt text")` crops from the rendered page
  (1191 × 1684 pixels for A4) and removes the pale watermark. Put it where it belongs: in the question,
  as an option's body (picture options), or in the solution.
- A small figure that only restates the working can be written as text instead.

When the source is wrong or unclear:
- Keep what is printed and add `note="..."` saying what is wrong (it shows in the preview).
- `status="NEEDS_REVIEW"` when the question or its answer is in doubt: the answer key is disputed
  (NTA vs the source), the question contradicts its solution, data is missing, or a figure is
  unreadable. A typo in the working that does not change the answer is a note only.
- When the source prints both NTA's answer and its own, use NTA's, with
  `key="NTA answer as quoted by <source> (<source>'s own answer: option N)"` and NEEDS_REVIEW.
- No solution printed: `solution=None`.

## Review (a person)

1. `python -m transcribe.tracker review` lists units waiting, with their preview.
2. Open `preview.md` in VS Code and press Cmd+K V (or open `preview.html` in a browser). Each question
   shows the PDF page it came from; compare with the PDF. Orange / ⚠️ items need a decision.
3. Approve: `python -m transcribe.tracker set <unit> reviewed`. Or ask for corrections: the transcript
   is edited and built again (it goes back to `transcribed`).

## Release and import into GradeGo

After a batch of reviewed papers (for example every 5–10 papers, or a whole year):

```
python -m transcribe.release 2025                 # -> data/final/pyq-data/jee-main-2025.jsonl (+ images)
cd ~/Bega/REA/gradego && npm run db:import-pyq -w api -- "<path printed above>" --dry-run
cd ~/Bega/REA/gradego && npm run db:import-pyq -w api -- "<path printed above>"
python -m transcribe.release 2025 --imported
```

Commit after each release. The `jee-main-<year>.jsonl` files are the record of what is in GradeGo:
on a new server, run the importer on each of them (it skips questions it already has). Questions
marked NEEDS_REVIEW are imported switched off until someone fixes them in GradeGo.

## JEE Advanced (2007–2025)

The same procedure, with its own tracker `data/tracker/jeeadv.csv` (114 units: Paper 1 and 2 of each year, three
subjects each, made by `python -m transcribe.tracker --exam jeeadv init`). Units are named `2025-p1-phy`;
transcripts go to `data/transcribed/jeeadv/<year>/<unit>.py`; question ids look like `jeeadv-2025-p1-phy-q12`.
Add `--exam jeeadv` before the tracker command (`tracker --exam jeeadv status`, `next`, `review`) and to release
(`release --exam jeeadv 2025` -> `data/final/pyq-data/jee-advanced-2025.jsonl`).

Sources (columns of the tracker row):
- `file`: what is typed from. 2007–2017: the official archived paper, which prints the official answer under each
  question. 2018–2025: Resonance's per-subject solutions (questions, answers, working). 2022 Physics and
  Chemistry: the official paper (Resonance's solution files for them were lost in the download).
- `key` / `key_file`: the answer source. Official final keys for 2019 and 2023–2025 (the official one wins over
  Resonance's printed answer); Resonance's answers for 2018 and 2020–2022.
- `sol_file`: Resonance's whole-paper solutions for 2013, 2015 and 2017 (another question-paper code, so solutions
  are matched to questions by content). 2007–2012, 2014 and 2016 have no worked solutions.
- `python -m transcribe.pages <unit> key` (or `sol`) renders those files; `img(..., src="key")` crops from them.

Extra rules: "one or more correct" questions are `multi=True`; integer and numerical answers are NUMERIC
(range a–b as for JEE Main); list-match with four options, assertion–reason and paragraph questions are
MCQ_SINGLE. The old matrix-match grid (rows A–D against p–t, no options) does not fit GradeGo and is skipped,
listed in the transcript's docstring.

## NEET

The same procedure, with its own tracker `data/tracker/neet.csv`. Add a year with
`python -m transcribe.tracker --exam neet init 2025`; when a year has several paper codes with the same questions in
another order (2021: M5, N2, N3, P2, P3), pick one with `--code n3`. A separate re-exam (2019 code G, 20 May) is
its own paper.

- Units are one section of one paper code: `2025-c48-phy`, `-che`, `-bot` (Botany), `-zoo` (Zoology). Botany
  and Zoology are both exported as `Biology` (GradeGo has one Biology subject); the section stays in `paper`
  ("Code 48 · Botany"). Question numbers are kept as printed (Botany 91–135, Zoology 136–180 in 2025).
- Transcripts go to `data/transcribed/neet/<year>/<unit>.py`; question ids look like `neet-2025-c48-bot-q91`.
- `file` is Resonance's whole-paper solutions (question, answer, working); `key_file` is Resonance's answer key,
  used to cross-check. Answers are Resonance's (provisional, not the NTA final key) until an official key is added.
- Chapters come from `taxonomy/neet.json` (NMC NEET-UG 2026 syllabus).
- Release: `python -m transcribe.release --exam neet 2025` -> `data/final/pyq-data/neet-2025.jsonl`.
- Biology layout: "Match List-I with List-II" as an HTML `<table>`; "two statements" questions as separate paragraphs;
  scientific names in `<i>`.
