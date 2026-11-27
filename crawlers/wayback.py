"""Official exam documents that are no longer online, from the Internet Archive's Wayback Machine.

Exam bodies take papers and answer keys down after a year or two (NTA's NEET 2024 keys were at
exams.nta.ac.in/NEET/images/, which now returns 404), and some exam sites refuse crawlers. The
Wayback Machine keeps copies of what it captured; its index (CDX API) lists them. The content is the
exam body's own; the archive is only where it is kept, so `source_url` is the archived copy and
`original_url` the official address. web.archive.org has no robots.txt rules.

Usage:
    python -m crawlers.wayback find exams.nta.ac.in/NEET/ [--grep key|paper]
    python -m crawlers.wayback add neet 2024 answer_key 20240603212939 https://exams.nta.ac.in/NEET/images/NEET_UG_2024_KEY_03.06.2024.pdf
    python -m crawlers.wayback download            # dry run: what would be fetched
    python -m crawlers.wayback download --execute

`add` records a capture in data/manifests/wayback.jsonl (the file goes to
data/raw/<exam>/<year>/<nta|iit>_<file name>); `download` fetches the unmodified capture (the `id_` form).
"""

import argparse
import re

import httpx

from .common import MANIFEST_DIR, PoliteClient, download_entries, read_manifest, write_manifest

MANIFEST = MANIFEST_DIR / "wayback.jsonl"
CDX = "https://web.archive.org/cdx/search/cdx"
EXAMS = {"neet": "NEET", "jeemain": "JEE Main", "jeeadv": "JEE Advanced"}
# File-name prefix saying whose document it is: NTA runs NEET and JEE Main, the IITs JEE Advanced.
BODY = {"neet": "nta", "jeemain": "nta", "jeeadv": "iit"}
KINDS = {"question_paper", "answer_key", "answer_key_final", "answer_key_provisional", "solutions"}


def find(prefix: str, pattern: str | None) -> None:
    try:
        resp = PoliteClient().get(f"{CDX}?url={prefix}&matchType=prefix&collapse=urlkey&fl=timestamp,original"
                                  "&filter=mimetype:application/pdf&limit=20000")
    except httpx.HTTPError as err:
        raise SystemExit(f"The archive's index did not answer ({err.__class__.__name__}); try again later.")
    for line in resp.text.splitlines():
        if not pattern or re.search(pattern, line, re.I):
            print(line)


def add(exam: str, year: int, kind: str, timestamp: str, url: str) -> None:
    entries = read_manifest(MANIFEST) if MANIFEST.exists() else []
    if any(e["original_url"] == url for e in entries):
        raise SystemExit(f"Already listed: {url}")
    name = url.rsplit("/", 1)[-1]
    entries.append({
        "exam": EXAMS[exam], "year": year, "paper": None, "kind": kind, "language": "en",
        "source_site": "web.archive.org", "third_party": False,
        "url": f"https://web.archive.org/web/{timestamp}id_/{url}", "original_url": url, "captured": timestamp,
        "local_path": f"data/raw/{exam}/{year}/{BODY[exam]}_{name}",
    })
    write_manifest(MANIFEST, entries)
    print(f"Listed {name} ({len(entries)} in {MANIFEST.name})")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("find")
    f.add_argument("prefix")
    f.add_argument("--grep")
    a = sub.add_parser("add")
    a.add_argument("exam", choices=EXAMS)
    a.add_argument("year", type=int)
    a.add_argument("kind", choices=sorted(KINDS))
    a.add_argument("timestamp")
    a.add_argument("url")
    d = sub.add_parser("download")
    d.add_argument("--execute", action="store_true")
    args = ap.parse_args()
    if args.cmd == "find":
        find(args.prefix, args.grep)
    elif args.cmd == "add":
        add(args.exam, args.year, args.kind, args.timestamp, args.url)
    else:
        download_entries(read_manifest(MANIFEST), args.execute)


if __name__ == "__main__":
    main()
