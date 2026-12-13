"""Builds design/shop-redesign/index.html: the redesigned cork shop page.

Content and photos are the ones on wearcork.shop/shop today (source/), shown in
black and white. Lower case only, one monospace, the shop read as a production
log: numbered pieces, dotted leaders to the price, cork purple only on what you
can click. Self-contained (photos embedded), so it opens straight from githack.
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


def product(p, i):
    sizes = ''.join(f'<li><a href="#">{s}</a></li>' for s in p['sizes'])
    return f'''<article class="prod">
  <a class="prod-media" href="#" aria-label="{p['name']}">
    <img class="flat" src="{P[p['img']]}" alt="{p['name']}, laid flat" width="900" height="900">
    <img class="worn" src="{P[p['worn']]}" alt="{p['name']}, worn" width="900" height="1125" loading="lazy">
    <span class="tags"><span>pre order</span><span>25 pieces</span></span>
  </a>
  <div class="prod-line"><span class="no">{p['no']}</span><a class="pname" href="#">{p['name']}</a><span class="lead" aria-hidden="true"></span><span class="price">{p['price']}</span></div>
  <p class="prod-note">{p['note']}</p>
  <div class="prod-foot"><ul class="sizes" aria-label="sizes">{sizes}</ul><a class="buy" href="#">buy now →</a></div>
</article>'''


html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<title>shop · cork 3 collection · cork</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&display=swap">
<style>
:root {{
  --paper: #f6f6f4;
  --ink: #111111;
  --mute: #8b8b87;
  --line: #d9d9d5;
  --tile: #ececea;
  --purple: #6f1d9b;   /* cork purple, only on things you can click */
  --mono: 'Space Mono', ui-monospace, Menlo, Consolas, monospace;
  --gut: max(16px, 3.4vw);
}}
* {{ box-sizing: border-box; }}
html {{ -webkit-text-size-adjust: 100%; }}
body {{ margin: 0; background: var(--paper); color: var(--ink); font: 14px/1.6 var(--mono); text-transform: lowercase; }}
img {{ display: block; max-width: 100%; height: auto; }}
a {{ color: inherit; text-decoration: none; }}
a:focus-visible, button:focus-visible, input:focus-visible {{ outline: 2px solid var(--purple); outline-offset: 2px; }}
h1, h2, h3, p, ul, ol, dl, figure {{ margin: 0; }}
ul, ol {{ list-style: none; padding: 0; }}
.wrap {{ padding-inline: var(--gut); }}
.mute {{ color: var(--mute); }}

/* ticker */
.ticker {{ overflow: hidden; white-space: nowrap; background: var(--ink); color: var(--paper); font-size: 12px; padding: 6px 0; }}
.ticker .track {{ display: inline-block; animation: tick 38s linear infinite; }}
@keyframes tick {{ to {{ transform: translateX(-50%); }} }}

/* header */
.head {{ display: grid; grid-template-columns: 1fr auto 1fr; align-items: center; height: 56px; border-bottom: 1px solid var(--line); }}
.head .logo {{ width: 74px; aspect-ratio: 825 / 215; background: url("{LOGO}") left center / contain no-repeat; }}
.head nav ul {{ display: flex; gap: 26px; }}
.head nav a[aria-current] {{ text-decoration: underline; text-underline-offset: 5px; }}
.head .cart {{ justify-self: end; }}
.head a:hover {{ color: var(--purple); }}
.menu {{ display: none; }}

/* intro */
.intro {{ display: grid; grid-template-columns: 1fr 1fr; gap: 24px 6vw; padding-block: 72px 40px; align-items: end; }}
.crumb {{ font-size: 12px; color: var(--mute); margin-bottom: 14px; }}
h1 {{ font-size: clamp(28px, 4.2vw, 56px); font-weight: 700; line-height: 1; letter-spacing: -0.02em; }}
.intro p {{ max-width: 46ch; }}
.count {{ display: flex; justify-content: space-between; border-block: 1px solid var(--line); padding-block: 10px; font-size: 12px; color: var(--mute); }}

/* products */
.prods {{ display: grid; grid-template-columns: 1fr 1fr; gap: 56px 24px; padding-block: 28px 96px; }}
.prod-media {{ position: relative; display: block; aspect-ratio: 4 / 5; background: var(--tile); overflow: hidden; }}
.prod-media img {{ position: absolute; inset: 0; width: 100%; height: 100%; transition: opacity .35s ease; }}
.prod-media .flat {{ object-fit: cover; }}  /* the product shot fills the tile, no box in a box */
.prod-media .worn {{ object-fit: cover; opacity: 0; }}
.prod-media:hover .worn, .prod-media:focus-visible .worn {{ opacity: 1; }}
.tags {{ position: absolute; left: 14px; top: 14px; display: flex; gap: 6px; font-size: 11px; }}
.tags span {{ border: 1px solid var(--ink); padding: 0 6px; background: var(--paper); }}
.tags span:first-child {{ background: var(--ink); color: var(--paper); }}
.prod-line {{ display: flex; align-items: baseline; gap: 12px; margin-top: 14px; font-size: 15px; }}
.prod-line .no {{ color: var(--mute); font-size: 12px; }}
.pname {{ font-weight: 700; }}
.pname:hover {{ color: var(--purple); }}
.lead {{ flex: 1; border-bottom: 1px dotted var(--ink); transform: translateY(-4px); min-width: 20px; }}
.prod-note {{ color: var(--mute); font-size: 12px; margin-top: 2px; }}
.prod-foot {{ display: flex; justify-content: space-between; align-items: center; gap: 16px; margin-top: 16px; }}
.sizes {{ display: flex; gap: 6px; }}
.sizes a {{ display: inline-grid; place-items: center; min-width: 36px; height: 36px; border: 1px solid var(--line); font-size: 12px; }}
.sizes a:hover {{ border-color: var(--purple); color: var(--purple); }}
.buy {{ display: inline-flex; align-items: center; height: 44px; padding: 0 20px; border: 1px solid var(--ink); }}
.buy:hover {{ background: var(--purple); border-color: var(--purple); color: #fff; }}

/* lookbook strip */
.look {{ display: grid; grid-template-columns: 1.4fr 1fr 1fr 1fr; gap: 10px; padding-bottom: 110px; }}
.look figure {{ display: grid; gap: 6px; }}
.look img {{ width: 100%; aspect-ratio: 3 / 4; object-fit: cover; }}
.look figure:first-child img {{ aspect-ratio: auto; height: 100%; max-height: 100%; }}
.look figcaption, .story figcaption {{ font-size: 11px; color: var(--mute); }}

/* history */
.hist {{ display: grid; grid-template-columns: 1fr 1.25fr; gap: 6vw; padding-block: 0 120px; }}
.hist .label {{ font-size: 12px; color: var(--mute); }}
h1, h2 {{ text-wrap: balance; }}
h2 {{ font-size: clamp(24px, 3vw, 40px); font-weight: 700; line-height: 1.05; letter-spacing: -0.02em; margin: 10px 0 22px; }}
.hist .txt {{ display: grid; gap: 12px; align-content: start; max-width: 44ch; }}
.hist .more {{ margin-top: 8px; color: var(--purple); text-decoration: underline; text-underline-offset: 4px; }}
.story {{ display: grid; grid-template-columns: 1fr 1fr 0.7fr; gap: 10px; align-items: start; }}
.story figure:nth-child(2) {{ margin-top: 48px; }}
.story img {{ width: 100%; aspect-ratio: 3 / 4; object-fit: cover; }}
.story figure:nth-child(3) img {{ aspect-ratio: 9 / 19; }}

/* info */
.info {{ padding-bottom: 110px; }}
.info ol {{ border-top: 1px solid var(--ink); }}
.info li {{ display: grid; grid-template-columns: 3em minmax(0, 1fr) minmax(0, 1.4fr); gap: 16px; padding: 16px 0; border-bottom: 1px solid var(--line); }}
.info .n {{ color: var(--mute); }}
.info b {{ font-weight: 700; }}

/* pre order + list */
.pre {{ display: grid; grid-template-columns: 1fr 1fr; gap: 6vw; align-items: end; padding-block: 64px; border-top: 1px solid var(--ink); }}
.pre p {{ max-width: 44ch; margin-top: 10px; }}
.signup {{ display: flex; border-bottom: 1px solid var(--ink); }}
.signup input {{ flex: 1; min-width: 0; height: 48px; border: 0; background: transparent; font: 16px var(--mono); text-transform: lowercase; }}
.signup button {{ border: 0; background: none; font: inherit; color: var(--purple); cursor: pointer; padding: 0 0 0 16px; }}
.signup button:hover {{ text-decoration: underline; }}
.done {{ font-size: 12px; color: var(--mute); margin-top: 8px; min-height: 1.6em; }}

/* footer */
.foot {{ background: var(--ink); color: #cfcfcb; padding-block: 56px 28px; font-size: 13px; }}
.foot .cols {{ display: grid; grid-template-columns: 2fr repeat(5, 1fr); gap: 32px; }}
.foot .flogo {{ width: 90px; aspect-ratio: 825 / 215; background: url("{LOGO_W}") left / contain no-repeat; margin-bottom: 14px; }}
.foot h3 {{ font-size: 12px; font-weight: 400; color: #8d8d89; margin-bottom: 10px; }}
.foot li {{ margin-bottom: 4px; }}
.foot a:hover {{ color: #c79be0; }}
.foot .base {{ display: flex; flex-wrap: wrap; justify-content: space-between; gap: 8px 24px; margin-top: 48px; padding-top: 16px; border-top: 1px solid #2c2c2c; color: #8d8d89; font-size: 12px; }}

@media (max-width: 900px) {{
  .head {{ grid-template-columns: auto 1fr auto; }}
  .head nav {{ display: none; }}
  .menu {{ display: inline; justify-self: center; }}
  .intro, .hist, .pre {{ grid-template-columns: 1fr; }}
  .intro {{ padding-block: 40px 28px; }}
  .prods {{ grid-template-columns: 1fr; gap: 48px; }}
  .look {{ grid-template-columns: 1fr 1fr; }}
  .look figure:first-child {{ grid-column: 1 / -1; }}
  .look figure:first-child img {{ aspect-ratio: 4 / 5; height: auto; }}
  .story figure:nth-child(2) {{ margin-top: 24px; }}
  .info li {{ grid-template-columns: 2.4em 1fr; }}
  .info li > span:last-child {{ grid-column: 2; }}
  .foot .cols {{ grid-template-columns: 1fr 1fr; }}
  .foot .cols > :first-child {{ grid-column: 1 / -1; }}
}}
@media (prefers-reduced-motion: reduce) {{ .ticker .track {{ animation: none; }} .prod-media img {{ transition: none; }} }}
</style>
</head>
<body>
<div class="ticker" aria-hidden="true"><div class="track">{TICKER * 6}{TICKER * 6}</div></div>
<header class="head wrap">
  <a class="logo" href="#" aria-label="cork – home"></a>
  <nav aria-label="main"><ul>{''.join(f'<li><a href="#"{" aria-current=\"page\"" if cur else ""}>{n}</a></li>' for n, cur in NAV)}</ul></nav>
  <a class="menu" href="#">menu</a>
  <a class="cart" href="#">cart (0)</a>
</header>

<main>
  <section class="intro wrap" aria-labelledby="t">
    <div><p class="crumb">home / shop</p><h1 id="t">cork 3 collection</h1></div>
    <p>cork baggy snowpants and the cork 3 puffy jacket. our first collection, named after the ski trick where it all started. a limited run of 25 per garment.</p>
  </section>
  <div class="wrap"><div class="count"><span>snowpants & puffy jacket</span><span>2 pieces · pre order · coming soon</span></div></div>

  <section class="prods wrap" aria-label="products">
    {''.join(product(p, i) for i, p in enumerate(PRODUCTS))}
  </section>

  <section class="look wrap" aria-label="worn">
    {''.join(f'<figure><img src="{P[k]}" alt="{c.split("— ")[1]}" loading="lazy"><figcaption>{c}</figcaption></figure>' for k, c in LOOK)}
  </section>

  <section class="hist wrap" aria-labelledby="h">
    <div class="txt">
      <span class="label">history</span>
      <h2 id="h">not made to fit in.</h2>
      <p>cork started in sweden as a small circle of friends who skied, filmed and made their own clothes.</p>
      <p class="mute">no plan. no investors. just pieces made for nights on the rail and days in the city.</p>
      <p class="mute">cork 3 is our first collection. named after the cork 3, the trick where it all started. two pieces, made in small numbers.</p>
      <a class="more" href="#">more about cork →</a>
    </div>
    <div class="story">{''.join(f'<figure><img src="{P[k]}" alt="{c}" loading="lazy"><figcaption>{c}</figcaption></figure>' for k, c in STORY)}</div>
  </section>

  <section class="info wrap" aria-labelledby="i">
    <h2 id="i">shipping & returns</h2>
    <ol>{''.join(f'<li><span class="n">0{n + 1}</span><b>{t}</b><span>{d}</span></li>' for n, (t, d) in enumerate(INFO))}</ol>
  </section>

  <section class="pre wrap" aria-labelledby="p">
    <div><span class="mute">made in small numbers</span><h2 id="p">pre order, then we make it.</h2>
      <p>each cork 3 piece is produced in a limited run. pre orders are open now and ship before 24 december.</p></div>
    <form class="signup-wrap" id="signup"><label class="mute" for="email">join the list</label>
      <div class="signup"><input id="email" type="email" required placeholder="your email" autocomplete="email"><button type="submit">join →</button></div>
      <p class="done" role="status"></p></form>
  </section>
</main>

<footer class="foot">
  <div class="wrap">
    <div class="cols">
      <div><div class="flogo" role="img" aria-label="cork"></div><p>independent freeski outerwear from uppsala, sweden. made in small runs for nights on the rail and days in the city.</p></div>
      <div><h3>shop</h3><ul><li><a href="#">cork 3 collection</a></li><li><a href="#">baggy pants</a></li><li><a href="#">cork 3 puffy</a></li></ul></div>
      <div><h3>explore</h3><ul><li><a href="#">team</a></li><li><a href="#">backstage</a></li><li><a href="#">mailing list</a></li><li><a href="#">creator program</a></li></ul></div>
      <div><h3>help</h3><ul><li><a href="#">shipping</a></li><li><a href="#">returns</a></li><li><a href="#">contact us</a></li></ul></div>
      <div><h3>follow</h3><ul><li><a href="#">instagram</a></li><li><a href="#">tiktok</a></li></ul></div>
      <div><h3>company</h3><ul><li><a href="#">about cork</a></li><li><a href="#">privacy</a></li><li><a href="#">terms of purchase</a></li></ul></div>
    </div>
    <div class="base"><span>© 2026 cork</span><span>pre orders are open</span><span>cork · run by florian mohr · uppsala, sweden · corksvc@gmail.com</span></div>
  </div>
</footer>
<script>
  document.addEventListener('click', function (e) {{ if (e.target.closest('a[href="#"]')) e.preventDefault(); }});
  document.getElementById('signup').addEventListener('submit', function (e) {{
    e.preventDefault(); this.querySelector('.done').textContent = 'thanks – this is a design preview, nothing was sent.';
  }});
</script>
</body>
</html>
'''
(HERE / 'index.html').write_text(html)
print(f'index.html: {len(html) // 1024} KB')
