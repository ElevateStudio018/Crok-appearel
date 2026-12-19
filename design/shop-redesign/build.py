"""Builds design/shop-redesign/index.html: the cork shop, stripped down.

cork's own world, drawn in the mascot's ink: a hand-drawn park rail across a
white page with legs down to a line of snow, the pieces hanging from it on
thin lines, price tags shaped like corks (with pores), and the angry cork
mascot standing on the rail, hopping over to whichever piece you point at.
A small top line (logo, pages, cart) and a one-line footer, nothing else.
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


MASCOT = 'data:image/svg+xml,' + urllib.parse.quote((SRC.parents[2] / 'src/assets/brand/cork-mascot.svg').read_text().strip())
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
    f'<span class="cork-tag"><span class="name">{p["name"]}</span><span>{p["price"]}</span><span class="pre">pre order</span></span></a></li>'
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

/* the park: an ink-drawn rail with legs down to a line of snow (svg behind),
   the pieces hanging from it, the mascot standing on top */
.shop {{ padding: clamp(40px, 8vh, 96px) var(--gut) 24px; }}
.park {{ position: relative; max-width: 1040px; margin: 0 auto; padding-top: 74px; }}
.park svg {{ position: absolute; left: 0; width: 100%; overflow: visible; pointer-events: none; }}
.park .rail-svg {{ top: 62px; height: 20px; }}   /* the rail line sits at 74px, where the hanging lines start */
.park .legs-svg {{ top: 74px; bottom: 0; height: calc(100% - 74px); }}
.park svg path {{ fill: none; stroke: var(--ink); stroke-linecap: round; stroke-linejoin: round; vector-effect: non-scaling-stroke; }}
.ink {{ filter: url(#wobble); }}
.pieces {{ position: relative; display: flex; justify-content: center; gap: clamp(24px, 9vw, 130px); padding: 0 9% 64px; }}
.pieces li {{ flex: 0 1 320px; min-width: 0; }}
.pieces a {{ display: grid; justify-items: center; text-align: center; }}
.hang {{ width: 1.5px; height: clamp(26px, 5vh, 48px); background: var(--ink); }}
.pieces img {{ width: 84%; aspect-ratio: 1; object-fit: contain; transform-origin: 50% 0; transition: transform .5s ease; }}
.pieces a:hover img, .pieces a:focus-visible img {{ transform: rotate(2deg); }}

/* price tags shaped like corks: rounded top and bottom, a few pores */
.cork-tag {{ display: grid; justify-items: center; gap: 0; margin-top: 18px; padding: 16px 26px 14px; min-width: 150px; border: 2.5px solid var(--ink); border-radius: 48% / 16%;
  background: radial-gradient(ellipse 3px 1.6px at 7% 30%, var(--ink) 98%, transparent), radial-gradient(ellipse 1.6px 3.6px at 94% 26%, var(--ink) 98%, transparent),
    radial-gradient(ellipse 3px 1.5px at 92% 76%, var(--ink) 98%, transparent), radial-gradient(ellipse 1.6px 3px at 7% 72%, var(--ink) 98%, transparent), var(--paper); }}
.pieces a:hover .name {{ text-decoration: underline; }}
.pre {{ color: var(--mute); }}

/* the mascot on the rail */
.mascot {{ position: absolute; top: 72px; left: var(--mx, 6%); width: 46px; aspect-ratio: 343 / 534; margin-left: -23px; background: url("{MASCOT}") center bottom / contain no-repeat;
  transform: translateY(-100%); transition: left .55s cubic-bezier(.4, 0, .2, 1); }}
.mascot.hop {{ animation: hop .55s ease; }}
@keyframes hop {{ 0% {{ transform: translateY(-100%); }} 45% {{ transform: translateY(-150%) rotate(-8deg); }} 100% {{ transform: translateY(-100%); }} }}

.foot {{ display: flex; flex-wrap: wrap; justify-content: space-between; gap: 6px 20px; padding: 40px var(--gut) 28px; color: var(--mute); font-size: 12px; }}

@media (max-width: 640px) {{
  .top {{ flex-wrap: wrap; gap: 6px 16px; padding-top: 16px; }}
  .top nav {{ order: 3; width: 100%; }}
  .top nav ul {{ gap: 0 16px; }}
  .top nav a {{ display: inline-block; padding: 8px 0; }}
  .cork-tag {{ background: var(--paper); }}
  .pieces {{ gap: 12px; padding: 0 5% 48px; }}
  .hang {{ height: 22px; }}
  .cork-tag {{ min-width: 0; width: 100%; padding: 12px 8px 10px; font-size: 12px; }}
  .mascot {{ width: 34px; margin-left: -17px; }}
}}
@media (prefers-reduced-motion: reduce) {{ .pieces img, .mascot {{ transition: none; animation: none; }} }}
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
  <div class="park" id="park">
    <svg class="rail-svg" viewBox="0 0 1000 20" preserveAspectRatio="none" aria-hidden="true">
      <defs><filter id="wobble"><feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="3"/></filter></defs>
      <g class="ink"><path d="M30 12 L970 12" style="stroke-width:5px"/><path d="M30 12 L30 3 M970 12 L970 3" style="stroke-width:5px"/></g>
    </svg>
    <svg class="legs-svg" viewBox="0 0 1000 300" preserveAspectRatio="none" aria-hidden="true">
      <g class="ink"><path d="M60 0 L60 288 M940 0 L940 288" style="stroke-width:3.5px"/>
        <path d="M0 292 C80 286 120 296 200 290 S340 284 420 292 S600 298 700 288 S880 286 1000 294" style="stroke-width:2px"/></g>
    </svg>
    <span class="mascot" id="mascot" aria-hidden="true"></span>
    <ul class="pieces">{items}</ul>
  </div>
</main>
<footer class="foot"><span>cork 3 · 25 pieces per style · shipping included · ships before 24 december</span><span>run by florian mohr · uppsala · corksvc@gmail.com</span></footer>
<script>
  document.addEventListener('click', function (e) {{ if (e.target.closest('a[href="#"]')) e.preventDefault(); }});
  // the mascot hops along the rail to the piece you point at
  (function () {{
    var park = document.getElementById('park'), m = document.getElementById('mascot'), still = matchMedia('(prefers-reduced-motion: reduce)').matches;
    function go(li) {{
      var p = park.getBoundingClientRect(), r = li.getBoundingClientRect();
      var x = ((r.left + r.width / 2 - p.left) / p.width * 100).toFixed(2) + '%';
      if (m.style.getPropertyValue('--mx') === x) return;
      m.style.setProperty('--mx', x);
      if (!still) {{ m.classList.remove('hop'); void m.offsetWidth; m.classList.add('hop'); }}
    }}
    park.querySelectorAll('.pieces li').forEach(function (li) {{
      li.addEventListener('pointerenter', function () {{ go(li); }});
      li.addEventListener('focusin', function () {{ go(li); }});
    }});
  }})();
</script>
</body>
</html>
'''
(HERE / 'index.html').write_text(html)
print(f'index.html: {len(html) // 1024} KB')
