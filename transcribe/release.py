"""Merges a year's approved units into the GradeGo import file, then records the import.

    python -m transcribe.release 2025              # reviewed units -> data/final/pyq-data/jee-main-2025.jsonl (+ images)
    python -m transcribe.release 2025 --imported   # after GradeGo's importer ran: released -> imported

The file always holds every reviewed, released and imported unit of the year, so it can be imported
again on any database (GradeGo skips questions it already has).
"""

import argparse
import json
import shutil

from transcribe import tracker
from validate.check_batch import check

FINAL = tracker.ROOT / "data" / "final" / "pyq-data"
GRADEGO = "~/Bega/REA/gradego"


def release(year: int) -> None:
    rows = [r for r in tracker.read() if int(r["year"]) == year and r["status"] in ("reviewed", "released", "imported")]
    if not rows:
        raise SystemExit(f"No reviewed units in {year}.")
    questions = []
    for r in rows:
        folder = tracker.TRANSCRIBED / r["year"] / r["unit"]
        for line in (folder / "questions.jsonl").read_text().splitlines():
            q = json.loads(line)
            for rel in q["images"]:
                (FINAL / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(folder / rel, FINAL / rel)
            questions.append(q)
    out = FINAL / f"jee-main-{year}.jsonl"
    out.write_text("".join(json.dumps(q, ensure_ascii=False) + "\n" for q in questions))
    _, issues = check(out)
    if issues:
        out.unlink()
        raise SystemExit("Not released:\n  " + "\n  ".join(issues))
    new = [r["unit"] for r in rows if r["status"] == "reviewed"]
    for unit in new:
        tracker.update(unit, status="released")
    print(f"{out.relative_to(tracker.ROOT)}: {len(questions)} questions from {len(rows)} units ({len(new)} newly released)")
    print(f"\nImport into GradeGo (check first with --dry-run):\n"
          f'  cd {GRADEGO} && npm run db:import-pyq -w api -- "{out}" --dry-run\n'
          f'  cd {GRADEGO} && npm run db:import-pyq -w api -- "{out}"\n'
          f"then: .venv/bin/python -m transcribe.release {year} --imported")


def imported(year: int) -> None:
    units = [r["unit"] for r in tracker.read() if int(r["year"]) == year and r["status"] == "released"]
    for unit in units:
        tracker.update(unit, status="imported")
    print(f"{len(units)} units of {year} marked imported")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("year", type=int)
    ap.add_argument("--imported", action="store_true", help="mark released units as imported")
    a = ap.parse_args()
    imported(a.year) if a.imported else release(a.year)


if __name__ == "__main__":
    main()
