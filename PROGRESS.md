# Progress

Last updated: 2026-11-27

## Decisions (agreed with Vaibhav, 2026-10-28)

Target format: GradeGo `question-format.md` (JSONL, one question per line). The format wins over the original brief.

1. The GradeGo export is **PYQ-only**. Practice questions (OpenStax, HF datasets, LLM-generated) wait for a second format.
2. Board exams (CBSE / Maharashtra Class 9–12) are out of scope: the format only allows JEE Main, JEE Advanced, NEET and MHT-CET.
3. `solution` and `difficulty` are exported as `null`. No generated solutions or LLM difficulty in the export.
4. The internal `taxonomy/` uses IDs and confidence scores, but only chapter/topic **names** are exported. The pilot year doubles as the 50–100 question sample GradeGo needs for chapter mapping.
5. NEET: export `Biology`; keep Botany/Zoology internally.
6. Marks, section and the original question type are kept internally; export uses `MCQ_SINGLE` / `MCQ_MULTI` / `NUMERIC`.
7. Paragraph questions: the shared passage is copied into each question's HTML.
8. A final key accepting more than one option for a single-correct question → `answer: ["A","B"]` with `MCQ_SINGLE`.
9. A numeric range `a–b` → `value: (a+b)/2, tolerance: (b-a)/2`. Asymmetric or "either value" answers → `NEEDS_REVIEW`.
10. JEE Advanced: `paper` = `"Paper 1"` / `"Paper 2"`; ids look like `jeeadv-2026-p1-phy-q12`.
11. Extraction: try Marker first; ask about a Mathpix key if too many questions end up `NEEDS_REVIEW` for their maths.

## Sources inspected

### JEE Advanced: jeeadv.ac.in (inspected 2026-10-28)
- No robots.txt (404), so nothing is disallowed. We still wait 3 s between requests.
- Homepage: 2026 papers (English/Hindi), provisional keys, **final keys** (`documents/p{1,2}_solutions_final.pdf`, labelled "Final Answer Key"; about 2.4 MB each, probably including solutions, of which we take only the answers).
- `archive.html`: question papers 2007–2025 (English/Hindi separate from 2019; a single file per paper before that) plus AAT papers (ignored). **No answer keys for past years.**
- Manifest: `data/manifests/jeeadv.jsonl` (60 entries).
- **Downloaded 2026-11-28** (`crawlers.jeeadv download --all --execute`): question papers 2007–2025 (Paper 1 and 2; English, or the single bilingual file before 2019), 38 files + the 4 from 2026, 1,208 pages, all open. 2007–2013, 2015, 2016 and 2019 are scans with no text layer; the rest have text. **2014 Paper 1 prints the official answer after each question** ("Answer: (A), (B) and (C)"); no other year does in the text layer (scanned years to be checked by eye). 2017 Paper 1 starts with two stray bytes before `%PDF`, harmless.
- Answer keys and solutions for 2013–2026: Resonance has a JEE Advanced section on the same portal and lead form as JEE Main (`jee-advanced.aspx`, pages `JEE-Advanced/<year>/Answer-Key-Solution.aspx`); `crawlers/resonance.py --exam advanced` added 2026-11-28. **Downloaded 2026-11-28: 182 PDFs, 1,327 pages, 0 errors** (`data/manifests/jeeadv_resonance.jsonl`, files in `data/raw/jeeadv/<year>/paper<N>/resonance_*`). Question papers (we have the official ones) and Hindi copies are skipped. Coverage: 2021–2026 answer key and worked solutions per subject, both papers (2021's form has no City field, now optional); 2018 and 2020 answer key per paper + solutions per subject; 2019 solutions per subject; 2013, 2015, 2017 answer keys for every question-paper code + one full solution per paper; **2014 and 2016 answer keys only (no worked solutions)**. Before 2013 (IIT-JEE 2007–2012) Resonance has no JEE Advanced page; those papers have no key yet. Career Point has at least 2024 with solutions (backup). SATHEE (sathee.iitk.ac.in, IIT Kanpur) lists ~6,000 JEE Main PYQ pages for 2022–2025 but answers automated browsers with 403, so it is not used.

### JEE Main (inspected 2026-10-28)
- nta.ac.in (home + /Downloads): no JEE Main question papers or answer keys linked.
- jeemain.nta.nic.in returned 403 to our User-Agent (Akamai). jeemain.nta.ac.in has an expired TLS certificate; not inspected (we don't skip certificate checks).
- Third-party sites the user suggested (listing pages only, nothing downloaded):
  - questions.examside.com: robots.txt `Content-Signal: search=yes, ai-train=no, use=reference` and `Disallow: /` for AI crawlers. Not used.
  - vedantu.com, ecareerpoint.com (Career Point): "Question Paper with Solution" pages for 2013–2026, mixing their own solutions in. No NTA question IDs.
  - selfstudys.com: robots.txt allows crawling (it explicitly allows AI crawlers). The listing mentions "memory-based" papers many times, so some are reconstructions, not the official paper.
- The format allows a third-party site only when the official paper is unavailable, with the site recorded in `source_url` and flagged; solutions from these sites are not allowed.
- **Decision (2026-10-28): the user chose to crawl the third-party sites (option C).** Applied as follows:
  - examside: **not crawled**. Its robots.txt disallows AI crawlers and only signals `use=reference`.
  - selfstudys: **not crawled**. PDFs are behind a login (the viewer's `source` is empty until sign-in; 30-download limit). We don't get around logins.
  - vedantu, careerpoint: crawled through `crawlers/vedantu.py` and `crawlers/careerpoint.py`. Only questions, options and answers are used; `solution` stays `null`; `source_url` = the site; `third_party: true` in the manifests.
  - Career Point manifest: 162 PDFs (2013–2026). The 2013–2017 papers are single offline papers with no date on the page, to be read from the PDF.
  - Vedantu manifest: 158 PDFs (2014–2025). The 2014–2018 papers are offline sets (Set A/E/W...) recorded as `set_code`. The 2026 pages are "Login Required" and skipped; the page for 8 Apr 2025 Shift 1 has no PDF.
  - Coverage: 158 unique dated shifts 2018–2026 + offline papers 2013–2017. 2019–2025 are mostly covered by both sites, which lets us cross-check answer keys (no official key: disagreement → `NEEDS_REVIEW`).
  - Estimated size: Vedantu 1–19 MB per PDF (about 1.3 GB), Career Point about 1–2 MB per PDF (about 0.2 GB). About 320 requests at 3 s, so about 20+ minutes.
  - **Downloaded 2026-10-29** (user approved): 320 PDFs, 0 errors, 939 MB.
  - Profile after download: Career Point = 5,232 pages, all with a text layer, NTA layout (`Q.n`, options `(1)-(4)`, `Ans. [n]`, `Sol.`). Vedantu = 14,113 pages; 38 PDFs (mostly 2021) are scans with no text layer, and some are **retyped/memory-based** (e.g. 2024 27 Jan S1: 15 pages of "Question: … Options: (a)… Answer: (b)", no question numbers). Plan: Career Point as the question-text source; Vedantu for answer cross-checks and 2014–2017 set papers.

- **Decision (2026-11-08): the user wants Resonance's JEE Main solutions** (resonance.ac.in, 2013-2025), overriding "solutions from these sites are not allowed" for this source. `crawlers/resonance.py` drives Chrome through the lead form (email, mobile, city) and the OTP, which the user types in the terminal; the user runs it. robots.txt allows the pages.
  - Sample (2 Apr 2025 S1 Physics, 10 pages): one PDF per subject, NTA numbering (Physics 26-50), `Ans. (n)`, `Sol.`. Text layer present but fractions, roots and Greek letters are garbled and figures are images, so it needs Marker OCR like the others.
  - Quality varies: Q33's solution uses different numbers from its question (10 V/100 Ω vs 25 V/400 Ω), Q44 ends in "cm" for metres, Q46 and Q36 have partial working. Solutions need a check before import.
  - Matching to our questions: by date + shift + subject, then question text similarity (not number alone).
  - First run (2026-11-09, 2025 only, list mode): no OTP was asked; the PDF links appeared right after the lead form. 55 PDFs = all 19 shifts × 3 subjects except 3 Apr Physics (both shifts), which open a viewer page (`jeemain.aspx?uid=…`) that embeds the document from Scribd and blocks right-click/devtools. Not downloaded (we don't get around copy protection); the crawler lists them as "only on Scribd, skipped". The question papers for those shifts come from Career Point/Vedantu anyway.
  - All-years list run (2026-11-09): 2025 = 55 PDFs (2 Scribd-only); 2023 = 72 (24 shifts × 3, complete); 2022 = 56 (22 shifts, 10 Scribd-only); **2024 has no page** (the 2024 URL redirects to 2025; the crawler now skips redirected years). 2021 stopped because its page reloaded while the form was being filled; the crawler now retries.
  - Rest of the years (2026-11-09, list mode), after fixes checked offline against the saved pages: 2021 = 78 (26 shifts × 3, complete); 2020 = 47 (16 shifts; Sept folders use 2-digit years `02-09-20`, now read from the URL; 1 Scribd-only; the Jan "Detailed Analysis" PDFs are dropped); **2019 = nothing downloadable** (all 52 documents, incl. B.Arch, are Scribd-only, linked as `jeemian.aspx`); 2013–2018 are the pen-and-paper years: files are classified by name as question_paper / answer_key / solutions with a set code (offline) or date (online CBT), and Paper 2 (B.Arch), Hindi and analysis files are skipped (2018's Paper 2 is only recognisable from the "Off Line Mode - Paper 2" section row). Totals: 2018 = 11, 2017 = 10, 2016 = 19, 2015 = 12, 2014 = 9, 2013 = 9. **378 PDFs in all.**
  - **Downloaded 2026-11-09** (user ran `--execute`): 359 PDFs, 755 MB, all start with `%PDF`. 19 errors, all HTTP 404 on Resonance's own server (the page links them, the files are gone): every 2020 January solution for 7, 8 and 9 Jan (18 files, both shifts, all subjects) and 2021 27 Aug Shift 1 Mathematics (`Mathematics_v1.pdf`). Not retried: they are dead links, not network failures. Those shifts have no Resonance solutions; question papers come from Career Point/Vedantu.

### MHT-CET (researched 2026-11-28)
- **No official public source.** CET Cell publishes each session's question paper and answer key only inside the candidate login (application number + password), after the exam. Its public sites (cetcell.mahacet.org, mahacet.org, info.mahacet.org), including all Wayback captures since 2016, hold only notices and brochures.
- What is online is third-party: Careers360 (session pages with **memory-based** questions typed in HTML with LaTeX, partial, "unofficial", sometimes garbled; PDFs behind a sign-up), PW, Prepp, Selectyouruniversity, Aglasem, CollegeDekho. Not good enough for an official PYQ bank as is.
- Checked 2026-11-28 at the user's suggestion: questions.examside.com **not used** (robots.txt disallows AI crawlers by name and signals `use=reference`, as on 2026-10-28). vedclass.com (robots.txt allows it; questions with LaTeX in the page's JSON) is a question-bank and paper-generator vendor for institutes, i.e. a competitor, "All Rights Reserved"; its MHT-CET questions carry no date, shift or source and its solutions are machine-written with hedged answers ("the most likely intended answer", duplicate options). **The user decided on 2026-11-28 to crawl it anyway** (`crawlers/vedclass.py`): MHT-CET 2004–2012 and 2014–2026, Physics, Chemistry, Mathematics, English. Treat as third-party: no paper/shift (label by year), no chapter (needs tagging), answers to be checked (hedged solutions → NEEDS_REVIEW).
- **Vedclass downloaded 2026-11-28:** all 66 subject pages complete (16,730 question rows, 1,467 figures, nothing missing). 16,474 distinct questions: 256 are tagged with two exam years (asked again later) and appear on both years' pages; convert once per `id` and keep every year. Each question's own exam-year tag matches its page. Per year about 50 per subject up to 2019 (2007–2012, 2016–2018; 2004 and 2014 only 1–2 questions; 2005, 2006, 2015 empty), then 1,400–2,500 per year from 2020 (all sessions of the year, no date or shift). Chemistry has more than 50 in some early years (e.g. 63 in 2007). 25 questions have no solution and 3 have empty options. Saved under `data/raw/mhtcet/vedclass/` (not in git); manifest `data/manifests/mhtcet_vedclass.jsonl`.
- **Conversion (`export/vedclass.py`, started 2026-11-28):** `tagset` writes tagging batches, `merge` keeps the chapter tags in `data/tags/mhtcet/vedclass-<year>.json` (in git), `build` makes JSONL + preview in `data/work/mhtcet/vedclass/<year>/`, `release` copies to `data/final/pyq-data/mht-cet-<year>.jsonl`. A repeated question goes under its first year (2025 has 2,362 of its own). Subject comes from the tag, not the site's page: 12 of 95 on the 2025 Chemistry page were Physics or Maths. NEEDS_REVIEW when the solution's leading letter disagrees with the answer, the solution hedges, options repeat or are empty, or `$` is unpaired: 43 of 2,362 in 2025. `paper` is null and `question_no` counts the year's questions in site order (no printed number exists). No logarithm chapter in the MHT-CET list: such questions go to Functions.
- **Sample for review:** 2025 site page 1 of each subject, 291 questions (5 flagged), GradeGo dry-run import 291 ok, 0 errors. The user approved the sample on 2026-11-28.
- **2025 fully tagged (2026-11-28):** 2,362 questions (Physics 776, Chemistry 785, Maths 801; 23 moved from the site's subject), every chapter used, Std XI/XII split close to the syllabus 20/80. 43 NEEDS_REVIEW. GradeGo dry-run import: 2,362 ok, 0 errors. Galvanometer conversion (shunt, ammeter, voltmeter) is tagged Current Electricity, as in the Std XII textbook.
- **Flagged questions checked by solving them (2026-11-28, user's request: review later in GradeGo, fix what can be fixed):** `reviewset` + `data/tags/mhtcet/vedclass-<year>.review.json` (ok / answer corrected / keep). 2025: 43 flagged → 16 ok, 5 answers corrected, 22 kept for review. 2026: 46 → 15 ok, 4 corrected, 27 kept. Every corrected answer was re-checked before import; the source solution is dropped where it argues the old answer.
- **Imported into GradeGo (2026-11-28):** MHT-CET 2025 (2,340 active + 22 inactive) and 2026 (2,545 + 27); files `data/final/pyq-data/mht-cet-2025.jsonl`, `mht-cet-2026.jsonl` + images. Then 2024 (2,381 active + 9 inactive; 21 flagged → 11 ok, 1 corrected, 9 kept) and 2023 (1,852 + 5; 9 flagged → 3 ok, 1 corrected, 5 kept). A correction that depends on an unreadable figure is kept for review, not applied.
- **All of Vedclass MHT-CET imported (2026-11-28):** 16,474 questions, 2004–2026 (19 years; Physics 5,495, Chemistry 5,381, Maths 5,598), 16,365 active and 109 inactive for review (duplicate options, no option correct, garbled text, or Biology questions filed under Chemistry). Files `data/final/pyq-data/mht-cet-<year>.jsonl` + images; re-running the importer on them rebuilds the same set on a new server. A converter bug let a hand-marked `keep` stay active when the question had no automatic flag (one 2022 Biology question); fixed, the 2022 file re-released and that question set inactive in the local database.
- Syllabus gaps seen while tagging: no periodic-table, group 13–15 (p-block), statistics or logarithm chapter in the MHT-CET list; such questions go to the nearest chapter (periodic trends → structure of atom or the group chapter, statistics → probability distributions, logarithms → functions).
- Options for the user: official papers from candidates' own CET Cell downloads (e.g. via institutes' students), or memory-based questions labelled as such (not origin PYQ), or practice from JEE Main/NEET PYQs tagged to MHT-CET chapters. Target Publications is excluded.

### Boards (first look 2026-11-28)
- CBSE: past board papers and marking schemes are on cbse.gov.in, which answers our crawler with 403 (Wayback route to try). cbseacademic.nic.in (no robots.txt rules) serves official **Sample Question Papers + Marking Schemes** per class, subject and year (`web_material/SQP/ClassXII_2025_26/<Subject>-SQP.pdf` / `-MS.pdf`).
- Board questions are mostly written answers: GradeGo needs a written-answer question type (marks, model answer) before importing them.

### Official documents from the Wayback Machine (2026-11-28)
- `crawlers/wayback.py` (`find` searches the archive's index, `add` lists a capture in `data/manifests/wayback.jsonl`, `download --execute` fetches it). For official papers and keys the exam bodies have taken down or serve only to browsers (neet.nta.nic.in answers 403; exams.nta.ac.in/NEET/ is gone).
- **NEET 2024 official NTA final keys** (all booklet codes, text layer): original 03.06.2024 (48 pages), revised 26.07.2024 after the Supreme Court ruling (52 pages), re-exam 30.06.2024 (4 pages).
- **JEE Advanced official IIT keys:** 2014 "Questions with Answers" P1/P2 (IIT Kharagpur, organising IIT), 2019 final keys P1/P2, **2023–2025 papers with the final answers marked** (the same kind of file as the 2026 pilot source). 2022's archived final key is a 404 capture. Not found yet: 2013, 2015–2018, 2020, 2021 (other organising IITs' sites to search).
- NTA's own `nta.ac.in/Download/ExamPaper/` (≈3,750 `Paper_<upload time>.pdf` files, served to us) holds UGC-NET, CSIR-NET, SWAYAM, CUET papers; samples from the weeks after NEET 2020 and 2024 were other exams, so NEET/JEE papers are not there.
- NEET 2020: nothing archived from ntaneet.nic.in; only coaching-site copies remain.

### NEET (2026-11-28)
- **Resonance** (`crawlers/resonance.py --exam neet`, same lead form; index `neet.aspx`, pages `NEET/<year>/Answer-Key-Solution.aspx`): **81 PDFs, 849 pages, 0 errors** (`data/manifests/neet_resonance.jsonl`, files in `data/raw/neet/<year>/`; 76 with a text layer, 5 scans). Question papers are kept (no official NEET papers downloaded yet); Hindi and regional-language keys skipped.
  - 2025: paper code 48, answer key + full solutions. 2023: solutions per subject (also the separate Manipur re-exam), answer keys for all codes. 2022: solutions per subject, paper code S3, answer key. 2021: answer key with solutions for 5 codes. 2019: solutions for codes G (20 May re-exam) and R3, keys for 6 codes. 2018: paper code QQ, keys for 5 codes. 2017: solutions per subject (code W), keys for 12 codes. 2016: NEET-II paper with solutions (code BB), question papers AA–DD, keys.
  - **AIPMT** (NEET's former name; `--exam aipmt`, `data/manifests/aipmt_resonance.jsonl`, same folders): **27 PDFs downloaded 2026-11-28**. 2016 AIPMT/NEET-I: question papers A–D, keys, paper with solutions (code C). 2015 Re-AIPMT: keys A–D, paper with solutions, paper code D. 2014: keys P–S only (the page's other file is an AIIMS mock test, skipped). 2012: Prelims and Mains, papers A–D, keys, solutions. No 2013 page (NEET-UG 2013) on Resonance.
  - **Gaps:** 2024 (the page redirects to 2025), 2020 (all 9 documents are Scribd-only, skipped), and 2013–2015 + NEET-I 2016, which Resonance files under AIPMT (`AIPMT/<year>/Answer-Key-Solution.aspx`, not crawled yet). Next: NTA's official NEET papers/keys for 2020 and 2024.

## JEE Main: transcription from page images (decided 2026-11-27)

- Marker OCR was too slow on this Mac (20–40 s/page; Low Power Mode, memory full) for ~10,700 pages, and the free Colab GPU was either unavailable or its OCR engine died silently (67 of 69 results empty). Dropped, with the Colab notebook.
- Instead each paper is **read from its page images and typed as GradeGo questions** (LaTeX maths, figures cropped from the page). Pilot 2026-11-27: 22 Jan 2025 Shift 1 Physics, 25 questions, 16 figures, 0 format issues, all 185 maths expressions render, GradeGo importer dry run 25/25. It also catches the source's own errors (Q26 question/solution mismatch, Q47 and Q50 typos, Q42/Q44 disputed answers), which OCR copies silently.
- Procedure and rules: `WORKFLOW.md`. Tools: `transcribe/`. State: `data/tracker/jeemain.csv` (486 units = paper × subject, 2013–2026; Resonance's per-subject PDF where downloaded, otherwise Career Point's whole paper).
- A session does one paper (three units); a person reviews the previews; reviewed units are released per year to `data/final/pyq-data/jee-main-<year>.jsonl` and imported with GradeGo's `db:import-pyq` (idempotent, so the same files rebuild a server's question bank).
- This replaces the planned `parse/careerpoint.py` + solution matching: Resonance and Career Point PDFs carry the question, answer and solution together.

## Done
- Project skeleton and venv (Python 3.14 from Homebrew, `.venv/`). Extra system dependency: `brew install llama.cpp` (Marker 2.0 runs its OCR model through llama-server).
- Crawlers: `crawlers/common.py` (polite client: robots.txt, 3 s per-host delay, descriptive UA; on-disk cache; `logs/downloads.jsonl`; `get_page` caches HTML under `data/raw/_pages/`; dry-run-by-default `download_entries`), `crawlers/jeeadv.py`, `crawlers/jeemain.py` (date/shift parsing), `crawlers/careerpoint.py`, `crawlers/vedantu.py`.
- **JEE Advanced 2026 pilot, end to end** (2026-10-29):
  - `extract/run_marker.py`: Marker with `--force_ocr` (without it inline maths is garbled). About 12 s/page on this Mac.
- `parse/jeeadv.py`: structure (subject/section/question numbers/answers) from the PDF **text layer** (sorted in visual order); each question located in Marker's Markdown by its `Q.n` marker, else by its first words, else right after the previous answer line. Marker supplies the LaTeX content.
  - `extract/pdf_crop.py`: options drawn as figures are cropped per option from the PDF using the (A)-(D) label positions; figures Marker lost (empty `![]()`) are re-cropped from the vector drawings, including figures in shared question stems.
  - `taxonomy/jee.json` v0.1: NCERT chapter names (pre- and post-2023), 87 chapters, no topics yet.
  - Tags: `data/parsed/jeeadv/2026.tags.json`, the pilot reference set (23 of 102 below 0.7 confidence).
  - `export/gradego.py` → `data/final/pyq-data/jee-advanced-2026.jsonl`: **101 questions, 94 OK, 7 NEEDS_REVIEW**; 1 structurally broken question (p1-phy-q16, options of two questions mixed) in `data/final/pyq-data/_rejected/`.
  - `validate/schema.py` (Pydantic model of the format), `validate/check_batch.py` (the format's pre-send checklist + maths delimiter/brace checks): 0 issues.
  - `export/preview.py` → `data/final/preview/jee-advanced-2026.html` (MathJax rendering; review items first).

## Pending
- [ ] User reviews the pilot (preview page) and sends the file to GradeGo for the chapter mapping.
- [ ] JEE Main: transcribe the 486 units (`python -m transcribe.tracker status`), review, release and import year by year. First unit `2025-01-22-s1-phy` transcribed, waiting for review.
- [ ] Automated tagger (LLM API) for scale; the pilot tags are its reference set.
- [ ] Decide how to get JEE Advanced answer keys for 2007–2025 (Wayback copies of jeeadv.ac.in proposed).
- [ ] NEET, MHT-CET papers. Chapter lists done 2026-11-08: `taxonomy/neet.json` (NMC NEET-UG 2026 syllabus, 82 chapters) and `taxonomy/mhtcet.json` (CET Cell 2026, 96 chapters), loaded into GradeGo by migration `20261108130000_neet_mhtcet_syllabus_chapters`. Open: NEET 2026 dropped chapters (e.g. Solid State, s-Block, Polymers) that pre-2026 PYQs use.

## Known issues / open questions
- Past JEE Advanced answer keys are not on the official site. Options: Wayback Machine copies of jeeadv.ac.in key URLs (official content, third-party mirror, so flag in `source_url`), or papers without keys go to `NEEDS_REVIEW`.
- Marker occasionally drops or reorders content on figure-heavy pages (matching questions with picture lists: p1-phy-q15/16; p1-che-q15). These stay NEEDS_REVIEW / rejected for manual fixing.
- JEE Main answers come from coaching sites, not NTA. `answer_key_source` must say so.

### JEE Main imported into GradeGo (2026-11-28)
- 2025 (57 units, all papers) and 2026 (30 units) were marked reviewed and imported at the user's request; review continues in GradeGo
  (flagged questions are imported switched off). 2026: 741 imported (731 active), 9 dropped. 2025: 1,423 imported (1,373 active), 2 dropped.
- Two 2025 questions set to DROPPED in their transcripts: 3 Apr S1 Physics Q45 (no option correct) and 23 Jan S1 Physics Q50
  (NTA bonus with misprinted data; its answer, 5 × 10^57, does not fit GradeGo's numeric answer).
- The transcription session's last uncommitted papers (2 Apr S2 to 4 Apr S1) were committed, and 4 Apr S2 to 8 Apr S2 transcribed,
  completing 2025. 2024 waits for the user's go-ahead.
- **2026-11-30: JEE Main 2013–2024 imported** (399 units, transcribed by the parallel sessions, marked reviewed at the user's request).
  11,726 questions imported (11,671 active, 55 inactive for review), 4 dropped. JEE Main in GradeGo is now complete: 13,890
  questions, 2013–2026, all 486 units imported. 16 Mar 2021 Shift 2 Physics Q15 set to DROPPED (no option correct).
