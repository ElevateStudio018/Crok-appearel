# Lovable prompt – cork shop redesign

Paste everything below the line into Lovable for the wearcork.shop project. The finished design to match is design/shop-redesign/index.html (open it via githack).

---

Redesign the /shop page of cork so it is almost empty, in the spirit of capeesh's web shop but cork's own. Keep the products, prices, product links, cart, checkout and pre order behaviour exactly as they work today. Remove everything else from this page. Do not invent new facts, numbers or people.

## Look

- Lower case only, every visible word. Add `text-transform: lowercase` on the page as a safety net.
- One typeface: Space Mono 400, 13px, line height 1.5. No bold, no big headings.
- White page `#ffffff`, ink `#111111`, grey `#8a8a86`. A black side bar `#111111` with light text `#f4f3ef`. No other colours, no shadows, no rounded corners except the small round cart count.
- Product photos in black and white, cut out on white: the light grey studio background must read as pure white (brighten the image levels or use photos with a white background), no tile or box around them.

## Page structure

1. **Top bar**: a thin black line across the page with centred light 12px text: `shipping included · ships before 24 december`.
2. **Side bar on the left, 240px wide, black, full height and sticky**, everything centred:
   - the white cork logo (128px wide), linking home;
   - `cart` with the real count in a small light circle;
   - the categories `all`, `pants`, `jackets` (the current one shown as light text on a dark-on-light highlight: light background, dark text), filtering the grid;
   - a gap, then the other pages in grey: `team`, `about`, `backstage`, `mailing list`;
   - the cork mascot, small (44px wide, in light colour), pinned to the bottom of the side bar.
3. **The shop**: to the right of the side bar, with about 56px top padding and 4vw side padding. A grid of products, cards about 300px wide minimum, max width about 980px, centred text under each photo:
   - the cut-out photo, square, `object-fit: contain`;
   - the name (`cork 3 baggy pants`, `cork 3 puffy`);
   - the real price (`145 usd`, `290 usd`);
   - `pre order` in grey.
   The whole card links to the product page; the name underlines on hover.
4. **Footer**: just one grey 12px line well below the grid: `cork 3 · 25 pieces per style`, `run by florian mohr · uppsala`, `corksvc@gmail.com`. Nothing else.

Remove from this page: the breadcrumb, the big collection heading (keep one visually hidden h1 `cork 3 collection` for search engines), the intro text, tags, buy buttons, the history section, the shipping & returns list, the pre order section and the large footer. That information stays on the product pages and the other pages.

## Mobile (below 760px)

The side bar becomes a black header: the logo centred, `menu` on the right (at least 44px tap target), `cart (count)` under the logo. `menu` opens the categories and pages under it and turns into `close`. The mascot is hidden. The grid shows two products side by side. Nothing scrolls sideways.

## Keep

The page title, meta description, structured data and image alt texts (in lower case). Visible keyboard focus. Do not change the product pages, cart, checkout or any other page in this step.
