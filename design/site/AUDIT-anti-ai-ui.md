# Audit anti-AI UI, Frituur De Ketel, voorstel 1

Modus: audit (niets aangepast). Getoetst aan `~/.claude/design-rules/anti-ai-ui.md` in de versie van 16 december 2026 met 132 regels (B1 tot B47, checklist van 30 vragen).
Werkwijze: grep op de HTML, CSS, JS en `_build/*.py`, eigen schermafdrukken op 390 en 1440 px (Playwright, `?nu=` woensdag 12:30), elke sectie naast haar beeld in `research/sectiebibliotheek/img/`. De zelfcontrole in `KEUZES.md` heb ik niet overgenomen, maar opnieuw nagekeken.

## Oordeel per pagina

| Pagina | Oordeel | Hoofdreden |
|---|---|---|
| Home (`index.html`) | **AFGEKEURD** | USP-01 zijn fingernail-kaarten (C9) en gelijke titel-plus-zin-kaarten (N3/B2 zonder iconen). Op gsm is de stapel gewoon de desktop onder elkaar (B46). De gevelfoto is een Instagram-schermafdruk (W11). |
| Menu (`menu/index.html`) | **GESLAAGD** | Sterk afgeleid van MENU-03/MENU-01/MENU-02. Enkel de gedeelde punten hieronder (brontab, logo-artefact). |
| Praktisch (`praktisch/index.html`) | **AFGEKEURD** | Dezelfde Instagram-schermafdruk met handle en IG-icoon (W11). Een terrasfoto staat boven het antwoord "open?", terwijl het terras zelf "te bevestigen" is. |
| Allergenen (`allergenen/index.html`) | **AFGEKEURD** | Elke groep zit in een omlijnd kader, ruim tien kaders (P2/C7). Daarboven drie nette "X + Y"-kopjes als triade (3.7). |
| Privacy (`privacy/index.html`) | **AFGEKEURD** | Een klein rood label onder de H1 (N1). De sectie heeft geen bron ("GAT", N5). |

## Overtredingen, van zwaar naar licht

1. **C9 + N3/B2, home, USP-01 (`index.html` r. 49-63, CSS `.etiket__label` r. 182-188).** Elk etiket is een kaart met een witte tab die boven de rand uitsteekt: dat is letterlijk de fingernail-kaart uit C9. Inhoudelijk zijn het vijf kaarten met telkens een titel van twee woorden en één zin. Dat is de structuur van B2, alleen zonder iconen en scheef gezet. "Verse friet" is maar ongeveer 1,3 keer groter, dus N3 ("de sterkste USP zichtbaar dominant") is niet gehaald. Alle tekst is gecentreerd (P4).
   *Oplossing:* vervang de sectie door **USP-09** (Ollie, labels op een ingrediëntenfoto). Gebruik een bovenaanzicht van een echte bak (`friet-snacks-doos.jpg` of een nieuwe foto, als "foto te maken" gemarkeerd) met 3 à 4 labels op de foto, zoals friet in vier maten met prijzen, stoofvlees van varkenswangetjes € 8,10 en kroketjes € 0,70. Op gsm worden die labels een lijst onder de foto. Valt de foto weg, neem dan **USP-03** (technische fiche): rijen met naam en waarde in de lijnstijl van de kaart, maximaal 6 rijen.
2. **Oordeel over USP-01 als "gedurfde keuze": dit glijdt af naar een cliché.** De sectie is een bijna 1-op-1 overname van de Bucks Sauce-compositie: gecentreerde zin bovenaan, scheve stapel en dezelfde zwart-plus-crème/wit-verhouding. Het element dat de bron draagt, de vrijstaande ingrediënten die diepte en bewijs geven, is weggelaten. Wat overblijft is 1605 px zwart vlak voor vijf korte feiten (desktop), met lege zijvlakken. Volgens de eigen `watch_out` van de bron ("niet meer dan 4 kaarten") zijn het er ook één te veel.
3. **B46, home 390 px, USP-01 en ALLERGEN-03.** Op gsm is de etiketstapel de desktopstapel in één kolom: 1443 px scrollen voor vijf feiten. De twee tegels staan gewoon onder elkaar. (De zegels zijn wel echt herschikt voor gsm, dat is goed.)
   *Oplossing:* volgt uit punt 1. Voor de tegels op gsm volstaan twee volle knoppen of één tegel met twee acties. De bron ALLERGEN-03 vraagt enkel dat allergenen even zichtbaar blijven, niet dat de tegels even groot zijn.
4. **W11 + I4, home INFO-01 (r. 115) en Praktisch INFO-02 (r. 76): `gevel-houten-lamellen.jpg`.** De foto is een Instagram-schermafdruk: onderaan staat de handle "@iovolckaert", rechtsboven het IG-icoon voor meerdere foto's, en er is een grijze rand rond de foto. Dat ziet er onaf uit en het beeldrecht ligt bij een derde.
   *Oplossing:* vraag de originele foto of toestemming, of markeer de plek als "foto te maken: gevel". Tot dan kun je de foto bijsnijden tot binnen het beeldvlak, zonder handle en icoon.
5. **P2 + C7, Allergenen ALLERGEN-09 (`.kader`, CSS r. 632).** Elke dieetgroep en elke rubriek staat in een afgerond, omlijnd kader, ruim tien keer na elkaar. Bovenaan staat nog een donkere afgeronde kaart. Als alles in een kader zit, betekent het kader niets meer. Bovendien noemt de bron zelf dat ze voor print is en geeft ze een fit van 3.
   *Oplossing:* hou de titel in de rand enkel voor de vier dieetblokken, want daar is het kader een waarschuwing. Zet de lijst "per product" in de vorm van **MENU-01** (groepstitel groot, regels zonder kaders) met de "Bevat"-regel uit **ALLERGEN-01**.
6. **Triade + D4, Allergenen FAQ-03 (r. 40-44).** "Vet + friteuse / Niet gekend + bellen / Recepten + wijzigingen": drie gelijk gebouwde kopjes van twee abstracte woorden (W7), met een gele "+" als accent. In de bron (Fly By Jing) zijn het onderwerpen van echte klantvragen. Hier is het een vorm die op een rijtje gezet werd.
   *Oplossing:* gewone vraagzinnen die mensen echt stellen ("Bakken jullie glutenvrij apart?", "Wat als er 'niet gekend' staat?"), zonder gekleurde plus.
7. **N1, Privacy (r. 39).** "Concepttekst, te laten nakijken." staat klein, cursief en in het rood direct onder de H1. Dat is een label onder een kop.
   *Oplossing:* haal het weg uit de pagina en meld het in `KEUZES.md`, of zet het als gewone zin in de lopende tekst.
8. **N5, Privacy ("GAT").** De sectie heeft geen referentie. In de bibliotheek past **MENU-02** (St. JOHN, smalle kolom als drukwerk): neem het zetwerk en de kolombreedte over.
9. **P6/P5 + W10, home eerste scherm.** In het eerste scherm staan twee gele "Bestel online"-knoppen van gelijk gewicht (kop en hero). Op de hele homepagina staat "Bestel online" vijf keer (kop, hero, INFO, voet, tray).
   *Oplossing:* op home toont de kop geen bestelknop zolang de hero in beeld is. In de INFO-kaart wordt het een tekstlink.
10. **Praktisch INFO-09, desktop.** De brede terrasfoto staat tussen de subnav en "Nu open tot 21:00" en duwt de status onder de vouw. De bron waarschuwt hier zelf voor ("eerst de info"). Daarbij toont de foto een terras, terwijl "terras" op dezelfde pagina "te bevestigen" is (W2/W8).
   *Oplossing:* status en uren eerst, de foto na Afhalen (zoals al op gsm), of de foto weglaten tot het terras bevestigd is.
11. **W4/W11, alle pagina's.** De zwevende tab "Bronnen" links en "Toon bronnen" in de voet zijn bouwcontext in de UI. Voor een voorstel is dat bruikbaar, maar het moet weg voor de livegang.
12. **D4, alle pagina's.** `logo-ink.png` en `logo-paper.png` hebben onderaan een grijze schuine scanlijn. Die is zichtbaar als haarlijn onder het logo in de kop, onder het zegel in USP-01 en onder het stempel in de allergenentegel.
    *Oplossing:* maak het logo schoon of zet het om naar SVG.
13. **Banned word, home.** "Ambachtelijke kroketjes" (r. 56) en "ambachtelijke kroketten" in meta en og:description. Het woord is vulsel (crafted/handcrafted), want "Verse aardappelkroketjes" zegt al meer.
    *Oplossing:* "Verse kroketjes" of "Kroketjes, € 0,70". In `menu.py` r. 265 komt "Ambachtelijk" uit de productomschrijving van de zaak zelf, dat laat ik staan.
14. **N1, twijfelgeval, home HERO-04 (r. 41).** "Frituur De Ketel in Lochristi" staat als kleinere regel binnen de H1, onder de kop. Het is niet in hoofdletters of mono, maar het is wel een kleine plaatsregel onder een kop. De plaats staat al in de noot bij de knop.
    *Oplossing:* weglaten, of in de kop zelf ("…van het huis, in Lochristi.").
15. **P7, home.** "Verse friet" en "stoofvlees van het huis" staan in de hero en nog eens als etiket. Eén idee hoort op één plaats.
16. **Checklist 29.** Er is geen eigen 404-pagina, dus op de hosting verschijnt de standaardpagina (risico op B41).
17. **Licht, alt-tekst.** "Friet met pulled pork en gesmolten cheddar" is volgens `KEUZES.md` nog niet bevestigd door De Ketel. Hou de alt-tekst neutraal tot de klant het bevestigt.

## Toetsing van de punten uit de opdracht

**USP-01, de vijf overlappende etiketten:** niet echt afgeleid. De vorm is overgenomen, maar wat de bron draagt (vrijstaande ingrediënten en droge humor) is weggevallen. Het resultaat raakt C9 en is in de kern de verboden B2-structuur in een scheef jasje. Afgekeurd, zie punt 1 tot 3.

**PRODUCT-04, de postzegels:** grotendeels echt afgeleid. Kartelrand, prijs als "waarde" en het stempellogo half over één zegel komen uit de bron en de `adapt`-notitie. Daarbij is de bron zelf een gelijke 4-up, en de bouwer heeft daar terecht één dominante zegel plus twee kleinere van gemaakt. Op gsm is de compositie echt anders. Opmerkingen: (a) op desktop staat onder "Van het huis" een lege linkerkolom van ongeveer 600 px hoog, en de kop hangt los van de zegels; (b) samen met de scheve etiketten, het scheve stempel in USP-01 en het scheve stempel op de allergenentegel wordt "alles een beetje gedraaid" een tic over de hele pagina. Draai enkel de zegels. Haal de rotatie weg bij het stempel op de tegel en bij de vervanger van USP-01. De sectie is geslaagd.

**Palet geel + bijna zwart + wit:** geen B21/K6. De basis is wit. `#15120f` vult enkel de kop, de hero-overlay, één band (USP-01) en de leeskaart. `#f2c200` is een warm dooiergeel en geen neon. Gloed is er niet (enkel functionele schaduw op de tray en het paneel). Twee kanttekeningen: (1) het bovenste derde van de homepagina is wel donker met geel als enige accent. Dat komt vooral door de zwarte USP-band, en met de vervanger uit punt 1 op een licht vlak verdwijnt het. (2) Het geel komt uit de studioreeks, maar de gevel en de tweede studiokleur zijn **groen**. Leg in `KEUZES.md` vast waarom groen niet gekozen werd, zodat het palet niet aanvoelt als het standaard "snackbar zwart-geel".

**Fonts:** Big Shoulders Display en Archivo staan niet op de T1-lijst. Er is lokaal geladen en een duidelijke schaal. Klein punt: de fallback is "Arial Narrow"/"Helvetica Neue". Dat is geen overtreding, maar `sans-serif` alleen volstaat.

**Claims uit `KEUZES.md` die niet kloppen:** vraag 3 (USP's zonder gelijke kaarten: nee, zie C9/B2), vraag 4 en 12 (geen decoratieve lijnen: het logo-artefact), vraag 14 (alle beelden echt en af: de Instagram-schermafdruk), vraag 5 (de referenties staan niet in de researchmap zoals N5 vraagt, enkel in `KEUZES.md`) en privacy N1. Correct nagekeken: geen dashes (0 treffers op U+2013, U+2014, `&mdash;`, `&ndash;` en " - " in tekst en attributen), geen verboden fonts, geen paars, geen backdrop-filter of blobs, één echte statusstip, alle interne links en ankers werken, reduced-motion is gerespecteerd.

## Getoetste verboden lay-outs

| ID | Lay-out | Resultaat |
|---|---|---|
| B1 | Gecentreerde hero met badge | niet gevonden (hero links uitgelijnd, geen badge) |
| B2 | 3/4/6-up iconraster | **gevonden in vermomming:** home USP-01, vijf gelijke titel-plus-zin-kaarten zonder iconen |
| B3 | Decoratieve bento | niet gevonden |
| B4 | Logowolk "Trusted by" | niet gevonden |
| B5 | Statrij | niet gevonden |
| B6 | Zigzagrijen | niet gevonden (INFO-01-bron is zigzag, maar hier staat maar één kaart) |
| B7 | Drie prijsniveaus | niet gevonden |
| B8 | FAQ-accordeon + CTA-band + 4-kolomsvoet | niet gevonden (voet = FOOTER-06, typografisch) |
| B9 | Standaard sectievolgorde | niet gevonden |
| B10 | "Hoe werkt het" 1-2-3 | niet gevonden |
| B11 | Drie testimonialkaarten | niet gevonden |
| B12 | Glas | niet gevonden |
| B13 | Paars/indigo | niet gevonden |
| B14 | Blobs/aurora | niet gevonden |
| B15 | Donkere hero met groen raster | niet gevonden |
| B16 | Sparkle/raket/bliksem | niet gevonden |
| B17 | "Built for X"-koppen | niet gevonden |
| B18 | Chatvenster/dashboard als hero | niet gevonden |
| B19 | Kaart-in-kaart-dashboard | niet gevonden |
| B20 | Crème + serif + terracotta | niet gevonden (crème werd eerder al geschrapt) |
| B21 | Bijna zwart + zuuraccent + gloed | niet gevonden; aandachtspunt bovenaan home, zie palet |
| B22 | Sans-kop met cursief serif-accentwoord | niet gevonden |
| B23 | Split hero met mockup en zwevende chips | niet gevonden |
| B24 | Hero in afgerond kader | niet gevonden (hero full-bleed) |
| B25 | Overladen hero | niet gevonden (kop, plaatsregel, één knop, één noot) |
| B26 | Nep-terminal | niet gevonden |
| B27 | Roterend woord / promptbox | niet gevonden |
| B28 | Zwevende pil-navbar met blur | niet gevonden (gewone kop; de gsm-tray is MOBILEBAR-01 zonder blur) |
| B29 | Probleem/oplossing met kruisjes en vinkjes | niet gevonden |
| B30 | Wij-tegen-zij-tabel | niet gevonden |
| B31 | Starter/Pro/Enterprise | niet gevonden |
| B32 | Testimonialmuur/-slider | niet gevonden |
| B33 | Teamraster | niet gevonden |
| B34 | Verhaaltijdlijn met bolletjes en jaartallen | niet gevonden (Praktisch INFO-02 is een lijn met praktische haltes, zonder jaartallen of bolletjes, en komt uit Dishoom) |
| B35 | Over-ons-blok met "15+ jaar"-badge | niet gevonden |
| B36 | Sticky-scroll-tabs | niet gevonden |
| B37 | Nieuwsbriefband | niet gevonden |
| B38 | Contact: formulier + 3 iconkaarten + kaart | niet gevonden |
| B39 | Blogkaartraster | niet gevonden |
| B40 | Uniforme galerij | niet gevonden |
| B41 | Standaard-404 | niet gevonden, maar er is geen 404 (risico, punt 16) |
| B42 | Standaard lege staat | niet gevonden |
| B43 | Standaard loginscherm | niet gevonden |
| B44 | KPI-tegels | niet gevonden |
| B45 | Alles-dashboard | niet gevonden |
| B46 | Gsm = desktop gestapeld | **gevonden:** home USP-01 en ALLERGEN-03; Allergenen-kaders gestapeld (licht). Menu, Praktisch en de zegels zijn wel eigen gsm-composities. |
| B47 | App-hamburger / 6-icoon-tabbar | niet gevonden (geen app; gsm-tray met 3 knoppen) |

## Pre-ship checklist

Juiste antwoord tussen haakjes. Een **vet** antwoord is een afwijking.

| # | Vraag | Home | Menu | Praktisch | Allergenen | Privacy |
|---|---|---|---|---|---|---|
| 1 | Nul eyebrows? [ja] | ja (twijfel H1-regel, punt 14) | ja | ja | ja | **nee** |
| 2 | Geen em/en-dash? [ja] | ja | ja | ja | ja | ja |
| 3 | USP's eigen, geen gelijke kaarten? [ja] | **nee** | n.v.t. | n.v.t. | n.v.t. | n.v.t. |
| 4 | Gelijke grid, bento, zigzag, mozaïek? [nee] | **ja** (USP-stapel) | nee | nee | nee | nee |
| 5 | 3+ referenties in het researchbestand? [ja] | **nee** (enkel in KEUZES.md) | **nee** (idem) | **nee** (idem) | **nee** (idem) | **nee** (GAT) |
| 6 | Verboden lay-out B1 tot B47? [nee] | **ja** (B2-vorm, B46) | nee | nee | **ja** (B46 licht) | nee |
| 7 | Volgorde uit de vragen van de bezoeker? [ja] | ja | ja | ja | ja | ja |
| 8 | Eén dominant element, één primaire actie? [ja] | **nee** (2 gelijke bestelknoppen in het eerste scherm) | ja | ja | ja | ja |
| 9 | Eenzijdige rand, chip, stip zonder staat? [nee] | nee | nee | nee | nee | nee |
| 10 | Verboden font? [nee] | nee | nee | nee | nee | nee |
| 11 | Paars, crème + terracotta, zwart + zuur? [nee] | nee | nee | nee | nee | nee |
| 12 | Gloed, glas, blob, decoratieve haarlijn? [nee] | **ja** (logo-artefact) | **ja** (idem in de kop) | **ja** | **ja** | **ja** |
| 13 | Emoji, sparkle, getinte cirkel, gemengde iconen? [nee] | nee | nee | nee | nee | nee |
| 14 | Alle beelden echt en af? [ja] | **nee** (IG-schermafdruk) | n.v.t. | **nee** (idem + terras onbevestigd) | n.v.t. | n.v.t. |
| 15 | Verboden woord of structuur? [nee] | **ja** (ambachtelijk) | nee | nee | **ja** (triade) | nee |
| 16 | Kan een concurrent de tekst overnemen? [nee] | nee | nee | nee | nee | nee |
| 17 | Alles echt en controleerbaar? [ja] | ja | ja | ja | ja | ja |
| 18 | Kan er een zin weg? [nee] | **ja** (H1-plaatsregel, herhaalde claim) | nee | nee | nee | nee |
| 19 | Beweging met reden, reduced-motion? [ja] | ja | ja | ja | ja | ja |
| 20 | Lege, fout-, hover- en focusstaten? [ja] | ja | ja | ja | ja | ja |
| 21 | Body-contrast AA? [ja] | ja | ja | ja | ja | ja |
| 22 | Kan iemand zien welke AI-tool dit maakte? [nee] | **ja** (USP-blok) | nee | nee | nee | nee |
| 23 | Eigen gsm-compositie, klikdoelen ≥ 44 px? [ja] | **nee** (USP, tegels) | ja | ja | **nee** (licht) | ja |
| 24 | Formuliervelden in orde? [ja] | n.v.t. | n.v.t. | n.v.t. | n.v.t. | n.v.t. |
| 25 | Elke link en knop werkt? [ja] | ja | ja | ja | ja | ja |
| 26 | Titel, meta, favicon, OG, alt af, geen bouwresten? [ja] | **nee** (brontab, favicon = raster-logo met artefact, IG-foto) | **nee** (brontab) | **nee** (brontab, IG-foto) | **nee** (brontab) | **nee** (brontab) |
| 27 | Standaard iconset onaangepast? [nee] | nee (eigen pijl en hoorn) | nee | nee | nee | nee |
| 28 | Animatie verbergt het eerste scherm, scrollkaping, tellers, shimmer, lift zonder klik? [nee] | nee | nee | nee | nee | nee |
| 29 | Eigen 404 en lege staten? [ja] | **nee** (geen 404) | **nee** | **nee** | **nee** | **nee** |
| 30 | Alle secties op dezelfde tokens? [ja] | ja | ja | ja | ja | ja |

## Voorstel nieuwe regel

**"Alles een beetje scheef" als persoonlijkheid.** Kaarten, etiketten, stempels en stickers die over meerdere secties met een paar graden rotatie en overlap gezet worden, als vervanging van een idee. In dit voorstel zie je het in drie secties na elkaar. De stijl is intussen een kant-en-klare preset die je met één prompt laat genereren: daisyUI's trendpagina "Scrapbook / Sticker UI" geeft theme-tokens en een voorbeeldprompt "Create a dashboard with Scrapbook / Sticker UI design" ([trends.daisyui.com](https://trends.daisyui.com/trend/scrapbook-sticker-ui/)). Vendorstukken prijzen dezelfde gekantelde collage aan als "het tegengif tegen AI-gladheid" ([Pixlr](https://pixlr.com/blog/handmade-scrapbooked-and-dopamine-bright-the-design-trend-bringing-back-the-human-touch/), [Bubble](https://bubble.io/blog/web-design-trends/)). Daardoor dreigt de stijl de derde golf van standaardkeuzes te worden.
Voorgestelde formulering: "Never rotate or overlap more than one element group per page; tilt only where the brand's physical material (a real stamp, a real label) is being imitated." Bewijs dat ontwerpers dit al AI-gegenereerd noemen, vond ik nog niet. Hou het daarom als kandidaat-regel.
