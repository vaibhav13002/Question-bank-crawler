"""Parsed questions + chapter tags -> GradeGo JSONL (data/final/pyq-data/), validated.

Inputs:
    data/parsed/<exam>/<year>.jsonl        from parse/
    data/parsed/<exam>/<year>.tags.json    {external_id: {chapter_id, topic, confidence, tagged_by}}
Images referenced by Marker are copied to images/<external_id>/<n>.png (JPEG if a PNG
would exceed the format's 500 KB limit).

Usage:
    python -m export.gradego jeeadv 2026
"""

import json
import sys
from pathlib import Path

from PIL import Image
from pydantic import ValidationError

from parse.common import md_to_html
from validate.schema import Question

ROOT = Path(__file__).resolve().parent.parent
PARSED = ROOT / "data" / "parsed"
FINAL = ROOT / "data" / "final" / "pyq-data"
TAXONOMY = ROOT / "taxonomy" / "jee.json"
OUT_NAMES = {"jeeadv": "jee-advanced", "jeemain": "jee-main"}
MAX_IMAGE_BYTES = 500 * 1024


def chapter_names() -> dict[str, str]:
    tax = json.loads(TAXONOMY.read_text())
    return {c["id"]: c["name"] for chs in tax["subjects"].values() for c in chs}


def copy_image(src: Path, ext_id: str, n: int) -> str:
    dest_dir = FINAL / "images" / ext_id
    dest_dir.mkdir(parents=True, exist_ok=True)
    img = Image.open(src)
    dest = dest_dir / f"{n}.png"
    img.save(dest, optimize=True)
    if dest.stat().st_size > MAX_IMAGE_BYTES:
        dest.unlink()
        dest = dest_dir / f"{n}.jpg"
        img.convert("RGB").save(dest, quality=85, optimize=True)
    return str(dest.relative_to(FINAL))


def build(rec: dict, tag: dict | None, names: dict[str, str]) -> dict:
    ext_id = rec["external_id"]
    image_map = {
        name: copy_image(ROOT / rec["_image_dir"] / name, ext_id, i)
        for i, name in enumerate(dict.fromkeys(rec["_images"]), 1)
    }
    status = rec["status"]
    if tag is None and status == "OK":
        status = "NEEDS_REVIEW"
    q = {k: v for k, v in rec.items() if not k.startswith("_")}
    q.update(
        chapter=names[tag["chapter_id"]] if tag else "Untagged",
        topic=(tag or {}).get("topic"),
        question=md_to_html(rec["_question_md"], image_map),
        options=[{"label": l, "body": md_to_html(b, image_map, inline=True)} for l, b in rec["_options_md"]],
        images=list(image_map.values()),
        status=status,
    )
    order = list(Question.model_fields)
    return {k: q[k] for k in order}


def main() -> None:
    exam, year = sys.argv[1], sys.argv[2]
    records = [json.loads(l) for l in (PARSED / exam / f"{year}.jsonl").read_text().splitlines() if l.strip()]
    tags_path = PARSED / exam / f"{year}.tags.json"
    tags = json.loads(tags_path.read_text()) if tags_path.exists() else {}
    names = chapter_names()

    out_lines, errors, rejected = [], [], []
    for rec in records:
        if rec["status"] == "DROPPED":  # kept in parsed data, not imported (format rule)
            continue
        q = build(rec, tags.get(rec["external_id"]), names)
        try:
            Question(**q)
        except ValidationError as e:
            # Structurally broken (e.g. options mixed up between questions): kept for manual
            # fixing in _rejected/, never in the import file.
            errors.append((rec["external_id"], str(e).splitlines()[1:3]))
            rejected.append(json.dumps({**q, "_errors": [err["msg"] for err in e.errors()]}, ensure_ascii=False))
            continue
        out_lines.append(json.dumps(q, ensure_ascii=False))

    ids = [json.loads(l)["external_id"] for l in out_lines]
    assert len(ids) == len(set(ids)), "duplicate external_id"
    out = FINAL / f"{OUT_NAMES[exam]}-{year}.jsonl"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(out_lines) + "\n")
    if rejected:
        rej = FINAL / "_rejected" / out.name
        rej.parent.mkdir(parents=True, exist_ok=True)
        rej.write_text("\n".join(rejected) + "\n")
    statuses = {}
    for l in out_lines:
        s = json.loads(l)["status"]
        statuses[s] = statuses.get(s, 0) + 1
    print(f"{len(out_lines)} questions -> {out} {statuses}; {len(errors)} failed validation")
    for ext_id, msg in errors:
        print(f"  {ext_id}: {msg}")


if __name__ == "__main__":
    main()
