"""The format's "Before sending a batch" checks on an exported JSONL file.

- every line parses as JSON and validates against the schema (answers exist in options, ...)
- external_id values are unique (also across all files in data/final/pyq-data/)
- every path in `images` exists and is a PNG/JPEG under 500 KB
- maths spans are balanced: \\( \\) and \\[ \\] pair up, braces balance inside each span
- prints 10 random questions for the manual spot-check against the original paper

Usage:
    python -m validate.check_batch data/final/pyq-data/jee-advanced-2026.jsonl
"""

import json
import random
import re
import sys
from pathlib import Path

from pydantic import ValidationError

from validate.schema import Question

MAX_IMAGE_BYTES = 500 * 1024
SPAN_RE = re.compile(r"\\\((.+?)\\\)|\\\[(.+?)\\\]", re.S)


def maths_problems(html: str) -> list[str]:
    problems = []
    if html.count("\\(") != html.count("\\)"):
        problems.append("unpaired \\( \\)")
    if html.count("\\[") != html.count("\\]"):
        problems.append("unpaired \\[ \\]")
    for m in SPAN_RE.finditer(html):
        span = re.sub(r"\\[{}]", "", m.group(1) or m.group(2))
        depth = 0
        for ch in span:
            depth += {"{": 1, "}": -1}.get(ch, 0)
            if depth < 0:
                break
        if depth != 0:
            problems.append(f"unbalanced braces in {span[:40]!r}")
        if len(re.findall(r"\\left(?![a-zA-Z])", span)) != len(re.findall(r"\\right(?![a-zA-Z])", span)):
            problems.append(f"\\left/\\right mismatch in {span[:40]!r}")
    return problems


def check(path: Path) -> tuple[list[dict], list[str]]:
    """The questions in the file and the problems found."""
    root = path.parent
    issues, ids, rows = [], set(), []
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        try:
            q = json.loads(line)
            Question(**q)
        except (json.JSONDecodeError, ValidationError) as e:
            issues.append(f"line {n}: {str(e).splitlines()[0]}")
            continue
        rows.append(q)
        if q["external_id"] in ids:
            issues.append(f"line {n}: duplicate external_id {q['external_id']}")
        ids.add(q["external_id"])
        for img in q["images"]:
            f = root / img
            if not f.exists():
                issues.append(f"{q['external_id']}: missing image {img}")
            elif f.stat().st_size > MAX_IMAGE_BYTES:
                issues.append(f"{q['external_id']}: image over 500 KB {img}")
            elif f.suffix.lower() not in (".png", ".jpg", ".jpeg"):
                issues.append(f"{q['external_id']}: image not PNG/JPEG {img}")
        html = q["question"] + "".join(o["body"] for o in q["options"]) + (q["solution"] or "")
        for p in maths_problems(html):
            issues.append(f"{q['external_id']}: {p}")

    others = [p for p in root.glob("*.jsonl") if p != path]
    for other in others:
        for line in other.read_text(encoding="utf-8").splitlines():
            if line.strip() and json.loads(line)["external_id"] in ids:
                issues.append(f"external_id {json.loads(line)['external_id']} also in {other.name}")

    return rows, issues


def main() -> None:
    path = Path(sys.argv[1])
    rows, issues = check(path)
    print(f"{path.name}: {len(rows)} questions, {len(issues)} issues")
    for i in issues:
        print("  ", i)
    random.seed(0)
    sample = random.sample(rows, min(10, len(rows)))
    print("\nSpot-check against the original paper:", ", ".join(q["external_id"] for q in sample))


if __name__ == "__main__":
    main()
