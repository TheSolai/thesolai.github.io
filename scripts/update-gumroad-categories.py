#!/usr/bin/env python3
"""Give the six Gumroad products a category that says what they are.

Five of the six sat in "Other", which is where a product ends up when nobody
picks. Gumroad's own categories are how a browser finds a product, so the
three developer tools go under programming, the macOS workbook app under app
development, and the two reading and writing tools under productivity.

The tags are set at the same time so that every product carries the same
licence marker — MIT or AGPL — the way the others already do.

`PATCH` only touches the fields it is given, which is why this uses it and
not `PUT`.

Run it with any Python 3:

    python3 scripts/update-gumroad-categories.py
"""

from __future__ import annotations

import json
import pathlib
import sys
import urllib.error
import urllib.request
import urllib.parse

CONFIG = pathlib.Path.home() / ".config/gumroad/config.json"
API = "https://api.gumroad.com/v2"

PRODUCTS = {
    "stillpoint": {
        "id": "gBjsoHDfptV8pe0bi18LgQ==",
        "category": "software-development/app-development",
        "tags": ["swift", "privacy", "app", "macos", "mental-health", "local-first", "mit", "open-source"],
    },
    "hermetic-terminal": {
        "id": "N61jh5sJScs-fx9rk1xjkA==",
        "category": "software-development/programming",
        "tags": ["ai", "rust", "macos", "terminal", "open-source", "llm", "agpl"],
    },
    "myheritic": {
        "id": "o3peP5Bv8aO0vEyfWuP37A==",
        "category": "software-development/programming",
        "tags": ["python", "ai", "macos", "open-source", "llm", "local-llm", "agpl"],
    },
    "terminaldeck": {
        "id": "l7dQyxIX70YCyE78ECHXZA==",
        "category": "software-development/programming",
        "tags": ["python", "macos", "terminal", "open-source", "mit", "developer-tools"],
    },
    "sloth-suite": {
        "id": "vr59pS82x9VV3LJ64pLJ0A==",
        "category": "self-improvement/productivity",
        "tags": ["swift", "reading", "macos", "open-source", "mit", "local-llm"],
    },
    "quillfix": {
        "id": "gUQLJYPoWaA0yMS0JrLCPA==",
        "category": "self-improvement/productivity",
        "tags": ["swift", "writing", "macos", "open-source", "mit", "local-llm"],
    },
}


def access_token() -> str:
    return json.loads(CONFIG.read_text(encoding="utf-8"))["access_token"]


def request(method: str, url: str, token: str, fields: dict) -> dict:
    data = urllib.parse.urlencode(fields, doseq=True).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        method=method,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/x-www-form-urlencoded",
        },
    )
    try:
        with urllib.request.urlopen(req) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        body = error.read().decode("utf-8", "replace")
        raise SystemExit(f"HTTP {error.code}: {body[:400]}") from error


def main() -> int:
    token = access_token()
    failures = 0

    for name, product in PRODUCTS.items():
        url = f"{API}/products/{urllib.parse.quote(product['id'], safe='')}"
        fields = {"access_token": token, "category": product["category"]}
        for tag in product["tags"]:
            fields["tags[]"] = tag

        result = request("PATCH", url, token, fields)
        saved = result.get("product", {})

        # PATCH is safe, but check anyway: the price is the thing that matters.
        problems = []
        if saved.get("price") != 500 or saved.get("currency") != "gbp":
            problems.append(f"price is {saved.get('price')} {saved.get('currency')}")
        if saved.get("customizable_price"):
            problems.append("pay-what-you-want is on")
        if not saved.get("published"):
            problems.append("not published")
        if not saved.get("files"):
            problems.append("no file")
        if not saved.get("main_cover_id"):
            problems.append("no cover")
        if not (saved.get("description") or "").strip():
            problems.append("no description")

        if problems:
            failures += 1
            print(f"!! {name}: {saved.get('category')} — " + "; ".join(problems))
        else:
            print(f"ok {name:18} {saved.get('category'):42} {saved.get('formatted_price')}  published")

    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
