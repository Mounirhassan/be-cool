# Be cool storefront

Static storefront for Be cool. Designs live in `data/designs.json`; every page reads from it.

## Adding a design (for the daily batch)

Append one object to the `designs` array in `data/designs.json`:

```json
{
  "slug": "keeper-of-the-bees",
  "title": "Keeper Of The Bees",
  "niche": "Beekeeping",
  "niche_slug": "beekeeping",
  "collection": "illustration",
  "image": "assets/img/keeper-of-the-bees.jpg",
  "price_from": "17.99",
  "currency": "USD",
  "links": { "redbubble": "https://www.redbubble.com/shop/ap/187042207", "spreadshop": null },
  "hook": "One line that sells the joke.",
  "artwork": "One line describing the artwork.",
  "added": "2026-12-21"
}
```

Rules:
- `slug` and `image` filename must match; the image goes in `assets/img/<slug>.jpg`, 1000x1250, artwork centred on #F0EFEC.
- `links.spreadshop` stays `null` until the design is live on Spreadshop; when it is set, the card shows a "Be cool" chip.
- Home (newest 8), `/shop/` and every `/niche/<niche_slug>/` page pick the entry up with no rebuild. A `/design/<slug>/` page needs `python3 build_pages.py`.
- New designs should go at the END of the array: the newest are shown first.

## Rebuild

```
python3 build.py         # images + designs.json (only for a fresh batch)
python3 build_pages.py   # HTML pages
```
