"""Renders a unit's source PDF to page images for reading and cropping figures.

Images go to data/work/<pdf path>/pNN.png (2x scale, 1191x1684 for A4; not committed). Crop boxes
given to `Paper.img` are in these pixels. Each page's line prints the start of its text layer, which
is enough to find where a subject starts in a Career Point paper (it has all three subjects).

Usage:
    python -m transcribe.pages 2025-01-22-s1-phy
    python -m transcribe.pages 2025-p1-phy key      # JEE Advanced: the row's key_file (or sol: sol_file)
"""

import sys
from pathlib import Path

import pypdfium2

from transcribe.tracker import ROOT, get

WORK = ROOT / "data" / "work"
SCALE = 2


def page_dir(pdf: Path) -> Path:
    return WORK / pdf.relative_to(ROOT / "data" / "raw").with_suffix("")


def page_image(pdf: Path, n: int) -> Path:
    """Page n (1-based) as a PNG, rendered on first use."""
    out = page_dir(pdf) / f"p{n:02d}.png"
    if not out.exists():
        out.parent.mkdir(parents=True, exist_ok=True)
        pypdfium2.PdfDocument(pdf)[n - 1].render(scale=SCALE).to_pil().save(out)
    return out


def main() -> None:
    row = get(sys.argv[1])
    which = sys.argv[2] if len(sys.argv) > 2 else "file"
    pdf = ROOT / row["file" if which == "file" else f"{which}_file"]
    doc = pypdfium2.PdfDocument(pdf)
    print(f"{row['unit']}: {row['subject']} from {pdf.relative_to(ROOT)}, {len(doc)} pages")
    for n in range(1, len(doc) + 1):
        text = " ".join(doc[n - 1].get_textpage().get_text_range().split())
        print(f"  {page_image(pdf, n).relative_to(ROOT)}  {text[:110]}")


if __name__ == "__main__":
    main()
