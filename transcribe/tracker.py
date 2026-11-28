"""The list of JEE Main papers to transcribe, one row per paper and subject, with where each stands.

data/tracker/jeemain.csv is the record of what is done and what is pending. A row's status moves
    pending -> transcribed -> reviewed -> released -> imported      (or skipped)
transcribed: written and checked by `transcribe.kit`, waiting for a person to review the preview.
reviewed:    a person compared the preview with the PDF and approved it.
released:    merged into data/final/pyq-data/jee-main-<year>.jsonl by `transcribe.release`.
imported:    loaded into GradeGo with its importer.

Usage:
    python -m transcribe.tracker init                 # add rows for downloaded papers (keeps existing rows)
    python -m transcribe.tracker status [--year 2025]
    python -m transcribe.tracker next [N]             # the next N pending rows
    python -m transcribe.tracker review               # rows waiting for review, with their previews
    python -m transcribe.tracker set UNIT [UNIT ...] STATUS [--note "..."]
"""

import argparse
import csv
import fcntl
import json
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TRACKER = ROOT / "data" / "tracker" / "jeemain.csv"
TRANSCRIBED = ROOT / "data" / "transcribed" / "jeemain"
MANIFESTS = ROOT / "data" / "manifests"
STATUSES = ["pending", "transcribed", "reviewed", "released", "imported", "skipped"]
FIELDS = ["unit", "year", "paper", "subject", "source", "file", "status", "questions", "review", "updated", "note"]
SUBJECTS = {"Physics": "phy", "Chemistry": "che", "Maths": "mat"}
# Resonance has one PDF per subject with questions, answers and solutions; Career Point has the
# whole paper (all subjects) with answers and solutions. Resonance first where it exists.
SOURCES = ["resonance", "careerpoint"]


def read() -> list[dict]:
    if not TRACKER.exists():
        return []
    with TRACKER.open(newline="") as f:
        return list(csv.DictReader(f))


def write(rows: list[dict]) -> None:
    rows.sort(key=order)
    TRACKER.parent.mkdir(parents=True, exist_ok=True)
    with TRACKER.open("w", newline="") as f:
        w = csv.DictWriter(f, FIELDS)
        w.writeheader()
        w.writerows(rows)


def order(row: dict):
    """Newest year first; within a year by paper, then Physics, Chemistry, Maths."""
    return (-int(row["year"]), row["unit"].rsplit("-", 1)[0], list(SUBJECTS).index(row["subject"]))


def get(unit: str) -> dict:
    for row in read():
        if row["unit"] == unit:
            return row
    raise SystemExit(f"No unit {unit!r} in {TRACKER.relative_to(ROOT)}")


def update(unit: str, **fields) -> None:
    """Changes one unit's row. Locked, so several units can be built at the same time."""
    lock = ROOT / "data" / "work" / "tracker.lock"
    lock.parent.mkdir(parents=True, exist_ok=True)
    with lock.open("w") as held:
        fcntl.flock(held, fcntl.LOCK_EX)
        rows = read()
        for row in rows:
            if row["unit"] == unit:
                row.update({k: str(v) for k, v in fields.items()}, updated=date.today().isoformat())
                write(rows)
                return
    raise SystemExit(f"No unit {unit!r}")


def paper_key(entry: dict) -> str:
    """The paper part of a unit id: the download folder (2025-01-22-s1), or <year>-offline."""
    folder = Path(entry["local_path"]).parent.name
    return f"{entry['year']}-offline" if folder == "undated" else folder


def init() -> None:
    rows = read()
    have = {r["unit"] for r in rows}
    papers: dict[str, dict] = {}   # paper key -> {"year", "paper", subject -> (source, file)}
    for source in SOURCES:
        for line in (MANIFESTS / f"jeemain_{source}.jsonl").read_text().splitlines():
            e = json.loads(line)
            if not (ROOT / e["local_path"]).exists():
                continue
            if source == "resonance" and e["kind"] != "question_paper_with_solutions":
                continue   # the pen-and-paper years' keys and solutions by set code are not used
            if source == "careerpoint" and e["kind"] != "question_paper_with_key":
                continue
            key = paper_key(e)
            p = papers.setdefault(key, {"year": e["year"], "paper": e.get("paper") or ""})
            subjects = [{"Mathematics": "Maths"}.get(e["subject"], e["subject"])] if e.get("subject") else list(SUBJECTS)
            for s in subjects:
                p.setdefault(s, (source, e["local_path"]))
    added = 0
    for key, p in papers.items():
        for subject, slug in SUBJECTS.items():
            unit = f"{key}-{slug}"
            if subject not in p or unit in have:
                continue
            source, file = p[subject]
            rows.append({"unit": unit, "year": p["year"], "paper": p["paper"], "subject": subject, "source": source,
                         "file": file, "status": "pending", "questions": "", "review": "", "updated": "", "note": ""})
            added += 1
    write(rows)
    print(f"{added} rows added; {len(rows)} in {TRACKER.relative_to(ROOT)}")


def status(year: int | None) -> None:
    rows = [r for r in read() if year is None or int(r["year"]) == year]
    by_year: dict[str, Counter] = {}
    for r in rows:
        by_year.setdefault(r["year"], Counter())[r["status"]] += 1
    print(f"{'year':6}" + "".join(f"{s:>13}" for s in STATUSES) + f"{'total':>8}")
    for y in sorted(by_year, reverse=True):
        c = by_year[y]
        print(f"{y:6}" + "".join(f"{c[s] or '':>13}" for s in STATUSES) + f"{sum(c.values()):>8}")
    total = Counter(r["status"] for r in rows)
    print(f"{'all':6}" + "".join(f"{total[s] or '':>13}" for s in STATUSES) + f"{len(rows):>8}")
    q = sum(int(r["questions"] or 0) for r in rows)
    print(f"\n{q} questions transcribed so far.")


def show_next(n: int) -> None:
    pending = [r for r in read() if r["status"] == "pending"][:n]
    for r in pending:
        print(f"{r['unit']:28} {r['subject']:10} {r['source']:12} {r['file']}")
    if not pending:
        print("Nothing pending.")


def review() -> None:
    waiting = [r for r in read() if r["status"] == "transcribed"]
    for r in waiting:
        d = TRANSCRIBED / r["year"] / r["unit"]
        flag = f"{r['review']} to check" if r["review"] not in ("", "0") else "no flags"
        print(f"{r['unit']:28} {r['questions']:>3} questions, {flag:14} {(d / 'preview.md').relative_to(ROOT)}")
    if not waiting:
        print("Nothing waiting for review.")


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init")
    s = sub.add_parser("status")
    s.add_argument("--year", type=int)
    n = sub.add_parser("next")
    n.add_argument("n", type=int, nargs="?", default=3)
    sub.add_parser("review")
    st = sub.add_parser("set")
    st.add_argument("args", nargs="+", help="UNIT [UNIT ...] STATUS")
    st.add_argument("--note")
    a = ap.parse_args()
    if a.cmd == "init":
        init()
    elif a.cmd == "status":
        status(a.year)
    elif a.cmd == "next":
        show_next(a.n)
    elif a.cmd == "review":
        review()
    else:
        *units, new = a.args
        if new not in STATUSES or not units:
            raise SystemExit(f"Usage: set UNIT [UNIT ...] STATUS   (STATUS one of {', '.join(STATUSES)})")
        for unit in units:
            get(unit)
            update(unit, status=new, **({"note": a.note} if a.note is not None else {}))
        print(f"{len(units)} set to {new}")


if __name__ == "__main__":
    main()
