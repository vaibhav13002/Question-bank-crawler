# question-bank

Pipeline that collects official past-year exam questions (PYQs) and exports them as GradeGo
JSONL (`data/final/pyq-data/`). See `ARCHITECTURE.md` for how it works and `PROGRESS.md` for status and decisions.

## Setup

```
/opt/homebrew/bin/python3.14 -m venv .venv
.venv/bin/pip install httpx pydantic pymupdf markdown marker-pdf playwright
brew install llama.cpp
```

## Crawling

Every crawler writes a manifest first and downloads only with `--execute`:

```
.venv/bin/python -m crawlers.jeeadv discover
.venv/bin/python -m crawlers.jeeadv download --year 2026            # dry run
.venv/bin/python -m crawlers.jeeadv download --year 2026 --execute
```

Raw files: `data/raw/<exam>/<year>/<paper>/`. Downloads are logged to `logs/downloads.jsonl`
(URL, timestamp, SHA-256, status), and files already on disk are never fetched again.

### Resonance (JEE Main with solutions)

Behind an email/mobile/city form and an OTP, so run it in your own terminal. A Chrome window
opens, the script fills the form and asks for the OTP in the terminal:

```
.venv/bin/python -m crawlers.resonance --email you@example.com --mobile 98xxxxxxxx --city Mumbai --year 2025            # list only
.venv/bin/python -m crawlers.resonance --email you@example.com --mobile 98xxxxxxxx --city Mumbai --year 2025 --execute  # download
```

Leave out `--year` for every year (2013-2025). Unlocked pages are saved to
`data/raw/_pages/resonance/<year>.html`, the list to `data/manifests/jeemain_resonance.jsonl`.

## JEE Main (transcription)

Papers are typed from their page images into GradeGo questions, one paper and subject at a time.
The procedure, the rules and how to continue are in `WORKFLOW.md`; what is done and pending is in
`data/tracker/jeemain.csv`:

```
.venv/bin/python -m transcribe.tracker status        # progress by year
.venv/bin/python -m transcribe.tracker next 3        # what to do next
.venv/bin/python -m transcribe.pages 2025-01-22-s1-phy
.venv/bin/python -m transcribe.build 2025-01-22-s1-phy
.venv/bin/python -m transcribe.tracker review        # waiting for review, with previews
.venv/bin/python -m transcribe.release 2025          # reviewed units -> data/final/pyq-data/jee-main-2025.jsonl
```

## Pipeline (JEE Advanced)

```
.venv/bin/python -m extract.run_marker data/raw/jeeadv/2026/paper1/p1_solutions_final.pdf data/raw/jeeadv/2026/paper2/p2_solutions_final.pdf
.venv/bin/python -m parse.jeeadv 2026                 # -> data/parsed/jeeadv/2026.jsonl
#   chapter tags: data/parsed/jeeadv/2026.tags.json   (taxonomy IDs from taxonomy/jee.json)
.venv/bin/python -m export.gradego jeeadv 2026        # -> data/final/pyq-data/jee-advanced-2026.jsonl
.venv/bin/python -m validate.check_batch data/final/pyq-data/jee-advanced-2026.jsonl
.venv/bin/python -m export.preview jeeadv 2026        # -> data/final/preview/jee-advanced-2026.html
```

Extraction needs `pip install marker-pdf pymupdf markdown` and `brew install llama.cpp`.
