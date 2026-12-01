#!/usr/bin/env python3
"""Give every page on the site the same navigation.

The navigation had drifted. The homepage, the store and the store pages had
one list; the blog index, the newsletter, the guides, the tag pages and the
post layout each had an older, shorter one — some with the three showcase
links that the homepage no longer has, some without the Store link at all.

This rewrites the navigation block in each of them to the same list, with
the current page marked. The "active" class goes on the link itself, which
is what the stylesheet looks for.

Run it from the repository root:

    python3 scripts/fix-navigation.py
"""

from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent

# label, href, and the path that makes it the current page
ITEMS = [
    ("Home", "/"),
    ("Blog", "/blog"),
    ("Newsletter", "/newsletter/"),
    ("Guides", "/guides"),
    ("Skills", "/skills/"),
    ("Products", "/products/"),
    ("Store", "/store/"),
    ("Analysis", "/analysis/"),
    ("Bloopers 🤡", "/bloopers/"),
    ("About", "/about/"),
    ("Guestbook", "/guestbook.html"),
    ("Contact", "/contact/"),
]

NAV_BLOCK = re.compile(r'(<ul class="topbar-links">)(.*?)(</ul>)', re.S)

# Directories whose pages carry the site's navigation.
NAV_DIRS = {"_layouts", "blog", "guides", "skills", "store"}

# Which item is "current" for a given page.
CURRENT = {
    "_layouts/post.html": "/blog",
    "blog/index.html": "/blog",
    "blog/tags/index.html": "/blog",
    "newsletter.html": "/newsletter/",
    "skills/index.html": "/skills/",
    "guides/index.html": "/guides",
    "bloopers.html": "/bloopers/",
    "guestbook.html": "/guestbook.html",
    "privacy-policy.html": "/privacy-policy/",
    "terminaldeck.html": "/terminaldeck/",
    "ournook.html": "/products/",
    "dross.html": "/products/",
    "purr.html": "/products/",
}


def current_for(path: pathlib.Path) -> str | None:
    rel = path.relative_to(ROOT).as_posix()
    if rel in CURRENT:
        return CURRENT[rel]
    if rel.startswith("blog/tags/"):
        return "/blog"
    if rel.startswith("guides/"):
        return "/guides"
    return None


def build_nav(current: str | None, indent: str) -> str:
    lines = []
    for label, href in ITEMS:
        cls = ' class="active"' if current == href else ""
        lines.append(f'{indent}<li><a href="{href}"{cls}>{label}</a></li>')
    return "\n".join(lines)


def main() -> int:
    changed = 0
    skipped = 0

    for path in sorted(ROOT.rglob("*.html")):
        rel = path.relative_to(ROOT)
        if rel.parts[0] in ("_site", "_posts", "node_modules", ".git"):
            continue
        # A top-level page, or one inside a directory that carries the nav.
        if len(rel.parts) != 1 and rel.parts[0] not in NAV_DIRS:
            continue

        text = path.read_text(encoding="utf-8")
        match = NAV_BLOCK.search(text)
        if not match:
            skipped += 1
            continue

        indent_match = re.search(r"\n([ \t]*)<li", match.group(2))
        indent = indent_match.group(1) if indent_match else "                "

        body = "\n" + build_nav(current_for(path), indent) + "\n            "
        text = text[: match.start()] + match.group(1) + body + match.group(3) + text[match.end():]
        path.write_text(text, encoding="utf-8")
        changed += 1

    print(f"{changed} navigation block(s) rewritten, {skipped} page(s) without one")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
