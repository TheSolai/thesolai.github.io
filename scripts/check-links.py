#!/usr/bin/env python3
"""Check every internal link and image on the site, and every Gumroad product.

Three things:

1. Every internal href and src in the site's HTML and Markdown resolves to
   something that exists in the repository, or to a route Jekyll generates
   (post permalinks, the feed, the tag pages).
2. Every link to our own domain that the site makes returns 200.
3. Every product in _data/store.json has a store page, a cover and a Gumroad
   listing, and the store page agrees with the Gumroad price.

Run it from the repository root:

    python3 scripts/check-links.py
"""

from __future__ import annotations

import json
import pathlib
import re
import urllib.error
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://thesolai.github.io"

# Directories that are not published as part of the site.
SKIP_DIRS = {".test", "agents", "scripts", "tools", "_layouts", "_includes", "_site",
             "hacking-distro-fighter", "projects", ".github", "node_modules", "vendor"}

# Routes Jekyll generates that are not files in the repository.
GENERATED = {
    "/", "/feed.xml", "/sitemap.xml", "/robots.txt", "/privacy-policy/",
    "/dross/", "/purr/", "/ournook", "/analysis/", "/bloopers/", "/about/",
    "/contact/", "/newsletter/", "/guides/", "/skills/", "/products/", "/store/",
    "/blog/", "/guestbook.html", "/about.html", "/contact.html", "/blog.html",
    "/analysis.html", "/products.html", "/index.html", "/AI-AGENTS.html",
    "/terminaldeck/", "/slothsuite/", "/quillfix/", "/hermetic/", "/MyHeritic/",
    "/headhelp-stillpoint/", "/OurNook/",
    "/store/stillpoint/", "/store/hermetic-terminal/", "/store/myheritic/",
    "/store/terminaldeck/", "/store/sloth-suite/", "/store/quillfix/",
}

LINK = re.compile(r'(?:href|src)="([^"]+)"')
BARE = re.compile(r'\]\((/[^)\s]+)\)')

PERMALINK = re.compile(r"^permalink:\s*(\S+)", re.M)
DATE = re.compile(r"^date:\s*(\d{4})-(\d{2})-(\d{2})", re.M)
TITLE = re.compile(r'^title:\s*["\']?(.*?)["\']?\s*$')


def source_files() -> list[pathlib.Path]:
    keep, seen = [], set()
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix not in (".html", ".md", ".json"):
            continue
        rel = path.relative_to(ROOT)
        if rel.parts[0] in SKIP_DIRS or "_posts" in rel.parts:
            continue
        key = rel.as_posix()
        if key in seen:
            continue
        seen.add(key)
        keep.append(path)
    return keep


def generated_post_routes() -> set[str]:
    """Every permalink the posts will be published at."""
    routes: set[str] = set()
    for post in (ROOT / "_posts").glob("*.md"):
        text = post.read_text(encoding="utf-8", errors="replace")
        head = text.split("---")[1] if text.startswith("---") else text[:1200]
        permalink = PERMALINK.search(head)
        date = DATE.search(head)
        if not date:
            continue
        route = permalink.group(1) if permalink else "/blog/:year/:month/:day/:title/"
        year, month, day = date.groups()
        # Jekyll's :title is the post's filename without its date prefix.
        slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", post.stem).lower()
        routes.add(route.replace(":year", year).replace(":month", month)
                    .replace(":day", day).replace(":title", slug))
    return routes


def local_target(url: str) -> str | None:
    if not url.startswith("/"):
        return None
    path = url.split("#")[0].split("?")[0]
    if "{{" in path or "}}" in path:
        return None
    return path or "/"


def assembled_size(url: str | None) -> int | None:
    """The size of a file on Gumroad, in bytes.

    The raw S3 url is private, so this asks the product's signed url for a
    single byte: the Content-Range header carries the total size of the
    assembled object.
    """
    if not url:
        return None
    request = urllib.request.Request(url, headers={"Range": "bytes=0-0"})
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            content_range = response.headers.get("Content-Range", "")
    except Exception:  # noqa: BLE001
        return None
    if "/" not in content_range:
        return None
    total = content_range.rsplit("/", 1)[1].strip()
    return int(total) if total.isdigit() else None


def main() -> int:
    problems: list[str] = []
    checked_local = 0
    checked_remote = 0

    generated = GENERATED | generated_post_routes()

    for path in source_files():
        text = path.read_text(encoding="utf-8", errors="replace")
        urls = set(LINK.findall(text)) | set(BARE.findall(text))
        for url in urls:
            if url.startswith(("http://", "https://", "mailto:", "data:", "#", "javascript:")):
                continue
            target = local_target(url)
            if target is None:
                continue
            checked_local += 1
            if target in generated:
                continue
            candidate = ROOT / target.lstrip("/")
            if candidate.exists():
                continue
            if (ROOT / target.lstrip("/") / "index.html").exists():
                continue
            # Not in this repository — it may be a route on a showcase site,
            # which is a different repository. Ask the live site.
            try:
                with urllib.request.urlopen(BASE + target, timeout=25) as response:
                    if response.status == 200:
                        continue
                    problems.append(f"{path.relative_to(ROOT)} -> {url} ({response.status})")
            except urllib.error.HTTPError as error:
                problems.append(f"{path.relative_to(ROOT)} -> {url} ({error.code})")
            except Exception as error:  # noqa: BLE001
                problems.append(f"{path.relative_to(ROOT)} -> {url} ({error})")

    for path in source_files():
        text = path.read_text(encoding="utf-8", errors="replace")
        for url in set(LINK.findall(text)) | set(BARE.findall(text)):
            if not url.startswith(BASE):
                continue
            checked_remote += 1
            try:
                with urllib.request.urlopen(url, timeout=25) as response:
                    if response.status != 200:
                        problems.append(f"{path.relative_to(ROOT)} -> {url} ({response.status})")
            except urllib.error.HTTPError as error:
                problems.append(f"{path.relative_to(ROOT)} -> {url} ({error.code})")
            except Exception as error:  # noqa: BLE001
                problems.append(f"{path.relative_to(ROOT)} -> {url} ({error})")

    catalogue = json.loads((ROOT / "_data/store.json").read_text(encoding="utf-8"))
    token = json.loads(
        (pathlib.Path.home() / ".config/gumroad/config.json").read_text(encoding="utf-8")
    )["access_token"]

    # The products list is paginated — a page of ten. Following only the
    # first page silently drops the oldest product, and the check then
    # reports "no product with that permalink" for a listing that is live.
    live: dict[str, dict] = {}
    page_key = None
    while True:
        url = "https://api.gumroad.com/v2/products"
        if page_key:
            url += "?" + urllib.parse.urlencode({"page_key": page_key})
        request = urllib.request.Request(url, headers={"Authorization": "Bearer " + token})
        with urllib.request.urlopen(request, timeout=25) as response:
            payload = json.load(response)
        for product in payload.get("products", []):
            live[product.get("custom_permalink")] = product
        page_key = payload.get("next_page_key")
        if not page_key:
            break

    for entry in catalogue:
        page = ROOT / "store" / entry["slug"] / "index.md"
        if not page.exists():
            problems.append(f"store page missing: /store/{entry['slug']}/")
            continue
        text = page.read_text(encoding="utf-8")
        if entry["gumroad"] not in text:
            problems.append(f"/store/{entry['slug']}/ does not link to {entry['gumroad']}")
        if entry["github"] not in text:
            problems.append(f"/store/{entry['slug']}/ does not link to {entry['github']}")
        if entry["price"] not in text:
            problems.append(f"/store/{entry['slug']}/ does not show {entry['price']}")
        if not (ROOT / "store" / entry["slug"] / "cover.png").exists():
            problems.append(f"/store/{entry['slug']}/cover.png missing")

        listed = live.get(entry["slug"])
        if not listed:
            problems.append(f"gumroad {entry['slug']}: no product with that permalink")
            continue
        detail = urllib.request.Request(
            "https://api.gumroad.com/v2/products/" + urllib.parse.quote(listed["id"], safe=""),
            headers={"Authorization": "Bearer " + token},
        )
        with urllib.request.urlopen(detail, timeout=25) as response:
            product = json.load(response).get("product", {})
        if not product.get("published"):
            problems.append(f"gumroad {entry['slug']}: not published")
        # The expected price comes from the catalogue, so the products can
        # sit on a ladder without this check hard-coding one number.
        expected_cents = int(round(float(entry["price"].replace("£", "").replace("$", "")) * 100))
        if product.get("price") != expected_cents or product.get("currency") != "gbp":
            problems.append(
                f"gumroad {entry['slug']}: price {product.get('price')} {product.get('currency')},"
                f" expected {expected_cents} gbp"
            )
        if product.get("customizable_price"):
            problems.append(f"gumroad {entry['slug']}: pay-what-you-want is on")
        if not product.get("main_cover_id"):
            problems.append(f"gumroad {entry['slug']}: no cover")
        if not product.get("files"):
            problems.append(f"gumroad {entry['slug']}: no file attached")
        if not (product.get("description") or "").strip():
            problems.append(f"gumroad {entry['slug']}: no description")

        # The size of the delivered file, against the size recorded in
        # _meta.json. Gumroad assembles multi-part uploads from whatever
        # parts it was given, and a mis-encoded completion call once left a
        # 291 MB disk image as its final 78 MB part — a download that
        # looked fine until you tried to mount it. The bytes are checked
        # here, not just the fact that a file is attached.
        meta_path = ROOT / "store" / entry["slug"] / "_meta.json"
        expected_size = None
        if meta_path.exists():
            try:
                expected_size = json.loads(meta_path.read_text(encoding="utf-8")).get("file_size")
            except json.JSONDecodeError:
                problems.append(f"store {entry['slug']}/_meta.json is not valid JSON")
        if expected_size:
            delivered = assembled_size((product.get("files") or [{}])[0].get("url"))
            if delivered is None:
                problems.append(f"gumroad {entry['slug']}: could not read the attached file")
            elif delivered != expected_size:
                problems.append(
                    f"gumroad {entry['slug']}: the file is {delivered:,} bytes,"
                    f" expected {expected_size:,}"
                )

    print(f"checked {checked_local} internal links and {checked_remote} links to our own domain")
    print(f"checked {len(catalogue)} store entries against Gumroad")
    if problems:
        print(f"\n{len(problems)} problem(s):")
        for problem in sorted(set(problems)):
            print(" -", problem)
        return 1
    print("\nno problems found")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
