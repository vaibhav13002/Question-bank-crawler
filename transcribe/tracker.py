"""The list of papers to transcribe, one row per paper and subject, with where each stands.

data/tracker/jeemain.csv (JEE Main, units like 2025-01-22-s1-phy), data/tracker/jeeadv.csv
(JEE Advanced, units like 2025-p1-phy) and data/tracker/neet.csv (NEET, units like 2025-c48-bot: year, paper
code, section) are the record of what is done and what is pending. A row's status moves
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
Add --exam jeeadv or --exam neet (before the command) for JEE Advanced or NEET; `set` finds the exam from the unit name.
"""

import argparse
import csv
import fcntl
import json
import re
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TRACKER = ROOT / "data" / "tracker" / "jeemain.csv"
TRANSCRIBED = ROOT / "data" / "transcribed" / "jeemain"
MANIFESTS = ROOT / "data" / "manifests"
STATUSES = ["pending", "transcribed", "reviewed", "released", "imported", "skipped"]
FIELDS = ["unit", "year", "paper", "subject", "source", "file", "status", "questions", "review", "updated", "note"]
# JEE Advanced rows also say where the answers and the worked solutions come from when that is not `file`:
# key = the answer_key_source text, key_file = the official key / answer-printed paper, sol_file = solutions.
EXAMS = {
    "jeemain": {"name": "JEE Main", "release": "jee-main", "fields": FIELDS},
    "jeeadv": {"name": "JEE Advanced", "release": "jee-advanced", "fields": FIELDS + ["key", "key_file", "sol_file"]},
    "neet": {"name": "NEET", "release": "neet", "fields": FIELDS + ["key", "key_file", "sol_file"]},
}


def exam_of(unit: str) -> str:
    if re.match(r"^\d{4}-p\d-", unit):
        return "jeeadv"
    if re.match(r"^\d{4}-c[a-z0-9]+-(phy|che|bot|zoo|bio1|bio2)$", unit):
        return "neet"
    return "jeemain"


def tracker_file(exam: str) -> Path:
    return ROOT / "data" / "tracker" / f"{exam}.csv"


def folder(row: dict) -> Path:
    """A unit's transcript folder: data/transcribed/<exam>/<year>/<unit> (the .py is next to it)."""
    return ROOT / "data" / "transcribed" / exam_of(row["unit"]) / row["year"] / row["unit"]
SUBJECTS = {"Physics": "phy", "Chemistry": "che", "Maths": "mat"}
# Resonance has one PDF per subject with questions, answers and solutions; Career Point has the
# whole paper (all subjects) with answers and solutions. Resonance first where it exists.
SOURCES = ["resonance", "careerpoint"]


def read(exam: str = "jeemain") -> list[dict]:
    path = tracker_file(exam)
    if not path.exists():
        return []
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def write(rows: list[dict], exam: str = "jeemain") -> None:
    rows.sort(key=order)
    path = tracker_file(exam)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, EXAMS[exam]["fields"])
        w.writeheader()
        w.writerows(rows)


SECTION_ORDER = ["phy", "che", "mat", "bot", "zoo", "bio1", "bio2"]


def order(row: dict):
    """Newest year first; within a year by paper, then Physics, Chemistry, Maths (NEET: Botany, Zoology)."""
    paper, slug = row["unit"].rsplit("-", 1)
    return (-int(row["year"]), paper, SECTION_ORDER.index(slug))


def get(unit: str) -> dict:
    exam = exam_of(unit)
    for row in read(exam):
        if row["unit"] == unit:
            return row
    raise SystemExit(f"No unit {unit!r} in {tracker_file(exam).relative_to(ROOT)}")


def update(unit: str, **fields) -> None:
    """Changes one unit's row. Locked, so several units can be built at the same time."""
    lock = ROOT / "data" / "work" / "tracker.lock"
    lock.parent.mkdir(parents=True, exist_ok=True)
    with lock.open("w") as held:
        fcntl.flock(held, fcntl.LOCK_EX)
        exam = exam_of(unit)
        rows = read(exam)
        for row in rows:
            if row["unit"] == unit:
                row.update({k: str(v) for k, v in fields.items()}, updated=date.today().isoformat())
                write(rows, exam)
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


ADV = ROOT / "data" / "raw" / "jeeadv"
OFFICIAL_KEY = {   # official final keys outside the papers (2023-2025: the paper with the final answers marked)
    2019: "iit_KEY-2019-Final-13.06.2019-P{n}.pdf",
    2023: "iit_Paper{n}_Final_Answer_Keys.pdf",
    2024: "iit_Paper{n}_English_2024_With_Final_Keys.pdf",
    2025: "iit_p{n}_solutions_final.pdf",
}


def init_jeeadv() -> None:
    """JEE Advanced 2007-2025, Paper 1 and 2, one row per subject.

    2007-2017: the official archived paper, which prints the official answer after each question;
    Resonance's whole-paper solutions (2013, 2015, 2017) supply worked solutions. 2018-2025: Resonance's
    per-subject solutions (questions, answers, working), answers from the official final key where one
    exists (2019, 2023-2025), else Resonance's. 2022 Physics and Chemistry: Resonance's solution files
    were lost in the download (same name as the answer key but for capitals), so the official paper
    and Resonance's answer key are used."""
    rows = read("jeeadv")
    have = {r["unit"] for r in rows}
    res = [json.loads(line) for line in (MANIFESTS / "jeeadv_resonance.jsonl").read_text().splitlines()]
    official = {(e["year"], e["paper"]): e["local_path"]
                for e in map(json.loads, (MANIFESTS / "jeeadv.jsonl").read_text().splitlines())
                if e["kind"] == "question_paper" and e.get("language") in ("en", "unknown", None)}

    def res_file(year, n, kind, subject=None):
        for e in res:
            if e["year"] == year and e["paper"] == n and e["kind"] == kind and \
                    (subject is None or {"Mathematics": "Maths"}.get(e.get("subject"), e.get("subject")) == subject):
                return e["local_path"]
        return ""

    added = 0
    for year in range(2025, 2006, -1):
        for n in (1, 2):
            paper = official[(year, n)]
            for subject, slug in SUBJECTS.items():
                unit = f"{year}-p{n}-{slug}"
                if unit in have:
                    continue
                row = {"unit": unit, "year": str(year), "paper": f"Paper {n}", "subject": subject, "status": "pending",
                       "questions": "", "review": "", "updated": "", "note": "", "key_file": "", "sol_file": ""}
                lost = year == 2022 and subject != "Maths"
                if year <= 2017 or lost:
                    exam = "IIT-JEE" if year <= 2012 else "JEE (Advanced)"
                    row.update(source="official", file=paper)
                    if lost:
                        row.update(key="Resonance (provisional, not the official final key)",
                                   key_file=res_file(year, n, "answer_key", subject),
                                   note="Resonance's solutions for this subject were lost in the download; no worked solutions")
                    else:
                        row.update(key=f"{exam} {year} official answers, printed in the archived paper",
                                   sol_file=res_file(year, n, "solutions"))
                else:
                    row.update(source="resonance", file=res_file(year, n, "solutions", subject))
                    if year in OFFICIAL_KEY:
                        row.update(key=f"JEE (Advanced) {year} final answer key",
                                   key_file=f"data/raw/jeeadv/{year}/" + OFFICIAL_KEY[year].format(n=n))
                    else:
                        row.update(key="Resonance (provisional, not the official final key)",
                                   key_file=res_file(year, n, "answer_key", subject) or res_file(year, n, "answer_key"))
                for f in ("file", "key_file", "sol_file"):
                    if row[f] and not (ROOT / row[f]).exists():
                        raise SystemExit(f"{unit}: {row[f]} is missing")
                rows.append(row)
                added += 1
    write(rows, "jeeadv")
    print(f"{added} rows added; {len(rows)} in {tracker_file('jeeadv').relative_to(ROOT)}")


neet_code = ""   # set by `init --code`
NEET_SECTIONS = {   # unit slug -> (subject, section as printed); GradeGo has one Biology subject
    "phy": ("Physics", None), "che": ("Chemistry", None), "bot": ("Biology", "Botany"), "zoo": ("Biology", "Zoology"),
    # Papers before 2021 print Biology as one block: split into its lower and upper half of question numbers.
    "bio1": ("Biology", None), "bio2": ("Biology", None),
}


def init_neet(years: list[int]) -> None:
    """NEET from Resonance's whole-paper solutions (questions, answers, working), one row per section.

    Biology is split into its printed sections, Botany and Zoology, so each unit is about 45-50 questions; both
    are exported as Biology. Years are added one at a time (`--exam neet init 2025`) because a year can have
    several paper codes with the same questions in another order (2021: M5, N2, N3, P2, P3) or a separate
    re-exam (2019: code G): give the code as `init 2021 --code n3` to choose one."""
    rows = read("neet")
    have = {r["unit"] for r in rows}
    entries = [json.loads(line) for line in (MANIFESTS / "neet_resonance.jsonl").read_text().splitlines()]
    added = 0
    for e in entries:
        if e["kind"] != "solutions" or e.get("subject") or not (ROOT / e["local_path"]).exists():
            continue
        code = (e.get("code") or "").lower()
        if e["year"] not in years or (neet_code and code != neet_code):
            continue
        key = next((k["local_path"] for k in entries if k["year"] == e["year"] and k["kind"] == "answer_key"
                    and (k.get("code") or "").lower() == code), "")
        for slug, (subject, section) in NEET_SECTIONS.items():
            unit = f"{e['year']}-c{code}-{slug}"
            if unit in have:
                continue
            rows.append({"unit": unit, "year": str(e["year"]), "paper": f"Code {e['code']}" + (f" · {section}" if section else ""),
                         "subject": subject, "source": "resonance", "file": e["local_path"], "status": "pending",
                         "questions": "", "review": "", "updated": "", "note": "",
                         "key": "Resonance (provisional, not the NTA final key)", "key_file": key, "sol_file": ""})
            added += 1
    write(rows, "neet")
    print(f"{added} rows added; {len(rows)} in {tracker_file('neet').relative_to(ROOT)}")


def status(year: int | None, exam: str = "jeemain") -> None:
    rows = [r for r in read(exam) if year is None or int(r["year"]) == year]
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


def show_next(n: int, exam: str = "jeemain") -> None:
    pending = [r for r in read(exam) if r["status"] == "pending"][:n]
    for r in pending:
        print(f"{r['unit']:28} {r['subject']:10} {r['source']:12} {r['file']}")
    if not pending:
        print("Nothing pending.")


def review(exam: str = "jeemain") -> None:
    waiting = [r for r in read(exam) if r["status"] == "transcribed"]
    for r in waiting:
        d = folder(r)
        flag = f"{r['review']} to check" if r["review"] not in ("", "0") else "no flags"
        print(f"{r['unit']:28} {r['questions']:>3} questions, {flag:14} {(d / 'preview.md').relative_to(ROOT)}")
    if not waiting:
        print("Nothing waiting for review.")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--exam", choices=list(EXAMS), default="jeemain")
    sub = ap.add_subparsers(dest="cmd", required=True)
    i = sub.add_parser("init")
    i.add_argument("years", type=int, nargs="*", help="NEET: the years to add")
    i.add_argument("--code", help="NEET: the paper code to use when a year has several")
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
        if a.exam == "neet":
            global neet_code
            neet_code = (a.code or "").lower()
            init_neet(a.years)
        else:
            init_jeeadv() if a.exam == "jeeadv" else init()
    elif a.cmd == "status":
        status(a.year, a.exam)
    elif a.cmd == "next":
        show_next(a.n, a.exam)
    elif a.cmd == "review":
        review(a.exam)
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
