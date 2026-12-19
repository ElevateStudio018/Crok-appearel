# Lovable prompt – cork shop redesign ("ink park")

Paste everything below the line into Lovable for the wearcork.shop project. The finished design to match is design/shop-redesign/index.html (open it via githack).

---

Redesign the /shop page of cork so it is almost empty and looks like cork's own world, drawn in the same black ink as the cork mascot: a hand-drawn park rail across the page, the pieces hanging from it, price tags shaped like corks, and the angry cork mascot standing on the rail. Keep the products, prices, product links, cart, checkout and pre order behaviour exactly as they work today. Remove everything else from this page. Do not invent new facts, numbers or people.

## Look

- Lower case only, every visible word. Add `text-transform: lowercase` on the page as a safety net.
- One typeface: Space Mono 400, 13px, line height 1.5. No bold, no big headings.
- White page `#ffffff`, ink `#111111`, grey `#8a8a86`. No other colours, no shadows, no boxes around the products.
- Product photos in black and white, cut out on pure white (lift the light grey studio background to white), each cropped so the garment starts at the top edge of its square, so the hanging line meets it.
- Every drawn line looks hand-inked: put the rail, legs and snow line in one inline SVG and run them through a subtle SVG filter (`feTurbulence` fractalNoise, baseFrequency about 0.02, `feDisplacementMap` scale about 3) so they wobble slightly, like the mascot's own lines.

## Page structure

1. **Top line**, 22px padding, in one row: the black cork logo (86px wide, links home), then the pages in grey (`shop team about backstage mailing list`, the current one in ink), and `cart (count)` on the right with the real count.
2. **The park** (max 1040px wide, centred, below about 8vh of white space), drawn in ink behind the pieces:
   - the rail: a 5px ink line across the width, with a short post turned up at each end;
   - two 3.5px legs going down from near each end of the rail;
   - a wavy 2px snow line along the bottom that runs a little past both legs.
3. **The mascot**: the existing cork mascot drawing (the angry cork, 46px wide) standing on top of the rail at the left. When a visitor hovers or keyboard-focuses a piece, the mascot moves along the rail to above that piece (0.55s) with a small hop (up by half its height, tilting -8deg, then back). With `prefers-reduced-motion` it moves without the hop or transition.
4. **The pieces**, side by side under the rail with a large gap: for each product a 1.5px ink line hanging from the rail (about 5vh), then the cut-out photo (84% of its column, square, `object-fit: contain`), then a cork tag. The whole piece links to its product page. On hover the photo swings very slightly (rotate 2deg from the top centre) and the name underlines.
5. **The cork tag**: centred text with the name (`cork 3 baggy pants`, `cork 3 puffy`), the real price (`145 usd`, `290 usd`) and `pre order` in grey. It is shaped like a cork seen from the side: a 2.5px ink border, `border-radius: 48% / 16%` so the top and bottom curve, padding 16px 26px 14px, min width 150px, white fill, and four tiny ink "pores" near the left and right edges (small radial gradients) that never touch the text.
6. **Footer**: one grey 12px line with two parts: `cork 3 · 25 pieces per style · shipping included · ships before 24 december` and `run by florian mohr · uppsala · corksvc@gmail.com`.

Remove from this page: the breadcrumb, the big heading (keep one visually hidden h1 `cork 3 collection` for search engines), the intro text, tags, buy buttons, the history section, the shipping & returns list, the pre order section and the large footer. That information stays on the product pages and the other pages.

## Mobile (below 640px)

Logo left and `cart (count)` right on the first row, the pages on the second row (tap targets at least 44px high). The park stays across the screen with both pieces hanging side by side and a 12px gap. The mascot shrinks to 34px. The tags fill their column (padding 12px 8px 10px, 12px text) and drop the pores. Nothing scrolls sideways.

## Keep

The page title, meta description, structured data and image alt texts (in lower case). Visible keyboard focus. Do not change the product pages, cart, checkout or any other page in this step.
