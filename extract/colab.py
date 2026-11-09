"""Moves OCR work to Google Colab's free GPU and back (notebook: colab/marker_ocr.ipynb).

pack:   zips one year's PDFs that are not extracted yet into data/colab/, for uploading to Drive.
unpack: puts the results zip the notebook made into data/extracted/, the same place
        extract.run_marker writes, skipping files that are already there.

Usage:
    python -m extract.colab pack 2025
    python -m extract.colab unpack ~/Downloads/ocr-jeemain-2025.zip
"""

import argparse
import zipfile
from pathlib import Path, PurePosixPath

from extract.run_marker import OUT, RAW, ROOT
from extract.run_year import MANIFESTS, done, pdfs

COLAB = ROOT / "data" / "colab"


def pack(year: int, sources: list[str]) -> None:
    todo = [pdf for pdf in pdfs(year, sources) if not done(pdf)]
    if not todo:
        print(f"Nothing to pack: every {year} PDF is already extracted.")
        return
    COLAB.mkdir(parents=True, exist_ok=True)
    dest = COLAB / f"pdfs-jeemain-{year}.zip"
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_STORED) as z:
        for pdf in todo:
            z.write(pdf, pdf.relative_to(RAW).as_posix())
    print(f"{len(todo)} PDFs -> {dest.relative_to(ROOT)} ({dest.stat().st_size / 1e6:.0f} MB)")


def unpack(zip_path: Path) -> None:
    added = skipped = 0
    with zipfile.ZipFile(zip_path) as z:
        for info in z.infolist():
            name = PurePosixPath(info.filename)
            if info.is_dir():
                continue
            if name.is_absolute() or ".." in name.parts or name.parts[0] != "jeemain":
                print(f"[ignored] {info.filename}")
                continue
            dest = OUT.joinpath(*name.parts)
            if dest.exists():
                skipped += 1
                continue
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(z.read(info))
            added += 1
    print(f"{added} files added to {OUT.relative_to(ROOT)}, {skipped} already there.")


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("pack")
    p.add_argument("year", type=int)
    p.add_argument("--sources", default="careerpoint,resonance", help="comma-separated: " + ", ".join(MANIFESTS))
    u = sub.add_parser("unpack")
    u.add_argument("zip", type=Path)
    args = ap.parse_args()
    if args.cmd == "pack":
        pack(args.year, args.sources.split(","))
    else:
        unpack(args.zip.expanduser())


if __name__ == "__main__":
    main()
