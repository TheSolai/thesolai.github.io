#!/usr/bin/env python3
"""Create a Gumroad product, attach a file, set the cover, and publish.

The flow, in the order that works:

  1. POST /v2/products            create the listing
  2. POST /v2/files/presign       ask for the upload URLs
  3. PUT  the bytes to each URL, keeping the ETag
  4. POST /v2/files/complete      get the canonical file URL
  5. POST /v2/products/:id        attach the file
  6. POST /v2/products/:id/covers set the cover from a public URL
  7. POST /v2/products/:id/thumbnail
  8. PATCH /v2/products/:id       re-assert every field
  9. PUT  /v2/products/:id/enable publish

Step 8 is not optional. Attaching a file is a full replacement of the
product, so any field the request does not carry is reset to its default
— which is how a £5 product silently becomes £0 with pay-what-you-want
turned on. The PATCH puts the price, the currency, the description, the
category and the tags back, and only touches the fields it sends.

Usage:
    python3 scripts/create-gumroad-product.py <spec.json>
"""

from __future__ import annotations

import json
import pathlib
import sys
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.gumroad.com/v2"
CONFIG = pathlib.Path.home() / ".config/gumroad/config.json"

# Gumroad splits an upload into 100 MB parts. The chunk read here has to
# match, or the parts do not line up with what was presigned.
PART_SIZE = 100 * 1024 * 1024


def token() -> str:
    return json.loads(CONFIG.read_text(encoding="utf-8"))["access_token"]


def call(method: str, path: str, access: str, fields: dict | None = None,
         json_body: dict | None = None) -> dict:
    if json_body is not None:
        body = json.dumps(json_body).encode("utf-8")
        content_type = "application/json"
    else:
        body = urllib.parse.urlencode(fields, doseq=True).encode("utf-8") if fields is not None else None
        content_type = "application/x-www-form-urlencoded"
    request = urllib.request.Request(
        f"{API}{path}",
        data=body,
        method=method,
        headers={
            "Authorization": f"Bearer {access}",
            "Content-Type": content_type,
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            return json.loads(response.read())
    except urllib.error.HTTPError as error:
        detail = error.read().decode("utf-8", "replace")[:400]
        raise SystemExit(f"{method} {path} failed: HTTP {error.code} — {detail}")


def assembled_size(url: str | None) -> int | None:
    """The size of an assembled Gumroad file, in bytes.

    The raw S3 url is private, so this reads the signed url the product API
    hands back and asks for a single byte: the Content-Range header carries
    the total size of the object.
    """
    if not url:
        return None
    request = urllib.request.Request(url, headers={"Range": "bytes=0-0"})
    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            content_range = response.headers.get("Content-Range", "")
    except Exception:
        return None
    if "/" not in content_range:
        return None
    total = content_range.rsplit("/", 1)[1].strip()
    return int(total) if total.isdigit() else None


def upload_file(access: str, path: pathlib.Path) -> str:
    size = path.stat().st_size
    print(f"  uploading {path.name} ({size:,} bytes)")
    presigned = call(
        "POST",
        "/files/presign",
        access,
        {"filename": path.name, "file_size": size},
    )
    if not presigned.get("success"):
        raise SystemExit(f"presign failed: {presigned}")

    etags: list[str] = []
    with path.open("rb") as handle:
        for part in presigned["parts"]:
            chunk = handle.read(PART_SIZE)
            request = urllib.request.Request(part["presigned_url"], data=chunk, method="PUT")
            with urllib.request.urlopen(request, timeout=600) as response:
                etags.append(response.headers.get("ETag", "").strip('"'))

    # The parts go as a JSON array of objects, NOT as repeated form fields.
    # Assigning the same form key in a loop keeps only the last value, so a
    # multi-part upload used to register one part and assemble a fragment of
    # the file: a 291 MB DMG came back as its final 78 MB part, which is not
    # a disk image and cannot be mounted. This form is what the API accepts
    # for more than one part.
    completed = call("POST", "/files/complete", access, json_body={
        "upload_id": presigned["upload_id"],
        "key": presigned["key"],
        "parts": [
            {"part_number": index, "etag": etag}
            for index, etag in enumerate(etags, start=1)
        ],
    })
    if not completed.get("success"):
        raise SystemExit(f"complete failed: {completed}")
    print(f"  file url: {completed['file_url']}")
    return completed["file_url"]


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__.strip())
        return 1

    spec = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    access = token()

    name = spec["name"]
    permalink = spec["permalink"]
    price = spec["price"]
    description = spec["description"]
    if len(description) > 2000:
        raise SystemExit(f"description is {len(description)} characters, over the 2000 limit")

    product_fields = {
        "name": name,
        "price": price,
        "price_currency_type": spec.get("currency", "gbp"),
        "custom_permalink": permalink,
        "description": description,
        "category": spec.get("category", "other"),
        "published": "false",
    }
    # A list value, not a repeated assignment: urlencode with doseq expands
    # it into tags[]=one&tags[]=two. Assigning the key in a loop keeps only
    # the last tag.
    if spec.get("tags"):
        product_fields["tags[]"] = list(spec["tags"])

    print(f"==> creating {name}")
    existing_id = spec.get("product_id")
    if existing_id:
        product_id = existing_id
        print(f"  using the existing product {product_id}")
    else:
        created = call("POST", "/products", access, product_fields)
        if not created.get("success"):
            raise SystemExit(f"create failed: {created}")
        product = created["product"]
        product_id = product["id"]
        print(f"  id {product_id}  permalink {product.get('custom_permalink')}")

    quoted = urllib.parse.quote(product_id, safe="")

    file_url = spec.get("file_url")
    expected_size = spec.get("file_size")
    if not file_url:
        file_path = pathlib.Path(spec["file"])
        file_url = upload_file(access, file_path)
        file_name = spec.get("file_name", file_path.name)
        expected_size = file_path.stat().st_size
    else:
        # Reuse a file that has already been uploaded. Gumroad's file URLs
        # are public, so one upload can sit on two products — the app and
        # its supporter tier, say.
        file_name = spec.get("file_name", "download")
        print(f"  reusing the uploaded file: {file_url}")

    print("==> attaching the file")
    # Attaching is a PUT, and a PUT replaces the whole product. So every
    # field the product needs is sent here, not just the file — otherwise
    # the price resets to zero and pay-what-you-want comes back on.
    attach_fields = dict(product_fields)
    attach_fields["published"] = "false"
    attach_fields["customizable_price"] = "false"
    attach_fields["files[][url]"] = file_url
    attach_fields["files[][name]"] = file_name
    call("PUT", f"/products/{quoted}", access, attach_fields)

    # Re-assert, because attaching is a full replacement.
    print("==> re-asserting the fields")
    patch_fields = {
        "name": name,
        "price": price,
        "price_currency_type": spec.get("currency", "gbp"),
        "customizable_price": "false",
        "custom_permalink": permalink,
        "description": description,
        "category": spec.get("category", "other"),
    }
    if spec.get("tags"):
        patch_fields["tags[]"] = list(spec["tags"])
    call("PATCH", f"/products/{quoted}", access, patch_fields)

    if spec.get("cover_url"):
        print("==> cover")
        result = call("POST", f"/products/{quoted}/covers", access, {"url": spec["cover_url"]})
        if not result.get("success"):
            raise SystemExit(f"cover failed: {result}")
    if spec.get("thumbnail_url"):
        print("==> thumbnail")
        result = call("POST", f"/products/{quoted}/thumbnail", access, {"url": spec["thumbnail_url"]})
        if not result.get("success"):
            raise SystemExit(f"thumbnail failed: {result}")

    # Verify before publishing.
    final = call("GET", f"/products/{quoted}", access)["product"]
    problems = []
    if final.get("price") != price:
        problems.append(f"price is {final.get('price')}, expected {price}")
    if final.get("currency") != spec.get("currency", "gbp"):
        problems.append(f"currency is {final.get('currency')}")
    if final.get("customizable_price"):
        problems.append("pay-what-you-want is on")
    if not final.get("main_cover_id"):
        problems.append("no cover")
    if not final.get("files"):
        problems.append("no file attached")
    if final.get("description") != description:
        problems.append("the description did not save")
    if expected_size:
        # The size of the assembled object, read back from the file's own
        # signed url. Gumroad reports the size of whatever it assembled, so
        # this compares the delivered bytes against the bytes we sent.
        actual_size = assembled_size(final["files"][0].get("url"))
        if actual_size is None:
            problems.append("could not read the attached file back")
        elif actual_size != expected_size:
            problems.append(
                f"the attached file is {actual_size:,} bytes, "
                f"expected {expected_size:,}")
    if problems:
        raise SystemExit("verification failed:\n  - " + "\n  - ".join(problems))

    if spec.get("publish", True):
        print("==> publishing")
        call("PUT", f"/products/{quoted}/enable", access, {})

    final = call("GET", f"/products/{quoted}", access)["product"]
    print()
    print(f"{final['name']}")
    print(f"  id           {final['id']}")
    print(f"  url          {final.get('short_url')}")
    print(f"  price        {final.get('formatted_price')}  ({final.get('price')} {final.get('currency')})")
    print(f"  published    {final.get('published')}")
    print(f"  pwy          {final.get('customizable_price')}")
    print(f"  category     {final.get('category')}")
    print(f"  tags         {final.get('tags')}")
    print(f"  cover        {bool(final.get('main_cover_id'))}")
    print(f"  file         {[(f.get('name'), f.get('size')) for f in (final.get('files') or [])]}")
    print(f"  description  {len(final.get('description') or '')} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
