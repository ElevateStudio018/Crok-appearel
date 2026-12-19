"""Builds design/shop-redesign/index.html: the cork shop, stripped down.

Capeesh's quiet web shop as the model, made cork's own: a white page, a black
side bar with the white logo, the cart and the categories, the cork mascot at
the foot of it, and the pieces cut out on white with their name and price in
small lower case. Nothing else on the page.
Content and photos are the ones on wearcork.shop/shop today (source/).
Usage: python design/shop-redesign/build.py   (needs Pillow)
"""

import base64
import io
import urllib.parse
from pathlib import Path

from PIL import Image

HERE = Path(__file__).parent
SRC = HERE / 'source'
ROOT = HERE.parents[1]


def cutout(name, width, crop=None):
    """Black and white, with the light grey studio ground lifted to pure white."""
    im = Image.open(SRC / name).convert('L')
    if crop:  # (left, top, right, bottom) as fractions, to frame the piece like the others
        w, h = im.size
        im = im.crop((int(crop[0] * w), int(crop[1] * h), int(crop[2] * w), int(crop[3] * h)))
    im = im.point(lambda v: min(255, round(v * 255 / 236)))
    im = im.resize((width, round(im.size[1] * width / im.size[0])), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, 'JPEG', quality=74, optimize=True, progressive=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()


def svg(path, colour):
    return 'data:image/svg+xml,' + urllib.parse.quote(path.read_text().strip().replace('currentColor', colour))


LOGO_W = svg(SRC / 'logo.svg', '#f4f3ef')
LOGO_K = svg(SRC / 'logo.svg', '#111111')
MASCOT = svg(ROOT / 'src/assets/brand/cork-mascot.svg', '#111111')

PRODUCTS = [
    dict(name='cork 3 baggy pants', price='145 usd', img=cutout('pants-front.jpg', 900), alt='cork 3 baggy pants', kind='pants'),
    dict(name='cork 3 puffy', price='290 usd', img=cutout('puff-worn.jpeg', 900, (0.14, 0.2, 0.86, 0.74)), alt='cork 3 puffy jacket', kind='jackets'),
]
CATS = ['all', 'pants', 'jackets']
PAGES = ['team', 'about', 'backstage', 'mailing list']

items = ''.join(
    f'''<li data-kind="{p['kind']}"><a href="#"><img src="{p['img']}" alt="{p['alt']}" width="900" height="900">'''
    f'''<span class="name">{p['name']}</span><span class="price">{p['price']}</span><span class="pre">pre order</span></a></li>'''
    for p in PRODUCTS
)
cats = ''.join(f'<li><a href="#" data-cat="{c}"{" aria-current=\"true\"" if c == "all" else ""}>{c}</a></li>' for c in CATS)
pages = ''.join(f'<li><a href="#">{p}</a></li>' for p in PAGES)

html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<title>shop · cork</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&display=swap">
<style>
:root {{ --ink: #111111; --paper: #ffffff; --side: #111111; --on: #f4f3ef; --mute: #8a8a86; --mono: 'Space Mono', ui-monospace, Menlo, monospace; }}
* {{ box-sizing: border-box; }}
html {{ -webkit-text-size-adjust: 100%; }}
body {{ margin: 0; background: var(--paper); color: var(--ink); font: 13px/1.5 var(--mono); text-transform: lowercase; }}
a {{ color: inherit; text-decoration: none; }}
ul {{ list-style: none; margin: 0; padding: 0; }}
img {{ display: block; max-width: 100%; height: auto; }}
:focus-visible {{ outline: 1px dotted currentColor; outline-offset: 3px; }}

.bar {{ background: var(--ink); color: var(--on); text-align: center; font-size: 12px; padding: 5px 16px; }}
.page {{ display: grid; grid-template-columns: 240px 1fr; min-height: calc(100vh - 27px); }}

/* the side bar: logo, cart, categories, pages, the mascot at the bottom */
.side {{ position: sticky; top: 0; height: calc(100vh - 27px); background: var(--side); color: var(--on); display: flex; flex-direction: column; align-items: center; gap: 22px; padding: 34px 16px 28px; text-align: center; }}
.side .logo {{ width: 128px; aspect-ratio: 825 / 215; background: url("{LOGO_W}") center / contain no-repeat; }}
.cart {{ display: inline-flex; align-items: center; gap: 8px; }}
.cart b {{ display: inline-grid; place-items: center; min-width: 18px; height: 18px; border-radius: 9px; background: var(--on); color: var(--ink); font-size: 11px; font-weight: 400; }}
.side ul {{ display: grid; gap: 2px; }}
.side a:hover {{ text-decoration: underline; }}
.cats a[aria-current] {{ background: var(--on); color: var(--ink); padding: 0 4px; }}
.pages {{ color: var(--mute); }}
.mascot {{ margin-top: auto; width: 44px; aspect-ratio: 343 / 534; background: url("{MASCOT}") center / contain no-repeat; filter: invert(1); opacity: .9; }}
.menu-btn {{ display: none; }}

/* the shop: cut-out pieces on white */
.shop {{ padding: 56px clamp(16px, 4vw, 64px) 80px; }}
.grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 300px), 1fr)); gap: 40px 24px; max-width: 980px; }}
.grid a {{ display: grid; justify-items: center; text-align: center; gap: 2px; }}
.grid img {{ width: 100%; aspect-ratio: 1; object-fit: contain; margin-bottom: 10px; }}
.grid a:hover .name {{ text-decoration: underline; }}
.pre {{ color: var(--mute); }}
.foot {{ margin-top: 96px; color: var(--mute); font-size: 12px; display: flex; flex-wrap: wrap; gap: 6px 20px; }}

@media (max-width: 760px) {{
  .page {{ grid-template-columns: 1fr; }}
  .side {{ position: static; height: auto; display: grid; grid-template-columns: 1fr auto 1fr; align-items: center; gap: 6px 14px; padding: 14px 16px 12px; }}
  .side .logo {{ grid-column: 2; width: 112px; }}
  .cart {{ grid-column: 2; grid-row: 2; justify-self: center; }}
  .menu-btn {{ display: block; grid-column: 3; grid-row: 1; justify-self: end; background: none; border: 0; color: var(--on); font: inherit; text-transform: lowercase; min-height: 44px; padding: 0; cursor: pointer; }}
  .side nav {{ grid-column: 1 / -1; display: none; gap: 14px; }}
  .side.open nav {{ display: grid; }}
  .mascot {{ display: none; }}
  .shop {{ padding-top: 32px; }}
  .grid {{ grid-template-columns: 1fr 1fr; gap: 32px 12px; }}
}}
</style>
</head>
<body>
<div class="bar">shipping included · ships before 24 december</div>
<div class="page">
  <aside class="side" id="side">
    <a class="logo" href="#" aria-label="cork – home"></a>
    <a class="cart" href="#">cart <b>0</b></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="side-nav">menu</button>
    <nav id="side-nav" aria-label="shop"><ul class="cats">{cats}</ul><ul class="pages" style="margin-top:22px">{pages}</ul></nav>
    <span class="mascot" aria-hidden="true"></span>
  </aside>
  <main class="shop">
    <h1 style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">cork 3 collection</h1>
    <ul class="grid">{items}</ul>
    <p class="foot"><span>cork 3 · 25 pieces per style</span><span>run by florian mohr · uppsala</span><span>corksvc@gmail.com</span></p>
  </main>
</div>
<script>
  var side = document.getElementById('side'), btn = side.querySelector('.menu-btn');
  btn.addEventListener('click', function () {{ var o = side.classList.toggle('open'); btn.setAttribute('aria-expanded', String(o)); btn.textContent = o ? 'close' : 'menu'; }});
  document.addEventListener('click', function (e) {{
    var c = e.target.closest('[data-cat]');
    if (c) {{
      document.querySelectorAll('[data-cat]').forEach(function (a) {{ a.toggleAttribute('aria-current', a === c); }});
      document.querySelectorAll('.grid li').forEach(function (li) {{ li.hidden = c.dataset.cat !== 'all' && li.dataset.kind !== c.dataset.cat; }});
    }}
    if (e.target.closest('a[href="#"]')) e.preventDefault();
  }});
</script>
</body>
</html>
'''
(HERE / 'index.html').write_text(html)
print(f'index.html: {len(html) // 1024} KB')
