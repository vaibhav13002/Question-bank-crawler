"""Vedclass (vedclass.com) previous-year questions with answers and solutions (third-party).

Decided by the user 2026-11-28 for MHT-CET, which has no official public papers (see PROGRESS.md for
the caveats: a question-bank vendor's content, questions tagged only with exam and year, no date,
shift or chapter, solutions partly machine-written).

Site layout (inspected 2026-11-28):
- robots.txt disallows only /app/ and /api/. sitemap/exam.xml lists one page per exam, year, subject
  and language: /exam/<exam>-<year>-<subject>-question-paper-with-answer-and-solution-in-english.
- Each page is a Next.js page whose __NEXT_DATA__ JSON carries 100 questions (`?page=N` for the
  rest; `totalRecords`, `totalPages`). A question has `id`, `ans_opt` (que_a..que_d), `que_level`,
  and per language the question, four options, the solution (LaTeX in $...$, HTML <br />) and
  image URLs on vedclass-cdn.s3.ap-south-1.amazonaws.com.

Only the English question data is kept, one JSON file per page:
data/raw/<exam>/vedclass/<year>/<subject>/page-<n>.json, figures in data/raw/<exam>/vedclass/images/.

Usage:
    python -m crawlers.vedclass discover                 # list the pages, fetch page 1 of each
    python -m crawlers.vedclass download                 # dry run: pages and images still to fetch
    python -m crawlers.vedclass download --execute
"""

import argparse
import json
import re

from .common import (MANIFEST_DIR, RAW_DIR, ROOT, PoliteClient, download, read_manifest, sha256,
                     log_download, write_manifest)

SITE = "https://www.vedclass.com"
SITEMAP = f"{SITE}/sitemap/exam.xml"
PAGE_RE = re.compile(r"/exam/(?P<exam>[a-z-]+?)-(?P<year>\d{4})-(?P<subject>physics|chemistry|mathematics|biology|botany|zoology)"
                     r"-question-paper-with-answer-and-solution-in-english$")
DATA_RE = re.compile(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', re.S)
EXAMS = {"mht-cet": "mhtcet"}
FIELDS = ["question", "question_image", "que_a", "que_a_image", "que_b", "que_b_image", "que_c", "que_c_image",
          "que_d", "que_d_image", "solution", "solution_image", "q_slug"]


def manifest_path(exam: str):
    return MANIFEST_DIR / f"{EXAMS[exam]}_vedclass.jsonl"


def page_file(entry: dict, n: int):
    return ROOT / entry["folder"] / f"page-{n}.json"


def fetch_page(client: PoliteClient, entry: dict, n: int) -> dict:
    """Fetches page n of a subject and saves its questions; returns the page's paging fields."""
    url = entry["url"] + (f"?page={n}" if n > 1 else "")
    html = client.get(url).text
    props = json.loads(DATA_RE.search(html).group(1))["props"]["pageProps"]
    questions = [{"id": q["id"], "ans_opt": q["ans_opt"], "que_level": q.get("que_level"),
                  "question_exams": q.get("question_exams"),
                  "en": {k: q.get("translation_en", {}).get(k) for k in FIELDS}} for q in props["questions"]]
    out = page_file(entry, n)
    out.parent.mkdir(parents=True, exist_ok=True)
    body = json.dumps({"url": url, "page": n, "questions": questions}, ensure_ascii=False, indent=1)
    out.write_text(body, encoding="utf-8")
    log_download(url, out, "downloaded", sha256(body.encode()), kind="question_page", questions=len(questions))
    return {"total_records": props.get("totalRecords"), "total_pages": props.get("totalPages")}


def discover(exam: str) -> None:
    client = PoliteClient()
    urls = re.findall(r"<loc>([^<]+)</loc>", client.get(SITEMAP).text)
    entries = []
    for url in urls:
        m = PAGE_RE.search(url)
        if not m or m["exam"] != exam:
            continue
        year, subject = int(m["year"]), m["subject"].capitalize()
        entry = {"exam": exam, "year": year, "subject": subject, "source_site": "vedclass", "third_party": True,
                 "url": url, "folder": str((RAW_DIR / EXAMS[exam] / "vedclass" / str(year) / subject.lower()).relative_to(ROOT))}
        entry.update(fetch_page(client, entry, 1))
        print(f"{year} {subject:12} {entry['total_records']:>5} questions, {entry['total_pages']} pages")
        entries.append(entry)
    entries.sort(key=lambda e: (-e["year"], e["subject"]))
    write_manifest(manifest_path(exam), entries)
    print(f"\n{len(entries)} subject pages, {sum(e['total_records'] or 0 for e in entries)} questions "
          f"-> {manifest_path(exam).relative_to(ROOT)}")


def images_of(entry: dict) -> list[str]:
    urls = []
    for path in sorted((ROOT / entry["folder"]).glob("page-*.json")):
        for q in json.loads(path.read_text(encoding="utf-8"))["questions"]:
            urls += [v for k, v in q["en"].items() if k.endswith("_image") and v]
    return urls


def download_all(exam: str, execute: bool) -> None:
    entries = read_manifest(manifest_path(exam))
    client = PoliteClient() if execute else None
    pages_todo = [(e, n) for e in entries for n in range(1, (e["total_pages"] or 1) + 1) if not page_file(e, n).exists()]
    print(f"{len(pages_todo)} question pages to fetch")
    for e, n in pages_todo:
        if execute:
            fetch_page(client, e, n)
            print(f"  [downloaded] {e['year']} {e['subject']} page {n}/{e['total_pages']}")
    image_dir = RAW_DIR / EXAMS[exam] / "vedclass" / "images"
    images = sorted({u for e in entries for u in images_of(e)})
    todo = [u for u in images if not (image_dir / u.rsplit("/", 1)[-1]).exists()]
    print(f"{len(images)} figures in the pages so far, {len(todo)} to fetch")
    counts: dict[str, int] = {}
    for u in todo:
        if execute:
            status = download(client, u, image_dir / u.rsplit("/", 1)[-1])
            counts[status] = counts.get(status, 0) + 1
            print(f"  [{status}] {u}")
    if not execute:
        print("Dry run: add --execute to download. Figures of pages not fetched yet are listed after the next run.")
    elif counts:
        print(f"Figures: {counts}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["discover", "download"])
    ap.add_argument("--exam", choices=EXAMS, default="mht-cet")
    ap.add_argument("--execute", action="store_true")
    a = ap.parse_args()
    discover(a.exam) if a.cmd == "discover" else download_all(a.exam, a.execute)


if __name__ == "__main__":
    main()
