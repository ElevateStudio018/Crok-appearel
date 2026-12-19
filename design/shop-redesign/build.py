"""Builds design/shop-redesign/index.html: the cork shop, stripped down.

As quiet as capeesh's web shop but its own idea: "the rail". The pieces hang
from one thin rail across a white page – a clothes rail and a park rail at
once (nights on the rail) – each on a thin line, with its name and price on a
small tag under it. A small top line (logo, pages, cart) and nothing else.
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


def cutout(name, width, crop=None):
    """Black and white, with the light grey studio ground lifted to pure white."""
    im = Image.open(SRC / name).convert('L')
    if crop:  # (left, top, right, bottom) as fractions, to frame the piece like the others
        w, h = im.size
        im = im.crop((int(crop[0] * w), int(crop[1] * h), int(crop[2] * w), int(crop[3] * h)))
    im = im.point(lambda v: min(255, round(v * 255 / 236)))
    # crop to the garment and set it top-centre on a white square, so the hanging line meets it
    box = im.point(lambda v: 255 if v < 230 else 0).getbbox()
    piece = im.crop(box)
    side = max(piece.size)
    square = Image.new('L', (side, side), 255)
    square.paste(piece, ((side - piece.size[0]) // 2, 0))
    im = square.resize((width, width), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, 'JPEG', quality=74, optimize=True, progressive=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()


LOGO = 'data:image/svg+xml,' + urllib.parse.quote((SRC / 'logo.svg').read_text().strip().replace('currentColor', '#111111'))

PRODUCTS = [
    dict(name='cork 3 baggy pants', price='145 usd', img=cutout('pants-front.jpg', 900), alt='cork 3 baggy pants'),
    dict(name='cork 3 puffy', price='290 usd', img=cutout('puff-worn.jpeg', 900, (0.14, 0.2, 0.86, 0.74)), alt='cork 3 puffy jacket'),
]
PAGES = ['shop', 'team', 'about', 'backstage', 'mailing list']
CURRENT = ' aria-current="page"'

items = ''.join(
    f'<li><a href="#"><span class="hang" aria-hidden="true"></span>'
    f'<img src="{p["img"]}" alt="{p["alt"]}" width="900" height="900">'
    f'<span class="tag"><span class="name">{p["name"]}</span><span>{p["price"]}</span><span class="pre">pre order</span></span></a></li>'
    for p in PRODUCTS
)
pages = ''.join(f'<li><a href="#"{CURRENT if p == "shop" else ""}>{p}</a></li>' for p in PAGES)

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
:root {{ --ink: #111111; --paper: #ffffff; --mute: #8a8a86; --mono: 'Space Mono', ui-monospace, Menlo, monospace; --gut: max(16px, 4vw); }}
* {{ box-sizing: border-box; }}
html {{ -webkit-text-size-adjust: 100%; }}
body {{ margin: 0; background: var(--paper); color: var(--ink); font: 13px/1.5 var(--mono); text-transform: lowercase; }}
a {{ color: inherit; text-decoration: none; }}
ul {{ list-style: none; margin: 0; padding: 0; }}
img {{ display: block; max-width: 100%; height: auto; }}
:focus-visible {{ outline: 1px dotted currentColor; outline-offset: 3px; }}

/* one quiet top line */
.top {{ display: flex; align-items: center; gap: 28px; padding: 22px var(--gut); }}
.logo {{ width: 86px; aspect-ratio: 825 / 215; background: url("{LOGO}") left center / contain no-repeat; flex: none; }}
.top nav ul {{ display: flex; flex-wrap: wrap; gap: 4px 22px; color: var(--mute); }}
.top nav a[aria-current], .top nav a:hover {{ color: var(--ink); }}
.cart {{ margin-left: auto; }}
.cart:hover {{ text-decoration: underline; }}

/* the rail: one thin bar with two small posts, the pieces hang from it */
.shop {{ padding: clamp(48px, 9vh, 110px) var(--gut) 56px; }}
.rail {{ position: relative; max-width: 1040px; margin: 0 auto; border-top: 2px solid var(--ink); }}
.rail::before, .rail::after {{ content: ''; position: absolute; top: -2px; width: 2px; height: 22px; background: var(--ink); }}
.rail::before {{ left: 0; }}
.rail::after {{ right: 0; }}
.pieces {{ display: flex; justify-content: center; gap: clamp(24px, 8vw, 120px); padding: 0 6%; }}
.pieces li {{ flex: 0 1 340px; min-width: 0; }}
.pieces a {{ display: grid; justify-items: center; text-align: center; }}
.hang {{ width: 1px; height: clamp(28px, 6vh, 56px); background: var(--ink); }}
.pieces img {{ width: 86%; aspect-ratio: 1; object-fit: contain; transform-origin: 50% 0; transition: transform .5s ease; }}
.pieces a:hover img {{ transform: rotate(1.5deg); }}
.tag {{ display: grid; justify-items: center; margin-top: 14px; }}
.pieces a:hover .name {{ text-decoration: underline; }}
.pre {{ color: var(--mute); }}

.foot {{ display: flex; flex-wrap: wrap; justify-content: space-between; gap: 6px 20px; padding: 40px var(--gut) 28px; color: var(--mute); font-size: 12px; }}

@media (max-width: 640px) {{
  .top {{ flex-wrap: wrap; gap: 6px 16px; padding-top: 16px; }}
  .top nav {{ order: 3; width: 100%; }}
  .top nav ul {{ gap: 0 16px; }}
  .top nav a {{ display: inline-block; padding: 8px 0; }}
  .pieces {{ gap: 14px; padding: 0 2%; }}
  .hang {{ height: 24px; }}
}}
@media (prefers-reduced-motion: reduce) {{ .pieces img {{ transition: none; }} }}
</style>
</head>
<body>
<header class="top">
  <a class="logo" href="#" aria-label="cork – home"></a>
  <nav aria-label="main"><ul>{pages}</ul></nav>
  <a class="cart" href="#">cart (0)</a>
</header>
<main class="shop">
  <h1 style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">cork 3 collection</h1>
  <div class="rail"><ul class="pieces">{items}</ul></div>
</main>
<footer class="foot"><span>cork 3 · 25 pieces per style · shipping included · ships before 24 december</span><span>run by florian mohr · uppsala · corksvc@gmail.com</span></footer>
<script>
  document.addEventListener('click', function (e) {{ if (e.target.closest('a[href="#"]')) e.preventDefault(); }});
</script>
</body>
</html>
'''
(HERE / 'index.html').write_text(html)
print(f'index.html: {len(html) // 1024} KB')
