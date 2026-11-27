"""JEE Advanced crawler (jeeadv.ac.in).

Site layout (inspected 2026-10-28):
- Homepage lists the current year's papers (documents/p{1,2}_{english,hindi}.pdf),
  provisional keys (documents/p{n}_provisional_keys.pdf) and final keys
  (documents/p{n}_solutions_final.pdf).
- archive.html lists past papers only (past_qps/<year>_<paper>[_<Language>].pdf),
  2007-2025, plus AAT papers. No answer keys for past years.
- No robots.txt (404).

Usage:
    python -m crawlers.jeeadv discover                 # write the manifest
    python -m crawlers.jeeadv download --year 2026     # dry run: list what would be fetched
    python -m crawlers.jeeadv download --year 2026 --execute
    python -m crawlers.jeeadv download --all --execute    # every year in the manifest
"""

import argparse
import json
import re
from pathlib import Path

from .common import MANIFEST_DIR, RAW_DIR, PoliteClient, download

BASE = "https://jeeadv.ac.in/"
EXAM = "JEE Advanced"
MANIFEST = MANIFEST_DIR / "jeeadv.jsonl"

HOME_DOC_RE = re.compile(
    r"documents/p(?P<paper>[12])_(?P<kind>english|hindi|provisional_keys|solutions_final)\.pdf"
)
ARCHIVE_RE = re.compile(r"past_qps/(?P<year>\d{4})_(?P<paper>[12])(?:_(?P<lang>English|Hindi))?\.pdf")

HOME_KINDS = {
    "english": ("question_paper", "en"),
    "hindi": ("question_paper", "hi"),
    "provisional_keys": ("answer_key_provisional", None),
    "solutions_final": ("answer_key_final", None),
}


def raw_path(year: int, paper: int, url: str) -> Path:
    return RAW_DIR / "jeeadv" / str(year) / f"paper{paper}" / url.rsplit("/", 1)[-1]


def discover(client: PoliteClient) -> list[dict]:
    entries = []

    home = client.get(BASE).text
    year = int(re.search(r"<title>\s*JEE \(Advanced\) (\d{4})", home).group(1))
    for m in sorted(set(HOME_DOC_RE.finditer(home)), key=lambda m: m.group(0)):
        kind, lang = HOME_KINDS[m.group("kind")]
        entries.append(
            {"year": year, "paper": int(m.group("paper")), "kind": kind,
             "language": lang, "url": BASE + m.group(0)}
        )

    archive = client.get(BASE + "archive.html").text
    for m in ARCHIVE_RE.finditer(archive):
        lang = {"English": "en", "Hindi": "hi"}.get(m.group("lang"), "unknown")
        entries.append(
            {"year": int(m.group("year")), "paper": int(m.group("paper")),
             "kind": "question_paper", "language": lang, "url": BASE + m.group(0)}
        )

    seen, unique = set(), []
    for e in entries:
        if e["url"] not in seen:
            seen.add(e["url"])
            e["exam"] = EXAM
            e["local_path"] = str(raw_path(e["year"], e["paper"], e["url"]).relative_to(RAW_DIR.parent.parent))
            unique.append(e)
    unique.sort(key=lambda e: (e["year"], e["paper"], e["kind"], e["language"] or ""))
    return unique


def load_manifest() -> list[dict]:
    return [json.loads(line) for line in MANIFEST.read_text().splitlines() if line.strip()]


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("discover")
    dl = sub.add_parser("download")
    years = dl.add_mutually_exclusive_group(required=True)
    years.add_argument("--year", type=int, action="append")
    years.add_argument("--all", action="store_true", help="every year in the manifest")
    dl.add_argument("--language", default="en", help="question-paper language to fetch (keys are always fetched)")
    dl.add_argument("--include-provisional", action="store_true")
    dl.add_argument("--execute", action="store_true", help="actually download; default is a dry run")
    args = ap.parse_args()

    if args.cmd == "discover":
        entries = discover(PoliteClient())
        MANIFEST.parent.mkdir(parents=True, exist_ok=True)
        MANIFEST.write_text("".join(json.dumps(e) + "\n" for e in entries))
        years = sorted({e["year"] for e in entries})
        keys = sorted({e["year"] for e in entries if e["kind"] == "answer_key_final"})
        print(f"{len(entries)} entries, years {years[0]}-{years[-1]}; final keys for: {keys}")
        print(f"wrote {MANIFEST}")
        return

    selected = [
        e for e in load_manifest()
        if (args.all or e["year"] in args.year)
        and (e["kind"] != "question_paper" or e["language"] in (args.language, "unknown"))
        and (e["kind"] != "answer_key_provisional" or args.include_provisional)
    ]
    root = RAW_DIR.parent.parent
    client = PoliteClient() if args.execute else None
    for e in selected:
        dest = root / e["local_path"]
        if not args.execute:
            state = "on disk" if dest.exists() else "would download"
            print(f"[{state}] {e['year']} P{e['paper']} {e['kind']:<24} {e['url']} -> {e['local_path']}")
        else:
            print(f"[{download(client, e['url'], dest)}] {e['url']}")
    if not args.execute:
        print(f"\n{len(selected)} files. Dry run only; re-run with --execute to download.")


if __name__ == "__main__":
    main()
