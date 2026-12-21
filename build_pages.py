#!/usr/bin/env python3
"""Write the HTML pages for the Be cool storefront from data/designs.json."""
import json, os, html

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open(os.path.join(ROOT, "data/designs.json")))
DESIGNS = list(reversed(DATA["designs"]))  # newest first
RB_SHOP = "https://www.redbubble.com/people/Designforyou86/shop"
SS_SHOP = "https://be-cool11.myspreadshop.com/"

def e(s):
    return html.escape(str(s), quote=True)

def head(title, desc, root, extra=""):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}assets/style.css">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' rx='8' fill='%23131316'/><text x='16' y='22' font-family='Inter,Arial' font-size='15' font-weight='700' fill='white' text-anchor='middle'>B</text></svg>">
{extra}</head>
<body data-root="{root}">
"""

def header(root):
    return f"""<header class="site-head">
  <div class="wrap">
    <a class="brand" href="{root}"><span class="mark">B</span> Be cool</a>
    <nav class="nav">
      <a href="{root}shop/">Shop</a>
      <a href="{root}about/">About</a>
    </nav>
    <div class="head-right">
      <a class="btn small" href="{root}shop/">Shop all designs <span class="arrow">→</span></a>
    </div>
  </div>
</header>
"""

def footer(root):
    niches = sorted({d["niche"] for d in DESIGNS})
    top = "".join(
        f'<li><a href="{root}niche/{e(d["niche_slug"])}.html">{e(d["niche"])}</a></li>'
        for d in sorted(DESIGNS, key=lambda x: x["niche"])[:6]
    )
    return f"""<footer class="site-foot">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="brand" href="{root}"><span class="mark">B</span> Be cool</a>
        <p style="margin-top:12px">Original designs by Be cool. Every order is printed and shipped by our print partners.</p>
      </div>
      <div>
        <h5>Browse</h5>
        <ul>
          <li><a href="{root}shop/">All designs</a></li>
          {top}
        </ul>
      </div>
      <div>
        <h5>Where to buy</h5>
        <ul>
          <li><a href="{RB_SHOP}" target="_blank" rel="noopener">Redbubble shop ↗</a></li>
          <li><a href="{SS_SHOP}" target="_blank" rel="noopener">Be cool on Spreadshop ↗</a></li>
          <li><a href="{root}about/">About Be cool</a></li>
        </ul>
      </div>
    </div>
    <p class="legal">© 2026 Be cool. Prices and sale periods are set by Redbubble and Spreadshop; the product page always shows the current price. This site does not take payments.</p>
  </div>
</footer>
<script src="{root}assets/app.js"></script>
</body>
</html>
"""

def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full) or ROOT, exist_ok=True)
    with open(full, "w") as f:
        f.write(content)
    print("wrote", path, len(content) // 1024, "KB")

# ---------------- home ----------------
def home():
    root = ""
    body = f"""<main>
  <div class="wrap">
    <section class="hero">
      <div class="hero-panel">
        <div>
          <p class="eyebrow"><span class="dot"></span> Printed to order</p>
          <h1>Original designs,<br>printed to order.</h1>
          <p class="lede">Tees, hoodies, mugs and stickers carrying artwork made by Be cool. Pick a design, and Redbubble or our Spreadshop prints and ships it.</p>
          <div class="hero-actions">
            <a class="btn" href="shop/">Shop all designs <span class="arrow">→</span></a>
            <a class="btn ghost" href="about/">About Be cool</a>
          </div>
        </div>
        <div class="stats">
          <div><span>Designs</span><strong data-total>{len(DESIGNS)}</strong></div>
          <div><span>Categories</span><strong data-nichecount>12</strong></div>
          <div><span>Print partners</span><strong>2</strong></div>
          <div><span>Ships from</span><strong>US · EU</strong></div>
        </div>
      </div>
      <div class="pillrow" data-niches></div>
    </section>

    <section>
      <div class="sec-head">
        <h2>Newest designs</h2>
        <a class="more" href="shop/">See all designs →</a>
      </div>
      <div class="grid" data-grid data-limit="8"></div>
    </section>

    <section>
      <div class="sec-head"><h2>How it works</h2></div>
      <div class="steps">
        <div class="step"><div class="num">01</div><h4>Pick a design</h4><p>Browse by category or search for the hobby you are buying for.</p></div>
        <div class="step"><div class="num">02</div><h4>Choose your product</h4><p>The product page on Redbubble or Spreadshop shows every product the design comes on.</p></div>
        <div class="step"><div class="num">03</div><h4>They print and ship</h4><p>Orders, printing, delivery and returns are handled by the print partner, not by this site.</p></div>
      </div>
    </section>
  </div>
</main>
"""
    write("index.html", head("Be cool — original designs, printed to order",
          "Original t-shirt, hoodie, mug and sticker designs by Be cool. Pick a design and Redbubble or our Spreadshop prints and ships it.",
          root) + body + footer(root))

# ---------------- shop ----------------
def shop():
    root = "../"
    body = f"""<main>
  <div class="wrap">
    <div class="shop-layout">
      <aside class="side">
        <h3>Categories</h3>
        <ul data-sidelist></ul>
      </aside>
      <div>
        <div class="toolbar">
          <label class="search">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
            <input type="search" placeholder="Search designs" data-search aria-label="Search designs">
          </label>
          <select class="sort" data-sort aria-label="Sort designs">
            <option value="newest">Newest</option>
            <option value="az">A – Z</option>
          </select>
        </div>
        <p class="count" data-count></p>
        <div class="grid" data-grid></div>
      </div>
    </div>
  </div>
</main>
"""
    write("shop/index.html", head("Shop all designs — Be cool",
          "Every Be cool design in one place: astronomy, camping, hiking, beekeeping, fishing, cycling, pottery and more.",
          root) + body + footer(root))

# ---------------- about ----------------
def about():
    root = "../"
    body = f"""<main>
  <div class="wrap">
    <div class="prose">
      <h1>A small design shop, printed to order.</h1>
      <p>Be cool is a one-person design shop. Everything here is drawn or set by hand: vintage screen-print illustrations for outdoor hobbies, and slab-serif type for the things people collect.</p>
      <p>The designs are printed on demand by two partners:</p>
      <ul>
        <li><a href="{RB_SHOP}" target="_blank" rel="noopener"><strong>Redbubble</strong></a> — tees, hoodies, stickers, mugs, cases, posters and more.</li>
        <li><a href="{SS_SHOP}" target="_blank" rel="noopener"><strong>Be cool on Spreadshop</strong></a> — organic tees, hoodies and caps.</li>
      </ul>
      <h2>How ordering works</h2>
      <p>This site is a catalogue, not a checkout. Every design links to its product page on Redbubble or Spreadshop, and the order, payment, printing and delivery all happen there. Nothing is charged here and no account is needed to browse.</p>
      <h2>Sizing and returns</h2>
      <p>Size charts, colours, shipping times and the returns policy are the print partner's, and they are shown on the product page before you pay.</p>
      <h2>Say hello</h2>
      <p>Questions about a design, or a hobby you would like to see covered? Write to <a href="mailto:monsalam1986@gmail.com">monsalam1986@gmail.com</a>.</p>
    </div>
  </div>
</main>
"""
    write("about/index.html", head("About — Be cool",
          "Be cool is a small design shop. Orders are printed and shipped by Redbubble and Spreadshop.",
          root) + body + footer(root))

# ---------------- niche pages ----------------
def niches():
    root = "../"
    for d in DESIGNS:
        slug = d["niche_slug"]
        label = d["niche"]
        body = f"""<main>
  <div class="wrap">
    <section style="padding-top:34px">
      <p class="crumbs"><a href="{root}">Home</a> / <a href="{root}shop/">Shop</a> / {e(label)}</p>
      <div class="sec-head"><h2 style="font-size:clamp(26px,3.4vw,38px);letter-spacing:-.03em">{e(label)} designs</h2></div>
      <p class="count" data-count></p>
      <div class="grid" data-grid></div>
      <div class="pillrow" data-niches></div>
    </section>
  </div>
</main>
"""
        write(f"niche/{slug}.html",
              head(f"{label} designs — Be cool", f"Be cool designs for {label.lower()}, printed to order on tees, hoodies, mugs and stickers.",
                   root) + body.replace('<body data-root="../">', f'<body data-root="../" data-niche="{slug}">') + footer(root))

# ---------------- design pages ----------------
def design_pages():
    root = "../"
    for d in DESIGNS:
        same = [x for x in DESIGNS if x["collection"] == d["collection"] and x["slug"] != d["slug"]][:3]
        rel = "".join(
            f"""<article class="card">
              <a class="card-media" href="{root}design/{e(x["slug"])}.html">
                <img loading="lazy" src="{root}{e(x["image"])}" alt="{e(x["title"])}">
                <span class="go">→</span>
              </a>
              <a class="card-title" href="{root}design/{e(x["slug"])}.html">{e(x["title"])}</a>
              <div class="card-meta"><span>{e(x["niche"])}</span><span class="sep">·</span><span>from ${x["price_from"]}</span></div>
            </article>""" for x in same)
        rb = d["links"]["redbubble"]
        ss = d["links"]["spreadshop"]
        buy = f'<a class="btn" href="{e(rb)}" target="_blank" rel="noopener">Buy on Redbubble <span class="arrow">→</span></a>' if rb else ""
        if ss:
            buy += f'<a class="btn ghost" href="{e(ss)}" target="_blank" rel="noopener">Buy on Be cool (Spreadshop) <span class="arrow">→</span></a>'
        body = f"""<main>
  <div class="wrap">
    <div class="design-wrap">
      <div class="design-art"><img src="{root}{e(d["image"])}" alt="{e(d["title"])} — {e(d["niche"])} design"></div>
      <div class="design-info">
        <p class="crumbs"><a href="{root}">Home</a> / <a href="{root}shop/">Shop</a> / <a href="{root}niche/{e(d["niche_slug"])}.html">{e(d["niche"])}</a></p>
        <h1>{e(d["title"])}</h1>
        <p class="hook">{e(d["hook"])}</p>
        <p class="artwork">{e(d["artwork"])}</p>
        <div class="buy">
          {buy}
          <p class="note">Opens the product page, where you choose product, size and colour. Printed and shipped by the print partner.</p>
        </div>
        <div class="spec">
          <div><span>Category</span><strong>{e(d["niche"])}</strong></div>
          <div><span>From</span><strong>${d["price_from"]}</strong></div>
          <div><span>Available on</span><strong>{"Redbubble" + (", Spreadshop" if ss else "")}</strong></div>
          <div><span>Added</span><strong>{e(d["added"])}</strong></div>
        </div>
      </div>
    </div>
    <section>
      <div class="sec-head"><h2>More from this collection</h2><a class="more" href="{root}shop/">See all designs →</a></div>
      <div class="grid">{rel}</div>
    </section>
  </div>
</main>
"""
        write(f"design/{d['slug']}.html",
              head(f"{d['title']} — Be cool",
                   f"{d['hook']} {d['niche']} design by Be cool, printed to order on tees, hoodies, mugs and stickers.",
                   root) + body + footer(root))

# ---------------- 404 + extras ----------------
def extras():
    root = "/be-cool/"
    body = """<main><div class="wrap"><div class="prose">
      <h1>Page not found</h1>
      <p>That link does not exist. Everything we make is one click away:</p>
      <p><a class="btn" href="/be-cool/shop/">Shop all designs <span class="arrow">→</span></a></p>
    </div></div></main>
"""
    write("404.html", head("Not found — Be cool", "Page not found.", root) + body + footer(root))
    write(".nojekyll", "")
    readme = """# Be cool storefront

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
"""
    write("README.md", readme)

if __name__ == "__main__":
    home(); shop(); about(); niches(); design_pages(); extras()
