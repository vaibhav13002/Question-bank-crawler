# Question Bank Pipeline: How It Works

This project collects past-year exam questions (PYQs) from exam papers published as PDFs, turns
them into structured questions (text with LaTeX maths, options, answers, figures, chapter tags),
and exports them as **GradeGo JSONL**, the import format defined in `question-format.md`.

- Current status, decisions and open issues: [PROGRESS.md](PROGRESS.md).
- Quick command reference: [README.md](README.md).
- This file explains the design: what each folder and file is for, how data flows through the
  pipeline, how to run each step from the terminal, and what output to expect.

---

## 1. The pipeline at a glance

The pipeline has eight stages. Each stage reads the previous stage's files from disk and writes
its own, so you can re-run any stage without repeating the ones before it.

```mermaid
flowchart LR
    A[1. Discover<br/>crawlers/*] -->|manifest| B[2. Download<br/>crawlers/*]
    B -->|PDFs| C[3. Extract<br/>extract/run_marker.py]
    C -->|Markdown + LaTeX| D[4. Parse<br/>parse/jeeadv.py]
    B -.->|PDF text layer| D
    D -->|parsed records| E[5. Tag<br/>taxonomy + tags.json]
    E --> F[6. Export<br/>export/gradego.py]
    F -->|GradeGo JSONL + images| G[7. Validate<br/>validate/check_batch.py]
    F --> H[8. Preview<br/>export/preview.py]
```

| # | Stage | What it does | Reads | Writes |
|---|---|---|---|---|
| 1 | **Discover** | Visits a source website and lists every paper PDF it offers (exam, year, date, shift, URL). Downloads no PDFs. | the website | `data/manifests/*.jsonl` |
| 2 | **Download** | Fetches the PDFs listed in a manifest, slowly and politely. A dry run by default. | manifest | `data/raw/<exam>/<year>/...pdf`, `logs/downloads.jsonl` |
| 3 | **Extract** | Converts each PDF into Markdown, with maths as LaTeX and figures as image files, using Marker OCR. | raw PDF | `data/extracted/...` |
| 4 | **Parse** | Splits the paper into questions: stem, options, answer, section, figures. Repairs what OCR lost. | extracted Markdown **and** the raw PDF | `data/parsed/<exam>/<year>.jsonl` |
| 5 | **Tag** | Assigns each question a chapter from the syllabus taxonomy. | parsed records, `taxonomy/jee.json` | `data/parsed/<exam>/<year>.tags.json` |
| 6 | **Export** | Converts parsed records to GradeGo format, copies images, and validates every line. | parsed + tags | `data/final/pyq-data/<exam>-<year>.jsonl`, `images/` |
| 7 | **Validate** | Runs the format's pre-send checklist on the exported file. | exported JSONL | terminal report |
| 8 | **Preview** | Renders the exported questions as a web page with maths, for a human spot-check. | exported JSONL | `data/final/preview/*.html` |

---

## 2. Folder structure

```
question-bank/
├── ARCHITECTURE.md      ← this file
├── README.md            ← short command reference
├── PROGRESS.md          ← status, decisions, known issues (read first in a new session)
├── .gitignore           ← keeps .venv/, data/raw/, data/extracted/ out of git
├── .venv/               ← Python 3.14 virtual environment (not committed)
│
├── crawlers/            ← Stages 1-2: find and download papers, one module per website
├── extract/             ← Stage 3 (plus PDF cropping used by stage 4): PDF → Markdown/LaTeX, figures
├── parse/               ← Stage 4: Markdown → individual questions with answers
├── tag/                 ← Stage 5 (empty for now; the automated tagger will live here)
├── generate/            ← Practice-question generation (empty; out of scope for the GradeGo PYQ export)
├── export/              ← Stages 6 and 8: write GradeGo JSONL, render the HTML preview
├── validate/            ← Format schema and the pre-send checks
├── taxonomy/            ← Syllabus chapter list that tags must use
│
├── data/
│   ├── manifests/       ← Stage 1 output: what each site offers
│   ├── raw/             ← Stage 2 output: downloaded PDFs (gitignored, never edited)
│   │   ├── _pages/      ←   cached HTML pages from discovery, so re-runs don't hit the sites
│   │   ├── jeeadv/<year>/paper<N>/
│   │   └── jeemain/<year>/<date>-s<shift>/<site>_<file>.pdf
│   ├── extracted/       ← Stage 3 output: Marker Markdown + figure images (gitignored)
│   ├── parsed/          ← Stage 4-5 output: internal question records + chapter tags
│   └── final/
│       ├── pyq-data/    ← Stage 6 output: THE FILES TO SEND TO GRADEGO
│       │   ├── jee-advanced-2026.jsonl
│       │   ├── images/<external_id>/1.png
│       │   └── _rejected/      ← questions too broken to import, kept for manual fixing
│       └── preview/     ← Stage 8 output: HTML pages for review
│
└── logs/                ← downloads.jsonl (every request) + run logs
```

### Why the data is split into stages

- **`raw/` is never modified.** If a later stage has a bug, fix it and re-run from the files on
  disk. Nothing is crawled twice.
- **`extracted/` is the expensive stage** (OCR takes about 12 seconds per page). It's cached, so
  parser changes don't trigger re-extraction.
- **`parsed/` keeps more than the export does.** Fields starting with `_` hold section, marks,
  original question type, parser notes and raw Markdown. They're useful for debugging and
  future formats, and they're stripped on export.
- **`final/pyq-data/` contains only validated, import-ready data**, laid out exactly as
  `question-format.md` specifies.

---

## 3. What each code file does

### `crawlers/`: find and download papers (stages 1-2)

| File | Purpose | Key pieces |
|---|---|---|
| `common.py` | Shared crawling infrastructure, used by every crawler. Enforces the crawling rules. | `PoliteClient`: checks robots.txt, waits **3 s between requests to the same host**, and sends a descriptive User-Agent. `get_page()`: fetches an HTML page once and caches it under `data/raw/_pages/`. `download()`: skips files already on disk, writes atomically (via `.part`), and logs URL, time, SHA-256 and status to `logs/downloads.jsonl`. `download_entries()`: the dry-run-by-default download loop. `write_manifest()` / `read_manifest()`. |
| `jeeadv.py` | JEE Advanced, from the official site **jeeadv.ac.in**. | `discover()` reads the homepage (current year's papers, provisional and final keys) and `archive.html` (2007–2025 papers; the archive has no answer keys). |
| `jeemain.py` | Helpers shared by the JEE Main crawlers. Not a crawler itself. | `parse_date()` reads "27 January 2024", "January 27", "12-April-2019" and "24-06-2022". `parse_shift()` reads "Shift 2" and "Morning/Evening Shift". `paper_label()` builds the format's `paper` value ("27 Jan 2024 Shift 1"). `entry()` builds one manifest row, marked `third_party: true`. |
| `careerpoint.py` | JEE Main from **ecareerpoint.com** (Career Point), 2013–2026. | Reads each year page's "Date \| Shift 1 \| Shift 2" tables, with a fallback for links outside tables. Skips "Analysis" PDFs. |
| `vedantu.py` | JEE Main from **vedantu.com**, 2014–2025. | Year page → shift pages → the PDF embedded in each. Records set codes (A/E/W…) for the 2014–2018 offline papers. **Skips pages marked "Login Required"** (all of 2026). |

Two other sites were looked at but are deliberately **not** crawled:

- **examside.com:** its robots.txt blocks AI crawlers.
- **selfstudys.com:** its PDFs need a login.

PROGRESS.md has the details.

### `extract/`: PDF → Markdown, LaTeX and images (stage 3, plus helpers for stage 4)

| File | Purpose |
|---|---|
| `run_marker.py` | Runs [Marker](https://github.com/datalab-to/marker) on each PDF with `--force_ocr`. Without forced OCR, Marker reuses the PDF's own text layer, which garbles inline maths (missing glyphs, fractions split across lines). Output mirrors `data/raw/` under `data/extracted/`, and PDFs already extracted are skipped. |
| `pdf_crop.py` | Crops figures **directly from the PDF** when Marker loses them. `crop_options()` finds the (A)–(D) labels in the PDF text layer and cuts out each option's box; this handles options drawn as structures or graphs. `crop_figures()` finds vector drawings in a question's stem, drops table borders, groups nearby strokes into whole figures (for example a full reaction scheme), and renders each one as a PNG. `before=True` crops the shared stem above paragraph-type questions. `_trim()` removes white margins and cell borders. |

### `parse/`: Markdown → individual questions (stage 4)

| File | Purpose |
|---|---|
| `common.py` | Shared by all paper parsers. `md_to_html()` converts Marker Markdown to the format's HTML: maths spans are protected so Markdown can't mangle them, `$…$` becomes `\(…\)` and `$$…$$` becomes `\[…\]`, and only the allowed tags are kept. `parse_answer()` turns answer-key text into the format's `answer`: `B` → `["B"]`, `AC` → `["A","C"]`, `A or B` (single-correct) → either accepted, `[3.9 TO 4.1]` → `{value: 4.0, tolerance: 0.1}`. It returns `BONUS`/`DROPPED`/`NEEDS_REVIEW` where needed. |
| `jeeadv.py` | The JEE Advanced parser. See "How parsing works" below. |

**How parsing works (`parse/jeeadv.py`).** Marker's OCR gets the maths right but sometimes drops
or merges lines at page breaks. The PDF's own **text layer** has the structure right but garbles
the maths. The parser combines the two:

1. **Structure from the text layer** (`text_layer_questions()`). Reads the PDF in visual order and
   finds every `SECTION n`, `Q.n` and `Answer Qn: …`. This gives the exact list of questions, with
   subject, section, section instructions (used to tell single-correct from multi-correct),
   official answer and first words.
2. **Locate each question in Marker's Markdown** (`parse_paper()`). Uses the `Q.n` marker if
   Marker kept it. Otherwise it matches the question's first words (`locate()`, which tolerates
   words that are maths in one source but not the other). As a last resort it starts right after
   the previous answer line. Guards stop it jumping into the next subject or into a stem that
   repeats a phrase.
3. **Split stem from options** (`split_options()`). Handles options written as paragraphs
   `(A) …`, as table rows `| (A) | … | (B) | … |`, or several on one line.
4. **Shared passages.** For paragraph questions ("Question Stem for Question Nos. 17 and 18"), the
   stem is copied into each question.
5. **Repairs.** Options Marker couldn't read are cropped from the PDF (or taken as text when they
   are plain text). Missing figures are re-cropped. A missing plain-text stem is taken from the
   text layer.
6. **Flag what can't be repaired** as `NEEDS_REVIEW` with a note in `_notes`. Examples: an option
   lost by OCR, figures that don't match up, a key with alternative answer sets.

`SUBJECT_ORDER` in this file must be checked for each new year, because the PDFs carry no subject
headings (2026 is Maths → Physics → Chemistry).

### `transcribe/`: JEE Main from page images (instead of stages 3–6)

JEE Main papers skip Marker and the parser: each paper and subject is typed from its rendered page
images into a transcript file, which `transcribe.kit` turns into GradeGo questions with cropped
figures and review pages. `tracker.py` keeps the list of units and their status, `pages.py` renders
pages, `build.py` runs transcripts, `preview.py` writes the review pages and `release.py` merges a
year's reviewed units into `data/final/pyq-data/`. The procedure is in `WORKFLOW.md`.

### `taxonomy/` and tagging (stage 5)

| File | Purpose |
|---|---|
| `taxonomy/jee.json` | Chapter list (v0.1): NCERT Class 11–12 chapter names for Physics, Chemistry and Maths, including chapters removed from NCERT in 2023 that JEE still examines. Each chapter has an ID such as `phy.12.wave-optics`. Topics are not populated yet. |
| `data/parsed/<exam>/<year>.tags.json` | One entry per question: `{chapter_id, topic, confidence, tagged_by}`. **Tags must use taxonomy IDs**; the export turns them into chapter names. The 2026 pilot tags are a one-off reference set. An automated tagger (LLM API) will go in `tag/`. |

### `export/`: GradeGo output (stages 6 and 8)

| File | Purpose |
|---|---|
| `gradego.py` | Joins the parsed records with their tags, converts Markdown to HTML, and copies every figure to `images/<external_id>/<n>.png` (as JPEG if a PNG would exceed 500 KB). Drops internal `_` fields and `DROPPED` questions, then **validates each line with the schema**. Lines that fail go to `_rejected/`, never into the import file. Untagged questions are exported as `NEEDS_REVIEW`. |
| `preview.py` | Builds an HTML page that renders every exported question with MathJax, highlights the correct options, and shows chapter, tag confidence, status and parser notes. Review items are listed first. |

### `validate/`: correctness checks (stage 7)

| File | Purpose |
|---|---|
| `schema.py` | The GradeGo format as a Pydantic model (`Question`, `Option`, `NumericAnswer`). It enforces the allowed values (exam, subject, type, status), lowercase-hyphen `external_id`, options labelled A… in order with no outer `<p>`, MCQ answers that exist among the options, NUMERIC questions with `options: []` and a `{value, tolerance}` answer, allowed HTML tags only, no single-`$` maths, and `images` exactly matching the `<img>` tags, each under `images/<external_id>/` and with a non-empty `src`. |
| `check_batch.py` | The format's "Before sending a batch" list. It checks that every line parses and validates, that ids are unique (also across other files in `pyq-data/`), that images exist and are PNG/JPEG under 500 KB, and that maths delimiters and braces are balanced. It then picks 10 random questions for a manual spot-check against the paper. |

---

## 4. How to run it

All commands are run from the `question-bank/` folder.

### One-time setup

```bash
cd "/Users/vaibhav.mishra/Bega/Personal Crawlers/question-bank"
/opt/homebrew/bin/python3.14 -m venv .venv
.venv/bin/pip install httpx pydantic pymupdf markdown marker-pdf
brew install llama.cpp        # Marker 2.0 runs its OCR model through llama-server
```

The first Marker run downloads its models (a few GB) from Hugging Face.

### Stage 1: discover (lists papers, downloads no PDFs)

```bash
.venv/bin/python -m crawlers.jeeadv discover
.venv/bin/python -m crawlers.careerpoint discover
.venv/bin/python -m crawlers.vedantu discover      # visits every shift page; about 10-15 min the first time
```

Expected output:

```
60 entries, years 2007-2026; final keys for: [2026]
wrote .../data/manifests/jeeadv.jsonl

162 PDFs -> .../data/manifests/jeemain_careerpoint.jsonl
  check: https://cms.careerpoint.ac.in/pdf/que_1733380595.pdf: date/shift unclear; context '...JEE Main 2013 Question Paper...'
```

"check:" / "unparsed:" lines are entries whose date or shift couldn't be read (for example the
undated 2013–2017 offline papers) or pages skipped because they need a login. Each manifest line
looks like this:

```json
{"exam": "JEE Main", "year": 2024, "date": "2024-01-27", "shift": 1, "paper": "27 Jan 2024 Shift 1",
 "source_site": "careerpoint", "third_party": true, "url": "https://cms.careerpoint.ac.in/pdf/que_….pdf",
 "local_path": "data/raw/jeemain/2024/2024-01-27-s1/careerpoint_que_….pdf", ...}
```

### Stage 2: download (dry run first, always)

```bash
.venv/bin/python -m crawlers.careerpoint download --year 2024              # dry run: lists files
.venv/bin/python -m crawlers.careerpoint download --year 2024 --execute    # actually downloads
.venv/bin/python -m crawlers.jeeadv download --year 2026 --execute
```

`--year` can be repeated. If you leave it out, the Career Point and Vedantu crawlers take every
year; the JEE Advanced crawler requires it. Expected output:

```
[would download] 2024 27 Jan 2024 Shift 1 question_paper_with_key https://cms.careerpoint.ac.in/pdf/que_1733316029.pdf
...
20 files: {'would download': 20} (dry run; add --execute to download)
```

With `--execute`, each line shows `[downloaded]`, `[cached]` (already on disk) or `[error]`. Every
request is also appended to `logs/downloads.jsonl`. **The project rule is to ask before any
large crawl**, so always review the dry run first.

### Stage 3: extract (slow: about 12 s per page)

```bash
.venv/bin/python -m extract.run_marker \
    data/raw/jeeadv/2026/paper1/p1_solutions_final.pdf \
    data/raw/jeeadv/2026/paper2/p2_solutions_final.pdf
```

Prints `[extracted] data/extracted/.../p1_solutions_final.md`, or `[cached]` if already done.
For long runs, run it in the background and redirect output to a file in `logs/`. The output
folder holds `<name>.md` (Markdown with `$…$` maths), `<name>_meta.json`, and the figure images
Marker found (`_page_12_Figure_9.jpeg`, …).

### Stage 4: parse

```bash
.venv/bin/python -m parse.jeeadv 2026
```

Expected output: a count, then every question that isn't `OK`, with the reason.

```
102 questions -> .../data/parsed/jeeadv/2026.jsonl; not OK: 8
  jeeadv-2026-p1-mat-q3: NEEDS_REVIEW ["options found: ['A', 'B', 'C']"]
  jeeadv-2026-p2-phy-q8: NEEDS_REVIEW ["key has alternative answer sets ['BD', 'D']"]
  ...
```

### Stage 5: tag

The pilot tag file `data/parsed/jeeadv/2026.tags.json` already exists. For a new year, write a
tags file with the same shape:

```json
{"jeeadv-2026-p1-mat-q1": {"chapter_id": "mat.12.application-of-derivatives", "topic": null,
                           "confidence": 0.9, "tagged_by": "..."}}
```

Every `chapter_id` must exist in `taxonomy/jee.json`. Until the automated tagger in `tag/`
exists, untagged questions are exported as `NEEDS_REVIEW` with chapter `Untagged`.

### Stage 6: export

```bash
.venv/bin/python -m export.gradego jeeadv 2026
```

Expected output:

```
101 questions -> .../data/final/pyq-data/jee-advanced-2026.jsonl {'OK': 94, 'NEEDS_REVIEW': 7}; 1 failed validation
  jeeadv-2026-p1-phy-q16: ["  Value error, MCQ needs 2-6 options ..."]
```

The questions that failed validation are in `data/final/pyq-data/_rejected/jee-advanced-2026.jsonl`
with their error messages.

### Stage 7: validate

```bash
.venv/bin/python -m validate.check_batch data/final/pyq-data/jee-advanced-2026.jsonl
```

Expected output:

```
jee-advanced-2026.jsonl: 101 questions, 0 issues

Spot-check against the original paper: jeeadv-2026-p2-mat-q3, jeeadv-2026-p2-che-q15, ...
```

Fix any issue before sending a batch. The 10 listed ids are for a manual comparison with the
original PDF, including the maths.

### Stage 8: preview

```bash
.venv/bin/python -m export.preview jeeadv 2026
open data/final/preview/jee-advanced-2026.html
```

The page shows each question as a student would see it. Correct options are highlighted in green,
`NEEDS_REVIEW` questions have an amber border and are listed first, and each card shows chapter,
tag confidence, answer and parser notes. MathJax loads from a CDN, so the page needs internet.

### Full JEE Advanced 2026 run, start to finish

```bash
.venv/bin/python -m crawlers.jeeadv discover
.venv/bin/python -m crawlers.jeeadv download --year 2026 --execute
.venv/bin/python -m extract.run_marker data/raw/jeeadv/2026/paper*/p*_solutions_final.pdf
.venv/bin/python -m parse.jeeadv 2026
.venv/bin/python -m export.gradego jeeadv 2026
.venv/bin/python -m validate.check_batch data/final/pyq-data/jee-advanced-2026.jsonl
.venv/bin/python -m export.preview jeeadv 2026
```

---

## 5. The final output

```
data/final/pyq-data/
├── jee-advanced-2026.jsonl                 ← one question per line, ready for GradeGo import
├── images/jeeadv-2026-p1-che-q8/1.png      ← figures referenced from the question HTML
└── _rejected/jee-advanced-2026.jsonl       ← not for import; fix by hand
```

One line, formatted for readability:

```json
{
  "external_id": "jeeadv-2026-p2-mat-q3",
  "exam": "JEE Advanced", "exam_year": 2026, "paper": "Paper 2", "question_no": 3,
  "language": "en", "subject": "Maths", "chapter": "Differential Equations", "topic": null,
  "type": "MCQ_SINGLE", "difficulty": null,
  "question": "<p>Let \\(y : (-\\infty, \\infty) \\rightarrow (0, \\infty)\\) be the solution of ...</p>",
  "options": [{"label": "A", "body": "\\(\\sqrt{\\frac{5 + \\sqrt{35}}{2}}\\)"}, ...],
  "answer": ["B"], "solution": null, "images": [],
  "source_url": "https://jeeadv.ac.in/documents/p2_solutions_final.pdf",
  "answer_key_source": "JEE (Advanced) 2026 final answer key",
  "status": "OK"
}
```

What each `status` means:

| Status | Meaning |
|---|---|
| `OK` | Ready to import. |
| `NEEDS_REVIEW` | Imported but held for a person to fix: an extraction problem, a missing figure, an unexpressible key, or untagged. The reason is in the parsed record's `_notes` and on the preview page. |
| `BONUS` / `DROPPED` | Set from the official key. `DROPPED` questions are kept in `parsed/` but not exported. |

`solution` and `difficulty` are always `null` (project decision). Solutions are written by
teachers inside GradeGo, and the format says not to guess difficulty.

---

## 6. Rules built into the code

- **robots.txt is respected** (`PoliteClient.allowed()`), and sites that opt out or need a login
  are not crawled.
- **At least 3 seconds between requests** to the same host, with a User-Agent that identifies
  the project and a contact.
- **Nothing is downloaded twice.** PDFs and HTML pages are cached on disk.
- **Every request is logged** (`logs/downloads.jsonl`: URL, timestamp, SHA-256, status).
- **Downloads are dry runs unless `--execute` is given.**
- **Third-party sources are marked.** JEE Main manifests carry `third_party: true`. Only questions,
  options and answers are used; the sites' solutions are discarded.

---

## 7. What's built and what isn't (as of 2026-10-31)

| Area | State |
|---|---|
| JEE Advanced 2026 | Complete end to end (pilot). |
| JEE Advanced 2007–2025 | Papers listed in the manifest, not downloaded. No official answer keys exist for these years. |
| JEE Main 2013–2026 | Downloaded from Career Point, Vedantu and Resonance. **Not OCR'd and parsed like JEE Advanced**: each paper is transcribed from its page images with `transcribe/` (see `WORKFLOW.md`), progress in `data/tracker/jeemain.csv`. |
| Automated tagging (`tag/`) | Not built. Needs an LLM API key. The pilot tags are its test set. |
| NEET, MHT-CET | Not started. |
| `generate/` (practice questions) | Out of scope for the GradeGo PYQ export. |

### Adding a new source

1. Inspect the site first: robots.txt, page structure, whether files need a login. Record the
   findings in PROGRESS.md.
2. Write `crawlers/<site>.py` with `discover` and `download` subcommands, using
   `common.PoliteClient`, `get_page`, `write_manifest` and `download_entries`.
3. Write `parse/<source>.py` that produces records with the same fields as `parse/jeeadv.py`.
   Reuse `parse/common.py` and `extract/pdf_crop.py`.
4. Add the exam key to `OUT_NAMES` in `export/gradego.py` and `export/preview.py`.

---

## 8. Troubleshooting

| Symptom | Cause / fix |
|---|---|
| `llama-server binary not found` | Run `brew install llama.cpp`. |
| Inline maths looks garbled (`��`, fractions split over lines) | Marker ran without `--force_ocr`. `extract/run_marker.py` always passes it; delete the bad output folder and re-run. |
| `ValueError: can't locate Q<n>` from the parser | Marker lost both the `Q.n` marker and the question's opening words. Look at the `.md` around that question; locating usually needs a small rule in `parse_paper()`. |
| `answer Q<n> out of order` | The PDF text layer has a different question order. Check `SUBJECT_ORDER` and the PDF. |
| Wrong subject on a block of questions | `SUBJECT_ORDER` for that year is wrong. Read the first question of each block. |
| A question is in `_rejected/` | It can't form a valid line (for example its options got mixed with another question's). Fix it by hand from the PDF. |
| Want to redo one stage | Delete that stage's output and re-run it. Earlier stages are cached; `raw/` and `extracted/` are never overwritten. |
