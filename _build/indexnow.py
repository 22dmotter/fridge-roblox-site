#!/usr/bin/env python3
"""Submit URLs to IndexNow (used by Bing, Yandex and others).

Usage, from the site root:

  python3 _build/indexnow.py --sitemap
      Submit every URL in sitemap.xml (the live file, or the one in this checkout).

  python3 _build/indexnow.py --changed [SHA]
      Submit HTML pages that changed since SHA (default: HEAD~1), intersected
      with the sitemap so noindex pages are skipped.

  python3 _build/indexnow.py https://robloxguides.org/about.html ...
      Submit the URLs you pass.

The key is stored in _build/indexnow.key and is published at
https://robloxguides.org/<key>.txt by build.py. After a production deploy,
run --changed (or --sitemap after a large update). The GitHub Actions deploy
workflow calls this script once the new container is live.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

HOST = "robloxguides.org"
BASE = f"https://{HOST}/"
ENDPOINT = "https://api.indexnow.org/indexnow"
ROOT = Path(__file__).resolve().parents[1]
KEY_FILE = Path(__file__).resolve().parent / "indexnow.key"
BATCH = 10000


def key() -> str:
    k = KEY_FILE.read_text(encoding="utf-8").strip()
    if not (8 <= len(k) <= 128):
        raise SystemExit(f"IndexNow key in {KEY_FILE} must be 8–128 characters")
    return k


def sitemap_urls(path: Path) -> list[str]:
    tree = ET.parse(path)
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    urls = [el.text.strip() for el in tree.findall(".//sm:loc", ns) if el.text]
    if not urls:
        urls = [el.text.strip() for el in tree.findall(".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc") if el.text]
    return urls


def live_url(rel: str) -> str:
    rel = rel.lstrip("/")
    if rel in ("index.html", ""):
        return BASE
    return BASE + rel


def changed_urls(since: str, sitemap: set[str]) -> list[str]:
    r = subprocess.run(
        ["git", "diff", "--name-only", "--diff-filter=ACMR", since, "HEAD"],
        cwd=ROOT, capture_output=True, text=True, check=True,
    )
    out = []
    for line in r.stdout.splitlines():
        line = line.strip()
        if not line.endswith(".html") or "/" in line.replace("\\", "/").lstrip("./"):
            # Only root-level site pages (the deployed HTML lives at the repo root).
            if not line.endswith(".html"):
                continue
            # still allow root only
            if Path(line).parent.as_posix() not in (".",):
                continue
        url = live_url(Path(line).name)
        if url in sitemap or (url == BASE and BASE in sitemap):
            out.append(url)
    # unique, stable
    seen, uniq = set(), []
    for u in out:
        if u not in seen:
            seen.add(u)
            uniq.append(u)
    return uniq


def post(urls: list[str], k: str) -> list[tuple[int, str, int]]:
    """Return a list of (status, reason, batch_size)."""
    results = []
    loc = f"{BASE}{k}.txt"
    for i in range(0, len(urls), BATCH):
        batch = urls[i:i + BATCH]
        payload = json.dumps({
            "host": HOST,
            "key": k,
            "keyLocation": loc,
            "urlList": batch,
        }).encode("utf-8")
        req = urllib.request.Request(
            ENDPOINT, data=payload,
            headers={"Content-Type": "application/json; charset=utf-8"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                results.append((resp.status, resp.reason, len(batch)))
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", "replace")[:500]
            results.append((e.code, f"{e.reason} {body}".strip(), len(batch)))
        except urllib.error.URLError as e:
            results.append((0, str(e.reason if hasattr(e, "reason") else e), len(batch)))
    return results


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sitemap", action="store_true", help="Submit every URL in sitemap.xml")
    ap.add_argument("--changed", nargs="?", const="HEAD~1", metavar="SHA",
                    help="Submit sitemap URLs whose HTML changed since SHA (default HEAD~1)")
    ap.add_argument("urls", nargs="*", help="Absolute URLs to submit")
    ap.add_argument("--sitemap-file", default=str(ROOT / "sitemap.xml"))
    args = ap.parse_args(argv)

    k = key()
    sm_path = Path(args.sitemap_file)
    if not sm_path.exists():
        raise SystemExit(f"Missing {sm_path}; run the site build first")
    sitemap = sitemap_urls(sm_path)

    if args.sitemap:
        urls = sitemap
        label = f"all {len(urls)} sitemap URLs"
    elif args.changed is not None:
        urls = changed_urls(args.changed, set(sitemap))
        label = f"{len(urls)} changed sitemap URLs since {args.changed}"
    elif args.urls:
        urls = args.urls
        label = f"{len(urls)} given URLs"
    else:
        ap.print_help()
        return 2

    if not urls:
        print("IndexNow: nothing to submit")
        return 0

    print(f"IndexNow: submitting {label} to {ENDPOINT}")
    rc = 0
    for status, reason, n in post(urls, k):
        print(f"IndexNow response: HTTP {status} {reason} ({n} URLs)")
        if status not in (200, 202):
            rc = 1
    return rc


if __name__ == "__main__":
    sys.exit(main())
