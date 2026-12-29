#!/usr/bin/env python3
"""Makes the documentation site of a plasmux checkout with blud.

usage: python3 build.py PLASMUX_CHECKOUT OUT

It changes the checkout, so give it one of its own. plasmux's guide is one long file, which this
splits into a page for each section, so that the guide stays the only source.
"""

import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "site-src"

# Section of docs/GUIDE.md: page, and what lists and the search say about it. A section that is not
# here still gets a page, after these.
PAGES = {
    "Quick start": ("quick-start", "From an empty terminal to an agent in a pane."),
    "Keys": ("keys", "Every key after ctrl-b."),
    "Mouse": ("mouse", "What a click, a drag and the wheel do."),
    "Copy mode": ("copy-mode", "Scroll back, search, select and copy."),
    "Search every pane": ("search", "Find text in all open panes at once."),
    "Agents": ("agents", "What the sidebar shows, and which agents report by themselves."),
    "Commands": ("commands", "Drive plasmux from a script or an agent, with JSON and exit codes."),
    "Settings": ("settings", "Keys, themes, and the files plasmux writes."),
    "Upgrading": ("upgrading", "Install a new version, and what happens to open sessions."),
    "Known limits": ("known-limits", "What plasmux does not do, or not yet."),
}


def slug(heading):
    return re.sub(r"[^a-z0-9 -]", "", heading.lower()).strip().replace(" ", "-")


def split_guide(guide):
    parts = re.split(r"^## (.+)$", guide, flags=re.M)[1:]
    sections = dict(zip(parts[::2], parts[1::2]))
    if not sections:
        sys.exit("docs/GUIDE.md has no sections")
    files = {h: PAGES.get(h, (slug(h), ""))[0] for h in sections}
    anchors = {slug(h): f"{name}.md" for h, name in files.items()}
    order = [h for h in PAGES if h in sections] + [h for h in sections if h not in PAGES]
    pages = {}
    for place, heading in enumerate(order, 1):
        def link(m):
            if m[1] not in anchors:
                sys.exit(f"docs/GUIDE.md links to #{m[1]}, which is no section")
            return f"]({anchors[m[1]]})"

        body = re.sub(r"\]\(#([^)]+)\)", link, sections[heading])
        about = PAGES.get(heading, ("", ""))[1]
        head = f"---\ntitle: {heading}\norder: {place}\ngroup: Use plasmux\nedit: false\n"
        head += f"description: {about}\n" if about else ""
        pages[files[heading] + ".md"] = f"{head}---\n{body}"
    return pages


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    project, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    guides = project / "docs"
    pages = split_guide((guides / "GUIDE.md").read_text())
    shutil.rmtree(guides)
    guides.mkdir()
    for name, text in pages.items():
        (guides / name).write_text(text)
    for page in (SRC / "inside").glob("*.md"):
        shutil.copy(page, guides / page.name)
    for name in ("mark.svg", "icon.svg", "plasmux.png", "social-preview.png", "style.css"):
        shutil.copy(SRC / name, guides / name)
    shutil.copy(SRC / "start.md", project / "README.md")
    shutil.copy(HERE / "blud.toml", project / "blud.toml")
    subprocess.run(["blood", "pkg", "fetch"], cwd=project, check=True)
    subprocess.run(["blud", "build", "-o", str(out), str(project)], check=True)
    shutil.copytree(SRC / "fonts", out / "fonts", dirs_exist_ok=True)


main()
