"""Runs Marker over one JEE Main year's downloaded PDFs, from the manifests.

Lists the files, their page counts and an estimated time by default; --execute runs Marker
(extract.run_marker) on each. Safe to stop and rerun: files already extracted are skipped. A file
Marker fails on is reported and skipped, and the run carries on.

Usage:
    python -m extract.run_year 2025                       # list only
    python -m extract.run_year 2025 --execute
    python -m extract.run_year 2025 --sources resonance --execute
"""

import argparse
import json
import subprocess
import time
from pathlib import Path

import pypdfium2

from extract.run_marker import ROOT, extract, out_dir

SECONDS_PER_PAGE = 12
MANIFESTS = {
    "careerpoint": ROOT / "data" / "manifests" / "jeemain_careerpoint.jsonl",
    "resonance": ROOT / "data" / "manifests" / "jeemain_resonance.jsonl",
    "vedantu": ROOT / "data" / "manifests" / "jeemain_vedantu.jsonl",
}


def pdfs(year: int, sources: list[str]) -> list[Path]:
    found = []
    for source in sources:
        for line in MANIFESTS[source].read_text().splitlines():
            e = json.loads(line)
            path = ROOT / e["local_path"]
            if e["year"] == year and path.exists():
                found.append(path)
    return sorted(set(found))


def done(pdf: Path) -> bool:
    return (out_dir(pdf) / pdf.stem / f"{pdf.stem}.md").exists()


def hours(seconds: float) -> str:
    return f"{seconds / 3600:.1f} h"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("year", type=int)
    ap.add_argument("--sources", default="careerpoint,resonance", help="comma-separated: " + ", ".join(MANIFESTS))
    ap.add_argument("--execute", action="store_true", help="run Marker (default: list only)")
    args = ap.parse_args()

    files = pdfs(args.year, args.sources.split(","))
    pages = {pdf: len(pypdfium2.PdfDocument(pdf)) for pdf in files}
    todo = [pdf for pdf in files if not done(pdf)]
    todo_pages = sum(pages[pdf] for pdf in todo)
    for pdf in files:
        print(f"  {'[done]' if pdf not in todo else '      '} {pages[pdf]:3d} pages  {pdf.relative_to(ROOT)}")
    print(
        f"\n{len(files)} PDFs, {sum(pages.values())} pages; {len(todo)} to extract "
        f"({todo_pages} pages, about {hours(todo_pages * SECONDS_PER_PAGE)})"
    )
    if not args.execute:
        print("List only. Add --execute to run Marker.")
        return

    failed, start, pages_done = [], time.time(), 0
    for i, pdf in enumerate(todo, 1):
        print(f"\n== {i}/{len(todo)}: {pdf.relative_to(ROOT)} ({pages[pdf]} pages)", flush=True)
        try:
            extract(pdf)
        except subprocess.CalledProcessError as err:
            print(f"[error] Marker failed (exit {err.returncode}); skipping")
            failed.append(pdf)
            continue
        pages_done += pages[pdf]
        per_page = (time.time() - start) / pages_done
        left = sum(pages[p] for p in todo[i:])
        print(f"   {per_page:.0f} s/page so far, about {hours(left * per_page)} left", flush=True)

    print(f"\nExtracted {len(todo) - len(failed)} of {len(todo)} in {hours(time.time() - start)}.")
    for pdf in failed:
        print(f"  failed: {pdf.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
