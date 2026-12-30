#!/usr/bin/env python3
"""Submit the production sitemap URLs to IndexNow (Bing and participating engines)."""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOST = "markedkeychains.com"
KEY = "550e5e97b6e24283a3a7e9eacdfb48e5"
KEY_URL = f"https://{HOST}/{KEY}.txt"
ENDPOINT = "https://api.indexnow.org/indexnow"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--sitemap", default=str(ROOT / "dist" / "sitemap.xml"))
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    key_file = ROOT / "public" / f"{KEY}.txt"
    if key_file.read_text("ascii").strip() != KEY:
        print(f"Key file mismatch: {key_file}", file=sys.stderr)
        return 2

    xml = Path(args.sitemap).read_text("utf-8")
    urls = re.findall(r"<loc>(.*?)</loc>", xml)
    if not urls:
        print("No URLs found in sitemap", file=sys.stderr)
        return 2
    wrong_host = [u for u in urls if not u.startswith(f"https://{HOST}/")]
    if wrong_host:
        print(f"Non-production URLs in sitemap: {wrong_host[:3]}", file=sys.stderr)
        return 2

    payload = {"host": HOST, "key": KEY, "keyLocation": KEY_URL, "urlList": urls}
    if args.dry_run:
        print(json.dumps({"endpoint": ENDPOINT, **payload}, indent=2)[:2500])
        print(f"Dry run: {len(urls)} URLs")
        return 0

    request = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json; charset=utf-8", "User-Agent": "MarkedKeychains-IndexNow/1.0"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=45) as response:
            body = response.read().decode("utf-8", "replace")
            print(f"IndexNow: HTTP {response.status} — submitted {len(urls)} URLs")
            if body:
                print(body[:1000])
            return 0
    except urllib.error.HTTPError as error:
        print(f"IndexNow: HTTP {error.code}: {error.read().decode('utf-8', 'replace')[:1000]}", file=sys.stderr)
        return 1
    except Exception as error:  # noqa: BLE001
        print(f"IndexNow request failed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
