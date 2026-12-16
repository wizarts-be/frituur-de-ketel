# Plan v2, Frituur De Ketel (for approval before building)

Nothing has been built or rendered yet. Assets that are ready: web images, the cleaned logo (traced SVG, no artefact), fonts, and a draft build script.

Thumbnails are relative to the project root: `research/sectiebibliotheek/img/<ID>-d.jpg` (desktop) or `-m.jpg` (mobile).

## Direction

- **Idea:** "Gevaarlijk lekker" is shown, not said. The client's own studio shot of a burger with a knife in it stands in front of the slogan. The site works like the studio backdrop of that photo series: whole sections in the studio yellow and the studio green, with the food standing on them.
- **Type:** Besley (a heavy Clarendon-style serif, like Belgian shop signs and old frituur lettering) for headlines and prices, set big and tight. Schibsted Grotesk for text and UI. Sentence case. No condensed caps, no labels above headings.
- **Colour:** studio yellow #E6B90A and studio green #36BE56, sampled from the photos and always used as full-width fields, never side by side in one component. Ink #15120E and white for reading. Square corners. No cards, boxes, stickers, stamps, tickets, polaroids or tilted elements.
- **Photography:** only the client's own photos, run full-bleed with no side margins. Text and photos sit close to the edge (16 to 32 px gutter). Left out: the facade photo (an Instagram screenshot of a third party) and the photo with the logo pasted over it.
- **Logo:** traced to a clean SVG. The script wordmark "De Ketel" goes in the slim nav and very large in the footer. The round stamp is not used as decoration.
- **Motion (CSS and a small observer, respects reduced motion):** the hero settles once on load (the photo eases from 1.035 to 1, the knife-and-burger layer drops 10 px; everything is visible from the first frame). The inline photos in the USP sentence open up when the sentence scrolls into view. The specialities' photos uncover upward once. Menu-index rows fill yellow on hover or focus and swap the preview photo. No scroll-jacking, no pinning, no cursor effects.

## All pages

| Block | ID | Thumbnail | How it looks, and why |
|---|---|---|---|
| Nav (sticky) | HEADER-08 (The Hoxton) | `HEADER-08-d.jpg`, `HEADER-08-m.jpg` | A solid ink bar, 56 px tall (52 on mobile), sticky. On the left: the white script wordmark and Kaart, Praktisch, Allergenen. On the right: the status as plain text ("Open tot 21u", or "Gesloten, maandag vanaf 12u"; no dot), then "Bestel online" as a yellow corner block flush right at full bar height. On home, that block only appears once you scroll past the hero, so the first screen has a single order button. Hotel-grade restraint: thin, quiet, one colour accent. |
| Mobile bar | MOBILEBAR-01 (Bavet) | `MOBILEBAR-01-m.jpg` | A full-width ink strip at the bottom (not a floating pill). The status in text on the left, then "Bel" and "Bestel online" (yellow, widest). It answers the brief's "Order and Call always reachable"; Kaart sits in the top bar. |
| Footer | FOOTER-04 (Burrito Madre) | `FOOTER-04-d.jpg` | An ink field. At the top, four clear groups with no labels needed: the address (links to the route), the phone number (tel link), the hours in words, and the page links. Below them, the script wordmark "De Ketel" across the full width in yellow. Then one small line: © 2026, the price date, Privacy. Clear and branded, with no tiny cramped rows. |

## Home

| Block | ID | Thumbnail | How it looks, and why |
|---|---|---|---|
| Hero | HERO-02 (Burger & Beyond), with the type-behind-subject layer from USP-12 (Burrito Madre) | `HERO-02-d.jpg`, `USP-12-d.jpg` | The yellow studio photo of the burger with a knife, full-bleed. "Gevaarlijk lekker." runs in Besley 900 at about 15vw across the photo, and the knife and burger stand in front of the letters (a cut-out layer of the same photo), so the knife cuts through "lekker.". Bottom left: one factual sentence ("Frituur in Lochristi. Bestel online en haal af aan Dorp-Oost 42."), today's status in words, the single "Bestel online" button and a text link to the menu. On mobile the slogan sits on two lines above the burger with the knife through it. It is the brand's own photo and slogan made into one image, which no competitor could copy. |
| USPs | STORY-08 (Tacaloa, a sentence with photos inside it) | `STORY-08-d.jpg` | A white field with one big Besley sentence, left-aligned, about 60 px on desktop. Small photos of the real food sit inside the words: "Verse friet [photo] in vier maten, van € 3,40 tot € 5,20. Stoofvlees van varkenswangetjes. Een Ierse burger [photo] met een mes erin. Kroketjes van verse aardappelen aan € 0,70 per stuk. En 31 sauzen [photo] om in te dippen." It ends with "In Lochristi sinds 2017. Team De Ketel." Every USP has a price or fact behind it, and they read as one confident statement, with no labels or cards. It is the quiet beat after the loud hero. |
| Specialities ("Van het huis") | PRODUCT-02 (Thunderbuns, tall photo columns) | `PRODUCT-02-d.jpg` | A studio-green field running edge to edge. "Van het huis" is set big, then three tall photo columns of unequal width (5, 4 and 3 of 12 columns): Ketelbekske € 14,50, Ketelburger plaat € 10,50, Schotel beenham € 17,80. Each column has its name in large Besley above the photo, and the composition and price below. Each column links to that dish on the menu. On mobile they become a horizontal swipe strip at 80% width, so you can see there is more. This replaces the empty stamp row with rich, appetising photos at full size. |
| Menu entry | MENU-01 (Hagi's, big title plus lined list) | `MENU-01-d.jpg` | A white field. "De kaart" huge in Besley, with one line: "236 producten, met wat erin zit. Prijzen van 16 december 2026." Below it, an index of the 9 sections as large rows: the name in Besley, a short line on what is in it, and "vanaf € x" on the right. The last row, in the same form, is "Allergenen: per product". On desktop a preview photo sits on the right and swaps on hover or focus. Each row is one tap target. Typographic, calm and scannable, like a printed menu cover. |
| Practical info | INFO-08 (Kunsthal Rotterdam, strict lists), with the hours table from FOOTER-07 | `INFO-08-d.jpg`, `FOOTER-07-d.jpg` | Split edge to edge. On the left, a full-bleed photo of the counter with the logo on the black wall. On the right, a yellow field with the status as a big headline ("Vandaag open tot 21u.") and the note "Nieuw sinds december: open op maandag en dinsdag". Then two columns: the hours per day with today in bold, and the address with the route link, the phone and a link to Praktisch. These are the answers people come for, in large, clear type. |

## Menu (kaart)

| Block | ID | Thumbnail | How it looks, and why |
|---|---|---|---|
| Page head | MENU-01 | `MENU-01-d.jpg` | A short, clean head: "De kaart" in Besley at the left edge, plus one line ("Prijzen van 16 december 2026. Bij elk product staat wat erin zit."). No explanation block, no button: the food starts within the first screen. |
| Section bar | MENU-03 (Tacos Aquí category bar) | `MENU-03-d.jpg`, `MENU-03-m.jpg` | A slim bar (48 px), sticky under the nav, with the nine sections as text links in Besley. The current section has a yellow block behind it. On mobile it scrolls sideways and keeps the active section in view. It replaces v1's boxed grid and slide-up panel. |
| Menu | MENU-03 (dotted leaders, specials in their own column), with ALLERGEN-01 (sweetgreen "Bevat" line) and MENU-02 (St. JOHN name lists for sauces and drinks) | `MENU-03-d.jpg`, `ALLERGEN-01-d.jpg`, `MENU-02-d.jpg` | Each section opens with its title in big Besley, one line, and a real photo: a left column on desktop, a full-bleed photo on mobile. Items have the name, a dotted leader and the price in Besley; the description and "Bevat …" go underneath. Missing data reads "Allergenen niet gekend, vraag het ons." in a warning colour, never a blank. The friet sizes show as a scale, with the type growing from mini to groot. Sauces are grouped by price as name lists. |

## Praktisch

| Block | ID | Thumbnail | How it looks, and why |
|---|---|---|---|
| Page head | INFO-08 | `INFO-08-d.jpg` | "Uren en adres" in Besley, plus one line with the address and the phone number. The same clean head as the menu. |
| Now and hours | INFO-08 + FOOTER-07 | `FOOTER-07-d.jpg` | The status as a big headline, the note about the new hours, and the week as a large table with today highlighted. This is the main question, answered first. |
| Afhalen, route, bellen | INFO-08 | `INFO-08-d.jpg` | Three columns of strict lists: the pickup rules from Unipage, the address in large type linking to the route, and the phone number in large type. |
| Photo | INFO-06 (Tacos Aquí full-bleed location photo) | `INFO-06-d.jpg` | The counter photo across the full width, as a breathing moment. It is the real place, not a terrace that still needs confirming. |
| Other info | INFO-08 | `INFO-08-d.jpg` | Delivery, gift voucher, parking and terrace, and exceptional closures, in small columns. Honest about what is not confirmed yet. |

## Allergenen

| Block | ID | Thumbnail | How it looks, and why |
|---|---|---|---|
| Page head | MENU-01 | `MENU-01-d.jpg` | "Allergenen" plus "Twijfel je? Bel 0477 94 31 16 voor je bestelt." |
| What you need to know | FAQ-04 (Pizza Pilgrims, short FAQ) | `FAQ-04-d.jpg` | Three real questions as plain question sentences, each with a short answer, open in a row (no accordion, no boxes): "Bakken jullie glutenvrij of vegan apart?", "Wat betekent 'niet gekend'?", "Kloppen deze gegevens altijd?". This replaces v1's "X + Y" triad and the dark card. |
| Allergen filter | ALLERGEN-02 (allergen picker), with ALLERGEN-01 | `ALLERGEN-02-d.jpg`, `ALLERGEN-01-d.jpg` | "Wat vermijd je?" with the 14 allergens as toggle buttons. These are real filters, the one place toggles are allowed. Products that contain a chosen allergen get struck through. Products without data get a clear "niet gekend, vraag het ons", so they are never shown as safe. The list follows the menu sections, in plain lines without frames. |
| Per diet | FAQ-03 (Fly By Jing editorial text), with ALLERGEN-01 | `FAQ-03-d.jpg` | Four text columns with no frames: Zonder gluten, Vegetarisch, Vegan, Halal. Each opens with its warning sentence in bold, then the products. Nothing is claimed as safe. |

## Privacy and 404

| Block | ID | Thumbnail | How it looks, and why |
|---|---|---|---|
| Privacy text | MENU-02 (St. JOHN, a narrow column like print) | `MENU-02-d.jpg` | A narrow, calm column with short headings. No label under the H1; the "concept" note moves to KEUZES.md. |
| 404 | HERO-10 (Lune, the headline as the action) | `HERO-10-d.jpg` | "Deze pagina staat niet op de kaart." in big Besley, plus four links: kaart, uren, allergenen, bestel online. |

## Explicitly not used

USP-01 labels, PRODUCT-04 stamps, ALLERGEN-03 tiles, and any sticker, stamp, ticket, polaroid or label format. No tilted elements, no bordered boxes, and no eyebrows. The "Bronnen" tab in the UI is removed; sources show only with `?bronnen=1` for review.
