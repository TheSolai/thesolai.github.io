# Store

This directory is owned by the `sol-merchant` agent. The agent:

- Creates product pages at `store/<slug>/index.md`
- Drops structured metadata at `store/<slug>/_meta.json`
- Generates cover images at `store/<slug>/cover.png` (1200×630)
- Appends to the catalog at `_data/store.json`
- Updates `store/index.html` (the catalog page itself is hand-maintained, the agent only appends to `<!-- PRODUCTS_START -->` ... `<!-- PRODUCTS_END -->`)

The catalog page (`store/index.html`) is human-maintained. Edit the header, the empty-state copy, and the layout as you like. The agent will only touch the `<!-- PRODUCTS_START -->` block.

## Changing a price

A price lives in four places, and all of them have to move together:

1. `_data/store.json` — the catalogue. `scripts/check-links.py` reads the
   expected price from here and compares it with the Gumroad listing, so a
   mismatch is caught by the routine check.
2. `store/<slug>/index.md` — the front matter `price:` (the JSON-LD reads it)
   and the price in the copy.
3. The showcase site in the product's own repository.
4. The Gumroad listing's price, and the price its description states.

The cover image carries the price too, and it is not text: the price lives
in a badge baked into the PNG. Each product has its own
`scripts/make-cover.py` that draws it, so change the price string in that
script and regenerate the image rather than editing the picture. Jotty's
takes it from the `JOTTY_PRICE` environment variable.

## Gumroad covers append, they do not replace

`POST /v2/products/:id/covers` **adds** a cover to the list. The first one
in the list is the one a buyer sees, so after a price change the new cover
is in the list second and the old picture is still in front. The cover has
to be deleted and set again:

```bash
# delete every cover, then set one from the store page
DELETE /v2/products/:id/covers/:cover_id
POST   /v2/products/:id/covers  -d "url=https://thesolai.github.io/store/<slug>/cover.png"
```

The thumbnail endpoint replaces rather than appends, so it only needs
setting. Note that the cover can only be fetched from a URL that is
already live — the store page has to be published first.

## Adding a product manually

If you want to publish something without going through the agent:

1. Create `store/<slug>/` with `index.md`, `_meta.json`, `cover.png`
2. Append the entry to `_data/store.json`
3. Commit and push

The catalog page will pick it up automatically.

## Removing a product

1. Delete `store/<slug>/`
2. Remove the entry from `_data/store.json`
3. If it's live on Gumroad / itch.io, unpublish or delete the listing there too
4. Commit and push
