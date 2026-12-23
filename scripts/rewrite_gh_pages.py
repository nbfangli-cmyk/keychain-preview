"""Prefix root-absolute URLs for a GitHub Pages project-site build.

Usage:
  SITE_URL=https://<user>.github.io BASE_PATH=/<repo>/ pnpm build
  python scripts/rewrite_gh_pages.py <repo>

The source site is intentionally written for a root domain. This post-build
step is only for the free project-page preview under /<repo>/.
"""

import json
import re
import sys
from pathlib import Path

DIST = Path(__file__).resolve().parent.parent / "dist"
repo = sys.argv[1] if len(sys.argv) > 1 else "keychain-preview"
base = f"/{repo}/"
attr_re = re.compile(r'(\b(?:href|src|data-image|content)=")/(?!/|' + re.escape(repo + "/") + r')([^"]*)"')
ld_re = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)


def prefix_json(value):
    if isinstance(value, dict):
        return {k: prefix_json(v) for k, v in value.items()}
    if isinstance(value, list):
        return [prefix_json(v) for v in value]
    if isinstance(value, str) and value.startswith("/") and not value.startswith("//"):
        if not value.startswith(base):
            return base + value.lstrip("/")
    return value


changed = 0
for path in DIST.rglob("*.html"):
    text = path.read_text("utf-8")
    new = attr_re.sub(lambda m: f'{m.group(1)}{base}{m.group(2)}"', text)
    new = ld_re.sub(
        lambda m: m.group(1) + json.dumps(prefix_json(json.loads(m.group(2))), ensure_ascii=False).replace("</", "<\\/") + m.group(3),
        new,
    )
    if new != text:
        path.write_text(new, "utf-8")
        changed += 1

print(f"rewrote {changed} HTML files for {base}")
