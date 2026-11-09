"""Crop option regions straight from a PDF, for options that are drawings (structures, graphs)
which Marker either drops or keeps as one picture.

Positions come from the PDF text layer: the k-th "Q.n" token starts the k-th question, the
next "Answer" token ends it, and the "(A)".."(D)" tokens inside it anchor the options. Each
option's box runs from its label to the next label on the same row (or the right margin) and
down to the next row of labels (or the answer line / page bottom).
"""

import re
from pathlib import Path

import pymupdf
from PIL import Image, ImageOps

LABELS = ["(A)", "(B)", "(C)", "(D)"]
MARGIN = 30


def _tokens(doc: pymupdf.Document) -> list[tuple[int, pymupdf.Rect, str]]:
    return [(pno, pymupdf.Rect(w[:4]), w[4]) for pno, page in enumerate(doc) for w in page.get_text("words")]


def _trim(path: Path, pad: int = 8, band: int = 25) -> None:
    """Crop to the drawing: drop table rules within `band` px of each edge (long dark
    lines), then white margins."""
    img = Image.open(path).convert("RGB")
    gray = ImageOps.invert(img.convert("L"))
    w, h = img.size
    px = gray.load()

    def col_dark(x: int) -> bool:
        return sum(px[x, y] > 60 for y in range(h)) > 0.9 * h

    def row_dark(y: int) -> bool:
        return sum(px[x, y] > 60 for x in range(w)) > 0.9 * w

    left = max((x + 1 for x in range(min(band, w)) if col_dark(x)), default=0)
    right = min((x for x in range(w - 1, max(w - 1 - band, 0), -1) if col_dark(x)), default=w)
    top = max((y + 1 for y in range(min(band, h)) if row_dark(y)), default=0)
    bottom = min((y for y in range(h - 1, max(h - 1 - band, 0), -1) if row_dark(y)), default=h)
    inner = gray.crop((left, top, right, bottom))
    bbox = inner.point(lambda v: 255 if v > 40 else 0).getbbox()
    if bbox:
        x0, y0, x1, y1 = bbox
        img = img.crop((max(left + x0 - pad, left), max(top + y0 - pad, top),
                        min(left + x1 + pad, right), min(top + y1 + pad, bottom)))
    img.save(path)


def crop_options(pdf: Path, q_index: int, out_dir: Path, prefix: str) -> list[tuple[str, str, str]] | None:
    """Crop the options of the q_index-th question (0-based, in paper order).
    Returns [(label, image file name, text inside the box)] or None if the labels aren't found."""
    doc = pymupdf.open(pdf)
    toks = _tokens(doc)
    q_starts = [i for i, (_, _, t) in enumerate(toks) if re.fullmatch(r"Q\.\d+", t)]
    if q_index >= len(q_starts):
        return None
    lo = q_starts[q_index]
    hi = next((i for i in range(lo, len(toks)) if toks[i][2] == "Answer"), len(toks))
    found = {}
    for i in range(lo, hi):
        if toks[i][2] in LABELS and toks[i][2] not in found:
            found[toks[i][2]] = toks[i]
    if list(found) != LABELS:
        return None
    end_page, end_rect = toks[hi][0], toks[hi][1] if hi < len(toks) else (None, None)

    out = []
    out_dir.mkdir(parents=True, exist_ok=True)
    for label in LABELS:
        pno, r, _ = found[label]
        page = doc[pno]
        same_row = [o[1] for o in found.values() if o[0] == pno and abs(o[1].y0 - r.y0) < 5 and o[1].x0 > r.x0]
        below = [o[1].y0 for o in found.values() if o[0] == pno and o[1].y0 > r.y0 + 5]
        x1 = min((o.x0 for o in same_row), default=page.rect.width - MARGIN)
        if below:
            y1 = min(below)
        elif end_page == pno:
            y1 = end_rect.y0
        else:
            y1 = page.rect.height - MARGIN
        box = pymupdf.Rect(r.x1 + 3, r.y0 - 1, x1 - 3, y1 - 3)  # after the label, inside cell borders
        name = f"{prefix}_opt{label[1]}.png"
        page.get_pixmap(clip=box, dpi=200).save(out_dir / name)
        _trim(out_dir / name)
        text = page.get_text(clip=pymupdf.Rect(r.x1, box.y0, box.x1, box.y1)).strip()
        out.append((label[1], name, text))
    return out


def _merge(rects: list[pymupdf.Rect], gap: float) -> list[pymupdf.Rect]:
    """Union rectangles that lie within `gap` of each other, until none do."""
    rects = [pymupdf.Rect(r) + (-0.5, -0.5, 0.5, 0.5) for r in rects]  # line segments have zero width/height
    merged = True
    while merged:
        merged = False
        out: list[pymupdf.Rect] = []
        for r in rects:
            for k, o in enumerate(out):
                if (o + (-gap, -gap, gap, gap)).intersects(r):
                    out[k] = o | r  # Rect |= returns a new object; assign back
                    merged = True
                    break
            else:
                out.append(r)
        rects = out
    return rects


def crop_figures(pdf: Path, q_index: int, out_dir: Path, prefix: str, stop_at_options: bool = True,
                 before: bool = False) -> list[str]:
    """Crop the drawings (vector paths and embedded images) inside the q_index-th question's
    stem, in reading order. Table rules and other thin lines are ignored.
    before=True crops the region between the previous answer line and this question instead
    (where a shared passage / question stem sits)."""
    doc = pymupdf.open(pdf)
    toks = _tokens(doc)
    q_starts = [i for i, (_, _, t) in enumerate(toks) if re.fullmatch(r"Q\.\d+", t)]
    if q_index >= len(q_starts):
        return []
    lo = q_starts[q_index]
    hi = next((i for i in range(lo, len(toks)) if toks[i][2] == "Answer"), len(toks) - 1)
    if before:
        hi = lo
        lo = max((i for i in range(lo) if toks[i][2] == "Answer"), default=0)
    elif stop_at_options:
        hi = next((i for i in range(lo, hi) if toks[i][2] == "(A)"), hi)
    (p0, r0, _), (p1, r1, _) = toks[lo], toks[hi]

    names = []
    out_dir.mkdir(parents=True, exist_ok=True)
    for pno in range(p0, p1 + 1):
        page = doc[pno]
        top = r0.y0 - 2 if pno == p0 else MARGIN
        bottom = r1.y0 if pno == p1 else page.rect.height - MARGIN
        drawn = [d["rect"] for d in page.get_drawings()]
        # The paper is laid out in tables: find the frame (long horizontal rules) so its
        # vertical border segments and corner dots can be dropped.
        rules = [r for r in drawn if r.height < 3 and r.width > 150]
        frame_x = {round(x) for r in rules for x in (r.x0, r.x1)}
        def is_frame(r: pymupdf.Rect) -> bool:
            thin = r.width < 3 or r.height < 3
            on_edge = any(abs(r.x0 - x) < 4 or abs(r.x1 - x) < 4 for x in frame_x)
            return (r.height < 3 and r.width > 150) or (r.width < 3 and r.height > 150) or (thin and on_edge) \
                or (r.width < 2 and r.height < 2)
        shapes = drawn + [r for img in page.get_images() for r in page.get_image_rects(img[0])]
        shapes = [r for r in shapes if r.y0 >= top and r.y1 <= bottom and not is_frame(r)]
        for fig in sorted(_merge(shapes, 40), key=lambda r: (round(r.y0 / 20), r.x0)):
            if fig.width < 25 or fig.height < 25:
                continue
            # Include atom labels / axis text drawn as text next to the paths.
            box = fig + (-12, -12, 12, 12)
            name = f"{prefix}_fig{len(names) + 1}.png"
            page.get_pixmap(clip=box, dpi=200).save(out_dir / name)
            _trim(out_dir / name)
            names.append(name)
    return names
