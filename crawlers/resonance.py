"""Resonance (resonance.ac.in) JEE Main and JEE Advanced papers with solutions (third-party; see crawlers/jeemain.py).

Site layout (inspected 2026-11-08):
- /answer-key-solutions/jee-main.aspx links one page per year,
  JEE-Main/<year>/Answer-Key-Solution.aspx (2013-2025).
- Each year page is an ASP.NET form. The PDFs appear only after a lead form (email, mobile,
  city) and an OTP sent to the mobile, so this crawler drives a real Chrome window and asks for
  the OTP in the terminal. The unlocked layout could not be seen beforehand, so PDF links are
  collected generically (any .pdf URL in an href or onclick) and every unlocked page is saved to
  data/raw/_pages/resonance/<year>.html for checking.
- robots.txt allows these paths.
- Sample PDF (2 Apr 2025 Shift 1, Physics): one PDF per subject, NTA question numbers
  (Physics 26-50), `Ans. (n)` and `Sol.` blocks. Text layer present, but fractions and Greek
  letters are garbled in it and figures are images, so extraction needs OCR (Marker/Mathpix).
- 2019's solutions are all Scribd-only (linked as jeemian.aspx). 2013-2018 pages list question
  papers, answer keys and solutions per set code (pen-and-paper) or date (online CBT) instead of
  shifts; Paper 2 (B.Arch), Hindi and analysis files are skipped.
- 2024 has no page: JEE-Main/2024/Answer-Key-Solution.aspx redirects to 2025 (seen 2026-11-09), so
  a year whose page ends up at another year's address is skipped.
- A few solutions (2025: 3 Apr Physics, both shifts) link to a viewer page (jeemain.aspx?uid=…)
  that embeds the document from Scribd and blocks copying. Those are listed as skipped, not
  downloaded. The first 2025 run needed no OTP: the PDF links appeared after the lead form.

Run it in your own terminal (the OTP goes to your phone):
    .venv/bin/python -m crawlers.resonance --email you@example.com --mobile 98xxxxxxxx --city Mumbai
    ... --year 2025 --year 2024    only these years (default: every year on the index page)
    ... --execute                  download the PDFs (without it: list them and write the manifest)

    ... --exam advanced            JEE Advanced (2013-2026) instead of JEE Main
    ... --exam neet                NEET (2016-2025): data/raw/neet/<year>/resonance_<file>.pdf, neet_resonance.jsonl
    ... --exam aipmt               AIPMT, NEET's former name (2012, 2014-2016): same folders, aipmt_resonance.jsonl

JEE Advanced (index jee-advanced.aspx, pages JEE-Advanced/<year>/Answer-Key-Solution.aspx, the same
lead form): files go to data/raw/jeeadv/<year>/paper<N>/resonance_<file>.pdf and the list to
data/manifests/jeeadv_resonance.jsonl. The unlocked layout was not seen before the first run, so files
are sorted by name (paper number, answer key or solutions, subject); pages are saved to
data/raw/_pages/resonance/advanced-<year>.html for checking.

The Chrome profile is kept in data/raw/_browser/resonance, so a later run may not need a new OTP.
"""

import argparse
import re
import time
from datetime import date

from playwright.sync_api import Error as PlaywrightError, Page, sync_playwright

from . import jeemain
from .common import (MANIFEST_DIR, MIN_DELAY_S, PAGE_CACHE, RAW_DIR, ROOT, PoliteClient, log_download,
                     read_manifest, sha256, write_manifest)

SITE = "resonance"
EXAMS = {
    "main": {"index": "https://www.resonance.ac.in/answer-key-solutions/jee-main.aspx", "path": "JEE-Main",
             "manifest": MANIFEST_DIR / "jeemain_resonance.jsonl", "page": "{year}.html"},
    "advanced": {"index": "https://www.resonance.ac.in/answer-key-solutions/jee-advanced.aspx", "path": "JEE-Advanced",
                 "manifest": MANIFEST_DIR / "jeeadv_resonance.jsonl", "page": "advanced-{year}.html"},
    "neet": {"index": "https://www.resonance.ac.in/answer-key-solutions/neet.aspx", "path": "NEET",
             "manifest": MANIFEST_DIR / "neet_resonance.jsonl", "page": "neet-{year}.html"},
    # Listed on the NEET index page.
    "aipmt": {"index": "https://www.resonance.ac.in/answer-key-solutions/neet.aspx", "path": "AIPMT",
              "manifest": MANIFEST_DIR / "aipmt_resonance.jsonl", "page": "aipmt-{year}.html"},
}
CACHE = PAGE_CACHE / SITE
PROFILE = RAW_DIR / "_browser" / SITE

SUBJECTS = {"physics": "Physics", "chemistry": "Chemistry", "math": "Mathematics", "biology": "Biology",
            "botany": "Biology", "zoology": "Biology"}

# Every link or clickable element that points at a PDF, with the text around it.
COLLECT_JS = r"""() => {
  const out = [];
  for (const el of document.querySelectorAll('a, [onclick]')) {
    const raw = [el.getAttribute('href'), el.getAttribute('onclick'), el.getAttribute('data')].join(' ');
    const m = raw.match(/[^"'\s()<>]+\.pdf(\?[^"'\s()<>]*)?/i);
    // Some solutions open a viewer page that embeds the document from Scribd instead of a PDF.
    const viewer = !m && /(jeem(ain|ian)|neet)\.aspx\?uid=/i.test(raw);  // 2019 spells it jeemian
    if (!m && !viewer) continue;
    const row = el.closest('tr, li') || el.parentElement;
    let column = '';
    const td = el.closest('td, th');
    if (td) {
      const idx = [...td.parentElement.children].indexOf(td);
      const head = td.closest('table')?.rows[0]?.cells[idx];
      if (head && head !== td) column = head.innerText;
    }
    let heading = '';
    for (let n = el; n && !heading; n = n.parentElement) {
      for (let p = n.previousElementSibling; p && !heading; p = p.previousElementSibling) {
        if (/^H[1-6]$/.test(p.tagName) || p.classList.contains('panel-heading')) heading = p.innerText;
      }
    }
    // A viewer link's date comes from a PDF link in the same table, its shift from its column.
    const sibling = viewer ? (el.closest('table')?.innerHTML.match(/[^"'\s()<>]+\.pdf/i) || [''])[0] : '';
    const cell = viewer && el.closest('td') ? [...el.closest('tr').children].indexOf(el.closest('td')) : 0;
    // Old pages split one table into sections by a row like "Off Line Mode - Paper 2".
    let section = '';
    for (let tr = el.closest('tr')?.previousElementSibling; tr && !section; tr = tr.previousElementSibling) {
      if (/mode\s*-\s*paper\s*\d/i.test(tr.innerText) && !tr.querySelector('a')) section = tr.innerText;
    }
    out.push({ url: new URL(m ? m[0] : el.getAttribute('href'), location.href).href, viewer, sibling, cell, section, text: el.innerText, row: row ? row.innerText : '', column, heading });
  }
  return out;
}"""


def ask(prompt: str) -> str:
    return input(f"\n>>> {prompt}").strip()


def message(page: Page) -> str:
    """The site's status message under the lead form (e.g. 'OTP sent' or a validation error)."""
    box = page.locator("#pnl_infomsg")
    return " ".join(box.inner_text().split()) if box.count() else ""


def settle(page: Page) -> None:
    try:
        page.wait_for_load_state("networkidle", timeout=20_000)
    except Exception:
        pass
    time.sleep(1)


def otp_box(page: Page):
    box = page.locator("input[id*='otp' i], input[name*='otp' i], input[placeholder*='otp' i]").filter(visible=True)
    return box.first if box.count() else None


def otp_button(page: Page):
    """The button that confirms the OTP: one named after OTP/verify, else any other visible submit."""
    buttons = page.locator("input[type=submit], button[type=submit], a.btn, button").filter(visible=True)
    fallback = None
    for i in range(buttons.count()):
        b = buttons.nth(i)
        label = " ".join(filter(None, [b.get_attribute("id"), b.get_attribute("name"),
                                       b.get_attribute("value"), b.inner_text()])).lower()
        if re.search(r"otp|verify|confirm", label) and "resend" not in label:
            return b
        if fallback is None and not re.search(r"btn_infome|btnsubmit|btnclose|close|resend", label):
            fallback = b
    return fallback


def unlock(page: Page, url: str, creds: dict) -> list[dict]:
    """Opens a year page, gets past the lead form and OTP, and returns the PDF links found."""
    page.goto(url, wait_until="domcontentloaded")
    settle(page)
    for _ in range(6):
        links = page.evaluate(COLLECT_JS)
        if links:
            return links
        box = otp_box(page)
        if box:
            code = ask("Type the OTP sent to your mobile (or press Enter to stop and finish in Chrome): ")
            if not code:
                break
            box.fill(code)
            button = otp_button(page)
            if button is None:
                ask("I can't find the OTP button. Click it in the Chrome window, then press Enter here: ")
            else:
                button.click()
            settle(page)
            if msg := message(page):
                print(f"    site says: {msg}")
            continue
        email = page.locator("#txtInfrmEMAIL")
        if email.count() and email.is_visible():
            print("    filling the email, mobile and city form")
            try:
                email.fill(creds["email"], timeout=10_000)
                page.locator("#txtInfrmMOBILE").fill(creds["mobile"], timeout=10_000)
                city = page.locator("#txtInfrmCITY")
                if city.count():   # some pages (JEE Advanced 2021) ask only for email and mobile
                    city.fill(creds["city"], timeout=10_000)
                page.locator("#btn_infome").click(timeout=10_000)
            except PlaywrightError:
                # Some year pages reload while the form is being filled; look at the page again.
                print("    the page reloaded while filling the form; trying again")
            settle(page)
            if msg := message(page):
                print(f"    site says: {msg}")
            continue
        break
    links = page.evaluate(COLLECT_JS)
    if not links:
        answer = ask("No PDF links found yet. Finish any remaining step in the Chrome window and press Enter "
                     "(or type 'skip' to move on): ")
        if answer.lower() != "skip":
            settle(page)
            links = page.evaluate(COLLECT_JS)
    return links


# Online papers' folders: Solutions/CBT/22-01-2025/Shift-1/, Solutions/02-09-20/Shift-1/ (2020: 2-digit year).
URL_SHIFT_RE = re.compile(r"/(\d{1,2})-(\d{1,2})-(\d{2}|\d{4})/Shift-(\d)/", re.I)
# Until 2018 most candidates wrote one pen-and-paper exam in several sets (codes), next to a few
# online (CBT) dates; those pages list papers, answer keys and solutions per code instead of shifts.
LAST_OFFLINE_YEAR = 2018


def url_date_shift(url: str, year: int) -> tuple[date | None, int | None]:
    m = URL_SHIFT_RE.search(url)
    if not m or int(m.group(3)) % 100 != year % 100:
        return None, None
    try:
        return date(year, int(m.group(2)), int(m.group(1))), int(m.group(4))
    except ValueError:
        return None, None


def subject_of(text: str) -> str | None:
    t = text.lower()
    return next((name for key, name in SUBJECTS.items() if key in t), None)


def old_paper(name: str, row: str, year: int) -> dict | None:
    """What a file on a 2013-2018 page is, from its file name (rows there are often SEO text).
    None for files we don't want: Paper 2 (B.Arch), Hindi versions, analysis."""
    n = name.lower()
    text = f"{n} {row.lower()}"
    if re.search(r"paper[-\s]?2|analysis|hindi", n) or re.search(r"paper[-\s]?2|analysis|hindi", row.lower()):
        return None
    key = r"an(s)?wer[-_\s]?key"
    # The file name decides; 2018's answer keys are just "Code-A.pdf", so then the row text does.
    kind = ("solutions" if "solution" in n
            else "answer_key" if re.search(key, n)
            else "question_paper" if "paper" in n
            else "answer_key" if re.search(key, row.lower())
            else "solutions" if "solution" in row.lower()
            else "question_paper")
    online = "cbt" in text or "online" in text
    code = None if online else (re.search(r"code[-\s]?([a-z])\b", text) or re.search(r"eng-([a-z])(?:_[\d.]+)?\.pdf$", n))
    return {"kind": kind, "online": online, "set_code": code.group(1).upper() if code else None,
            "date": jeemain.parse_date(n, year) or jeemain.parse_date(row, year) if online else None}


def to_entries(links: list[dict], year: int, page_url: str) -> list[dict]:
    entries, seen, paths = [], set(), set()
    for link in links:
        if link.get("viewer"):
            continue
        url = link["url"]
        label = " ".join(link["text"].split())
        row = " ".join(link["row"].split())
        heading = " ".join(link["heading"].split())
        context = " | ".join(filter(None, [heading, row, link["column"].strip(), label]))
        if url in seen or re.search("analysis", f"{label} {row} {url}", re.I):
            continue
        seen.add(url)
        if year <= LAST_OFFLINE_YEAR:
            old = old_paper(url.rsplit("/", 1)[-1], f"{row} {link.get('section', '')}", year)
            if old is None:
                continue
            e = jeemain.entry(SITE, year, old["date"], None, url, page_url, set_code=old["set_code"],
                              kind=old["kind"], subject=None, context=context[:300])
            e["paper"] = e["paper"] or (f"Code {old['set_code']}" if old["set_code"] else "Paper 1")
        else:
            d, shift = url_date_shift(url, year)
            d = d or jeemain.parse_date(row, year) or jeemain.parse_date(heading, year) or jeemain.parse_date(url, year)
            shift = (shift or jeemain.parse_shift(link["column"]) or jeemain.parse_shift(row)
                     or jeemain.parse_shift(label) or jeemain.parse_shift(heading)
                     or jeemain.parse_shift(url.replace("-", " ")))
            e = jeemain.entry(SITE, year, d, shift, url, page_url, kind="question_paper_with_solutions",
                              subject=subject_of(f"{label} {url}"), context=context[:300])
        # Two links with the same file name in one folder: keep both.
        while e["local_path"] in paths:
            stem, dot, ext = e["local_path"].rpartition(".")
            e["local_path"] = f"{stem}-{len(paths)}{dot}{ext}"
        paths.add(e["local_path"])
        entries.append(e)
    return entries


PAPER_RE = re.compile(r"paper[-_\s]?([12])\b", re.I)
CODE_RE = re.compile(r"code[-_\s]?(\w+?)(?:[-_.]|$)", re.I)


def advanced_entries(links: list[dict], year: int, page_url: str, exam: str = "advanced") -> list[dict]:
    """JEE Advanced (or NEET) answer keys and solutions, sorted by their folder and name: paper 1 or 2
    (JEE Advanced only), kind, subject, question-paper code. Question papers (we have the official
    JEE Advanced ones) and Hindi copies are skipped."""
    neet = exam in ("neet", "aipmt")
    base = f"/{EXAMS[exam]['path']}/"
    entries, seen, paths = [], set(), set()
    for link in links:
        url = link["url"]
        if link.get("viewer") or url in seen:
            continue
        seen.add(url)
        name = url.rsplit("/", 1)[-1]
        label, row, heading = (" ".join(link[k].split()) for k in ("text", "row", "heading"))
        path = url.split(base, 1)[-1]
        if re.search(r"analysis|hindi|regional|mock", f"{path} {label} {row}", re.I):
            continue
        if not neet and re.search(r"(^|/)(papers|official-papers|paper)/|question-paper", path, re.I):
            continue
        paper = PAPER_RE.search(path) or PAPER_RE.search(f"{label} {row} {link['column']} {heading}")
        key = re.search(r"an(s)?wer[-_\s]?key", path, re.I) and not re.search("solution", path, re.I)
        code = CODE_RE.search(url)
        folder = f"paper{paper.group(1)}" if paper else "unsorted"
        if neet:
            question_paper = (re.search(r"(^|/)(papers?|question-?papers?)/|question-?paper", path, re.I)
                              or re.search(r"question paper", label, re.I)
                              or re.search(r"question paper", row, re.I) and not re.search("solution", row, re.I))
            kind = ("question_paper" if re.search(r"without solution", row, re.I)
                    else "solutions" if re.search(r"with solution", row, re.I)
                    else "question_paper" if question_paper else "answer_key" if key else "solutions")
            e = {"exam": exam.upper(), "year": year, "paper": None, "code": code.group(1) if code else None,
                 "kind": kind, "subject": subject_of(f"{label} {name}"), "language": "en", "source_site": SITE,
                 "third_party": True, "url": url, "page_url": page_url,
                 "local_path": f"data/raw/neet/{year}/resonance_{path.split('/', 1)[-1].replace('/', '_')}",
                 "context": " | ".join(filter(None, [heading, row, link["column"].strip(), label]))[:300]}
            entries.append(e)
            continue
        e = {"exam": "JEE Advanced", "year": year, "paper": int(paper.group(1)) if paper else None,
             "code": code.group(1) if code else None, "kind": "answer_key" if key else "solutions",
             "subject": subject_of(f"{label} {name}"), "language": "en", "source_site": SITE, "third_party": True,
             "url": url, "page_url": page_url, "local_path": f"data/raw/jeeadv/{year}/{folder}/resonance_{name}",
             "context": " | ".join(filter(None, [heading, row, link["column"].strip(), label]))[:300]}
        while e["local_path"] in paths:
            stem, dot, ext = e["local_path"].rpartition(".")
            e["local_path"] = f"{stem}-{len(paths)}{dot}{ext}"
        paths.add(e["local_path"])
        entries.append(e)
    return entries


def unclear(e: dict) -> bool:
    """An entry we couldn't place: JEE Advanced without a paper number; JEE Main online without date, shift, subject."""
    if e["exam"] == "JEE Advanced":
        return e["paper"] is None
    if e["exam"] in ("NEET", "AIPMT"):
        return False
    if e["year"] > LAST_OFFLINE_YEAR:
        return not (e["date"] and e["shift"] and e["subject"])
    return False  # older files are placed by date (online), set code, or are the one Paper 1 file


def scribd_only(links: list[dict], year: int) -> list[str]:
    """Solutions shown only through Resonance's Scribd viewer, which blocks copying: not downloaded."""
    found = []
    for link in links:
        row = " ".join(link["row"].split())
        if not link.get("viewer") or "analysis" in row.lower():
            continue
        d = url_date_shift(link["sibling"], year)[0] or jeemain.parse_date(link["sibling"], year)
        found.append(f"{d or 'date?'} Shift {link['cell'] or '?'} {subject_of(row) or row[:40]}: {link['url']}")
    return found


def download(page: Page, robots: PoliteClient, entries: list[dict]) -> dict[str, int]:
    """Downloads through the browser session, since the PDFs may need the unlocked cookies."""
    counts: dict[str, int] = {}
    for e in entries:
        dest = ROOT / e["local_path"]
        if dest.exists():
            status = "cached"
        elif not robots.allowed(e["url"]):
            status = "robots-disallowed"
            log_download(e["url"], dest, status)
        else:
            time.sleep(MIN_DELAY_S)
            resp = page.context.request.get(e["url"], timeout=120_000)
            body = resp.body()
            if resp.ok and body[:5] == b"%PDF-":
                dest.parent.mkdir(parents=True, exist_ok=True)
                tmp = dest.with_suffix(dest.suffix + ".part")
                tmp.write_bytes(body)
                tmp.rename(dest)
                status = "downloaded"
                log_download(e["url"], dest, status, sha256(body), bytes=len(body))
            else:
                status = "error"
                log_download(e["url"], dest, status, error=f"HTTP {resp.status}, {resp.headers.get('content-type')}")
        label = e["paper"] or (f"Code {e['code']}" if e.get("code") else "date?" if e["exam"] == "JEE Main" else "")
        print(f"  [{status}] {label} {e['subject'] or ''} {e['url']}")
        counts[status] = counts.get(status, 0) + 1
    return counts


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--email")
    ap.add_argument("--mobile")
    ap.add_argument("--city")
    ap.add_argument("--year", type=int, action="append")
    ap.add_argument("--exam", choices=EXAMS, default="main", help="main (default) or advanced")
    ap.add_argument("--execute", action="store_true", help="download the PDFs (default: list only)")
    args = ap.parse_args()
    creds = {
        "email": args.email or ask("Email: "),
        "mobile": args.mobile or ask("Mobile (10 digits): "),
        "city": args.city or ask("City: "),
    }

    CACHE.mkdir(parents=True, exist_ok=True)
    PROFILE.mkdir(parents=True, exist_ok=True)
    robots = PoliteClient()
    exam = EXAMS[args.exam]
    manifest = exam["manifest"]
    year_link_re = re.compile(exam["path"] + r"/(\d{4})/Answer-Key-Solution\.aspx", re.I)
    previous = read_manifest(manifest) if manifest.exists() else []
    found: list[dict] = []
    done_years: set[int] = set()
    counts: dict[str, int] = {}

    with sync_playwright() as p:
        browser = p.chromium.launch_persistent_context(str(PROFILE), channel="chrome", headless=False,
                                                       viewport={"width": 1200, "height": 900})
        page = browser.pages[0] if browser.pages else browser.new_page()
        try:
            page.goto(exam["index"], wait_until="domcontentloaded")
            years = sorted({int(y) for y in year_link_re.findall(page.content())}, reverse=True)
            if args.year:   # a year asked for by name is tried even when the index doesn't list it yet (NEET 2026)
                years = sorted(set(args.year), reverse=True)
            print(f"Years: {', '.join(map(str, years)) or 'none'}")
            for year in years:
                url = f"https://www.resonance.ac.in/answer-key-solutions/{exam['path']}/{year}/Answer-Key-Solution.aspx"
                print(f"\n== {year}: {url}")
                links = unlock(page, url, creds)
                if f"/{exam['path']}/{year}/".lower() not in page.url.lower():
                    # The site sends years it has taken down to another year's page (2024 → 2025).
                    print(f"    no page for {year}: the site redirects to {page.url}")
                    done_years.add(year)
                    write_manifest(manifest, [e for e in previous if e["year"] not in done_years] + found)
                    continue
                saved = CACHE / exam["page"].format(year=year)
                saved.write_text(page.content(), encoding="utf-8")
                entries = (advanced_entries(links, year, url, args.exam) if args.exam != "main"
                           else to_entries(links, year, url))
                print(f"    {len(entries)} PDFs found (page saved to {saved.relative_to(ROOT)})")
                scribd = scribd_only(links, year)
                for v in scribd if len(scribd) <= 12 else scribd[:3] + [f"... and {len(scribd) - 3} more"]:
                    print(f"    only on Scribd, skipped: {v}")
                for e in entries:
                    if unclear(e):
                        print(f"    check: {e['url']}  [{e['context'][:120]}]")
                if args.exam in ("neet", "aipmt") and entries:
                    kinds = {k: sum(e["kind"] == k for e in entries) for k in ("question_paper", "answer_key", "solutions")}
                    print(f"    {kinds}; codes: {sorted({e['code'] for e in entries if e['code']})}")
                elif args.exam == "advanced" and entries:
                    kinds = {f"paper {p} {k}": sum(e["paper"] == p and e["kind"] == k for e in entries)
                             for p in (1, 2) for k in ("solutions", "answer_key")}
                    print(f"    {kinds}")
                elif year <= LAST_OFFLINE_YEAR and entries:
                    kinds = {k: sum(e["kind"] == k for e in entries) for k in ("question_paper", "answer_key", "solutions")}
                    print(f"    pen-and-paper/online sets: {kinds}")
                found += entries
                done_years.add(year)
                write_manifest(manifest, [e for e in previous if e["year"] not in done_years] + found)
                if args.execute:
                    for status, n in download(page, robots, entries).items():
                        counts[status] = counts.get(status, 0) + n
        finally:
            browser.close()

    print(f"\n{len(found)} PDFs listed in {manifest.relative_to(ROOT)}")
    if args.execute:
        print(f"Downloads: {counts}")
    else:
        print("Dry run: add --execute to download them.")


if __name__ == "__main__":
    main()
