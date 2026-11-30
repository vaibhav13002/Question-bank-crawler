"""Runs transcript files: data/transcribed/<exam>/<year>/<unit>.py -> <unit>/questions.jsonl, figures, previews.

Usage:
    python -m transcribe.build 2025-01-22-s1-phy [more units]
"""

import runpy
import sys

from transcribe.tracker import folder, get


def main() -> None:
    for unit in sys.argv[1:]:
        script = folder(get(unit)).with_suffix(".py")
        if not script.exists():
            raise SystemExit(f"No transcript yet: {script}")
        runpy.run_path(str(script), run_name="__main__")


if __name__ == "__main__":
    main()
