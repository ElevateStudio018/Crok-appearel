"""Builds design/shop-redesign/index.html: the redesigned cork shop page.

Content and photos are the ones on wearcork.shop/shop today (source/), shown in
black and white. It carries the live home hero through the whole page: dark,
camcorder viewfinder corners, rec and a timecode on every section ("clips"),
scanlines on the photos, small numbers before menu items and products. Lower
case only, Space Mono, cork purple only on what you can click. Self-contained
(photos embedded), so it opens straight from githack.
Usage: python design/shop-redesign/build.py   (needs Pillow)
"""

import base64
import io
import urllib.parse
from pathlib import Path

from PIL import Image

HERE = Path(__file__).parent
SRC = HERE / 'source'


def img(name, width, crop=None):
    im = Image.open(SRC / name).convert('L')
    if crop:  # (left, top, right, bottom) as fractions
        w, h = im.size
        im = im.crop((int(crop[0] * w), int(crop[1] * h), int(crop[2] * w), int(crop[3] * h)))
    im = im.resize((width, round(im.size[1] * width / im.size[0])), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, 'JPEG', quality=72, optimize=True, progressive=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()


logo = (SRC / 'logo.svg').read_text().strip()
LOGO = 'data:image/svg+xml,' + urllib.parse.quote(logo.replace('currentColor', '#111111'))
LOGO_W = 'data:image/svg+xml,' + urllib.parse.quote(logo.replace('currentColor', '#f4f3ef'))

P = {
    'pants': img('pants-front.jpg', 900),
    'pants_worn': img('pants-fit.jpeg', 900),
    'puff': img('puff-worn.jpeg', 900, (0.08, 0.14, 0.92, 0.86)),
    'puff_worn': img('model-front.jpeg', 900, (0.3, 0, 0.7, 1)),
    'look1': img('model-front.jpeg', 1100, (0.22, 0, 0.78, 1)),
    'look2': img('pants-fit.jpeg', 700),
    'look3': img('pants-cargo.jpeg', 700),
    'look4': img('puff-back.jpg', 700),
    'story1': img('story-1.webp', 700),
    'story2': img('story-2.webp', 700),
    'story3': img('story-3.webp', 500),
}

NAV = [('shop', True), ('team', False), ('about', False), ('backstage', False), ('mailing list', False)]

PRODUCTS = [
    dict(no='c3—01', name='cork 3 baggy pants', price='145 usd', img='pants', worn='pants_worn',
         sizes=['xs', 's', 'm', 'l'], note='snowpants · cargo + zip pockets'),
    dict(no='c3—02', name='cork 3 puffy', price='290 usd', img='puff', worn='puff_worn',
         sizes=['s', 'm', 'l'], note='puffy jacket · mascot front'),
]

INFO = [
    ('limited runs', '25 pieces per style, made after the pre order closes.'),
    ('ships before 24 december', 'shipping included in the price. sent with postnord from uppsala with tracking.'),
    ('free returns & size exchange', 'free returns for unused pants within 14 days of delivery. one free size exchange per order.'),
    ('1 year rip free guarantee', 'for cork 3 baggy pants. contact us with your order number and photos if your pants tear.'),
]

LOOK = [('look1', 'fig. 01 — full fit'), ('look2', 'fig. 02 — pants, worn'), ('look3', 'fig. 03 — cargo pocket'), ('look4', 'fig. 04 — puffy, back')]
STORY = [('story1', 'mirror, before the first run'), ('story2', 'night session'), ('story3', 'waiting at the jump')]

TICKER = ' · '.join(['pre order open', '25 pieces per style', 'ships before 24 december', 'shipping included', 'made in uppsala']) + ' · '


def clip(n, tc, inner, cls='', label=''):
    """A section framed like the hero: four viewfinder corners, rec + clip number left, timecode right."""
    return f'''<section class="clip {cls}"{label}>
  <span class="vf tl"></span><span class="vf tr"></span><span class="vf bl"></span><span class="vf br"></span>
  <div class="clip-meta"><span class="rec"><i></i>rec · clip {n:02d}</span><span class="tc">{tc}</span></div>
  {inner}
</section>'''


def product(p, i):
    sizes = ''.join(f'<li><a href="#">{s}</a></li>' for s in p['sizes'])
    return f'''<article class="prod">
  <a class="prod-media cam" href="#" aria-label="{p['name']}">
    <img class="flat" src="{P[p['img']]}" alt="{p['name']}, laid flat" width="900" height="900">
    <img class="worn" src="{P[p['worn']]}" alt="{p['name']}, worn" width="900" height="1125" loading="lazy">
    <span class="tags"><span>pre order</span><span>25 pieces</span></span>
  </a>
  <div class="prod-line"><sup>{i + 1:02d}</sup><a class="pname" href="#">{p['name']}</a><span class="lead" aria-hidden="true"></span><span class="price">{p['price']}</span></div>
  <p class="prod-note">{p['no']} · {p['note']}</p>
  <div class="prod-foot"><ul class="sizes" aria-label="sizes">{sizes}</ul><a class="buy" href="#">buy now →</a></div>
</article>'''


CURRENT = ' aria-current="page"'
nav_html = ''.join(f'<li><a href="#"{CURRENT if cur else ""}><sup>{i + 1:02d}</sup>{n}</a></li>' for i, (n, cur) in enumerate(NAV))

intro = f'''<div class="intro"><div><p class="crumb">home / shop</p><h1 id="t">cork 3 collection</h1></div>
<p>cork baggy snowpants and the cork 3 puffy jacket. our first collection, named after the ski trick where it all started. a limited run of 25 per garment.</p></div>
<div class="count"><span>snowpants & puffy jacket</span><span>2 pieces · pre order · coming soon</span></div>'''

prods = '<div class="prods">' + ''.join(product(p, i) for i, p in enumerate(PRODUCTS)) + '</div>'

look = '<div class="look">' + ''.join(f'<figure><div class="cam"><img src="{P[k]}" alt="{c.split("— ")[1]}" loading="lazy"></div><figcaption>{c}</figcaption></figure>' for k, c in LOOK) + '</div>'

hist = f'''<div class="hist"><div class="txt"><span class="label">history</span><h2 id="h">not made to fit in.</h2>
<p>cork started in sweden as a small circle of friends who skied, filmed and made their own clothes.</p>
<p class="mute">no plan. no investors. just pieces made for nights on the rail and days in the city.</p>
<p class="mute">cork 3 is our first collection. named after the cork 3, the trick where it all started. two pieces, made in small numbers.</p>
<a class="more" href="#">more about cork →</a></div>
<div class="story">{''.join(f'<figure><div class="cam"><img src="{P[k]}" alt="{c}" loading="lazy"></div><figcaption>{c}</figcaption></figure>' for k, c in STORY)}</div></div>'''

info = '<h2 id="i">shipping & returns</h2><ol class="info">' + ''.join(f'<li><span class="n">{n + 1:02d}</span><b>{t}</b><span>{d}</span></li>' for n, (t, d) in enumerate(INFO)) + '</ol>'

pre = '''<div class="pre"><div><span class="mute">made in small numbers</span><h2 id="p">pre order, then we make it.</h2>
<p>each cork 3 piece is produced in a limited run. pre orders are open now and ship before 24 december.</p></div>
<form id="signup"><label class="mute" for="email">join the list</label>
<div class="signup"><input id="email" type="email" required placeholder="your email" autocomplete="email"><button type="submit">join →</button></div>
<p class="done" role="status"></p></form></div>'''

css = (HERE / 'style.css').read_text().replace('/*LOGO_W*/', LOGO_W)

html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<title>shop · cork 3 collection · cork</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&display=swap">
<style>{css}</style>
</head>
<body>
<header class="head">
  <span class="rec live"><i></i>rec</span>
  <a class="logo" href="#" aria-label="cork – home"></a>
  <span class="tc" id="tc" aria-hidden="true">00:00:00:00</span>
  <nav aria-label="main"><ul>{nav_html}</ul></nav>
  <a class="menu" href="#">menu</a>
  <a class="cart" href="#">cart (0)</a>
</header>
<div class="ticker" aria-hidden="true"><div class="track">{TICKER * 6}{TICKER * 6}</div></div>
<main class="wrap">
  {clip(1, '00:00:04:12', intro, 'c-intro', ' aria-labelledby="t"')}
  {clip(2, '00:00:31:07', prods, 'c-prods', ' aria-label="products"')}
  {clip(3, '00:01:12:20', look, 'c-look', ' aria-label="worn"')}
  {clip(4, '00:02:05:03', hist, 'c-hist', ' aria-labelledby="h"')}
  {clip(5, '00:02:48:16', info, 'c-info', ' aria-labelledby="i"')}
  {clip(6, '00:03:20:16', pre, 'c-pre', ' aria-labelledby="p"')}
</main>
<footer class="foot wrap">
  <div class="cols">
    <div><div class="flogo" role="img" aria-label="cork"></div><p>independent freeski outerwear from uppsala, sweden. made in small runs for nights on the rail and days in the city.</p></div>
    <div><h3>shop</h3><ul><li><a href="#">cork 3 collection</a></li><li><a href="#">baggy pants</a></li><li><a href="#">cork 3 puffy</a></li></ul></div>
    <div><h3>explore</h3><ul><li><a href="#">team</a></li><li><a href="#">backstage</a></li><li><a href="#">mailing list</a></li><li><a href="#">creator program</a></li></ul></div>
    <div><h3>help</h3><ul><li><a href="#">shipping</a></li><li><a href="#">returns</a></li><li><a href="#">contact us</a></li></ul></div>
    <div><h3>follow</h3><ul><li><a href="#">instagram</a></li><li><a href="#">tiktok</a></li></ul></div>
    <div><h3>company</h3><ul><li><a href="#">about cork</a></li><li><a href="#">privacy</a></li><li><a href="#">terms of purchase</a></li></ul></div>
  </div>
  <div class="base"><span>© 2026 cork</span><span>pre orders are open</span><span>cork · run by florian mohr · uppsala, sweden · corksvc@gmail.com</span></div>
</footer>
<script>
  document.addEventListener('click', function (e) {{ if (e.target.closest('a[href="#"]')) e.preventDefault(); }});
  document.getElementById('signup').addEventListener('submit', function (e) {{
    e.preventDefault(); this.querySelector('.done').textContent = 'thanks – this is a design preview, nothing was sent.';
  }});
  // the running timecode in the header, like the hero's
  (function () {{
    var el = document.getElementById('tc'), start = Date.now() - 200160;
    var pad = function (n) {{ return String(n).padStart(2, '0'); }};
    function tick() {{
      var ms = Date.now() - start, f = Math.floor(ms / 40) % 25, s = Math.floor(ms / 1000);
      el.textContent = pad(Math.floor(s / 3600)) + ':' + pad(Math.floor(s / 60) % 60) + ':' + pad(s % 60) + ':' + pad(f);
    }}
    tick();
    if (!matchMedia('(prefers-reduced-motion: reduce)').matches) setInterval(tick, 40);
  }})();
</script>
</body>
</html>
'''
(HERE / 'index.html').write_text(html)
print(f'index.html: {len(html) // 1024} KB')
