# Section library: shared brief for all research agents

## Goal
Build a library of beautiful, real website sections for the new site of **Frituur De Ketel** (Lochristi, Belgium). A UI agent will later build the site only from sections in this library. Every section therefore needs a unique ID that everyone uses: the designer, the testers and the UI agent.

Think like a senior UI/UX designer. Quality and taste count, not quantity. Choose only sections that are genuinely well designed: layout, typography, rhythm, image treatment, how the CTA is placed, and how they behave on mobile.

## About De Ketel (for judging fit)
- A local frituur. Fresh fries, artisan croquettes, homemade stew (stoofvlees), Irish burgers, vegetarian options.
- Takeaway. Ordering happens externally on Unipage; the site only links to it.
- Logo: a round black-and-white stamp, "De Ketel · Anno 2017 · Gevaarlijk lekker". There's a strong studio series of burger photos on yellow and green.
- The visitor is a local on a phone who wants to know: is it open, what's on the menu, what does it cost, where do I order, where is it.
- See ../design-inspiratie.md for the directions already explored (A poster/street food, B stamp and heritage, C warm and local).

## Where to look
**Any industry.** The layout matters, not the sector: a hairdresser, renovation firm, bakery, architect, brand or studio is fine. Use:
- Awwwards (SOTD/HM/Nominees, filter by section)
- Godly
- Land-book
- Siteinspire
- Lapa Ninja
- One Page Love
- Minimal Gallery
- Httpster
- Dribbble
- Behance
- Pinterest
- SaaSframe / Footer.design / Navbar Gallery and other section-specific galleries

Prefer real, live sites, and capture the section yourself from the live site. Dribbble, Behance and Pinterest shots are allowed: mark them as `"concept": true` and save the image from the shot page. If a platform blocks you, move on to another one. Don't invent sites or awards; check the award on the award page itself.

## Avoid
Generic AI-template sections: three icon cards in a row, pill/chip rows, centred "Why choose us" with stock icons, "photo strip" fillers, or a bland gradient hero. A section must have a clear design idea.

## How many
Your type(s) are given in your task. For each type: **8–12 candidates**, varied in approach (not 10 versions of the same idea). Include at least 2 from outside the food sector.

## Capture
- Use Python Playwright (installed). Run Python with `-I`, and keep your scripts in your own scratch folder, not in this project.
- Take a screenshot of **only that section** (element screenshot or a clip). Do desktop at 1440 wide; add mobile at 390 wide when the section's mobile version is interesting.
- Close cookie banners first.
- Save as JPG, quality around 80, max 1600 px wide:
  - `img/<ID>-d.jpg` for desktop;
  - `img/<ID>-m.jpg` for mobile.
- Look at every image yourself before you keep it. Throw away broken or cookie-covered captures.

## IDs
`<TYPE>-<NN>`, e.g. `HERO-01`, `FOOTER-07`. Use only the TYPE codes assigned to you, and number from 01.

## Output
Write **one JSON file per type**: `data/<TYPE>.json`, an array of objects:

```json
{
  "id": "HERO-01",
  "type": "HERO",
  "name": "Short descriptive name, 2-5 words (e.g. 'Stempel over volle foto')",
  "site": "Site name",
  "url": "https://exact-page-url",
  "platform": "Awwwards SOTD 2026-03-12 | Godly | Dribbble shot | ...",
  "award_url": "https://... or null",
  "concept": false,
  "industry": "bakery",
  "images": ["img/HERO-01-d.jpg", "img/HERO-01-m.jpg"],
  "what_works": ["3-5 concrete, specific points a designer recognises"],
  "fit_ketel": 4,
  "fit_why": "Why it suits (or doesn't quite suit) De Ketel",
  "adapt": "Concretely how this would look with De Ketel's content",
  "watch_out": "Risks or what not to copy",
  "tags": ["typografisch", "foto-groot", "asymmetrisch", "sticky", "..."]
}
```

Write the text fields in **Dutch**. `fit_ketel` is 1–5. Mark your 2–3 strongest per type with the tag `"topkeuze"`.

Don't create any HTML. A separate step compiles everything into a filterable overview.
