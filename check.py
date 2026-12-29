#!/usr/bin/env python3
"""Fails when a page of the site links to a file or a heading of it that is not there.

usage: python3 check.py SITE
"""

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

site = Path(sys.argv[1]).resolve()
pages = {p: p.read_text() for p in site.rglob("*.html")}
ids = {p: set(re.findall(r'\bid="([^"]+)"', text)) for p, text in pages.items()}
wrong = []
for page, text in pages.items():
    if page.name == "404.html":
        continue
    for link in re.findall(r'\b(?:href|src)="([^"]+)"', text):
        to = urlsplit(link)
        if to.scheme or to.netloc:
            continue
        target = (page.parent / unquote(to.path)).resolve() if to.path else page
        if target.is_dir():
            target /= "index.html"
        name = page.relative_to(site)
        if not target.is_file():
            wrong.append(f"{name}: no file for {link}")
        elif to.fragment and target in ids and unquote(to.fragment) not in ids[target]:
            wrong.append(f"{name}: no heading for {link}")
print("\n".join(wrong[:50]) or f"{len(pages)} pages, every link leads somewhere")
sys.exit(bool(wrong) or not pages)
