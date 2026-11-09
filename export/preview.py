"""Render an exported JSONL file as a local HTML page (MathJax) for spot-checking.

Shows each question as students would see it, plus answer, chapter, tag confidence, status
and parser notes. Questions needing review are listed first.

Usage:
    python -m export.preview jeeadv 2026      # -> data/final/preview/jee-advanced-2026.html
"""

import html
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FINAL = ROOT / "data" / "final" / "pyq-data"
PARSED = ROOT / "data" / "parsed"
OUT_NAMES = {"jeeadv": "jee-advanced", "jeemain": "jee-main"}

PAGE = """<!doctype html><html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<script>window.MathJax={{tex:{{inlineMath:[['\\\\(','\\\\)']],displayMath:[['\\\\[','\\\\]'],['$$','$$']]}}}};</script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/mathjax/3.2.2/es5/tex-chtml.min.js"></script>
<style>
body{{font:15px/1.5 system-ui,sans-serif;max-width:900px;margin:24px auto;padding:0 16px;color:#1d1d1f;background:#fff}}
.q{{border:1px solid #ddd;border-radius:8px;padding:14px 16px;margin:14px 0}}
.q.NEEDS_REVIEW{{border-color:#d97706;background:#fffbeb}}
.meta{{font-size:12px;color:#555;margin-bottom:8px}} .meta b{{color:#111}}
.opt{{margin:4px 0}} .opt.ok{{background:#dcfce7;border-radius:4px}}
.notes{{font-size:12px;color:#92400e}} img{{max-width:100%}}
table{{border-collapse:collapse}} td,th{{border:1px solid #ccc;padding:2px 6px}}
</style></head><body><h1>{title}</h1><p>{summary}</p>{body}</body></html>"""


def render(q: dict, parsed: dict, tag: dict) -> str:
    ans = q["answer"]
    correct = set(ans) if isinstance(ans, list) else set()
    opts = "".join(
        f'<div class="opt{" ok" if o["label"] in correct else ""}"><b>({o["label"]})</b> {o["body"]}</div>'
        for o in q["options"]
    )
    ans_text = ", ".join(ans) if isinstance(ans, list) else f'{ans["value"]} ± {ans["tolerance"]}'
    notes = "; ".join(parsed.get("_notes", []))
    return f"""<div class="q {q['status']}"><div class="meta"><b>{q['external_id']}</b> · {q['paper']} Q{q['question_no']} ·
{q['subject']} · {html.escape(q['chapter'])} (tag confidence {tag.get('confidence', '–')}) · {q['type']} ·
<b>{q['status']}</b> · answer: <b>{html.escape(ans_text)}</b></div>{q['question']}{opts}
{f'<div class="notes">{html.escape(notes)}</div>' if notes else ''}</div>"""


def main() -> None:
    exam, year = sys.argv[1], sys.argv[2]
    name = f"{OUT_NAMES[exam]}-{year}"
    rows = [json.loads(l) for l in (FINAL / f"{name}.jsonl").read_text().splitlines() if l.strip()]
    parsed = {r["external_id"]: r for r in map(json.loads, (PARSED / exam / f"{year}.jsonl").read_text().splitlines())}
    tags_path = PARSED / exam / f"{year}.tags.json"
    tags = json.loads(tags_path.read_text()) if tags_path.exists() else {}
    rows.sort(key=lambda q: (q["status"] == "OK", q["external_id"]))
    out = ROOT / "data" / "final" / "preview" / f"{name}.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    body = "".join(render(q, parsed.get(q["external_id"], {}), tags.get(q["external_id"], {})) for q in rows)
    body = body.replace('src="images/', 'src="../pyq-data/images/')
    review = sum(q["status"] != "OK" for q in rows)
    out.write_text(PAGE.format(title=name, summary=f"{len(rows)} questions, {review} need review (listed first).", body=body))
    print(out)


if __name__ == "__main__":
    main()
