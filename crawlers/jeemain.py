"""JEE Main helpers shared by the third-party crawlers (vedantu, careerpoint).

NTA does not publish JEE Main papers publicly (inspected 2026-10-28), so the user chose to
take them from third-party sites. Every entry is marked third_party=True, and only
questions, options and answers are used; the sites' solutions are discarded.
"""

import re
from datetime import date

from .common import RAW_DIR

EXAM = "JEE Main"

MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}
MONTH_RE = r"(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*"


def parse_date(text: str, year: int, last: bool = False) -> date | None:
    """Find 'D Month' or 'Month D' in text (e.g. '27 January 2024', 'January 27', '12-April-2019').

    With last=True, return the date closest to the end of text.
    """
    t = text.lower()
    found = [(m.start(), int(m.group(1)), m.group(2))
             for m in re.finditer(rf"(\d{{1,2}})(?:st|nd|rd|th)?[\s\-]+{MONTH_RE}", t)]
    if not found:
        found = [(m.start(), int(m.group(2)), m.group(1))
                 for m in re.finditer(rf"{MONTH_RE}[\s\-]+(\d{{1,2}})\b", t)]
    if not found:
        found = [(m.start(), int(m.group(1)), list(MONTHS)[int(m.group(2)) - 1])
                 for m in re.finditer(rf"\b(\d{{1,2}})[-/.](\d{{1,2}})[-/.]{year}\b", t) if 1 <= int(m.group(2)) <= 12]
    if not found:
        return None
    _, day, mon = found[-1] if last else found[0]
    try:
        return date(year, MONTHS[mon], day)
    except ValueError:
        return None


def parse_shift(text: str) -> int | None:
    """'Shift 2', 'Shift-1', 'Morning Shift' -> 1, 'Evening Shift' -> 2; the last mention wins."""
    found = [(m.start(), int(m.group(1))) for m in re.finditer(r"shift\s*-?\s*(\d)", text, re.I)]
    found += [(m.start(), 1 if m.group(1).lower() == "morning" else 2)
              for m in re.finditer(r"(morning|evening|afternoon)\s+shift", text, re.I)]
    return max(found)[1] if found else None


def paper_label(d: date | None, shift: int | None) -> str | None:
    """Format's `paper` field, e.g. '27 Jan 2024 Shift 1'."""
    if d is None:
        return None
    label = f"{d.day} {d.strftime('%b')} {d.year}"
    return f"{label} Shift {shift}" if shift else label


def raw_path(site: str, year: int, d: date | None, shift: int | None, url: str, set_code: str | None = None) -> str:
    folder = (d.isoformat() if d else "undated") + (f"-s{shift}" if shift else "") + (f"-set{set_code}" if set_code else "")
    name = url.rsplit("/", 1)[-1]
    return str((RAW_DIR / "jeemain" / str(year) / folder / f"{site}_{name}").relative_to(RAW_DIR.parent.parent))


def entry(site: str, year: int, d: date | None, shift: int | None, url: str, page_url: str,
          set_code: str | None = None, **extra) -> dict:
    """Manifest entry. set_code is the paper set (A, E, W...) of the offline papers (2013-2018)."""
    return {
        "exam": EXAM,
        "year": year,
        "date": d.isoformat() if d else None,
        "shift": shift,
        "paper": paper_label(d, shift),
        "set_code": set_code,
        "kind": "question_paper_with_key",
        "language": "en",
        "source_site": site,
        "third_party": True,
        "url": url,
        "page_url": page_url,
        "local_path": raw_path(site, year, d, shift, url, set_code),
        **extra,
    }
