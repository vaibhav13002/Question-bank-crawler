"""Runs transcript files: data/transcribed/jeemain/<year>/<unit>.py -> <unit>/questions.jsonl, figures, previews.

Usage:
    python -m transcribe.build 2025-01-22-s1-phy [more units]
"""

import runpy
import sys

from transcribe.tracker import TRANSCRIBED, get


def main() -> None:
    for unit in sys.argv[1:]:
        script = TRANSCRIBED / get(unit)["year"] / f"{unit}.py"
        if not script.exists():
            raise SystemExit(f"No transcript yet: {script}")
        runpy.run_path(str(script), run_name="__main__")


if __name__ == "__main__":
    main()
