"""Vedclass MHT-CET questions (crawlers/vedclass.py) -> GradeGo JSONL, one file per exam year.

Vedclass gives each question with its answer, solution and figures, tagged only with exam and year:
no date, shift, question number or chapter, and its subject pages are not reliable (a Doppler-effect
question sits on the 2025 Chemistry page). So conversion has three steps:

1. Chapter tagging (subject and chapter from taxonomy/mhtcet.json), done by reading each question:
       python -m export.vedclass tagset 2025 [--pages 1]   # writes batches to data/work/.../tagging/2025/
   For each batch `<subject>-p<n>.md`, the tagger writes `<subject>-p<n>.json`: {"<id>": "<chapter id>"}.
       python -m export.vedclass merge 2025                # -> data/tags/mhtcet/vedclass-2025.json (kept in git)
2. Build: python -m export.vedclass build 2025
   -> data/work/mhtcet/vedclass/2025/questions.jsonl, images/, preview.md, preview.html (for review);
   only tagged questions are built.
3. Release after review: python -m export.vedclass release 2025
   -> data/final/pyq-data/mht-cet-2025.jsonl + images/, imported with GradeGo's db:import-pyq.

Rules:
- A question on several years' pages (asked again) is converted once, under its first year.
- external_id `mhtcet-vedclass-<vedclass id>`; paper null; question_no counts the year's questions in
  the site's order (Vedclass prints no number).
- `$...$` maths becomes `\\( \\)`; text is HTML-escaped except the line breaks and tables the site uses.
- The solution's leading "(B)" is removed and compared with the recorded answer.
- NEEDS_REVIEW (imported switched off) when: that letter disagrees with the answer, the solution
  hedges ("intended", "typo", "closest option", ...), two options are the same, an option is empty,
  or the maths delimiters do not pair up. The reasons are in notes.json and the preview.
- Flagged questions are then checked by solving them (`reviewset <year>` lists them in full); the
  decisions go in data/tags/mhtcet/vedclass-<year>.review.json, {"<id>": {"verdict": "ok" | "answer" |
  "keep", "answer": "C", "solution_ok": false, "reason": "..."}}, and `build` applies them (see apply_review).
"""

import argparse
import html
import json
import re
import shutil
from pathlib import Path

from PIL import Image

from crawlers.common import MANIFEST_DIR, RAW_DIR, ROOT
from validate.check_batch import check

EXAM_DIR = RAW_DIR / "mhtcet" / "vedclass"
IMAGE_SRC = EXAM_DIR / "images"
MANIFEST = MANIFEST_DIR / "mhtcet_vedclass.jsonl"
TAGS = ROOT / "data" / "tags" / "mhtcet"
WORK = ROOT / "data" / "work" / "mhtcet" / "vedclass"
FINAL = ROOT / "data" / "final" / "pyq-data"
TAXONOMY = json.loads((ROOT / "taxonomy" / "mhtcet.json").read_text())["subjects"]
SUBJECTS = ("Physics", "Chemistry", "Maths")
CHAPTERS = {c["id"]: (s, c["name"]) for s in SUBJECTS for c in TAXONOMY[s]}
KEY_SOURCE = "Vedclass (third-party; not checked against the State CET Cell key)"
MAX_IMAGE_BYTES = 500 * 1024

KEEP_TAG = re.compile(r"<\s*(/?)\s*(br|table|thead|tbody|tr|th|td|u|sub|sup)\b[^>]*?>", re.I)
HEDGE = re.compile(r"most likely|intended|typo|none of the (?:given )?options|closest (?:option|answer)|does ?n[o']t match"
                   r"|not (?:among|in) the (?:given )?options|mistake|error in the question|ambigu"
                   r"|assum(?:e|ing) (?:that )?the (?:question|option)", re.I)
LEAD = re.compile(r"^\s*(?:\$\s*\(([A-D])\)\s*\$|\(([A-D])\))\s*")  # "(B)" or "$(B)$"


# ---------- reading the download ----------

def questions() -> dict[int, dict]:
    """Every question once, with the years whose pages list it, its first page and the site order."""
    entries = [json.loads(l) for l in MANIFEST.read_text().splitlines() if l.strip()]
    out: dict[int, dict] = {}
    order = 0
    for e in sorted(entries, key=lambda e: (e["year"], e["subject"])):
        folder = ROOT / e["folder"]
        for n in range(1, (e["total_pages"] or 1) + 1):
            page = json.loads((folder / f"page-{n}.json").read_text(encoding="utf-8"))
            for q in page["questions"]:
                if q["id"] in out:
                    out[q["id"]]["years"].add(e["year"])
                    continue
                order += 1
                out[q["id"]] = {**q, "years": {e["year"]}, "page_subject": e["subject"], "page": n,
                                "url": page["url"], "order": order}
    return out


def of_year(qs: dict[int, dict], year: int) -> list[dict]:
    return sorted((q for q in qs.values() if min(q["years"]) == year), key=lambda q: q["order"])


def tags_path(year: int) -> Path:
    return TAGS / f"vedclass-{year}.json"


def load_tags(year: int) -> dict[str, str]:
    p = tags_path(year)
    return json.loads(p.read_text()) if p.exists() else {}


# ---------- step 1: tagging batches ----------

def plain(text: str | None) -> str:
    return re.sub(r"\s*<br\s*/?>\s*", " / ", text or "").strip()


def tagset(year: int, pages: list[int] | None) -> None:
    qs, tags = of_year(questions(), year), load_tags(year)
    folder = WORK / "tagging" / str(year)
    folder.mkdir(parents=True, exist_ok=True)
    header = ["Chapters (answer with the id):"]
    for s in SUBJECTS:
        header.append(f"\n{s}: " + ", ".join(f"{cid} ({name})" for cid, (subj, name) in CHAPTERS.items() if subj == s))
    batches: dict[str, list[dict]] = {}
    for q in qs:
        if str(q["id"]) in tags or (pages and q["page"] not in pages):
            continue
        batches.setdefault(f"{q['page_subject'].lower()}-p{q['page']}", []).append(q)
    for name, batch in batches.items():
        lines = header + [f"\n\n{len(batch)} questions. The source files them under {batch[0]['page_subject']}, "
                          "but some belong to another subject.\n"]
        for q in batch:
            en = q["en"]
            lines.append(f"\n### {q['id']}\n{plain(en['question'])}" + (" [figure]" if en["question_image"] else ""))
            for k in "abcd":
                lines.append(f"({k.upper()}) {plain(en[f'que_{k}'])}" + (" [figure]" if en[f"que_{k}_image"] else ""))
            lines.append(f"Answer: {q['ans_opt'][-1].upper()}")
        (folder / f"{name}.md").write_text("\n".join(lines), encoding="utf-8")
        print(f"{folder.relative_to(ROOT)}/{name}.md  {len(batch)} questions")
    if not batches:
        print("Nothing left to tag.")


def merge(year: int) -> None:
    ids = {str(q["id"]) for q in of_year(questions(), year)}
    tags = load_tags(year)
    added, bad = 0, []
    for f in sorted((WORK / "tagging" / str(year)).glob("*.json")):
        for qid, cid in json.loads(f.read_text()).items():
            if qid not in ids:
                bad.append(f"{f.name}: {qid} is not a {year} question")
            elif cid not in CHAPTERS:
                bad.append(f"{f.name}: {qid} has unknown chapter id {cid!r}")
            else:
                added += tags.get(qid) != cid
                tags[qid] = cid
    for b in bad:
        print("  ", b)
    tags_path(year).parent.mkdir(parents=True, exist_ok=True)
    tags_path(year).write_text(json.dumps(dict(sorted(tags.items(), key=lambda t: int(t[0]))), indent=0) + "\n")
    print(f"{len(tags)} of {len(ids)} {year} questions tagged ({added} new or changed, {len(bad)} rejected) "
          f"-> {tags_path(year).relative_to(ROOT)}")


def reviewset(year: int) -> None:
    """Writes the built year's flagged questions, in full, for checking."""
    folder = WORK / str(year)
    rows = [json.loads(l) for l in (folder / "questions.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    notes = json.loads((folder / "notes.json").read_text(encoding="utf-8"))
    out = [f"# MHT-CET {year}: flagged questions to check\n"]
    for r in rows:
        if r["status"] == "OK":
            continue
        qid = r["external_id"].rsplit("-", 1)[-1]
        out.append(f"\n### {qid}\n{r['subject']} · {r['chapter']}\nFlagged: {'; '.join(notes.get(r['external_id'], []))}\n")
        out.append(to_md(r["question"]))
        for o in r["options"]:
            out.append(f"({o['label']}) {to_md(o['body'])}")
        out.append(f"Recorded answer: {r['answer'][0]}\nSource solution: {to_md(r['solution']) if r['solution'] else '(none)'}")
    path = folder / "flagged.md"
    path.write_text("\n".join(out), encoding="utf-8")
    print(f"{path.relative_to(ROOT)}: {sum(r['status'] != 'OK' for r in rows)} questions")


# ---------- step 2: build ----------

def to_html(text: str | None, notes: list[str], where: str) -> str:
    """Site text -> safe HTML with \\( \\) maths. Keeps only line breaks and table markup."""
    text = (text or "").strip()
    parts, last = [], 0
    for m in KEEP_TAG.finditer(text):
        parts.append(html.escape(text[last:m.start()], quote=False))
        tag = m[2].lower()
        parts.append("<br>" if tag == "br" else f"<{m[1]}{tag}>")
        last = m.end()
    parts.append(html.escape(text[last:], quote=False))
    out = "".join(parts)
    if out.count("$") % 2:
        notes.append(f"{where}: unpaired $ in the source maths")
        out = out.replace("$", r"\$")
        return out
    out = re.sub(r"\$\$(.+?)\$\$", lambda m: r"\[" + m[1].strip() + r"\]", out, flags=re.S)
    segments = re.split(r"\$(.+?)\$", out, flags=re.S)
    # Odd segments are maths. The site drops the space after commas in text ("process,the").
    return "".join(r"\(" + s.strip() + r"\)" if i % 2 else re.sub(r"(?<=[A-Za-z]),(?=[A-Za-z]|$)", ", ", s)
                   for i, s in enumerate(segments))


def paragraphs(fragment: str) -> str:
    """Splits on line breaks into <p>s; a table stays outside paragraphs."""
    out = []
    for part in re.split(r"<br>(?![^<]*</t[dh]>)", fragment):
        part = part.strip()
        if part:
            out.append(part if "<table" in part else f"<p>{part}</p>")
    return "".join(out)


def figure(url: str, ext_id: str, n: int, folder: Path) -> str:
    src = IMAGE_SRC / url.rsplit("/", 1)[-1]
    dest = folder / "images" / ext_id / f"{n}{src.suffix.lower()}"
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dest)
    if dest.stat().st_size > MAX_IMAGE_BYTES:
        smaller = dest.with_suffix(".jpg")
        Image.open(src).convert("RGB").save(smaller, quality=80, optimize=True)
        if smaller != dest:
            dest.unlink()
        dest = smaller
    return str(dest.relative_to(folder))


def build_one(q: dict, no: int, year: int, chapter_id: str, folder: Path, review: dict | None = None) -> tuple[dict, list[str]]:
    en, notes = q["en"], []
    ext_id = f"mhtcet-vedclass-{q['id']}"
    images: list[str] = []

    def img(url: str, alt: str) -> str:
        images.append(figure(url, ext_id, len(images) + 1, folder))
        return f'<img src="{images[-1]}" alt="{alt}">'

    question = paragraphs(to_html(en["question"], notes, "question"))
    if en["question_image"]:
        question += f"<p>{img(en['question_image'], 'figure for the question')}</p>"
    options = []
    for k in "abcd":
        body = to_html(en[f"que_{k}"], notes, f"option {k.upper()}")
        if en[f"que_{k}_image"]:
            body = (body + "<br>" if body else "") + img(en[f"que_{k}_image"], f"option {k.upper()}")
        if not body:
            notes.append(f"option {k.upper()} is empty in the source")
        options.append({"label": k.upper(), "body": body})
    answer = q["ans_opt"][-1].upper()

    solution_text = en["solution"] or ""
    lead = LEAD.match(solution_text)
    if lead:
        solution_text = solution_text[lead.end():]
        letter = lead[1] or lead[2]
        if letter != answer:
            notes.append(f"the solution says ({letter}) but the recorded answer is ({answer})")
    hedge = HEDGE.search(solution_text)
    if hedge:
        notes.append(f"the solution is unsure of the answer (“{hedge[0]}”)")
    solution = paragraphs(to_html(solution_text, notes, "solution")) if solution_text.strip() else ""
    if en["solution_image"]:
        solution += f"<p>{img(en['solution_image'], 'figure in the solution')}</p>"
    bodies = [o["body"] for o in options]
    if len(set(bodies)) < len(bodies):
        notes.append("two options are the same")

    subject, chapter = CHAPTERS[chapter_id]
    others = sorted(q["years"] - {year})
    row = {
        "external_id": ext_id, "exam": "MHT-CET", "exam_year": year, "paper": None, "question_no": no,
        "language": "en", "subject": subject, "chapter": chapter, "topic": None, "type": "MCQ_SINGLE",
        "difficulty": None, "question": question, "options": options, "answer": [answer],
        "solution": solution or None, "images": images, "source_url": q["url"],
        "answer_key_source": KEY_SOURCE, "status": "NEEDS_REVIEW" if notes else "OK",
    }
    info = []
    if review:
        notes = apply_review(row, review, notes, info)
    if others:
        info.append(f"also listed for {', '.join(map(str, others))}")
    if subject != ("Maths" if q["page_subject"] == "Mathematics" else q["page_subject"]):
        info.append(f"filed under {q['page_subject']} on the site")
    return row, notes + [f"({i})" for i in info]


def apply_review(row: dict, review: dict, notes: list[str], info: list[str]) -> list[str]:
    """A checked flagged question (data/tags/mhtcet/vedclass-<year>.review.json):
    ok = the recorded answer is right; answer = the right answer is another option (the source's solution is
    kept only if it reaches that answer); keep = still unresolved, stays NEEDS_REVIEW."""
    verdict, reason = review["verdict"], review["reason"]
    if verdict == "keep":
        row["status"] = "NEEDS_REVIEW"
        return notes + [f"checked, unresolved: {reason}"]
    if verdict == "answer":
        old = row["answer"][0]
        row["answer"] = [review["answer"]]
        row["answer_key_source"] = "Vedclass answer, corrected on review (third-party)"
        info.append(f"answer corrected from ({old}) to ({review['answer']}): {reason}")
        if not review.get("solution_ok"):
            row["solution"] = None
            info.append("the source's solution was removed because it argues the old answer")
    else:
        info.append(f"checked: {reason} (was flagged: {'; '.join(notes)})")
    row["status"] = "OK"
    return []


def to_md(fragment: str) -> str:
    text = re.sub(r"</p>\s*(<p>|(?=<table))", "\n\n", fragment)
    text = re.sub(r"</?p>", "", text)
    out = []
    for part in re.split(r"(\\\(.+?\\\)|\\\[.+?\\\])", text, flags=re.S):
        if part.startswith("\\("):
            out.append("$" + html.unescape(part[2:-2]) + "$")
        elif part.startswith("\\["):
            out.append("\n$$\n" + html.unescape(part[2:-2]) + "\n$$\n")
        else:
            out.append(part.replace("_", "\\_"))
    return "".join(out)


def write_preview(folder: Path, year: int, rows: list[dict], notes: dict[str, list[str]]) -> None:
    flagged = sum(r["status"] != "OK" for r in rows)
    md = [f"# MHT-CET {year} · Vedclass\n",
          f"{len(rows)} questions, {flagged} flagged for review. ✅ marks the recorded answer. "
          "Compare with the source link under each question.\n"]
    cards = []
    for r in rows:
        why = notes.get(r["external_id"], [])
        md.append(f"\n---\n\n## Q{r['question_no']} · {r['subject']} · {r['chapter']} · {r['status']}\n")
        md.append(f"[source]({r['source_url']}) · id {r['external_id'].rsplit('-', 1)[-1]}\n")
        md.append(to_md(r["question"]) + "\n")
        for o in r["options"]:
            md.append(f"- **({o['label']})** {to_md(o['body'])}{' ✅' if o['label'] in r['answer'] else ''}")
        for n in why:
            md.append(f"\n> {'⚠️' if not n.startswith('(') else 'ℹ️'} {n}")
        md.append("\n**Solution:**\n\n" + (to_md(r["solution"]) if r["solution"] else "*No solution in the source.*") + "\n")
        opts = "".join(f'<div class="opt{" ok" if o["label"] in r["answer"] else ""}"><b>({o["label"]})</b> {o["body"]}</div>'
                       for o in r["options"])
        notes_html = "".join(f'<div class="note">{html.escape(n)}</div>' for n in why)
        cards.append(f'<section class="q {r["status"]}"><div class="meta"><b>Q{r["question_no"]}</b> · {r["subject"]} · '
                     f'{html.escape(r["chapter"])} · <b>{r["status"]}</b> · <a href="{r["source_url"]}">source</a></div>'
                     f'{r["question"]}{opts}{notes_html}<details><summary>Solution</summary>'
                     f'{r["solution"] or "<i>No solution in the source.</i>"}</details></section>')
    (folder / "preview.md").write_text("\n".join(md), encoding="utf-8")
    (folder / "preview.html").write_text(f"""<!doctype html><html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>MHT-CET {year} preview</title>
<script>window.MathJax={{tex:{{inlineMath:[['\\\\(','\\\\)']]}}}};</script>
<script src="https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-chtml.js"></script>
<style>body{{font:16px/1.5 system-ui,sans-serif;max-width:860px;margin:0 auto;padding:16px;background:#fff;color:#111}}
.q{{border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:16px 0}}.q.NEEDS_REVIEW{{border-color:#e08a00;background:#fff8ec}}
.meta{{color:#555;font-size:14px;margin-bottom:8px}}.opt{{padding:4px 8px;border-radius:6px}}.opt.ok{{background:#e3f6e8}}
.note{{color:#8a4b00;font-size:14px;margin-top:6px}}img{{max-width:100%}}table{{border-collapse:collapse}}td,th{{border:1px solid #ccc;padding:4px 8px}}
</style></head><body><h1>MHT-CET {year} · Vedclass</h1><p>{len(rows)} questions, {flagged} flagged for review.</p>
{''.join(cards)}</body></html>""", encoding="utf-8")


def build(year: int) -> None:
    qs, tags = of_year(questions(), year), load_tags(year)
    review_file = TAGS / f"vedclass-{year}.review.json"
    reviews = json.loads(review_file.read_text()) if review_file.exists() else {}
    folder = WORK / str(year)
    if folder.exists():
        shutil.rmtree(folder)
    folder.mkdir(parents=True)
    rows, notes = [], {}
    for no, q in enumerate(qs, 1):
        cid = tags.get(str(q["id"]))
        if not cid:
            continue
        row, why = build_one(q, no, year, cid, folder, reviews.get(str(q["id"])))
        rows.append(row)
        if why:
            notes[row["external_id"]] = why
    jsonl = folder / "questions.jsonl"
    jsonl.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    (folder / "notes.json").write_text(json.dumps(notes, indent=1, ensure_ascii=False), encoding="utf-8")
    _, issues = check(jsonl)
    write_preview(folder, year, rows, notes)
    flagged = sum(r["status"] != "OK" for r in rows)
    untagged = f" ({len(qs) - len(rows)} not tagged yet)" if len(rows) < len(qs) else ""
    print(f"MHT-CET {year}: {len(rows)} of {len(qs)} questions built{untagged}, "
          f"{flagged} flagged, {len(issues)} format problems")
    for i in issues[:30]:
        print("  ", i)
    print(f"Review: {(folder / 'preview.md').relative_to(ROOT)}  (or preview.html in a browser)")


def release(year: int) -> None:
    src = WORK / str(year)
    rows = [json.loads(l) for l in (src / "questions.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    total = len(of_year(questions(), year))
    if len(rows) < total:
        print(f"Note: {total - len(rows)} questions of {year} are not tagged yet; releasing the {len(rows)} that are.")
    out = FINAL / f"mht-cet-{year}.jsonl"
    for r in rows:
        if r["images"]:
            dest = FINAL / "images" / r["external_id"]
            shutil.rmtree(dest, ignore_errors=True)
            shutil.copytree(src / "images" / r["external_id"], dest)
    out.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    _, issues = check(out)
    print(f"{out.relative_to(ROOT)}: {len(rows)} questions, {len(issues)} problems")
    print(f'Import: cd ~/Bega/REA/gradego && npm run db:import-pyq -w api -- "{out}" --dry-run')


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["tagset", "merge", "build", "reviewset", "release"])
    ap.add_argument("year", type=int)
    ap.add_argument("--pages", type=int, nargs="+", help="tagset: only these site pages (sample)")
    a = ap.parse_args()
    if a.cmd == "tagset":
        tagset(a.year, a.pages)
    else:
        {"merge": merge, "build": build, "reviewset": reviewset, "release": release}[a.cmd](a.year)


if __name__ == "__main__":
    main()
