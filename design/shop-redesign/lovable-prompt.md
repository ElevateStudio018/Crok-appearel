# Lovable prompt – cork shop redesign

Paste everything below the line into Lovable for the wearcork.shop project. The finished design to match is design/shop-redesign/index.html (open it via githack).

---

Redesign the /shop page of cork. Keep every product, price, link, cart, checkout and pre order behaviour exactly as it works today. Change only how the page looks. Do not invent new facts, numbers, reviews or people.

## Look

Carry the home page hero through the whole shop page. The hero is a camcorder viewfinder: dark footage, white corner marks, "rec" top left, a running timecode top right, a small number before each menu item. The shop becomes a series of "clips" in that same viewfinder.

- Lower case only. Every visible word is lower case, including product names, buttons, headings, tags, the menu and the footer. Do it in the content where you can, and add `text-transform: lowercase` on the page as a safety net.
- One typeface: Space Mono (400 and 700), like the hero.
- Colours: background `#0b0b0b`, text `#ededea`, muted `#8a8a86`, hairlines `#2a2a2a`, photo tiles `#151515`. A small red rec dot `#e23b3b`. One accent: cork purple `#8b3fc0`, used only on things you can click (hover on links and buttons, "join", "more about cork"). No gradients, shadows or rounded corners anywhere else.
- Photos in black and white (`filter: grayscale(1)`), with a camera look on top: thin horizontal scanlines (`repeating-linear-gradient` of 1px dark lines every 3px) and a soft dark vignette at the edges, drawn with an `::after` overlay.
- Small numbers like the hero: `01 shop 02 team …` in the menu and `01`, `02` before the product names, as small grey superscript.

## Page structure, top to bottom

1. **Header**, dark: top line with a blinking red dot and `rec` on the left, the white cork logo in the middle (120px wide) and a running timecode `hh:mm:ss:ff` on the right that ticks like the hero's (25 frames a second; it stands still with `prefers-reduced-motion`). Second line: the numbered menu on the left (current page underlined) and `cart (0)` on the right with the real cart count. Below 900px the menu becomes `menu`, which opens the existing mobile menu.
2. **Ticker**: a thin line between two hairlines, grey 12px text scrolling slowly and endlessly: `pre order open · 25 pieces per style · ships before 24 december · shipping included · made in uppsala ·`. It stops with `prefers-reduced-motion`.
3. **Every section below is a clip**: four white corner marks (2px L-shapes, about 80px by 120px on desktop, smaller on mobile) at the section's corners, and a top line inside it with a red dot and `rec · clip 01` on the left and a fixed timecode on the right (`00:00:04:12`, `00:00:31:07`, `00:01:12:20`, `00:02:05:03`, `00:02:48:16`, `00:03:20:16`). Generous padding inside each clip and about 28px between clips.
4. **Clip 01, intro**: two columns. Left a small grey crumb `home / shop` and the heading `cork 3 collection` (Space Mono 700, clamp 30–64px, tight). Right the existing intro text. Under it a hairline and a line: `snowpants & puffy jacket` left, `2 pieces · pre order · coming soon` right, both 12px grey.
5. **Clip 02, products**: two columns (one on mobile). Each product:
   - A 4:5 tile with the product shot filling it and the camera look. On hover or keyboard focus, crossfade (0.35s) to a worn photo: the pants to the worn fit photo, the puffy to the model photo.
   - Two tags top left: `pre order` (light box, dark text) and `25 pieces` (outlined).
   - One line under the photo: small grey `01` / `02`, the name in bold, a dotted line filling the space, then the real price (`145 usd`, `290 usd`).
   - A grey note: `c3—01 · snowpants · cargo + zip pockets` / `c3—02 · puffy jacket · mascot front`.
   - The real sizes as 40px outlined squares, and on the right an outlined `buy now →` button, 44px high, that fills purple on hover and goes to the product page like today.
6. **Clip 03, worn**: four photos with the camera look and grey captions `fig. 01 — full fit`, `fig. 02 — pants, worn`, `fig. 03 — cargo pocket`, `fig. 04 — puffy, back` (one wide and three narrow on desktop; the wide one on top and three in a row on mobile).
7. **Clip 04, history**: left a grey `history`, the heading `not made to fit in.`, the existing three paragraphs (first light, the other two grey) and `more about cork →` in purple. Right the three existing history photos side by side with the camera look, the middle one set lower, each with a small grey caption.
8. **Clip 05, shipping & returns**: the heading and a numbered list with a light line above it and hairlines between rows: grey number, bold title, the existing text. Rows: limited runs, ships before 24 december, free returns & size exchange, 1 year rip free guarantee.
9. **Clip 06, pre order**: left grey `made in small numbers`, heading `pre order, then we make it.` and the existing text. Right `join the list` and an email field with only a light bottom line and a purple `join →`, hooked up to the existing mailing list signup.
10. **Footer**: a hairline above, the white logo and the existing short description, the existing link columns with small grey headings, then a bottom row: `© 2026 cork`, `pre orders are open`, `cork · run by florian mohr · uppsala, sweden · corksvc@gmail.com`.

## Rules

- Mobile first. At 390px nothing may scroll sideways, tap targets are at least 44px and every section stacks to one column.
- Headings use `text-wrap: balance` so no single word sits alone on the last line.
- Keep the page title, meta description, structured data and image alt texts (in lower case).
- Visible keyboard focus in purple.
- Do not change the product pages, checkout, cart or any other page in this step.
