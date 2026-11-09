"""Vedantu JEE Main papers (third-party; see crawlers/jeemain.py).

Site layout (inspected 2026-10-28):
- /jee-main/previous-year-question-paper links one page per year: /jee-main/<year>-question-paper
- Each year page links one page per shift (/jee-main/<year>-question-paper-<d>-<month>-shift-<n>)
  plus per-subject pages, which we skip because the full-paper PDF covers them.
- Each shift page embeds /content-files-downloadable/jee-main/<shift slug>.pdf
- 2014-2018 offline papers are listed by set code (/jee-main/<year>-question-paper-set-<x>).
- 2026 pages link /content-files/... instead and are marked "PDF Download (Login Required)".
  We don't get around logins, so those pages are skipped (PDF_RE only matches the free path).
- robots.txt does not disallow these paths.

Usage:
    python -m crawlers.vedantu discover
    python -m crawlers.vedantu download [--year 2024 ...] [--execute]
"""

import argparse
import re

from . import jeemain
from .common import MANIFEST_DIR, PAGE_CACHE, PoliteClient, download_entries, get_page, read_manifest, write_manifest

SITE = "vedantu"
BASE = "https://www.vedantu.com"
INDEX = BASE + "/jee-main/previous-year-question-paper"
MANIFEST = MANIFEST_DIR / "jeemain_vedantu.jsonl"
CACHE = PAGE_CACHE / SITE

YEAR_PAGE_RE = re.compile(r'href="(?:https://www\.vedantu\.com)?(/jee-main/(\d{4})-question-paper)"')
LINK_RE = re.compile(r'href="(?:https://www\.vedantu\.com)?(/jee-main/[^"#?]+)"')
SUBJECT_RE = re.compile(r"physics|chemistry|maths|mathematics", re.I)
SHIFT_RE = re.compile(r"shift-?(\d)", re.I)
SET_RE = re.compile(r"set-([a-z])$", re.I)
PDF_RE = re.compile(r"https://www\.vedantu\.com/content-files-downloadable/[^\"'\s>]+\.pdf")


def discover(client: PoliteClient) -> tuple[list[dict], list[str]]:
    index = get_page(client, INDEX, CACHE)
    years = sorted({(int(y), path) for path, y in YEAR_PAGE_RE.findall(index)})
    entries, unparsed = [], []
    for year, path in years:
        year_html = get_page(client, BASE + path, CACHE)
        shift_pages = sorted({
            p for p in LINK_RE.findall(year_html)
            if str(year) in p and "question-paper" in p and p != path and not SUBJECT_RE.search(p)
        })
        for p in shift_pages:
            html = get_page(client, BASE + p, CACHE)
            pdfs = sorted(set(PDF_RE.findall(html)))
            if not pdfs:
                gated = "Login Required" in html
                unparsed.append(f"{BASE + p}: {'login required, skipped' if gated else 'no PDF on page'}")
                continue
            slug = p.rsplit("/", 1)[-1]
            d = jeemain.parse_date(slug.replace("-", " "), year)
            m = SHIFT_RE.search(slug)
            s = SET_RE.search(slug)
            set_code = s.group(1).upper() if s else None
            for pdf in pdfs:
                entries.append(jeemain.entry(SITE, year, d, int(m.group(1)) if m else None, pdf, BASE + p, set_code))
            if d is None and set_code is None:
                unparsed.append(f"{BASE + p}: no date or set in slug")
    return entries, unparsed


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("discover")
    dl = sub.add_parser("download")
    dl.add_argument("--year", type=int, action="append")
    dl.add_argument("--execute", action="store_true")
    args = ap.parse_args()

    if args.cmd == "discover":
        entries, unparsed = discover(PoliteClient())
        write_manifest(MANIFEST, entries)
        print(f"{len(entries)} PDFs -> {MANIFEST}")
        for u in unparsed:
            print("  unparsed:", u)
    else:
        entries = [e for e in read_manifest(MANIFEST) if not args.year or e["year"] in args.year]
        download_entries(entries, args.execute)


if __name__ == "__main__":
    main()
