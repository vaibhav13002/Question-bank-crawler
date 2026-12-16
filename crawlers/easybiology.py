"""Easy Biology Class (easybiologyclass.com) AIPMT/NEET solved papers (third-party).

Site layout (inspected 2026-12-16):
- /neet-aipmt-previous-year-solved-question-papers-download-pdf/ links one page per paper: AIPMT 2005-2015
  (Preliminary and Main for 2007-2012), NEET 2016-2021.
- Each paper page links its PDF under /wp-content/uploads/ ("Original Solved Question Paper with Answer Key").
- robots.txt allows /wp-content/uploads/ and the post pages; we still wait 3 s between requests.
Used for the years no other source has (AIPMT 2005-2011, 2013, 2014). Answers are the site's, to be checked.

Usage:
    python -m crawlers.easybiology discover            # list the papers and their PDFs, write the manifest
    python -m crawlers.easybiology download [--year 2010 ...] [--execute]
"""

import argparse
import re

from .common import MANIFEST_DIR, PAGE_CACHE, PoliteClient, download_entries, get_page, read_manifest, write_manifest

SITE = "easybiology"
INDEX = "https://easybiologyclass.com/neet-aipmt-previous-year-solved-question-papers-download-pdf/"
MANIFEST = MANIFEST_DIR / "neet_easybiology.jsonl"
CACHE = PAGE_CACHE / SITE

PAGE_RE = re.compile(r'href="(https://easybiologyclass\.com/(neet-aipmt-(\d{4})-[^"/]*|neet-(\d{4})-[^"/]*)/)"', re.I)
PDF_RE = re.compile(r"https://(?:www\.)?easybiologyclass\.com/wp-content/uploads/[^\"'\s>]+\.pdf", re.I)


def describe(slug: str, year: int) -> tuple[str, str | None]:
    """(exam, paper) from a page slug: AIPMT up to 2015 (Preliminary / Main), NEET after."""
    exam = "AIPMT" if year <= 2015 and year != 2013 else "NEET"
    paper = "Main" if "-main-" in slug else "Preliminary" if "preliminary" in slug else None
    m = re.search(r"-pdf-(\d)$", slug)
    if m:
        paper = f"Phase {m.group(1)}"
    return exam, paper


def discover() -> None:
    client = PoliteClient()
    index = get_page(client, INDEX, CACHE)
    entries, seen = [], set()
    for url, slug, y1, y2 in PAGE_RE.findall(index):
        if url in seen:
            continue
        seen.add(url)
        year = int(y1 or y2)
        exam, paper = describe(slug, year)
        page = get_page(client, url, CACHE)
        pdfs = sorted(set(PDF_RE.findall(page)))
        print(f"{year} {exam:6} {paper or '':12} {len(pdfs)} pdf  {url}")
        for pdf in pdfs:
            name = pdf.rsplit("/", 1)[1]
            entries.append({"exam": exam, "year": year, "paper": paper, "kind": "question_paper_with_key", "subject": None,
                            "language": "en", "source_site": SITE, "third_party": True, "url": pdf, "page_url": url,
                            "local_path": f"data/raw/neet/{year}/{SITE}_{name}"})
            print(f"      {pdf}")
    write_manifest(MANIFEST, entries)
    print(f"{len(entries)} PDFs -> {MANIFEST.relative_to(MANIFEST.parent.parent.parent)}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("discover")
    d = sub.add_parser("download")
    d.add_argument("--year", type=int, action="append")
    d.add_argument("--execute", action="store_true")
    a = ap.parse_args()
    if a.cmd == "discover":
        discover()
    else:
        entries = [e for e in read_manifest(MANIFEST) if not a.year or e["year"] in a.year]
        download_entries(entries, a.execute)


if __name__ == "__main__":
    main()
