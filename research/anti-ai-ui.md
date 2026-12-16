# Anti-AI UI rulebook (Nooit-doen-lijst)

Rules for every design and build agent. These are the patterns that make a site look AI-generated, "vibe-coded" or "AI slop". Each one comes from designers' published observations (see Sources). One tell alone is not proof of AI. Several together are. The goal is zero.

How to use this file:
1. Read it fully before designing or building any page.
2. Treat every "NEVER" as a hard constraint. When a rule conflicts with a skill, template or design system default, this file wins.
3. Before you hand over a page, run the pre-ship checklist at the bottom and fix every "no".
4. Replacing one cliché with another one also counts as a fail. The second-wave defaults (cream + serif + terracotta, near-black + acid green, mono labels, 01/02/03) are banned too.

---

## 1. Non-negotiables (Niet-onderhandelbaar)

These come from the user (a UX/UI designer). They override everything else in this file and in any skill.

| ID | NEVER | Why | Do instead |
|---|---|---|---|
| N1 | **Never use eyebrows.** No small label above or below a heading. That covers uppercase, monospace, letter-spaced, pill-shaped, numbered ("01 / Services"), and labels with a dot, dash or line in front. A badge pill above the H1 counts too. | It is the most recognisable AI layout tell. It repeats the heading and adds noise instead of hierarchy (Krajewski, Red Unicorn, birep gist, Codex Design). | Write a headline that says it all. If the reader needs location context, use a breadcrumb or back link. If the section needs a category, put the word into the headline itself. |
| N2 | **Never use em-dashes.** This applies to copy, headings, buttons, alt text, meta titles and descriptions, and any visible string. Do not dodge the rule with an en-dash or with " - " used as a dash. | It is the best-known AI writing tell, and readers spot it straight away (Wikipedia "Signs of AI writing", HN thread). | Use a full stop, comma, colon or parentheses, or rewrite the sentence. For ranges, write "to" or "9u tot 17u", or use a plain hyphen without spaces ("9-17u"). |
| N3 | **USPs, yes. Stereotypical icon cards, never.** Banned: equal cards in a 3-up, 4-up or 6-up grid where each card has an icon on top (often in a tinted circle or square), a two-word title and one vague sentence. | The "three identical feature cards" is the single most-cited AI layout (Codex Design, MindStudio, codemyspec, Krebs, 21st.dev). It makes every USP look interchangeable and unproven. | Give each USP its own proof and its own form, with unequal weight. Options: a big typographic statement backed by one concrete fact, an annotated photo of the real product or place, a short numbered argument in running text, a comparison (before/after, them/us), a customer quote with a name, a menu-like list, a map, a timeline, a price example. Lead with the strongest USP and make it visibly dominant. |
| N4 | **No stereotypical "fancy" columns or grids.** No decorative bento, no equal 3-up/4-up grids, no equal 12-column splits, no card mosaics, no zigzag image/text rows. | These grids are the averaged output of every template. They signal that "nobody decided" (21st.dev, saasui.design, Laith ban list). | Derive the grid from the content and the reference research. Use asymmetry, but only with a reason (one dominant element, secondary elements compact). Mix full-width moments, narrow text columns and offset images. Every section should look like it was designed for this business only. |
| N5 | **Never design a layout without real reference research.** | Models drift towards the statistical mean of the web. Vague prompts produce sameness (Anthropic, Fountain Institute, codemyspec). | Every section must trace back to at least one real, human-made reference from the project's reference research (e.g. a section library with IDs such as HERO-04). The research as a whole must include examples from the client's sector and from outside it. Write down per section which reference you used and what you are borrowing (ratio, rhythm, type system, image treatment, never assets or copy) in the project's research file. If there is no reference research, stop and do it first. |

---

## 2. Banned stereotypical layouts (Verboden standaardlayouts)

Never build any of these. Only use one if the user explicitly asks for that exact pattern.

| ID | Banned layout | Seen in |
|---|---|---|
| B1 | Centred hero: badge/pill above the H1 + gradient or italic-accent headline + subline that restates the headline + two equal buttons (+ glowing product mockup behind it). | Krebs, codemyspec, 21st.dev, MindStudio |
| B2 | The three-up (or four-up, six-up) icon feature grid: icon on top, two-word title, one sentence, equal cards. | Codex Design, MindStudio, Krebs, codemyspec |
| B3 | A bento grid used as decoration (mixed-size rounded tiles holding icons, tiny charts or glass cards). | ebaqdesign (via search), 21st.dev |
| B4 | The "Trusted by" logo cloud: a row or marquee of greyscale logos, especially logos that aren't real customers. | 21st.dev, Codex Design |
| B5 | Stat rows / stat banners: "10k+ users / 99% uptime / 24/7 support / 5★", round numbers with no source. | Krebs, Laith ban list, Codex Design |
| B6 | Alternating zigzag rows: image left/text right, then flipped, repeated 3+ times. | User; also the "uniform rhythm" tell in Codex Design |
| B7 | Three pricing tiers with the middle one scaled up and labelled "Most popular" / "Recommended". | User; also the codemyspec section-order template |
| B8 | The default page ending: FAQ accordion + gradient CTA band ("Ready to get started?") + 4-column footer. | codemyspec (section order), Laith ban list (four equal footer columns) |
| B9 | Default section order: Hero > features grid > social proof > pricing > FAQ > footer. | codemyspec |
| B10 | "How it works" in 1-2-3 numbered steps when the order isn't real or important. | Krebs, Codex Design |
| B11 | Three equal testimonial cards (avatar, name, 5 stars, generic praise), or an anonymous testimonial carousel. | Laith ban list, Codex Design |
| B12 | Glassmorphism panels (frosted, blurred, translucent cards). | Krebs, Codex Design, Laith ban list |
| B13 | Purple/indigo/violet or purple-to-blue gradients (backgrounds, buttons, text). | Fountain Institute, Anthropic, Adam Wathan, Krebs |
| B14 | Blurred gradient blobs, aurora backgrounds, floating abstract shapes. | birep gist, Kartalio, Laith ban list |
| B15 | A dark hero with a green wireframe, particle or grid "topography" on near-black. | Framer community (via search), HN thread |
| B16 | Sparkle (✨), rocket, bolt or lightbulb icons, especially as a symbol for "smart"/"AI". | Codex Design, birep gist, Kartalio |
| B17 | "Built for X", "The AI copilot for X", "X, reimagined", "Your all-in-one X" headlines. | User; ebaqdesign (via search) |
| B18 | A chat window or fake dashboard as the hero visual. | ebaqdesign (via search), 21st.dev |
| B19 | Card-inception dashboards: sidebar + row of 4 KPI cards + cards inside cards, reused for every screen. | saasui.design, birep gist |
| B20 | The "tasteful AI" second wave: oatmeal/cream background + editorial serif headline + mono labels + terracotta or sage accent. | birep gist, Codex Design, Kartalio, codemyspec |
| B21 | Near-black page with one acid accent (neon green, vermilion) and glows. | Codex Design, Fountain Institute |
| B22 | A sans hero headline with one italic serif accent word ("Design that *feels* human"). | Krebs |
| B23 | Split hero: text left, a product screenshot, phone or laptop mockup right (often tilted or in a rounded browser frame), with small floating UI cards stuck around it (a notification, a "+32%" stat chip, an avatar stack, a star rating). **Why:** the floating chips are invented proof and turn the product into a prop. **Do instead:** show one real, readable piece of the product or the real place, at full size, with at most one or two callouts that point at something true. | Lovart ("one or two callouts max"), Calvin Maighan, Superdesign (added 2026-12-16) |
| B24 | The hero image inset in a big rounded frame with a margin around it, floating on the page background. **Why:** reads as a template unless the design system really owns that shape. **Do instead:** let the hero photo run full-bleed, or crop it hard into a shape that comes from the brand. | Calvin Maighan (added 2026-12-16) |
| B25 | The overloaded hero: headline plus stats, logo strip, avatar stack with "Loved by 2,000+", 5 stars and a mini testimonial, all crammed into the first viewport. **Why:** "agents stuff stats, logos, and testimonials into the hero because a full screen looks finished in a demo". **Do instead:** one headline, one supporting sentence, one CTA group, one dominant visual. Proof gets its own section. | Calvin Maighan, Performative-UI (Vincent Tran) (added 2026-12-16) |
| B26 | A fake terminal, code editor or IDE window (three red/yellow/green dots, mono text typing itself) as hero or section visual. **Why:** "terminal chic without readable content is cosplay"; it performs technicality instead of showing the product. **Do instead:** show the real output the customer gets. Use a code block only on a developer product, with real, copyable code. | Sailop (#11), Lovart, Performative-UI (added 2026-12-16) |
| B27 | A headline with a rotating, typewriter or "word roll" word ("Built for [designers / teams / founders]"), or a prompt-box hero with a fake typed request. **Why:** it "implies breadth without forcing the page to choose one use case" and makes every product look like a chat box. **Do instead:** choose the one audience and write one static headline for it. | Performative-UI (added 2026-12-16) |
| B28 | The floating pill navbar: a rounded, blurred (backdrop-filter) bar hovering over the content that shrinks on scroll, often with a "New" pill, a GitHub star counter or a glowing CTA inside it. **Why:** it is the stock component of every AI builder and component library; with many sections it hides the navigation rather than presenting it. **Do instead:** derive the header from the site's real navigation needs (number of items, phone number, opening hours, language switch). A plain, solid header is fine. | Upstate Web Co. ("sticky nav with a backdrop blur"), Superdesign library note, Tildes thread (star counter) (added 2026-12-16) |
| B29 | The "problem / solution" two-column: a list of pains with red crosses on the left, the same list rewritten as gains with green checks on the right. **Why:** AI describes the problem generically, and the mirrored lists add no information. **Do instead:** tell one concrete before/after situation in the customer's own words (from reviews, calls, e-mails). | User; Kerry Dixon on AI problem sections (via search) (added 2026-12-16) |
| B30 | The "us vs. them" comparison table where every row is a green check for us and a red cross for an unnamed "Others" or "Traditional agencies". **Why:** a comparison nobody could lose is not a comparison, and readers know it. **Do instead:** if a comparison helps, name the real alternative and show real trade-offs, including the rows where you lose. (This does not forbid the honest comparisons N3 recommends.) | User; Swipe Pages on fair comparison tables (via search) (added 2026-12-16) |
| B31 | Pricing tiers named "Starter / Pro / Enterprise" (or "Basic / Plus / Premium") with long, equal checkmark lists and a monthly/yearly pill toggle with "Save 20%". **Why:** the names and the toggle are copied whether or not the business sells subscriptions. **Do instead:** show prices the way this business really sells (a menu, a price list, a price example, a calculator, "from" prices with what changes the price). | Honello, Sailop (#8), Sahil Kargutkar checklist (added 2026-12-16) |
| B32 | The testimonial wall or slider: a masonry wall or a double-row marquee of many short tweet-style quote cards, or a slider with dots, round avatar, first name + initial and 5 stars. **Why:** volume and motion stand in for credibility; "one real quote beats five fake ones". **Do instead:** one or two long, specific quotes with full name, context and the result, placed next to the claim they prove. | Sailop (#9), Sahil Kargutkar checklist, Brafton (added 2026-12-16) |
| B33 | The team grid: equal cards with round cut-out portraits, name, job title, one line of bio and a row of LinkedIn/X/Instagram icons under every person. **Why:** it is the template team block, and the social icons usually lead nowhere. With a one-person business it invents a team. **Do instead:** real photos of real people at work, in a layout that fits the team size (one owner gets one portrait and a story). Leave out social links that aren't used. | User; Sailop (#18), template galleries (via search) (added 2026-12-16) |
| B34 | The "Our story" vertical timeline: a thin line with dots and year labels ("2015 Founded", "2019 Expanded", "2024 Today"), alternating left and right. **Why:** it gives every company the same shape of history and usually holds filler milestones. **Do instead:** tell the one moment that explains why the business is the way it is, with a real photo or document from that time. Use a timeline only when the dates matter to the visitor. | User (added 2026-12-16) |
| B35 | The about block: rounded image left with a floating "15+ years of experience" badge over its corner, text right with three or four green-check bullets and a signature or "Learn more" button. **Why:** it is a stock template block in every AI site builder; the badge is a stat chip in disguise. **Do instead:** write the about section as a story with one real detail per paragraph and one honest photo. | User (added 2026-12-16) |
| B36 | Sticky-scroll feature tabs: a pinned section with a list of tabs on one side and a swapping image on the other that advances as you scroll. **Why:** scroll hijacking was the most common problem in the YC review of vibe-coded sites ("And now we're scroll-jacked"). **Do instead:** let the page scroll normally and show each feature in place, or use real tabs the user clicks. | SEJ (Roger Montti on Aaron Epstein and Raphael Schaad), User (added 2026-12-16) |
| B37 | The newsletter or waitlist band: a tinted rounded box above the footer with "Stay in the loop", one email field and a "Subscribe" button. **Why:** "a waitlist form is not traction"; it is added because pages usually have one, even when there is no newsletter. **Do instead:** only offer a sign-up that exists, say what people get and how often, and put it where the interest is. | Performative-UI (added 2026-12-16) |
| B38 | The contact section: form on one side, three cards on the other (phone, e-mail, address, each with an icon in a tinted circle), plus a generic map embed. **Why:** the visitor's real question (can I call now, where do I park, when are you open) is buried under card chrome. **Do instead:** lead with the contact detail people need most as plain, large text (click-to-call number, hours, address with route), then a short form. | User; CrazyEgg (missing location signals on local pages) (added 2026-12-16) |
| B39 | The blog card grid: equal 3-up cards with image on top, category pill, date, title, two-line excerpt and "Read more →". **Why:** the same centred heading + subheading + card grid rhythm repeats in every section of AI sites. **Do instead:** design the list from the content: a featured article larger, the rest as a plain list with dates, or no blog section at all if there are no posts. | Honello, User (added 2026-12-16) |
| B40 | The gallery as a uniform grid or masonry of rounded thumbnails that zoom on hover with a dark overlay and caption. **Why:** every photo gets the same weight, so nothing is shown off. **Do instead:** edit hard: pick a few photos, vary their sizes by importance, and caption them with real information. | User (added 2026-12-16) |
| B41 | The default 404: a giant "404" numeral, "Oops! Looks like you're lost" and one "Go home" button, or the framework's stock not-found page. **Why:** v0 and Next.js ship the stock page by default, and the "Oops" version is the template. **Do instead:** say plainly what went wrong and offer the 3 or 4 pages people most likely wanted (and search if the site has it), in the brand's own voice. | Sailop (#15), Dorik and RapidDevelopers on v0 404s (via search) (added 2026-12-16) |
| B42 | The stock empty state: a centred line icon or illustration, "No items yet" and one button. In AI products, a centred prompt box with generic placeholder text and suggestion chips. **Why:** it is identical in every generated app and doesn't teach the next step. **Do instead:** show what this screen will look like when used (a worked example), offer the first action as a verb, and state limits. | Sahil Kargutkar checklist, uxdesign.cc "The death of the empty state" (via search) (added 2026-12-16) |
| B43 | The stock auth screen: a centred card on a gradient or blob background with logo, "Welcome back", Google/GitHub buttons, an "or continue with" divider and marketing slogans around it. **Why:** "login screens with seven slogans" is a listed LLM UI smell. **Do instead:** a plain, fast form with only the sign-in methods this product supports and no marketing copy. | birep gist, User (added 2026-12-16) |
| B44 | The KPI tile: big number, a green or red "+12.5% vs last month" pill and a sparkline, repeated four times across the top of every dashboard. **Why:** raw numbers without target, benchmark or meaning; copied tiles with different formulas. **Do instead:** show the few numbers that drive a decision, each with its target or comparison and what to do when it is off. | BI textbook ch. 15.7, The Data School, Panintelligence (via search) (added 2026-12-16) |
| B45 | The "everything" dashboard: 20 to 30 panels covering every metric, or small charts tiled as decorative background. **Why:** "dashboards with 30 panels covering every metric" hide the one thing that needs attention. **Do instead:** start from the user's question per screen; show exceptions first and put the rest one click away. | Sahil Kargutkar checklist, Kosta Canatselis (added 2026-12-16) |
| B46 | The mobile layout that is the desktop page stacked into one column: every card full width, the same desktop padding, the hero image scaled down, grids turned into long scrolls. **Why:** agents check only the wide breakpoint. **Do instead:** design the 390px layout as its own composition: cut, reorder and resize for the thumb and the small screen. | PromptsRush, Calvin Maighan, Sahil Kargutkar checklist (added 2026-12-16) |
| B47 | App screens with a hamburger menu as main navigation, or a tab bar with six or more icons, or website-style headers on a phone app ("web in a costume"). **Why:** vague prompts return "hamburger menu, tiny tap targets, a dense row list, a six-icon tab bar". **Do instead:** a bottom tab bar with 3 to 5 sections, platform sheets and pickers, back behaviour where the thumb expects it. | VP0 (Lawrence Arya), Superdesign, uxdesign.cc "Native is a floor, not a ceiling" (via search) (added 2026-12-16) |

---

## 3. NEVER rules by category

### 3.1 Layout and page structure (Layout en paginastructuur)

| ID | NEVER | Why | Do instead |
|---|---|---|---|
| P1 | Never fill every inch of space. | Clutter makes the page hard to scan. "Empty space isn't wasted space." (Krajewski) | Remove before you add. Give the key element room. |
| P2 | Never wrap every block in a card, and never nest cards inside cards. | When everything is a card, the card signal disappears (Fountain Institute, birep gist). | Group with whitespace, proximity and type. Use cards only for bounded, clickable objects. |
| P3 | Never give every section the same height, padding and structure. | Uniform rhythm means no emphasis and no pace (Codex Design, saasui.design). | Vary scale. Plan one dominant moment per page. Use tight spacing within groups and large spacing between them. |
| P4 | Never centre everything. | Centred heroes, cards and footers are harder to scan and have no direction (Codex Design, Laith). | Left-align running text. Centre only short, single items. |
| P5 | Never give equal visual weight to everything on a screen. | With no focal point, users have to hunt (saasui.design). | One primary action and one dominant element per screen. Keep secondary actions quiet. |
| P6 | Never put two hero CTAs of equal weight side by side. | Splits attention (Laith ban list). | One clear primary button. Make the secondary a text link if it is needed at all. |
| P7 | Never repeat the same claim across features, benefits and "why us" sections. | Repeated sections are filler (Codex Design). | One idea, one place. Cut the rest. |
| P8 | Never use number prefixes ("01 / 02 / 03") on sections or items when the order doesn't matter. | It is a second-wave AI tell (Codex Design, Kartalio). | Number only real sequences. |
| P9 | Never use full-height (`h-screen`) heroes on mobile, or full-bleed images that carry no information. | Pushes content below the fold for decoration (Laith). | Size the hero to its content. Show something informative in the first viewport. |
| P10 | Never use one layout template for every screen in an app. | The layout should follow the task, not a default dashboard (saasui.design). | Pick per task: editor, list/detail, guided flow, decision view. |
| P11 | Never let sections drift apart in style (a second blue, a new radius, a different icon style, an off-grid gap like 15px, a section that "looks generated separately"). | Inconsistent visual systems and "palette drift" are listed tells of prompt-by-prompt building (SEJ, VP0). (added 2026-12-16) | Build every section from the same tokens for colour, spacing, radius and type. Review the whole page at once before handover. |
| P12 | Never show every task, control and option on screen at once. | "Everything visible at all times" is a named AI default; it skips progressive disclosure (Kosta Canatselis). NN/g found AI prototypes lack "visual hierarchy or grouping among related elements" (NN/g). (added 2026-12-16) | Reveal information at the step where it is needed. Keep related items visibly grouped and unrelated items apart. |

### 3.2 Components (Componenten)

| ID | NEVER | Why | Do instead |
|---|---|---|---|
| C1 | Never put single-sided coloured borders (left or top accent bars) on cards, callouts or list items. | "The single-sided colored border is the em dash of AI-generated UI" (Krajewski). Designers in Krebs' audit call it "almost as reliable a sign... as em-dashes". | Use emphasis only for priority, status or a required action. Find other ways to add visual interest. |
| C2 | Never use chips, tags or pills unless they have one consistent function. | "Not everything needs to be a chip." Meaningless chips hide the ones that matter (Krajewski). | Use chips only for filters or real status. Show everything else as plain text. |
| C3 | Never use status dots, pulsing dots or badges ("LIVE", "ACTIVE", "VERIFIED", "All systems operational") without a real, changing state. | Fake telemetry looks like data but says nothing (Fountain Institute, birep gist, Krajewski). | Map every indicator to a defined state, or remove it. Show exceptions only. |
| C4 | Never give every element the same radius and the same shadow (`rounded-2xl shadow-lg p-6` everywhere). | Uniform styling flattens hierarchy (Codex Design, codemyspec). | Set radius per element role. Only raised elements get a shadow. |
| C5 | Never ship shadcn/ui or UI kit components untouched. | Default buttons, inputs and shadows are recognisable across thousands of generated apps (saasui.design, Krebs). | Restyle 3 to 4 core components on purpose (radius, weight, focus state, elevation) from the brand. |
| C6 | Never mix several primary button styles or leave button hierarchy unclear. | No visual logic (Laith, Substack/robotsonpayroll). | One primary, one secondary, one tertiary style, used consistently. |
| C7 | Never put hairlines, `<hr>` rules or thin outlined boxes between every block. | "Hairlines everywhere" is a second-wave tell (Codex Design, Laith). | Use dividers only where they separate content meaningfully. |
| C8 | Never put an arrow (→, chevron) in every button and link, and never make every button a rounded-full pill. | "Arrows in almost every button" and "round CTA pills with chevron arrows" are named tells (Racheal James via search, Laith "How to detect AI slop", Sahil Kargutkar checklist). (added 2026-12-16) | Use an arrow only where it means "go to another place". Choose the button shape from the brand. |
| C9 | Never use "fingernail" cards: a curved notch or coloured pill tab sticking out of the top edge of a card. | Listed LLM UI smell (birep gist). (added 2026-12-16) | Put the label in the card's content, or drop it. |
| C10 | Never add a hover lift (translate up + bigger shadow) to cards that are not clickable. | "Every card lifts and casts a shadow on hover, even when it isn't clickable" (Brafton). It promises an action that isn't there. (added 2026-12-16) | Give hover feedback only to elements that do something, and make the whole clickable area obvious. |

### 3.3 Typography (Typografie)

| ID | NEVER | Why | Do instead |
|---|---|---|---|
| T1 | Never use the AI default fonts: Inter, Roboto, Arial, system-ui stack, DM Sans, Open Sans, Manrope, Geist, Geist Mono, Space Grotesk, Playfair Display, Instrument Serif, Fraunces. | These are the faces models reach for (Krajewski, Anthropic, Krebs, Kartalio, HN thread). | Choose type from the brand, sector and references. Pair a distinctive display face with a legible text face, and write down why. |
| T2 | Never use monospace as decoration (labels, numbers, "// comments", "data" styling). | It is fake technicality (birep gist, Kartalio, Codex Design). | Use mono only for actual code or tabular data that needs it. |
| T3 | Never use small uppercase letter-spaced labels or all-caps headings. | It is the eyebrow pattern in another form (Krebs, Krajewski). | Use sentence case and hierarchy from size and weight. |
| T4 | Never use one family at one or two weights with a flat size scale. | Headlines, labels and body blur together (Codex Design, Laith). | Use a clear scale with real contrast in size and weight. |
| T5 | Never set every heading in Title Case. | It is a listed AI tell (Laith ban list). | Use sentence case for headings and buttons (also the Dutch convention). |
| T6 | Never use gradient or rainbow text in headlines. | It is part of the aurora palette (Kartalio, Laith). | Use solid colour. Get emphasis from size, weight or one word in the accent colour. |
| T7 | Never let headlines wrap to 5 or 6 lines, and never set display faces below 24px. | Both are signs nobody checked the layout (Laith). | Tighten the copy or widen the measure. Use display faces only at display sizes. |
| T8 | Never introduce orphan type sizes (a stray 15px or 17px between the scale steps, a fourth body size) or cramped body text. | Generated output adds near-miss sizes and "trends cramped" (VP0). (added 2026-12-16) | Use only the defined type scale, with generous line height for body text. |

### 3.4 Colour (Kleur)

| ID | NEVER | Why | Do instead |
|---|---|---|---|
| K1 | Never use purple/indigo/violet as the default primary (`indigo-500`, `#6366f1`, `indigo-600`). | The "VibeCode Purple". Adam Wathan apologised that Tailwind UI's indigo buttons made AI UIs indigo (Krebs, aibase, codemyspec). | Derive colour from the product, the audience and the brand. Start from one deliberate colour. |
| K2 | Never use neon or high-saturation palettes where everything competes. | Nothing gets priority (Fountain Institute). | One dominant colour, one accent, neutrals. |
| K3 | Never cycle accent colours through blocks (each card or icon in a different palette colour). | The model can't manage a colour budget, so the accents cancel each other out (Fountain Institute). | Treat colour as a shared budget. Decide which elements get accent and why. |
| K4 | Never put gradients on everything, and never default to 135° diagonal gradients. | It is the aurora monoculture (birep gist, Kartalio, Laith). | Use flat colour. Use a gradient only where it means something (for example, a real light source in a photo). |
| K5 | Never default to dark mode, and never use mid-grey body text on dark. | Permanent dark mode + low-contrast grey is a Krebs pattern and fails readability. | Choose light or dark for the brand. Body text must meet WCAG AA (4.5:1). |
| K6 | Never fall back on the second-wave palettes: cream/oatmeal + terracotta/sage, or near-black + one acid accent. | Sidestepping purple produced new defaults (Codex Design, birep gist, codemyspec). | Choose colour from the actual client (their storefront, product, packaging, location, photos). |
| K7 | Never use pastel or low-contrast accents for text. | Fails AA (Laith). | Check every text/background pair for contrast. |
| K8 | Never make dark mode by inverting the light palette. | Models "frequently generate it by inversion", which breaks contrast and flashes white in transitions (VP0, PromptsRush). (added 2026-12-16) | If dark mode is needed, design its surfaces, accents and contrast pairs separately. |

### 3.5 Decoration and effects (Decoratie en effecten)

| ID | NEVER | Why | Do instead |
|---|---|---|---|
| D1 | Never add glows, coloured box-shadows or glow rings under buttons or cards. | "Dark background + glow = premium" is learned noise (Fountain Institute, Krebs). | Build depth with type, contrast and surface levels. |
| D2 | Never use glassmorphism (frosted or translucent panels). | It is a listed CSS tell (Krebs, Codex Design). | Use solid surfaces. |
| D3 | Never add blurred blobs, aurora backgrounds, floating shapes, or particle/wireframe grids. | It is decoration standing in for content (birep gist, Laith, Framer community). | Use a real photo, a real texture from the brand, or nothing. |
| D4 | Never add thin decorative lines, dots or ornaments that carry no meaning. | "Make sure every dot or accent communicates something." (Krajewski) | Remove them. Every mark must have a job. |
| D5 | Never use animated rainbow or gradient borders. | Listed slop (Laith). | Use a plain border only when a border is needed. |
| D6 | Never use wavy, blob or slanted SVG section dividers. | Listed default decoration (Sahil Kargutkar checklist). (added 2026-12-16) | Separate sections with space, a change of surface, or a full-width image. |

### 3.6 Imagery and icons (Beeld en iconen)

| ID | NEVER | Why | Do instead |
|---|---|---|---|
| I1 | Never use emoji as icons, bullets, nav items or heading prefixes. | It skips the decisions a real icon system needs (Fountain Institute, birep gist, HN thread). | Use one consistent icon set, and only where it adds clarity. |
| I2 | Never put icons in tinted circles or squares as feature decoration, and never use sparkles, rockets or bolts. | These are generic placeholders for real visuals (Codex Design). | Show the product, the place or the people. |
| I3 | Never mix icon styles (line, filled, emoji, illustration). | Inconsistency (Laith). | Use one family with one stroke weight. |
| I4 | Never use stock photos, abstract 3D renders, generic illustrations or fake device mockups. | They replace the actual product (Codex Design, 21st.dev, MindStudio). | Use real photos and real screenshots of this client. If there are none yet, mark the spot as a photo to shoot. |
| I5 | Never use placeholder people or brands ("John Doe", "Sarah J.", "Acme", "TechCorp"), fake logos or anonymous testimonials. | Fake proof destroys trust (Laith, Codex Design, 21st.dev). | Use real names, real quotes and real logos, or leave the proof out. |
| I6 | Never ship the default icon set untouched (Lucide or Heroicons at default size and 2px stroke, as installed by shadcn/ui). | Inter, shadcn/ui, Lucide and Tailwind are "the defaults that come before any design decision"; Lucide is "baked into templates, starter kits, AI-generated components" (uxdesign.cc via search, Sailop #25, InfoQ on Hugeicons via search). Tiny, thin icons are part of the AI app look (Jim Nielsen). (added 2026-12-16) | Use fewer icons. Where icons are needed, pick or adjust a set that matches the type (stroke weight, corners, size), or draw the few that matter. |
| I7 | Never use AI-generated images of people, places or products as if they were real (including AI faces for testimonials or the team). | They look "slightly too smooth, slightly too symmetrical", often with garbled text or wrong anatomy, and "AI face generation for testimonials is a trust hazard" (Utsubo, Lovart). (added 2026-12-16) | Use real photography. If it doesn't exist yet, mark the spot as a photo to shoot. |

### 3.7 Copy and microcopy (Tekst en microcopy)

| ID | NEVER | Why | Do instead |
|---|---|---|---|
| W1 | Never add descriptions to things that are clear without them (cards, buttons, nav, helper text that repeats the label). | "Not everything needs an explanation." (Krajewski, HN thread, birep gist) | Cut every line the user doesn't need to act. |
| W2 | Never write value props that would still work with a competitor's name in them. | That is generic copy (21st.dev). Cover-the-logo test. | Make one specific claim with a real number, name, place or date. |
| W3 | Never use round-number stats or claims with no source ("10,000+ happy customers", "100% satisfaction"). | Vague social proof (Laith, Codex Design). | Use exact, verifiable figures, or leave them out. |
| W4 | Never leak build or tech context into the UI ("Built with Astro", "100% client-side", "Not processed yet"). | It is context leakage (birep gist, Kartalio). | Every string should be about the user's task. |
| W5 | Never open with throat-clearing ("Welcome to...", "Ready to...?", "Looking for...?"). | Listed tells (Laith, Microcopy Secrets). | Start with the point. |
| W6 | Never write a subheadline that restates the headline in softer words. | It is the hero formula (MindStudio). | Use the subline for a new fact: price, place, hours, proof. |
| W7 | Never name features with two abstract nouns ("Seamless Integration", "Smart Analytics"). | Listed by codemyspec. | Name what the thing does ("Bestel online, haal af in 10 minuten"). |
| W8 | Never ship lorem ipsum or "Your headline here" placeholder copy. | Laith, Emergent. | Use real content, or flag the gap clearly to the user. |
| W9 | Never hedge claims ("may help you", "can potentially", "designed to help"). | Hedging tries to cover every benefit without taking a position (Utsubo). (added 2026-12-16) | State a clear position, including who it is for and who it isn't for. |
| W10 | Never use the same generic CTA label everywhere ("Get started", "Learn more", "Let's go!") or inflated CTA copy ("We would love to partner with visionary teams like yours"). | Generic and repeated CTA labels are listed tells (Sahil Kargutkar checklist, PromptsRush, Calvin Maighan, hustletoai). (added 2026-12-16) | Name the action and its result ("Bel ons", "Bestel voor 17u"). Use each CTA in at most a few planned places. |
| W11 | Never leave builder or framework leftovers in the page shell: default favicon, tab title like "Vite + React" or "Lovable App", duplicate meta descriptions, no or default share (OG) image, alt text like "image", "Made with" badges, default subdomains. | "Nobody finished the job" (Utsubo, Honello, hustletoai). (added 2026-12-16) | Write a unique title, meta description and alt text per page, make a custom favicon and OG image, and remove every builder badge. |
| W12 | Never write FAQ questions nobody asked (setup questions invented to fill an accordion). | Listed in the Sahil Kargutkar checklist. (added 2026-12-16) | Use real questions from the client's inbox, phone calls or reviews, or leave the FAQ out. |

**Banned words (in any language variant, including Dutch equivalents):**
elevate, unlock, unleash, empower, supercharge, seamless / seamlessly, effortless, revolutionize, transform, reimagine, game-changer, cutting-edge, next-level, innovative, robust, leverage, streamline, boost, delve, tapestry, testament, curated, infused, delight / delightful, crafted / handcrafted (as filler), elevated, journey, ever-changing, landscape, at its core, unparalleled, world-class, best-in-class, one-stop, all-in-one, powerful, intuitive, AI-powered (unless literally true and relevant).
Dutch watch-list: "naadloos", "moeiteloos", "ontgrendel", "til ... naar een hoger niveau", "ontdek de kracht van", "jouw partner in", "tot in de puntjes", "met passie", "zorgeloos".
(Sources: Kartalio, birep gist, Laith, Microcopy Secrets, Wikipedia, codemyspec, Codex Design.)

**Banned structures:**
- "It's not just X, it's Y" / "Not X, but Y" / "More than just X" (negative parallelism).
- Tidy triads everywhere: "Fast. Simple. Reliable." / three adjectives / three benefits by reflex (rule of three).
- "Unlock the power of X" / "Elevate your X" / "Supercharge your X" / "Take your X to the next level".
- "Built for X" / "Designed for X" / "X, reimagined" / "The future of X" / "Reimagine the Future" slogans with nothing behind them.
- "Ready to get started?" / "Ready to X?" CTA openers.
- "Oh-so-[adjective]".
- "Whether you're a X or a Y, ..." audience sweeps.
- Generic mission statements and "Welcome to our platform".
- Superficial -ing tails: "..., ensuring a seamless experience" / "..., highlighting our commitment to quality".
- "Serves as" / "boasts" / "stands as a testament to" instead of "is" / "has".
- Bold-every-other-phrase emphasis, emoji in headings or buttons.
- "In today's fast-paced / digital / ever-changing world" openers (Utsubo, Sahil Kargutkar checklist). (added 2026-12-16)
- Overly upbeat button and success copy: "Let's go!", "You're all set!", "Woohoo!" (hustletoai). (added 2026-12-16)
- Em-dashes (see N2).

### 3.8 Motion (Beweging)

| ID | NEVER | Why | Do instead |
|---|---|---|---|
| M1 | Never use the same fade-up or slide-up on every section or element. | "Fade-in on every section" is a listed tell (Codex Design, Laith). | Animate only where motion explains something (state change, sequence, feedback). |
| M2 | Never animate things continuously with no state purpose (pulsing dots, floating shapes, looping marquees). | Distraction posing as polish (Laith, birep gist). | Make motion respond to the user or to a real process. |
| M3 | Never put parallax on multiple elements. | Laith. | Use one considered scroll effect at most, with a reason. |
| M4 | Never use 600ms+ durations on routine actions, or linear/default `ease`. | Feels sluggish (Laith). | Keep UI transitions short (around 150 to 250ms) with custom easing. |
| M5 | Never animate width/height/top/left. | Janky (Laith). | Animate transform and opacity. Respect `prefers-reduced-motion`. |
| M6 | Never animate numbers counting up from zero. | "Count up stats that animate from zero to a number nobody can source" (Brafton); "a stat counter is not proof" (Performative-UI). (added 2026-12-16) | Show the real number, static, with its source. |
| M7 | Never hide the hero or above-the-fold content behind an entrance animation, and never run below-the-fold animations on page load. | A hero that fades in from opacity 0 delays Largest Contentful Paint (Vishal Solanki); off-screen content animating before you scroll is a listed tell (Brafton). (added 2026-12-16) | Render the first viewport immediately. Animate later content only when it enters the viewport, if at all. |
| M8 | Never hijack scrolling (pinned scroll sequences, scroll-jacked sections, smooth-scroll libraries that change scroll speed) or add cursor-following lights and spotlights. | Scroll hijacking was the most common problem in the YC review of vibe-coded sites; cursor-following lights break expectations (SEJ). (added 2026-12-16) | Leave native scroll alone. Effects must respond to an action the user chose. |
| M9 | Never use shimmer or sweeping-gradient text, on headlines or as a "thinking" loader for any async task. | The shimmer is a chat-app idiom now reused everywhere (Jim Nielsen); a never-ending headline shimmer is a listed tell (Brafton). (added 2026-12-16) | Use a skeleton with the shape of the content, or a plain progress message that says what is happening. |

### 3.9 States and interaction (Staten en interactie)

| ID | NEVER | Why | Do instead |
|---|---|---|---|
| S1 | Never build only the happy path. | Missing empty, loading and error states is a core LLM smell (Emergent, saasui.design). | Design empty states that point to the next step, errors that explain and offer a fix, and skeleton loaders. |
| S2 | Never leave out hover, focus and active states. | Laith. | Every interactive element gets visible states, focus included. |
| S3 | Never make interaction hover-only. | Breaks on touch (Laith). | Everything works with tap and keyboard. |
| S4 | Never build forms with placeholder-only fields, missing `name`/`autocomplete`/`required`, or no inline validation. | In a test, two of five AI-generated contact forms had no labels at all, and none added autocomplete (AgentKit). "Forms with no inline validation" is a listed default (Sahil Kargutkar checklist). (added 2026-12-16) | Visible label on every field, correct input type and keyboard, autocomplete, required marked in text, specific inline errors, and a clear success state. |
| S5 | Never ship dead interactive elements: buttons with no handler, links to `#`, social icons or footer links that lead nowhere, forms that fail silently. | Common in vibe-coded sites (hustletoai, Honello, CrazyEgg "blank buttons with no functional purpose"). (added 2026-12-16) | Click every link and button before handover. Remove anything that has no destination yet. |
| S6 | Never use tap targets below 44 x 44px, or let the mobile keyboard cover the field being typed in. | Listed failures of generated mobile UI (VP0, Sahil Kargutkar checklist). NN/g also flagged "tight icon margins" in AI prototypes. (added 2026-12-16) | Size touch targets for thumbs and test forms on a real phone. |
| S7 | Never let a control move, resize or re-render under the pointer after a click. | "Whack-a-mole" toggles that repaint the screen force users to hunt for the control again (Jim Nielsen). (added 2026-12-16) | Keep controls in place across state changes and avoid layout shift. |
| S8 | Never use a disabled button labelled with an instruction ("Select items to import"). | Listed LLM UI smell (birep gist). (added 2026-12-16) | Keep the action label, and explain what is missing next to it or on click. |

---

## 4. Pre-ship checklist (Controle voor oplevering)

Answer every question for every page. Every answer must be the one in brackets. Fix the page until it is.

1. Is there zero eyebrow text (no small/uppercase/mono/pill/numbered label above or below any heading, and no badge above the H1)? [yes]
2. Does a search for em-dash (U+2014) and en-dash (U+2013) characters in all copy, markup and meta return nothing? [yes]
3. Are the USPs shown in forms specific to this business, with no equal icon cards? [yes]
4. Is there any equal 3-up/4-up grid, decorative bento, zigzag row or card mosaic? [no]
5. Can I name the 3+ real references this layout was derived from, with what was borrowed from each, written in the research file? [yes]
6. Does the page match any banned layout B1 to B47? [no]
7. Does the section order come from this visitor's questions rather than hero > features > proof > pricing > FAQ > CTA > footer? [yes]
8. Does each screen have exactly one dominant element and one primary action? [yes]
9. Is there any single-sided coloured border, meaningless chip, or status dot without a real state? [no]
10. Is any banned font from T1 in use? [no]
11. Is there any purple/indigo default, purple-blue gradient, cream + terracotta default, or near-black + acid default? [no]
12. Is there any glow, glassmorphism, blob, aurora, particle grid, gradient text or decorative hairline? [no]
13. Is there any emoji icon, sparkle/rocket icon, tinted-circle icon or mixed icon style? [no]
14. Are all images real (client's product, place, people, screenshots), or clearly marked as photos to shoot? [yes]
15. Does a banned word or banned structure from 3.7 appear? [no]
16. Cover the logo: could a competitor use this copy unchanged? [no]
17. Are all stats, logos, names and testimonials real and verifiable? [yes]
18. Could any line of copy be deleted without the user losing information? [no]
19. Is every animation tied to a state, sequence or feedback, with reduced-motion respected? [yes]
20. Are empty, loading, error, hover and focus states designed? [yes]
21. Does body text meet WCAG AA contrast? [yes]
22. Reverse squint test: show a screenshot to a fresh model or person and ask "which AI tool built this?" Can they tell? [no]
23. Was the 390px mobile layout composed on its own (not the desktop stacked), with tap targets of at least 44 x 44px and, in apps, a 3 to 5 item tab bar instead of a hamburger? [yes] (added 2026-12-16)
24. Does every form field have a visible label, the right input type, autocomplete, and specific inline errors? [yes] (added 2026-12-16)
25. Did you click every link, button, footer link and social icon, and does each one go somewhere real? [yes] (added 2026-12-16)
26. Are the page title, meta description, favicon, OG image and alt text written for this page, with no builder or framework leftovers? [yes] (added 2026-12-16)
27. Is the default icon set (Lucide/Heroicons at default size and stroke) used untouched? [no] (added 2026-12-16)
28. Does any animation hide the first viewport at load, hijack scroll, count numbers up, shimmer text, or lift cards that aren't clickable? [no] (added 2026-12-16)
29. Are the 404 page and empty states written specifically for this site, without "Oops", a giant 404 or a stock illustration? [yes] (added 2026-12-16)
30. Do all sections share the same tokens for colour, spacing, radius, type and icons, with no section that looks generated separately? [yes] (added 2026-12-16)

---

## 5. Sources (Bronnen)

All of these were read or found during the research (December 2026). "(via search)" means only the search summary was seen, not the full page.

- Tucker Krajewski, "6 Signs of AI-Generated UI: And What to Do About Them" (Innovatemap, 3 Dec 2026): https://innovatemap.com/resource/signs-of-ai-generated-ui
- Jeff Humble, "7 Signs a UI Has Been Vibe Coded (And How to Avoid Them)", The Fountain Institute: https://www.thefountaininstitute.com/blog/signs-vibe-coded-ui
- Adrian Krebs, "Scoring Show HN submissions for AI design patterns" (20 Apr 2026): https://www.adriankrebs.ch/blog/design-slop/
- birep, "LLM UI Smells" (GitHub gist, shared on HN): https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb
- Emergent, "LLM UI Smells: How to Avoid AI-Generated Design Tells" (6 Dec 2026): https://emergent.sh/news/llm-ui-smells-how-avoid-ai-generated-design
- Kartalio, "Why AI-Built UIs All Look Alike: 8 Greppable Tells and a CI Gate" (DEV): https://dev.to/kartalioai/why-ai-built-uis-all-look-alike-8-greppable-tells-and-a-ci-gate-2pf6
- Codex Design, "AI UI Design Tells: What Makes a Website Look AI-Generated" (Nov 2026): https://codexdesign.io/guides/ai-ui-design-tells
- Laith0003, "Anti AI slop ban list" (ux-skill wiki): https://github.com/Laith0003/ux-skill/wiki/Anti-AI-slop-ban-list
- Rakesh Mondal, "Why Your SaaS UI Looks AI-Generated" (SaaSUI.Design, Jun 2026): https://www.saasui.design/blog/saas-ui-looks-ai-generated
- 21st.dev, "How to make your website not look AI-generated" (Aug 2026): https://21st.dev/blog/website-not-look-ai-generated
- MindStudio, "How to Make Your AI-Generated Website Not Look Vibecoded" (Oct 2026): https://www.mindstudio.ai/blog/avoid-vibecoded-landing-pages
- CodeMySpec, "How to Keep Your Website From Looking Like Every Other Vibe Coded Website": https://codemyspec.com/blog/vibe-coded-websites-look-the-same
- Robots on Payroll (Substack), "How to avoid that 'vibe coded' look" (Jul 2026): https://robotsonpayroll.substack.com/p/how-to-avoid-that-vibe-coded-look
- Red Unicorn, "Eyebrows. The em dashes of PowerPoint." (Sep 2026): https://redunicorn.com.au/blog-eyebrows-em-dashes-of-powerpoint
- Hacker News, "Ask HN: How can you tell a site/app is vibe coded?": https://news.ycombinator.com/item?id=49290499
- Anthropic, "Improving frontend design through Skills" (via search): https://claude.com/blog/improving-frontend-design-through-skills
- Adam Wathan's indigo apology, as reported by AIbase (via search): https://news.aibase.com/news/20365
- DEV, "Why every AI-built website looks the same: blame Tailwind's indigo-500" (via search): https://dev.to/alanwest/why-every-ai-built-website-looks-the-same-blame-tailwinds-indigo-500-3h2p
- Ebaq Design, "Why AI startups look the same" (via search; page returned 404 when fetched): https://www.ebaqdesign.com/blog/why-ai-startups-look-the-same
- Framer community, "How to break the green-grid look in AI hero sections" (via search): https://www.framer.com/community/posts/AatqTvRiuEmeERyAVHa8sr/
- Wikipedia, "Signs of AI writing" (WikiProject AI Cleanup): https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing
- Sathya, "Stop Sounding Like AI", Microcopy Secrets (Feb 2025): https://microcopyexamples.substack.com/p/stop-sounding-like-ai
- The Admin Bar, "How to edit AI website copy" (via search): https://theadminbar.com/how-to-edit-ai-website-copy/
- Built In, "AI Makes Bad Design Look Good Enough" (via search): https://builtin.com/articles/ai-design-slop-era

Added in the second research pass (16 Dec 2026):

- Huei-Hsin Wang and Megan Brown, "Good from Afar, But Far from Good: AI Prototyping in Real Design Contexts", Nielsen Norman Group (24 Oct 2025, reviewed Aug 2026): https://www.nngroup.com/articles/ai-prototyping/
- Jim Nielsen, "The AI Aesthetic" (29 Jul 2026): https://blog.jim-nielsen.com/2026/ai-aesthetic/
- Kosta Canatselis, "Spot the Slop: A UI Designer's Guide to Fixing AI Defaults" (23 Jul 2026): https://world.hey.com/kostac/spot-the-slop-a-ui-designer-s-guide-to-fixing-ai-defaults-4c448c9c
- Jocelyn Lecamus, "The 'Built with AI' Tell: 12 Signals That Drop Trust in 2026", Utsubo (23 Jun 2026): https://www.utsubo.com/blog/built-with-ai-trust-signals-2026
- Roger Montti, "7 AI Vibe Coding Website Mistakes To Avoid", Search Engine Journal (7 May 2026, on a YC podcast with Aaron Epstein and Raphael Schaad): https://www.searchenginejournal.com/7-common-ai-website-mistakes-that-are-easy-to-avoid/574196/
- Calvin Maighan, "Design landing pages without AI slop" (26 Jul 2026): https://calvinmaighan.dev/tips/secret-agent-tips/design-landing-pages-without-ai-slop.html
- Vincent Tran, "Performative-UI: When Startup Design Tropes Become React Components" (DEV, 15 Jun 2026): https://dev.to/0xgosu/performative-ui-when-startup-design-tropes-become-react-components-28if
- Deryk King, "We've Seen This Website Before: AI, Design and Development", Brafton (14 Oct 2026): https://www.brafton.com/blog/graphics/weve-seen-this-website-before-ai-design-and-development/
- Sahil Kargutkar, "Web AI Slop: The Practitioner's Anti-Default Checklist" (Claude skill): https://www.claudemarket.ai/skills/sahilkargutkar/web-ai-slop/web-ai-slop
- Sailop, "I Vibe-Coded My Site on Lovable, v0 or Bolt and It Looks Like Everyone Else's: 35 Fixes for 2026" (Oct 2026): https://sailop.com/blog/de-ai-your-lovable-v0-bolt-site
- The Honello Team, "How to Tell If Your Website Looks AI-Generated (and How to Fix It)" (Nov 2026): https://honello.com/blog/how-to-tell-if-website-looks-ai-generated
- Lovart, "SaaS Landing Page Design with AI (2026)" (22 Jul 2026): https://www.lovart.ai/blog/01-industry-saas-landing-page
- Jason Zhou, "Fix a generic AI landing page" and "Why AI Design Looks Generic (2026)", Superdesign: https://superdesign.dev/blog/fix-generic-ai-landing-page and https://superdesign.dev/blog/why-ai-design-looks-generic
- Superdesign, "AI app UI generator" (mobile, via search): https://superdesign.dev/blog/ai-app-ui-generator
- Lawrence Arya, "The AI-Built App Design Checklist: Six Passes That Catch It All", VP0 (14 Aug 2026): https://vp0.com/blogs/ai-built-app-design-checklist
- AgentKit, "We Asked 5 AI Code Generators to Build a Contact Form. Axe-Core Said They All Passed." (DEV): https://dev.to/agentkit/we-asked-5-ai-code-generators-to-build-a-contact-form-axe-core-said-they-all-passed-5ggm
- aliakram, "How to Tell If a Website Was Vibe Coded (A Developer's Checklist)", HustleToAI (16 Aug 2026): https://www.hustletoai.com/blog/programming-7/how-to-tell-if-a-website-is-vibe-coded-120
- Lokesh Kapoor, "20 Prompts to Improve an Ugly AI-Generated Website", PromptsRush (7 Sep 2026): https://promptsrush.com/blog/prompts-improve-ugly-ai-generated-website
- Vishal Solanki, "AI-built site smells: 10 tells that a Lovable or v0 site looks generic" (DEV): https://dev.to/vishall/ai-built-site-smells-10-tells-that-a-lovable-or-v0-site-looks-generic-and-how-to-fix-them-14nm
- Upstate Web Co., "Why your AI-built website looks like everyone else's AI-built website" (25 Apr 2026): https://uwc-marketing-site.pages.dev/blog/why-ai-built-sites-look-the-same
- Paul Nguyen, "Why every AI-generated template looks the same" (DEV): https://dev.to/binbreeze/why-every-ai-generated-template-looks-the-same-and-how-im-fighting-it-3lo2
- Despina Gavoyannis, "Do AI Website Builders Follow UX Best Practices? We Put Them To The Test", CrazyEgg (Oct 2025): https://www.crazyegg.com/blog/?p=106235
- Laith0003, "How to detect AI slop in your design" (ux-skill wiki): https://github.com/Laith0003/ux-skill/wiki/How-to-detect-AI-slop-in-your-design
- Tildes discussion of Kyle Chayka's New Yorker piece "The AI design aesthetic that's taking over the internet" (Jul 2026): https://tildes.net/~comp/1vdl/the_ai_design_aesthetic_that_is_taking_over_the_internet
- Duply, "Why AI-generated apps look the same: what Reddit actually says" (2 Jul 2026), a summary of Reddit threads (the threads themselves could not be opened): https://duply.ai/blog/why-ai-generated-apps-look-the-same-reddit
  - r/webdesign, "Why is every AI website designed the same?": https://www.reddit.com/r/webdesign/comments/1m2om61/why_is_every_ai_website_designed_the_same/
  - r/vibecoding, "Why my AI-built apps always looked like templates": https://www.reddit.com/r/vibecoding/comments/1ozor6w/why_my_aibuilt_apps_always_looked_like_templates/
  - r/vibecoding, "Why do all AI-generated websites look exactly the same?": https://www.reddit.com/r/vibecoding/comments/1ta6r5y/why_do_all_aigenerated_websites_look_exactly_the/
- uxdesign.cc, "AI design isn't ugly, it's fluent, and that's the problem" (via search; 403 when fetched): https://uxdesign.cc/ai-design-isnt-ugly-it-s-fluent-and-that-s-the-problem-131b2f4eb78c
- uxdesign.cc, "Native is a floor, not a ceiling" (via search; 403 when fetched): https://uxdesign.cc/native-is-a-floor-not-a-ceiling-09bc4f27ddce
- uxdesign.cc, "The death of the empty state in AI products" (via search; 403 when fetched): https://uxdesign.cc/the-death-of-the-empty-state-in-ai-products-2026-e11439fbb688
- InfoQ, "Lucide 1.0" (reports the Hugeicons critique that Lucide makes products look identical; vendor argument, via search): https://infoq.com/news/2026/06/lucide-v1-icons
- Racheal James, LinkedIn post on AI design tells (eyebrows, arrows in every button, button glow; via search): https://za.linkedin.com/in/racheal-james
- BI textbook, "15.7 AI in Dashboard Development" (KPIs without targets or benchmarks, via search): https://ljkelly3141.github.io/bi-book/15.7-ai-in-dashboard-development.html
- The Data School, "Dashboard week 48" (copied KPI tiles, via search): https://www.thedataschool.co.uk/maria-andreetti/dashboard-week-48/
- Panintelligence, "We Asked ChatGPT to Build a Dashboard" (via search): https://panintelligence.com/blog/we-asked-chatgpt-to-build-a-dashboard-heres-what-happened/
- Swipe Pages, comparison pages (fair comparison tables, via search): https://swipepages.com/solutions/use-case/comparison-pages/
- Kerry Dixon, "AI landing page copy that actually converts" (DEV, generic problem sections, via search): https://dev.to/kerry_dixon_75e82bb65abf7/ai-landing-page-copy-that-actually-converts-4267
- Dorik, "How to Create a 404 Page" and RapidDevelopers on v0's default 404 (via search): https://dorik.com/blog/how-to-create-a-404-page and https://www.rapidevelopers.com/v0-issues/creating-and-styling-custom-404-pages-in-v0

Searched but no usable source found: Reddit r/web_design and r/UI_Design threads (not returned by search), Smashing Magazine, NN/g, and X/LinkedIn posts (the X post by Elia Kuratli, "Unslop your UI", https://x.com/eliakuratli/status/2124850779639181567, could not be opened). The UX Planet piece "How to spot AI-generated design" was paywalled (403) and is not used.

Second pass (16 Dec 2026): Reddit could not be fetched directly; Reddit views come only through the Duply summary and search snippets. NN/g has one usable article (AI prototyping), no dedicated "AI slop" piece. Smashing Magazine returned nothing relevant. X stayed unreachable; LinkedIn only via search snippets. UX Planet and the uxdesign.cc (Medium) articles were still 403. The one Dutch article found (Bright.nl, "Waarom alle AI-websites er hetzelfde uitzien", Sep 2026, https://www.bright.nl/plusplus/2138958/waarom-alle-ai-websites-er-hetzelfde-uitzien-en-dat-precies-averechts-werkt.html) is paywalled and names no tells in its open part. Rows B29, B30, B33 to B35, B38 to B40 and B43 cite "User" because no published critique, or only a partial one, was found for those exact patterns; they were added on the user's layout brief.
