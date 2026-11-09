"""Career Point (ecareerpoint.com) JEE Main papers (third-party; see crawlers/jeemain.py).

Site layout (inspected 2026-10-28):
- /jee-main-previous-year-question-paper links one page per year (2013-2026); the slugs vary
  (jee-main-<y>-question-paper, jee-main-<y>-answer-key, jee-main-<y>-answer-key-paper-solutions).
- Year pages hold tables "Date | Shift 1 | Shift 2" whose cells link PDFs on
  cms.careerpoint.ac.in/pdf/que_<n>.pdf. Older years have a single link.
- robots.txt: none on ecareerpoint.com (404); cms.careerpoint.ac.in allows everything.

Usage:
    python -m crawlers.careerpoint discover
    python -m crawlers.careerpoint download [--year 2024 ...] [--execute]
"""

import argparse
import html as htmllib
import re

from . import jeemain
from .common import MANIFEST_DIR, PAGE_CACHE, PoliteClient, download_entries, get_page, read_manifest, write_manifest

SITE = "careerpoint"
INDEX = "https://ecareerpoint.com/jee-main-previous-year-question-paper"
MANIFEST = MANIFEST_DIR / "jeemain_careerpoint.jsonl"
CACHE = PAGE_CACHE / SITE

YEAR_LINK_RE = re.compile(r'<a[^>]+href="(https://ecareerpoint\.com/jee-main-(\d{4})-[^"]+)"[^>]*>([^<]*)</a>', re.I)
PDF_RE = re.compile(r"https://cms\.careerpoint\.ac\.in/pdf/[^\"'\s>]+\.pdf")


def text(fragment: str) -> str:
    return " ".join(htmllib.unescape(re.sub(r"<[^>]+>", " ", fragment)).split())


def parse_year_page(page: str, year: int, page_url: str) -> tuple[list[dict], list[str]]:
    entries, unparsed, seen = [], [], set()
    for table in re.findall(r"<table.*?</table>", page, re.S | re.I):
        header = None
        for tr in re.findall(r"<tr.*?</tr>", table, re.S | re.I):
            cells = re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", tr, re.S | re.I)
            texts = [text(c) for c in cells]
            if header is None and not any(PDF_RE.search(c) for c in cells):
                header = texts
                continue
            if texts and "analysis" in texts[0].lower():
                continue  # paper-analysis write-ups, not question papers
            d = jeemain.parse_date(texts[0], year) if texts else None
            for i, cell in enumerate(cells):
                for pdf in PDF_RE.findall(cell):
                    col = header[i] if header and i < len(header) else ""
                    shift = jeemain.parse_shift(col) or jeemain.parse_shift(texts[i])
                    entries.append(jeemain.entry(SITE, year, d, shift, pdf, page_url,
                                                 context=f"{texts[0]} | {col}"))
                    seen.add(pdf)
    # Links outside tables (older years): use the text just before the link as context.
    for m in PDF_RE.finditer(page):
        pdf = m.group(0)
        if pdf in seen:
            continue
        seen.add(pdf)
        ctx = text(page[max(0, m.start() - 600):m.start()])[-150:]
        if "analysis" in ctx[-60:].lower():
            continue
        d = jeemain.parse_date(ctx, year, last=True)
        shift = jeemain.parse_shift(ctx)
        entries.append(jeemain.entry(SITE, year, d, shift, pdf, page_url, context=ctx))
        if d is None or shift is None:
            unparsed.append(f"{pdf}: date/shift unclear; context '{ctx[-80:]}'")
    return entries, unparsed


def discover(client: PoliteClient) -> tuple[list[dict], list[str]]:
    index = get_page(client, INDEX, CACHE)
    year_pages = {}
    for url, y, label in YEAR_LINK_RE.findall(index):
        if re.search(r"question paper|paper solution|answer key", label, re.I):
            year_pages.setdefault(int(y), url)
    entries, unparsed = [], []
    for year, url in sorted(year_pages.items()):
        e, u = parse_year_page(get_page(client, url, CACHE), year, url)
        entries += e
        unparsed += u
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
            print("  check:", u)
    else:
        entries = [e for e in read_manifest(MANIFEST) if not args.year or e["year"] in args.year]
        download_entries(entries, args.execute)


if __name__ == "__main__":
    main()
