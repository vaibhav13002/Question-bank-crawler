"""Review pages for a transcribed unit: preview.md (VS Code: Cmd+K V) and preview.html (browser, MathJax).

Correct options are ticked, NEEDS_REVIEW questions and notes about the source are flagged, and each
question shows the PDF page it came from, so it can be compared with the original.
"""

import html
import json
import re
from pathlib import Path

MATH = re.compile(r"(\\\(.+?\\\)|\\\[.+?\\\])", re.S)


def answer_text(q: dict) -> str:
    def one(a):
        return ", ".join(a) if isinstance(a, list) else f'{a["value"]} (± {a["tolerance"]})'
    return " or ".join(one(a) for a in [q["answer"], *q.get("accepted_answers", [])])


def to_md(fragment: str) -> str:
    """HTML fragment -> Markdown: paragraphs become blank lines, \\( \\) becomes $ $, underscores outside maths escaped."""
    text = re.sub(r"</p>\s*<p>", "\n\n", fragment)
    text = re.sub(r"</?p>", "", text)
    out = []
    for part in MATH.split(text):
        if part.startswith("\\("):
            out.append("$" + part[2:-2].strip() + "$")
        elif part.startswith("\\["):
            out.append("\n$$\n" + part[2:-2].strip() + "\n$$\n")
        else:
            out.append(part.replace("_", "\\_"))
    return "".join(out)


def write(folder: Path, title: str, pdf: str, rows: list[dict], notes: dict, pages: dict) -> None:
    review = sum(q["status"] != "OK" for q in rows)

    md = [f"# {title}\n",
          f"{len(rows)} questions, {review} flagged for review. ✅ marks the correct option. Source: `{pdf}`\n"]
    for q in rows:
        correct = set(q["answer"]) if isinstance(q["answer"], list) else set()
        md.append(f"\n---\n\n## Q{q['question_no']} · {q['chapter']} · {q['status']} · PDF page {pages.get(q['external_id'], '?')}\n")
        md.append(to_md(q["question"]) + "\n")
        for o in q["options"]:
            md.append(f"- **({o['label']})** {to_md(o['body'])}{' ✅' if o['label'] in correct else ''}")
        md.append(f"\n**Answer:** {answer_text(q)}\n")
        if q["external_id"] in notes:
            md.append(f"> ⚠️ {to_md(notes[q['external_id']])}\n")
        md.append("**Solution:**\n\n" + (to_md(q["solution"]) if q["solution"] else "*No solution in the source.*") + "\n")
    (folder / "preview.md").write_text("\n".join(md))

    cards = []
    for q in rows:
        correct = set(q["answer"]) if isinstance(q["answer"], list) else set()
        opts = "".join(f'<div class="opt{" ok" if o["label"] in correct else ""}"><b>({o["label"]})</b> {o["body"]}</div>'
                       for o in q["options"])
        note = notes.get(q["external_id"])
        cards.append(f"""<section class="q {q['status']}">
<div class="meta"><b>Q{q['question_no']}</b> · {html.escape(q['chapter'])} · {q['type']} · answer <b>{answer_text(q)}</b> · <b>{q['status']}</b> · PDF page {pages.get(q['external_id'], '?')}</div>
{q['question']}{opts}
{f'<div class="note">{html.escape(note)}</div>' if note else ''}
<details open><summary>Solution</summary>{q['solution'] or '<p><i>No solution in the source.</i></p>'}</details>
</section>""")
    (folder / "preview.html").write_text(f"""<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<script>window.MathJax = {{tex: {{inlineMath: [['\\\\(', '\\\\)']], displayMath: [['\\\\[', '\\\\]'], ['$$', '$$']]}}}};</script>
<script async src="https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-chtml.js"></script>
<style>
body{{font:15px/1.55 system-ui,sans-serif;max-width:900px;margin:24px auto;padding:0 16px;color:#1d1d1f;background:#fff}}
.q{{border:1px solid #ddd;border-radius:8px;padding:12px 16px;margin:14px 0}}
.q.NEEDS_REVIEW{{border-color:#d97706;background:#fffbeb}}
.meta{{font-size:13px;color:#555}} .opt{{margin:4px 0;padding:2px 6px}} .opt.ok{{background:#dcfce7;border-radius:4px}}
.note{{font-size:13px;color:#92400e;margin-top:6px}} summary{{cursor:pointer;color:#4f46e5;margin-top:8px}}
img{{max-width:100%;vertical-align:middle}}
</style></head><body>
<h1>{html.escape(title)}</h1>
<p>{len(rows)} questions, {review} flagged for review (orange). Correct option in green. Source: {html.escape(pdf)}</p>
{''.join(cards)}</body></html>""")

