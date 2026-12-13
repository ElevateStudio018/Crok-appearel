# Lovable prompt – cork shop redesign

Paste everything below the line into Lovable for the wearcork.shop project. The finished design to match is design/shop-redesign/index.html (open it via githack).

---

Redesign the /shop page of cork. Keep every product, price, link, cart, checkout and pre order behaviour exactly as it works today. Change only how the page looks. Do not invent new facts, numbers, reviews or people.

## Look

- Lower case only. Every visible word on the page is lower case, including product names, buttons, headings, tags, the menu and the footer. Do it in the content itself where you can, and add `text-transform: lowercase` on the page as a safety net.
- One typeface: Space Mono (400 and 700), the same font the home page already uses. No other font on this page.
- Colours: paper `#f6f6f4` background, ink `#111111` text, muted `#8b8b87`, hairlines `#d9d9d5`, product tile `#ececea`. One accent: cork purple `#6f1d9b`, used only on things you can click (hover on links and buttons, the "join" button, "more about cork"). No other colours, gradients, shadows or rounded corners.
- All photos in black and white (CSS `filter: grayscale(1)` is fine).
- Quiet and raw like capeesh or harlaut, but its own thing: the shop reads like a production log. Numbered pieces, dotted leaders running to the price, thin hairlines, small mono captions under photos.

## Page structure, top to bottom

1. **Ticker.** A thin black bar at the very top with a slow, endless scrolling line in paper colour, 12px: `pre order open · 25 pieces per style · ships before 24 december · shipping included · made in uppsala ·`. It stops moving with `prefers-reduced-motion`.
2. **Header**, 56px high, hairline under it: the cork logo small on the left (74px wide), the menu centred (`shop team about backstage mailing list`, the current page underlined), `cart (0)` on the right showing the real cart count. Below 900px: logo left, `menu` in the middle (opens the existing mobile menu), `cart (0)` right.
3. **Intro**, two columns: left a small grey crumb `home / shop` and the heading `cork 3 collection` (Space Mono 700, clamp 28–56px, tight). Right the existing intro text in lower case. Under it, a line between two hairlines: left `snowpants & puffy jacket`, right `2 pieces · pre order · coming soon`, both 12px grey.
4. **Products**, two columns (one on mobile). Each product:
   - A 4:5 tile with the product shot filling it (`object-fit: cover`). On hover or keyboard focus, crossfade (0.35s) to a worn photo: the pants use the worn fit photo, the puffy uses the model photo.
   - Two small tags top left: `pre order` (black box, paper text) and `25 pieces` (outlined).
   - One line under the photo: a grey product number (`c3—01`, `c3—02`), the name in bold (`cork 3 baggy pants`, `cork 3 puffy`), a dotted line that fills the space, then the real price (`145 usd`, `290 usd`).
   - A grey note line: `snowpants · cargo + zip pockets` / `puffy jacket · mascot front`.
   - The sizes as small 36px outlined squares (the real sizes from the product data), and on the right an outlined `buy now →` button, 44px high, that fills purple on hover and goes to the product page like today.
5. **Worn strip**: four photos in a row (one wide, three narrow; two by two on mobile) with grey captions `fig. 01 — full fit`, `fig. 02 — pants, worn`, `fig. 03 — cargo pocket`, `fig. 04 — puffy, back`. Use the existing model, fit, cargo pocket and puffy back photos.
6. **History**, two columns: left a grey label `history`, the heading `not made to fit in.` and the existing three history paragraphs (first one in ink, the other two grey), then `more about cork →` in purple, underlined. Right the three existing history photos side by side, the middle one set lower, each with a small grey caption.
7. **Shipping & returns**: heading `shipping & returns`, then a numbered list with an ink line above it and hairlines between rows. Each row: grey number (`01`–`04`), the title in bold, the existing text. Rows: limited runs, ships before 24 december, free returns & size exchange, 1 year rip free guarantee.
8. **Pre order**: a hairline above, two columns. Left: grey `made in small numbers`, heading `pre order, then we make it.` and the existing text. Right: `join the list` and an email field with only a bottom line and a purple `join →` button, hooked up to the existing mailing list signup.
9. **Footer**, black, paper text: the white logo and the existing short description, then the existing link columns (shop, explore, help, follow, company) with small grey headings, then a bottom row: `© 2026 cork`, `pre orders are open`, `cork · run by florian mohr · uppsala, sweden · corksvc@gmail.com`.

## Rules

- Mobile first. At 390px nothing may scroll sideways, tap targets are at least 44px and every section stacks to one column.
- Headings use `text-wrap: balance` so no single word sits alone on the last line.
- Keep the page title, meta description, structured data and image alt texts (in lower case).
- Visible keyboard focus in purple.
- Do not change the product pages, checkout, cart or any other page in this step.
