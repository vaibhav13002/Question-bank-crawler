"""Segment Marker output of the JEE Advanced final-key PDFs into questions.

The final-key PDF is the question paper with "Answer Qn: X" after every question, so the
questions and the official answers come from the same document. Each subject block starts
with SECTION 1 and numbers its questions from Q.1; the PDFs carry no subject headings, so the
subject order is configured per year (checked by reading each block's first question).

Structure (numbers, sections, answers) comes from the PDF text layer; each question is then
located in Marker's Markdown by its first words, and Marker supplies the content (LaTeX).

Output: data/parsed/jeeadv/<year>.jsonl, one record per question with the GradeGo fields
(except chapter/topic, added by tag/) plus internal fields prefixed with "_".

Usage:
    python -m parse.jeeadv 2026
"""

import json
import re
import sys
from pathlib import Path

import pymupdf

from extract.pdf_crop import crop_figures, crop_options

from .common import parse_answer

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "jeeadv"
EXTRACTED = ROOT / "data" / "extracted" / "jeeadv"
PARSED = ROOT / "data" / "parsed" / "jeeadv"

SUBJECT_ORDER = {
    2026: {1: ["Maths", "Physics", "Chemistry"], 2: ["Maths", "Physics", "Chemistry"]},
}
SUBJECT_CODE = {"Maths": "mat", "Physics": "phy", "Chemistry": "che"}
SOURCE_URL = "https://jeeadv.ac.in/documents/p{paper}_solutions_final.pdf"
ANSWER_SOURCE = "JEE (Advanced) {year} final answer key"

SECTION_RE = re.compile(r"SECTION\s*(\d+)\s*\(\s*Maximum Marks\s*:\s*(\d+)\s*\)", re.I)
ANSWER_ANY_RE = re.compile(r"[#*]*\s*Answer\s*Q\s*\d+\s*:\s*(?:\[[^\]]*\]|[A-D]+)(?:\s+or\s+(?:\[[^\]]*\]|[A-D]+))*\**", re.I)
QPREFIX_RE = re.compile(r"^[#*\s-]*Q\.\s*\d+[*\s]*")
HEADER_RE = re.compile(r"^[#*\s]*JEE\s*\(Advanced\)\s*\d{4}\s*Paper\s*\d.*$|^\s*\d+\s*/\s*\d+\s*$", re.I)
OPTION_LINE_RE = re.compile(r"^\s*(?:[-*•]\s*)?\(([A-D])\)\s*(.*)$")
OPTION_CELL_RE = re.compile(r"^\(?([A-D])\)$")
PASSAGE_RE = re.compile(r"Question\s+Stem\s+for\s+Question|PARAGRAPH\s*(?:[IVX]+|\d+)?\s*$|Paragraph\s+for\s+Question", re.I | re.M)
PASSAGE_HEAD_RE = re.compile(r"^[#*\s]*(?:Question\s+Stem\s+for\s+Question\s+Nos?\.?\s*\d+\s*(?:and|&|,)\s*\d+|PARAGRAPH\s*(?:[IVX]+|\d+)?|Paragraph\s+for\s+Questions?[^\n*]*)[*\s]*", re.I)
IMG_RE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")
EMPTY_IMG_RE = re.compile(r"!\[[^\]]*\]\(\)")
FULL_MARKS_RE = re.compile(r"Full Marks\W*:?\W*\+\s*(\d+)", re.I)


def table_cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def split_options(lines: list[str]) -> tuple[list[str], list[tuple[str, str]]]:
    """Separate stem lines from options (A)-(D), which Marker writes either as
    '(A) text' paragraphs or as table rows '| (A) | text | (B) | text |'."""
    stem, options = [], []
    current = None
    for line in lines:
        if line.strip().startswith("|"):
            cells = table_cells(line)
            if all(re.fullmatch(r":?-+:?", c) or not c for c in cells):
                continue
            labelled = [i for i, c in enumerate(cells) if OPTION_CELL_RE.match(c)]
            if labelled:
                for i in labelled:
                    body = cells[i + 1] if i + 1 < len(cells) else ""
                    options.append([OPTION_CELL_RE.match(cells[i]).group(1), body])
                current = None
                continue
            if options:  # continuation of the last option's cell
                options[-1][1] += " " + " ".join(cells)
            else:  # a data table in the stem
                stem.append(line)
            continue
        # Several options on one line: "(A) x (B) y ..."
        markers = list(re.finditer(r"\(([A-D])\)\s*", line))
        if len(markers) > 1 and [m.group(1) for m in markers] == list("ABCD"[: len(markers)]) or (
            len(markers) > 1 and options and markers[0].group(1) == chr(ord(options[-1][0]) + 1)
        ):
            for j, m in enumerate(markers):
                end = markers[j + 1].start() if j + 1 < len(markers) else len(line)
                options.append([m.group(1), line[m.end():end].strip()])
            current = options[-1]
            continue
        m = OPTION_LINE_RE.match(line)
        if m:
            current = [m.group(1), m.group(2)]
            options.append(current)
        elif current is not None:
            if line.strip():
                current[1] += "\n" + line
        else:
            stem.append(line)
    return stem, [(label, body.strip()) for label, body in options]


def text_layer_questions(pdf: Path, subjects: list[str]) -> list[dict]:
    """Questions in order from the PDF's own text layer: subject, section, number, answer,
    section instructions and the first words of the stem. The text layer is exact for
    structure (Marker's OCR occasionally drops or merges lines at page breaks) but garbles
    maths, so it is used only to locate questions."""
    text = "\n".join(page.get_text(sort=True) for page in pymupdf.open(pdf))  # visual order
    text = "\n".join(l for l in text.splitlines() if not HEADER_RE.match(l))
    events = sorted(
        [(m.start(), "section", m) for m in SECTION_RE.finditer(text)]
        + [(m.start(), "q", m) for m in re.finditer(r"(?m)^\s*Q\.\s*(\d+)\s", text)]
        + [(m.start(), "answer", m) for m in re.finditer(r"Answer\s*Q\s*(\d+)\s*:\s*([^\n]+)", text)],
        key=lambda e: e[0],
    )
    out, subject_idx, section, instr_start, current = [], -1, None, 0, None
    for i, (pos, kind, m) in enumerate(events):
        if kind == "section":
            subject_idx += int(m.group(1)) == 1
            section, instr_start = int(m.group(1)), m.end()
        elif kind == "q":
            nxt = events[i + 1][0] if i + 1 < len(events) else len(text)
            stem_end = re.search(r"\(A\)|Answer\s*Q", text[m.end():nxt])
            current = {
                "subject": subjects[subject_idx], "section": section, "qno": int(m.group(1)),
                "instructions": text[instr_start:pos] if instr_start else "",
                "first_words": ascii_words(text[m.end():nxt])[:8],
                "stem_text": " ".join(text[m.end():m.end() + (stem_end.start() if stem_end else 0)].split()),
            }
            instr_start = 0
            out.append(current)
        elif kind == "answer":
            if current is None or int(m.group(1)) != current["qno"]:
                raise ValueError(f"{pdf.name}: answer Q{m.group(1)} out of order")
            current["answer_raw"] = m.group(2).strip()
    for q, prev in zip(out[1:], out):  # instructions carry over within a section
        if not q["instructions"] and q["section"] == prev["section"]:
            q["instructions"] = prev["instructions"]
    return out


MATH_WORDS = {"sin", "cos", "tan", "cot", "sec", "cosec", "log", "loge", "lim", "det", "max", "min", "exp", "dx", "dy"}


def ascii_words(text: str) -> list[str]:
    return [w.lower() for w in re.findall(r"\b[A-Za-z]{3,}\b", text) if w.lower() not in MATH_WORDS]


def md_word_index(md: str) -> list[tuple[str, int]]:
    """(word, offset) for prose words in Marker Markdown, skipping maths spans."""
    masked = re.sub(r"\$\$.+?\$\$|\$.+?\$", lambda m: " " * len(m.group(0)), md, flags=re.S)
    return [(m.group(0).lower(), m.start()) for m in re.finditer(r"\b[A-Za-z]{3,}\b", masked)]


def locate(words: list[tuple[str, int]], target: list[str], after: int) -> tuple[int, int] | None:
    """(start, end) offsets of the first place after `after` where most of target's words
    appear in order (a few may be missing or extra, e.g. words that are maths in one source
    but not the other). end is the offset of the last matched word."""
    n = len(target)
    need = max(3, n - 2)
    start = next((i for i, (_, off) in enumerate(words) if off > after), len(words))
    for i in range(start, len(words)):
        if words[i][0] not in target[:3]:
            continue
        t, hits, last = target.index(words[i][0]), 0, i
        for j in range(i, min(i + n + 4, len(words))):
            w = words[j][0]
            if t < n and w == target[t]:
                hits, t, last = hits + 1, t + 1, j
            elif t + 1 < n and w == target[t + 1]:
                hits, t, last = hits + 1, t + 2, j
        if hits >= need:
            return words[i][1], words[last][1]
    return None


def parse_paper(year: int, paper: int) -> list[dict]:
    base = f"p{paper}_solutions_final"
    pdf = RAW / str(year) / f"paper{paper}" / f"{base}.pdf"
    md_path = EXTRACTED / str(year) / f"paper{paper}" / base / f"{base}.md"
    md = "\n".join(l for l in md_path.read_text(encoding="utf-8").splitlines() if not HEADER_RE.match(l))
    questions = text_layer_questions(pdf, SUBJECT_ORDER[year][paper])
    words = md_word_index(md)

    # Start offset of each question in the Markdown, at the start of its line.
    subject_starts = [m.start() for m in SECTION_RE.finditer(md) if m.group(1) == "1"]
    first_of_subject = {}
    for q in questions:
        first_of_subject.setdefault(q["subject"], q)
    starts, after = [], -1
    notes_by_q = {k: [] for k in range(len(questions))}
    for k, q in enumerate(questions):
        # The next question can't start before the previous one's answer line, when Marker
        # kept it (stems can contain phrases that open later questions).
        if k > 0 and q["subject"] == questions[k - 1]["subject"]:
            prev_ans = re.compile(rf"Answer\s*Q\s*{questions[k - 1]['qno']}\s*:").search(md, starts[-1])
            nxt_subject = next((pos for pos in subject_starts if pos > starts[-1]), len(md))
            if prev_ans and prev_ans.start() < nxt_subject:
                after = max(after, prev_ans.start())
        # The "Q.n" marker when Marker kept it; otherwise match the stem's first words.
        marker = re.compile(rf"(?m)^[#*\s]*Q\.\s*{q['qno']}(?!\d)")
        m = marker.search(md, after + 1)
        # A marker only counts inside the current subject block: the number of subject
        # starts (SECTION 1 headers) crossed must be 1 for a subject's first question, else 0.
        crossed = sum(after < pos < m.start() for pos in subject_starts) if m else -1
        if m and crossed == (1 if q["section"] == 1 and q is first_of_subject[q["subject"]] else 0):
            off = m.start()
        else:
            found = locate(words, q["first_words"], after) if q["first_words"] else None
            off = found[0] if found else None
            if off is None and k > 0:
                # Last resort: right after the previous question's answer line.
                prev_ans = re.compile(rf"Answer\s*Q\s*{questions[k - 1]['qno']}\s*:").search(md, after)
                if prev_ans:
                    off = ANSWER_ANY_RE.match(md, prev_ans.start()).end()
                    notes_by_q[k].append("start located from previous answer line")
            if off is None:
                raise ValueError(f"{md_path.name}: can't locate Q{q['qno']} ({q['subject']}) words {q['first_words']}")
            if not notes_by_q[k]:
                off = md.rfind("\n", 0, off) + 1
        starts.append(off)
        # Search for the next question after this one's own opening words, so two questions
        # that open identically ("Match each entry in List-I ...") aren't confused.
        own = locate(words, q["first_words"], off - 1) if q["first_words"] else None
        after = own[1] if own is not None and own[0] - off < 400 else off

    def fill_passage_figures(text: str, k: int) -> tuple[str, list[str]]:
        """Replace Marker's empty images in a passage with figures cropped from the PDF
        region just before question k."""
        empties = len(EMPTY_IMG_RE.findall(text))
        if not empties:
            return text, []
        q = questions[k]
        prefix = f"jeeadv-{year}-p{paper}-{SUBJECT_CODE[q['subject']]}-q{q['qno']}-stem"
        figs = crop_figures(pdf, k, md_path.parent, prefix, before=True)
        if len(figs) != empties:
            return EMPTY_IMG_RE.sub("", text), [f"shared stem: {len(figs)} figures cropped vs {empties} expected"]
        it = iter(figs)
        return EMPTY_IMG_RE.sub(lambda m: f"![]({next(it)})", text), []

    records, passage, passage_notes = [], "", []
    for k, q in enumerate(questions):
        end = starts[k + 1] if k + 1 < len(questions) else len(md)
        chunk = md[starts[k]:end]
        lead = ANSWER_ANY_RE.match(chunk)  # previous answer on the same line: "**Answer Q1: C**Q.2 ..."
        if lead:
            chunk = chunk[lead.end():]
        # Everything after this question's answer marker (or the next SECTION header) is
        # interstitial: section instructions and/or a passage for the following questions.
        cut = [m.start() for m in (ANSWER_ANY_RE.search(chunk), SECTION_RE.search(chunk)) if m]
        body = chunk[:min(cut)] if cut else chunk
        tail = chunk[min(cut):] if cut else ""
        body = body.strip()
        p = PASSAGE_RE.search(body)
        q_in_body = re.search(rf"(?m)^[#*\s]*Q\.\s*{q['qno']}(?!\d)", body)
        if p and q_in_body and p.start() < q_in_body.start():
            passage = PASSAGE_HEAD_RE.sub("", body[:q_in_body.start()][p.start() - (p.start() - body.rfind("\n", 0, p.start()) - 1):], count=1).strip()
            passage, passage_notes = fill_passage_figures(passage, k)
            body = body[q_in_body.start():]
        body = QPREFIX_RE.sub("", body, count=1).strip()

        records.append(build_record(year, paper, q, body, passage, md_path, pdf, k))
        records[-1]["_notes"] += notes_by_q[k] + passage_notes
        if passage_notes:
            records[-1]["status"] = "NEEDS_REVIEW"
        if SECTION_RE.search(tail):
            passage, passage_notes = "", []  # a new section starts; any passage after its header is picked up below
        p = PASSAGE_RE.search(tail)
        if p:
            passage = ANSWER_ANY_RE.sub("", tail[tail.rfind("\n", 0, p.start()) + 1:]).strip()
            passage = PASSAGE_HEAD_RE.sub("", passage, count=1).strip()
            if k + 1 < len(questions):
                passage, passage_notes = fill_passage_figures(passage, k + 1)
    return records


def build_record(year: int, paper: int, q: dict, body: str, passage: str, md_path: Path, pdf: Path, k: int) -> dict:
    subject, qno = q["subject"], q["qno"]
    raw_answer = q.get("answer_raw", "")
    numeric = raw_answer.startswith("[")
    multi = re.search(r"ONE OR MORE", q["instructions"], re.I)
    qtype = "NUMERIC" if numeric else ("MCQ_MULTI" if multi else "MCQ_SINGLE")
    lines = body.splitlines()
    stem_lines, options = ([*lines], []) if qtype == "NUMERIC" else split_options(lines)
    stem_md = "\n".join(stem_lines).strip()
    body_md = "\n\n".join(x for x in [passage, stem_md] if x)
    answer, status, note = parse_answer(raw_answer, qtype) if raw_answer else ([], "NEEDS_REVIEW", "no answer in key")
    notes = [note] if note else []
    ext_id = f"jeeadv-{year}-p{paper}-{SUBJECT_CODE[subject]}-q{qno}"
    if qtype != "NUMERIC" and [o[0] for o in options] != list("ABCD"):
        # Options Marker couldn't read (usually drawings): crop them from the PDF instead.
        crops = crop_options(pdf, k, md_path.parent, ext_id) if not options else None
        if crops:
            # Plain-text options are used as text; drawings (no text in the box) as images.
            # Text with maths italics (U+1D400..) needs retyping as LaTeX.
            options = [(label, " ".join(text.split()) if text else f"![]({name})") for label, name, text in crops]
            stem_md = re.sub(r"!\[[^\]]*\]\(\)", "", stem_md).strip()  # Marker's empty image refs
            body_md = "\n\n".join(x for x in [passage, stem_md] if x)
            notes.append("options taken from the PDF directly")
            mathy = [label for label, _, text in crops if re.search("[\U0001D400-\U0001D7FF]", text)]
            if mathy:
                status = "NEEDS_REVIEW"
                notes.append(f"options {mathy} contain maths from the PDF text layer; retype as LaTeX")
        else:
            status, notes = "NEEDS_REVIEW", notes + [f"options found: {[o[0] for o in options]}"]
    if not re.sub(r"!\[[^\]]*\]\([^)]*\)", "", stem_md).strip():
        # Marker dropped the stem; a plain-text stem can come from the PDF text layer.
        plain = q.get("stem_text", "")
        if plain and not re.search("[\U0001D400-\U0001D7FF]", plain):
            stem_md = (plain + "\n\n" + stem_md).strip()
            body_md = "\n\n".join(x for x in [passage, stem_md] if x)
            notes.append("question text taken from the PDF text layer")
        else:
            status, notes = "NEEDS_REVIEW", notes + ["question text missing from extraction"]
    empty_img = re.compile(r"!\[[^\]]*\]\(\)")
    empties = len(empty_img.findall(stem_md))
    if empties:
        # Marker lost these drawings; crop them from the PDF and put them back in order.
        figs_list = crop_figures(pdf, k, md_path.parent, ext_id)
        if len(figs_list) == empties:
            it = iter(figs_list)
            stem_md = empty_img.sub(lambda m: f"![]({next(it)})", stem_md)
            notes.append("figures cropped from the PDF")
        elif figs_list:
            first = True
            def put(m: re.Match) -> str:
                nonlocal first
                out = "\n\n".join(f"![]({f})" for f in figs_list) if first else ""
                first = False
                return out
            stem_md = empty_img.sub(put, stem_md)
            status, notes = "NEEDS_REVIEW", notes + [f"figures cropped from the PDF ({len(figs_list)}) don't match Marker's {empties}; check placement"]
        else:
            stem_md = empty_img.sub("", stem_md)
            status, notes = "NEEDS_REVIEW", notes + ["figure missing (Marker produced an empty image)"]
        body_md = "\n\n".join(x for x in [passage, stem_md] if x)
    if re.search(r"List[-\s]*I\b", stem_md) and not re.search(r"\(1\)", stem_md):
        status, notes = "NEEDS_REVIEW", notes + ["matching question without List-II entries"]
    fm = FULL_MARKS_RE.search(q["instructions"])
    return {
        "external_id": ext_id,
        "exam": "JEE Advanced",
        "exam_year": year,
        "paper": f"Paper {paper}",
        "question_no": qno,
        "language": "en",
        "subject": subject,
        "type": qtype,
        "difficulty": None,
        "solution": None,
        "answer": answer,
        "source_url": SOURCE_URL.format(paper=paper),
        "answer_key_source": ANSWER_SOURCE.format(year=year),
        "status": status,
        "_question_md": body_md,
        "_options_md": options,
        "_images": IMG_RE.findall(body_md + " ".join(b for _, b in options)),
        "_image_dir": str(md_path.parent.relative_to(ROOT)),
        "_section": q["section"],
        "_full_marks": int(fm.group(1)) if fm else None,
        "_has_passage": bool(passage),
        "_orig_type": "matching" if re.search(r"List[-\s]*I\b", stem_md) else qtype,
        "_answer_raw": raw_answer,
        "_notes": notes,
    }


def main() -> None:
    year = int(sys.argv[1])
    PARSED.mkdir(parents=True, exist_ok=True)
    records = [r for paper in sorted(SUBJECT_ORDER[year]) for r in parse_paper(year, paper)]
    out = PARSED / f"{year}.jsonl"
    out.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records))
    review = [r for r in records if r["status"] != "OK"]
    print(f"{len(records)} questions -> {out}; not OK: {len(review)}")
    for r in review:
        print(f"  {r['external_id']}: {r['status']} {r['_notes']}")


if __name__ == "__main__":
    main()
