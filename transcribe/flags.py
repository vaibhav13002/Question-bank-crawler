"""The list of flagged questions left for later: data/tracker/review-flags.md.

Every question whose status is not OK (NEEDS_REVIEW, DROPPED, BONUS) in a unit that is transcribed or
reviewed but not yet released, with its source page and note. Rebuilt from the units' questions.jsonl
and notes.json, so run it after each paper (transcribe.build does not run it):

    python -m transcribe.flags
"""

import json

from transcribe import tracker

OUT = tracker.ROOT / "data" / "tracker" / "review-flags.md"
ORDER = ["NEEDS_REVIEW", "DROPPED", "BONUS"]
MEANING = {
    "NEEDS_REVIEW": "Needs a decision: answer key disputed, question and solution disagree, data missing or figure unreadable.",
    "DROPPED": "Dropped by the exam body (marks to all). Nothing to fix; confirm against the official final key.",
    "BONUS": "Bonus question (marks to all). Nothing to fix; confirm against the official final key.",
}


def collect() -> list[dict]:
    flags = []
    for row in tracker.read("jeemain") + tracker.read("jeeadv") + tracker.read("neet"):
        if row["status"] not in ("transcribed", "reviewed"):
            continue
        out = tracker.folder(row)
        jsonl, notes_file = out / "questions.jsonl", out / "notes.json"
        if not jsonl.exists():
            continue
        notes = json.loads(notes_file.read_text()) if notes_file.exists() else {"notes": {}, "pages": {}}
        for line in jsonl.read_text().splitlines():
            q = json.loads(line)
            if q["status"] == "OK":
                continue
            eid = q["external_id"]
            flags.append({
                "status": q["status"], "unit": row["unit"], "exam": q["exam"],
                "paper": f"{row['year']} {row['paper']}" if q["exam"] in ("JEE Advanced", "NEET") else row["paper"], "subject": row["subject"],
                "no": q["question_no"], "page": notes["pages"].get(eid), "chapter": q["chapter"],
                "note": notes["notes"].get(eid, ""), "key": q["answer_key_source"],
                "preview": f"../transcribed/{tracker.exam_of(row['unit'])}/{row['year']}/{row['unit']}/preview.md",
            })
    return flags


def main() -> None:
    flags = collect()
    lines = ["# JEE Main, JEE Advanced and NEET: flagged questions left for review", "",
             "Questions marked during transcription that still need a person's decision or confirmation.",
             "Rebuilt by `python -m transcribe.flags`; do not edit by hand. A flag disappears once the transcript",
             "is fixed (status back to OK) or the unit is released.", "",
             f"{len(flags)} flagged: " + ", ".join(f"{sum(f['status'] == s for f in flags)} {s}" for s in ORDER), ""]
    for s in ORDER:
        group = [f for f in flags if f["status"] == s]
        if not group:
            continue
        lines += [f"## {s} ({len(group)})", "", MEANING[s], "",
                  "| Exam | Paper | Subject | Q | PDF page | Chapter | Note |", "|---|---|---|---|---|---|---|"]
        for f in group:
            note = f["note"].replace("|", "\\|").replace("\n", " ")
            if f["key"] and "NTA answer" in f["key"]:
                note += f" (key: {f['key']})"
            lines.append(f"| {f['exam']} | {f['paper']} | {f['subject']} | [{f['no']}]({f['preview']}) | {f['page'] or ''} "
                         f"| {f['chapter']} | {note} |")
        lines.append("")
    OUT.write_text("\n".join(lines))
    print(f"{len(flags)} flagged questions -> {OUT.relative_to(tracker.ROOT)}")


if __name__ == "__main__":
    main()
