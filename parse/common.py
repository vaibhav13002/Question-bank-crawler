"""Helpers shared by the paper parsers: Marker Markdown -> GradeGo HTML, answer-key parsing."""

import html as htmllib
import re

import markdown

from validate.schema import ALLOWED_TAGS

# Display maths first so $$...$$ isn't read as two inline spans.
MATH_RE = re.compile(r"\$\$(.+?)\$\$|\$(.+?)\$", re.S)
IMG_MD_RE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")
TAG_RE = re.compile(r"<(/?)\s*([a-zA-Z][a-zA-Z0-9]*)([^>]*)>")
HEADING_TAGS = {"h1", "h2", "h3", "h4", "h5", "h6"}


def _protect_math(text: str) -> tuple[str, list[str]]:
    spans: list[str] = []

    def repl(m: re.Match) -> str:
        if m.group(1) is not None:
            spans.append(r"\[" + m.group(1).strip() + r"\]")
        else:
            spans.append(r"\(" + m.group(2).strip() + r"\)")
        return f"MATHSPAN{len(spans) - 1}X"

    return MATH_RE.sub(repl, text), spans


def _restore_math(html: str, spans: list[str]) -> str:
    return re.sub(r"MATHSPAN(\d+)X", lambda m: htmllib.escape(spans[int(m.group(1))], quote=False), html)


def sanitize(html: str) -> str:
    """Keep only the format's allowed tags; headings become <strong>, attributes are dropped
    except <img src/alt>."""

    def repl(m: re.Match) -> str:
        closing, tag, attrs = m.group(1), m.group(2).lower(), m.group(3)
        if tag in HEADING_TAGS:
            return f"<{closing}strong>"
        if tag not in ALLOWED_TAGS:
            return ""
        if tag == "img":
            kept = re.findall(r'\s(?:src|alt)="[^"]*"', attrs)
            return f"<img{''.join(kept)}>"
        return f"<{closing}{tag}>"

    return TAG_RE.sub(repl, html)


def md_to_html(md: str, image_map: dict[str, str] | None = None, inline: bool = False) -> str:
    """Marker Markdown -> sanitized HTML with \\( \\) / \\[ \\] maths.

    image_map maps Marker image file names to the final `images/<id>/n.png` paths.
    inline=True strips a single outer <p> (option bodies).
    """
    image_map = image_map or {}
    md = IMG_MD_RE.sub(lambda m: f'<img src="{image_map.get(m.group(1), m.group(1))}" alt="figure">', md)
    protected, spans = _protect_math(md)
    html = markdown.markdown(protected, extensions=["tables"])
    html = sanitize(_restore_math(html, spans)).strip()
    if inline and html.startswith("<p>") and html.endswith("</p>"):
        html = re.sub(r"</p>\s*<p>", "<br>", html[3:-4].strip())
    return html


NUM = r"-?\d+(?:\.\d+)?"


def parse_answer(raw: str, qtype: str) -> tuple[list[str] | dict, str, str | None]:
    """Official key text -> (answer, status, note).

    'B' / 'AC' -> labels; 'A or B' on single-correct -> both labels (either is accepted);
    alternatives on multi-correct can't be expressed -> NEEDS_REVIEW;
    '[5]' -> {value 5, tol 0}; '[3.9 to 4.1]' -> {value 4.0, tol 0.1}.
    """
    s = raw.strip().strip("*").strip()
    low = s.lower()
    if re.search(r"bonus|marks to all|all candidates", low):
        return [], "BONUS", f"key: {s}"
    if re.search(r"drop|cancel", low):
        return [], "DROPPED", f"key: {s}"

    if qtype == "NUMERIC":
        m = re.fullmatch(rf"\[?\s*({NUM})\s*(?:to|-|–)\s*({NUM})\s*\]?", s, re.I)
        if m:
            lo, hi = float(m.group(1)), float(m.group(2))
            return {"value": round((lo + hi) / 2, 6), "tolerance": round((hi - lo) / 2, 6)}, "OK", None
        m = re.fullmatch(rf"\[?\s*({NUM})\s*\]?", s)
        if m:
            return {"value": float(m.group(1)), "tolerance": 0}, "OK", None
        return {"value": 0, "tolerance": 0}, "NEEDS_REVIEW", f"unparsed numeric key: {s}"

    alts = [re.sub(r"[^A-F]", "", a.upper()) for a in re.split(r"\bor\b|/|,", s, flags=re.I)]
    alts = [a for a in alts if a]
    if not alts:
        return [], "NEEDS_REVIEW", f"unparsed key: {s}"
    if len(alts) == 1:
        return sorted(set(alts[0])), "OK", None
    if qtype == "MCQ_SINGLE" and all(len(a) == 1 for a in alts):
        return sorted(set(alts)), "OK", f"key accepts any of {alts}"
    return sorted(set(alts[0])), "NEEDS_REVIEW", f"key has alternative answer sets {alts}"
