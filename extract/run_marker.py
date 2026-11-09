"""PDF -> Markdown + LaTeX with Marker (forced OCR), mirroring data/raw/ under data/extracted/.

--force_ocr is required: without it Marker reuses the PDF text layer, which garbles inline
maths in the JEE papers (missing glyphs, fractions split over lines). Needs llama.cpp
(`brew install llama.cpp`). About 20 s per page on an M-series Mac.

Usage:
    python -m extract.run_marker data/raw/jeeadv/2026/paper1/p1_solutions_final.pdf [...]
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
OUT = ROOT / "data" / "extracted"
MARKER = ROOT / ".venv" / "bin" / "marker_single"


def out_dir(pdf: Path) -> Path:
    return OUT / pdf.resolve().relative_to(RAW).parent


def extract(pdf: Path) -> Path:
    md = out_dir(pdf) / pdf.stem / f"{pdf.stem}.md"
    if md.exists():
        print(f"[cached] {md.relative_to(ROOT)}")
        return md
    out_dir(pdf).mkdir(parents=True, exist_ok=True)
    subprocess.run([str(MARKER), str(pdf), "--force_ocr", "--output_dir", str(out_dir(pdf))], check=True)
    print(f"[extracted] {md.relative_to(ROOT)}")
    return md


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        extract(Path(arg))
