"""Shared crawling helpers: polite HTTP client, local cache, download log."""

import hashlib
import json
import re
import time
import urllib.robotparser
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit

import httpx

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
MANIFEST_DIR = ROOT / "data" / "manifests"
PAGE_CACHE = ROOT / "data" / "raw" / "_pages"
DOWNLOAD_LOG = ROOT / "logs" / "downloads.jsonl"

USER_AGENT = "GradeGoPYQBot/0.1 (question-bank research; contact vaibhavmishra.bs@gmail.com)"
MIN_DELAY_S = 3.0


class PoliteClient:
    """HTTP client that honours robots.txt and waits MIN_DELAY_S between requests to a host."""

    def __init__(self, delay: float = MIN_DELAY_S):
        self.delay = delay
        self.client = httpx.Client(
            headers={"User-Agent": USER_AGENT}, follow_redirects=True, timeout=60
        )
        self._last_request: dict[str, float] = {}
        self._robots: dict[str, urllib.robotparser.RobotFileParser | None] = {}

    def _wait(self, host: str) -> None:
        elapsed = time.monotonic() - self._last_request.get(host, 0.0)
        if elapsed < self.delay:
            time.sleep(self.delay - elapsed)
        self._last_request[host] = time.monotonic()

    def allowed(self, url: str) -> bool:
        parts = urlsplit(url)
        host = f"{parts.scheme}://{parts.netloc}"
        if host not in self._robots:
            self._wait(parts.netloc)
            resp = self.client.get(f"{host}/robots.txt")
            if resp.status_code == 200 and "text/plain" in resp.headers.get("content-type", ""):
                rp = urllib.robotparser.RobotFileParser()
                rp.parse(resp.text.splitlines())
                self._robots[host] = rp
            else:
                self._robots[host] = None  # no robots.txt: nothing disallowed
        rp = self._robots[host]
        return rp is None or rp.can_fetch(USER_AGENT, url)

    def get(self, url: str) -> httpx.Response:
        if not self.allowed(url):
            raise PermissionError(f"robots.txt disallows {url}")
        self._wait(urlsplit(url).netloc)
        resp = self.client.get(url)
        resp.raise_for_status()
        return resp


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def log_download(url: str, path: Path, status: str, file_hash: str | None = None, **extra) -> None:
    DOWNLOAD_LOG.parent.mkdir(parents=True, exist_ok=True)
    entry = {
        "url": url,
        "path": str(path.relative_to(ROOT)),
        "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "sha256": file_hash,
        "status": status,
        **extra,
    }
    with DOWNLOAD_LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")


def get_page(client: PoliteClient, url: str, cache_dir: Path) -> str:
    """Fetch an HTML page, caching it under cache_dir so re-runs don't hit the site."""
    name = re.sub(r"[^A-Za-z0-9._-]+", "_", url.split("://", 1)[1]).strip("_")[:180] + ".html"
    path = cache_dir / name
    if path.exists():
        return path.read_text(encoding="utf-8")
    text = client.get(url).text
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    log_download(url, path, "downloaded", sha256(text.encode()), kind="html_page")
    return text


def write_manifest(path: Path, entries: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(e, ensure_ascii=False) + "\n" for e in entries))


def read_manifest(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def download_entries(entries: list[dict], execute: bool) -> None:
    """Dry run (default) lists what would be fetched; execute downloads what isn't on disk."""
    client = PoliteClient() if execute else None
    counts: dict[str, int] = {}
    for e in entries:
        dest = ROOT / e["local_path"]
        if execute:
            status = download(client, e["url"], dest)
            print(f"[{status}] {e['url']}")
        else:
            status = "on disk" if dest.exists() else "would download"
            print(f"[{status}] {e['year']} {e.get('paper') or ''} {e['kind']} {e['url']}")
        counts[status] = counts.get(status, 0) + 1
    print(f"\n{len(entries)} files: {counts}" + ("" if execute else " (dry run; add --execute to download)"))


def download(client: PoliteClient, url: str, dest: Path) -> str:
    """Download url to dest unless it is already on disk. Returns the status logged."""
    if dest.exists():
        log_download(url, dest, "cached", sha256(dest.read_bytes()))
        return "cached"
    try:
        resp = client.get(url)
    except Exception as e:  # logged, then reported by the caller
        log_download(url, dest, "error", error=str(e))
        return "error"
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".part")
    tmp.write_bytes(resp.content)
    tmp.rename(dest)
    log_download(url, dest, "downloaded", sha256(resp.content), bytes=len(resp.content))
    return "downloaded"
