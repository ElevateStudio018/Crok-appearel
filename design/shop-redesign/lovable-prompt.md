# Lovable prompt – cork shop redesign ("the rail")

Paste everything below the line into Lovable for the wearcork.shop project. The finished design to match is design/shop-redesign/index.html (open it via githack).

---

Redesign the /shop page of cork so it is almost empty, with one idea of its own: "the rail". Keep the products, prices, product links, cart, checkout and pre order behaviour exactly as they work today. Remove everything else from this page. Do not invent new facts, numbers or people.

## The idea

The pieces hang from one thin rail across the page, like clothes on a rail and like a rail in a terrain park (cork is "made for nights on the rail"). Each piece hangs on a thin line from the rail, with its name and price on a small tag under it. Nothing else competes with that.

## Look

- Lower case only, every visible word. Add `text-transform: lowercase` on the page as a safety net.
- One typeface: Space Mono 400, 13px, line height 1.5. No bold, no big headings.
- White page `#ffffff`, ink `#111111`, grey `#8a8a86`. No other colours, no shadows, no rounded corners, no boxes around the products.
- Product photos in black and white, cut out on pure white (lift the light grey studio background to white), each cropped so the garment starts at the top edge of its square, so the hanging line meets it.

## Page structure

1. **Top line**, 22px padding, in one row: the black cork logo (86px wide, links home), then the pages in grey (`shop team about backstage mailing list`, the current one in ink), and `cart (count)` on the right with the real count.
2. **The rail**: below about 10vh of white space, a 2px ink line across the content (max 1040px wide, centred), with a small 2px by 22px post going down at each end.
3. **The pieces**, centred under the rail with a large gap between them (about 8vw): for each product a 1px ink line hanging from the rail (about 6vh long), then the cut-out photo (86% of its column, square, `object-fit: contain`), then a small centred tag: the name (`cork 3 baggy pants`, `cork 3 puffy`), the real price (`145 usd`, `290 usd`) and `pre order` in grey. The whole piece links to its product page. On hover the photo swings very slightly (rotate 1.5deg from the top centre, 0.5s) and the name underlines; no swing with `prefers-reduced-motion`.
4. **Footer**: one grey 12px line with two parts: `cork 3 · 25 pieces per style · shipping included · ships before 24 december` and `run by florian mohr · uppsala · corksvc@gmail.com`.

Remove from this page: the breadcrumb, the big heading (keep one visually hidden h1 `cork 3 collection` for search engines), the intro text, tags, buy buttons, the history section, the shipping & returns list, the pre order section and the large footer. That information stays on the product pages and the other pages.

## Mobile (below 640px)

Logo left and `cart (count)` right on the first row, the pages on the second row (tap targets at least 44px high). The rail stays across the screen with both pieces hanging side by side, a 24px hanging line and a small gap. Nothing scrolls sideways.

## Keep

The page title, meta description, structured data and image alt texts (in lower case). Visible keyboard focus. Do not change the product pages, cart, checkout or any other page in this step.
