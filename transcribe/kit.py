"""Building blocks for transcript files: data/transcribed/<exam>/<year>/<unit>.py (jeemain or jeeadv).

A transcript file is the questions of one paper and subject, typed from the PDF's page images with
these helpers, and ends with `paper.save()`. Running it writes, next to it in <unit>/:
questions.jsonl (GradeGo format), images/ (figures cropped from the pages), notes.json, and the review
pages preview.md / preview.html; then checks the file and marks the unit "transcribed".

    from transcribe.kit import Paper, p, opts

    paper = Paper("2025-01-22-s1-phy")
    q, img, at = paper.q, paper.img, paper.at

    at(4)                                   # the PDF page the next questions start on
    q(31, "Electric Charges and Fields",
      p(r"A line charge of length \\(\\frac{a}{2}\\) ...", img(31, 4, (400, 230, 680, 490), "cube")),
      opts(r"\\(\\frac{\\lambda a}{4\\varepsilon_0}\\)", ...),
      ["B"],
      p(r"\\(\\phi = \\frac{q_{in}}{\\varepsilon_0}\\)"))
    ...
    paper.save()

Rules (from gradego/docs/question-format.md): maths as LaTeX in \\( \\) or \\[ \\]; chapter names from
taxonomy/jee.json (NEET: taxonomy/neet.json); options for MCQ, `answer` a list of labels; NUMERIC has no options and answer
{"value": x, "tolerance": t}; anything doubtful gets status="NEEDS_REVIEW" and a `note`.
"""

import json
import sys
from pathlib import Path

from PIL import Image

from transcribe import preview, tracker
from transcribe.pages import page_image
from validate.check_batch import check

ROOT = tracker.ROOT
TAXONOMY_FILE = {"jeemain": "jee.json", "jeeadv": "jee.json", "neet": "neet.json"}
KEY_SOURCE = {
    "resonance": "Resonance (provisional, not the NTA final key)",
    "careerpoint": "Career Point answer key",
    "vedantu": "Vedantu answer key (provisional, not the NTA final key)",
}
# Figures are scanned against a white page; anything lighter than this is the source's watermark.
WATERMARK_LEVEL = 175


def p(*paragraphs: str) -> str:
    """HTML paragraphs."""
    return "".join(f"<p>{x}</p>" for x in paragraphs)


def opts(*bodies: str) -> list[dict]:
    """MCQ options (A), (B), ... in the order printed."""
    return [{"label": "ABCDEF"[i], "body": b} for i, b in enumerate(bodies)]


def source_url(file: str) -> str:
    for manifest in [*(ROOT / "data" / "manifests").glob("jee*.jsonl"), *(ROOT / "data" / "manifests").glob("neet*.jsonl")]:
        for line in manifest.read_text().splitlines():
            e = json.loads(line)
            if e["local_path"] == file:
                return e["url"]
    raise SystemExit(f"{file} is in no manifest")


class Paper:
    def __init__(self, unit: str):
        self.row = tracker.get(unit)
        self.unit = unit
        self.exam = tracker.exam_of(unit)
        self.pdf = ROOT / self.row["file"]
        self.out = tracker.folder(self.row)
        self.taxonomy = TAXONOMY_FILE[self.exam]
        taxonomy = json.loads((ROOT / "taxonomy" / self.taxonomy).read_text())["subjects"]
        self.chapters = {c["name"] for c in taxonomy[self.row["subject"]]}
        self.rows: list[dict] = []
        self.notes: dict[str, str] = {}
        self.pages: dict[str, int] = {}
        self.figures: dict[int, int] = {}
        self.page: int | None = None
        self.url = source_url(self.row["file"])

    def at(self, page: int) -> None:
        """The PDF page the following questions start on (shown in the preview for comparison)."""
        self.page = page

    def eid(self, no: int) -> str:
        return f"{self.exam}-{self.unit}-q{no}"

    def img(self, no: int, page: int, box: tuple[int, int, int, int], alt: str, level: int = WATERMARK_LEVEL,
            src: str = "file") -> str:
        """Crops box (left, top, right, bottom, in transcribe.pages pixels) from a page as question no's next figure.

        Pixels paler than `level` are whitened to remove the watermark; raise it for a figure whose thin
        or pale strokes (a minus sign, a dashed line) would otherwise disappear. `src` is the PDF the page
        is from: "file" (the unit's source), "key" or "sol" (the tracker row's key_file / sol_file)."""
        n = self.figures[no] = self.figures.get(no, 0) + 1
        rel = f"images/{self.eid(no)}/{n}.png"
        pdf = self.pdf if src == "file" else ROOT / self.row[f"{src}_file"]
        im = Image.open(page_image(pdf, page)).crop(box).convert("L")
        im = im.point(lambda v: 255 if v > level else v)
        (self.out / rel).parent.mkdir(parents=True, exist_ok=True)
        im.save(self.out / rel, optimize=True)
        return f'<img src="{rel}" alt="{alt}">'

    def q(self, no: int, chapter: str, question: str, options: list[dict], answer, solution: str | None,
          *, status: str = "OK", note: str | None = None, key: str | None = None, multi: bool = False,
          alt: list | None = None):
        """alt: other answers the official key also accepts, each shaped like `answer`
        (e.g. [["A"]] for "(A) OR (A),(C)", or [{"value": 4, "tolerance": 0}] for "4 OR 5")."""
        if self.page is None:
            raise SystemExit("Call at(page) before the first question")
        if chapter not in self.chapters:
            raise SystemExit(f"Q{no}: {chapter!r} is not a {self.row['subject']} chapter in taxonomy/{self.taxonomy}")
        if any(r["question_no"] == no for r in self.rows):
            raise SystemExit(f"Q{no} is written twice")
        qtype = "NUMERIC" if not options else "MCQ_MULTI" if multi else "MCQ_SINGLE"
        html = question + "".join(o["body"] for o in options) + (solution or "")
        images = sorted({part.split('"', 1)[0] for part in html.split('src="')[1:]})
        self.rows.append({
            "external_id": self.eid(no), "exam": tracker.EXAMS[self.exam]["name"], "exam_year": int(self.row["year"]),
            "paper": self.row["paper"] or None, "question_no": no, "language": "en",
            "subject": self.row["subject"], "chapter": chapter, "topic": None, "type": qtype, "difficulty": None,
            "question": question, "options": options, "answer": answer,
            **({"accepted_answers": alt} if alt else {}), "solution": solution, "images": images,
            "source_url": self.url, "answer_key_source": key or self.row.get("key") or KEY_SOURCE[self.row["source"]], "status": status,
        })
        self.pages[self.eid(no)] = self.page
        if note:
            self.notes[self.eid(no)] = note

    def save(self) -> None:
        self.rows.sort(key=lambda r: r["question_no"])
        self.out.mkdir(parents=True, exist_ok=True)
        jsonl = self.out / "questions.jsonl"
        jsonl.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in self.rows))
        (self.out / "notes.json").write_text(json.dumps({"notes": self.notes, "pages": self.pages}, indent=1, ensure_ascii=False))
        _, issues = check(jsonl)
        if issues:
            print(f"{self.unit}: {len(issues)} problems, fix them and run this file again:")
            for i in issues:
                print("  ", i)
            sys.exit(1)
        paper = {"jeeadv": f"JEE Advanced {self.row['year']} {self.row['paper']}",
                 "neet": f"NEET (UG) {self.row['year']} {self.row['paper']}"}.get(self.exam, self.row["paper"])
        title = f"{paper or self.row['year']} · {self.row['subject']}"
        preview.write(self.out, title, self.row["file"], self.rows, self.notes, self.pages)
        review = sum(r["status"] != "OK" for r in self.rows)
        tracker.update(self.unit, status="transcribed", questions=len(self.rows), review=review)
        print(f"{self.unit}: {len(self.rows)} questions ({review} flagged), "
              f"{sum(self.figures.values())} figures -> {(self.out / 'preview.md').relative_to(ROOT)}")
