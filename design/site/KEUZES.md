# Keuzes voor voorstel 1, Frituur De Ketel

Statische site in `design/site/`. Openen kan als bestand (`index.html`) of via een server vanuit de projectmap:
`python3 -m http.server 8765` in `frituur-ketel/` en dan `http://127.0.0.1:8765/design/site/`.
Zo kloppen ook de miniaturen van "Toon bronnen" (die wijzen naar `../research/sectiebibliotheek/img/`).

De HTML wordt gegenereerd door `_build/build.py` (pagina's) en `_build/menu.py` (de kaart uit
`_source/bestelplatform/unipage-menu-2026-12-16.md`). Na een wijziging: `python3 _build/build.py`.
Schermafdrukken op 390 en 1440 px staan in `_shots/`.

Geen PRODUCT.md in het project (de Impeccable-launcher meldde NO_PRODUCT_MD). Als subagent kon ik de gebruiker
niets vragen en mocht ik niet buiten `design/site/` schrijven. De productcontext komt dus uit de brief,
`content/` en `research/`.

## Per pagina en blok

Elke sectie draagt `data-section="ID"`. Een tweede ID (`data-section-extra`) betekent: de opbouw komt van het
eerste ID, een klein detail van het tweede.

### Alle pagina's

| Blok | ID | Waarom | Overwogen | Aanpassing |
|---|---|---|---|---|
| Kop | HEADER-02 (+ detail HEADER-06) | Openingsstatus links in de kop beantwoordt "zijn ze nu open?" op elke pagina; badge-logo midden past bij het ronde stempellogo. | HEADER-06 alleen (nav gesplitst rond logo): te weinig plaats voor de status. | Status is live (JS, Belgische tijd). Bestelknop rechts als enige kleur (detail HEADER-06). Op gsm: logo, status, drie links; de bestelknop zit dan in de tray. Geen gestippelde lijnen van de bron. |
| Voet | FOOTER-06 | Adres, telefoon en "Bestel online" als reuzentekst: de drie dingen die mensen in de voet zoeken. | FOOTER-07 (urentabel): staat al op home en Praktisch. | Geel vlak, woordmerk "De Ketel." rechtsonder, uren in één zin, kleine links, "Toon bronnen". |
| Gsm-balk | MOBILEBAR-01 | Brief eist Bestellen en Bellen altijd bereikbaar. | Een enkele zwevende knop: dan valt Bellen weg. | Kaart / Bestel online / Bel. Bestel is de enige gevulde en de breedste knop. Op de menupagina wordt "Kaart" "Rubrieken" (detail MENU-03). Verdwijnt vanaf 960 px. |

### Home (`index.html`)

| Blok | ID | Waarom | Overwogen | Aanpassing |
|---|---|---|---|---|
| Hero | HERO-04 | Grote sfeerfoto met donker filter en korte kop, de uren staan in de kop erboven. | HERO-01/02 (split met tekstblok): leest als template. | Kop "Verse friet en stoofvlees van het huis." in plaats van een drieluik van woorden (de bron doet "Coffee. Breakfast. Lunch.", dat is een verboden triade). Eén knop. Geen volle schermhoogte op gsm. |
| Troeven | USP-01 | Etiketten die schuin over elkaar hangen: troeven zonder iconkaartjes. | USP-03/05 (iconrij): verboden gelijke iconkaarten. | Vijf etiketten met een echte prijs of feit uit de kaart. "Verse friet" is groter (ongelijk gewicht, N3). Stempellogo als los zegel. |
| Specialiteiten | PRODUCT-04 | Postzegels met kartelrand passen bij richting B "Stempel en ketel". | PRODUCT-01 (productgrid): gelijke kaarten. | Drie in plaats van vier, één groot (Ketelbekske), twee kleinere en scheef. Prijs als "waarde" van de zegel. Fish & chips weggelaten om de grid niet gelijk te maken. |
| Kaart en allergenen | ALLERGEN-03 | Allergenen even zichtbaar als de kaart, zoals de UX-research vraagt. | Een tekstlink onder de specialiteiten: te verstopt. | Kaart-tegel geel en breder (7/5), allergenen-tegel wit met lijn. Geen uitleg in de tegels. |
| Praktisch | INFO-01 | Eén vestiging: kaart met uren, aftelling, bestelknop en foto van de gevel. | INFO-09 (staat op Praktisch). | Aftelling "sluit over 2 u 30 min" naast de status; vandaag geel in de tabel met "(vandaag)". |

### Menu (`menu/index.html`)

| Blok | ID | Waarom | Overwogen | Aanpassing |
|---|---|---|---|---|
| Titel | MENU-01 | Reuzentitel met korte regels ernaast. | MENU-02 als titel: te stil. | Regels: allergie + telefoon, link naar dieetinfo, datum van de prijzen, bestelknop. |
| Kaart | MENU-03 (+ ALLERGEN-01, MENU-02) | Puntjeslijn naam/prijs, specials in eigen kolom, rubriekbalk. 249 producten blijven leesbaar. | MENU-05 (foto per gerecht): geen foto's van alle gerechten. | Negen rubrieken (structuur K1-K9). Friet-maten op één rij als vakjes. "Bevat"-regel per gerecht (ALLERGEN-01). Sauzen en dranken als naamlijst per prijs (MENU-02). Halal en veggie als woord achter de naam, geen dubbele items. Rubriekbalk: desktop vast onderaan met actieve rubriek; gsm als paneel vanuit de tray (Esc sluit, focus keert terug). |

### Praktisch (`praktisch/index.html`)

| Blok | ID | Waarom | Overwogen | Aanpassing |
|---|---|---|---|---|
| Uren en afhalen | INFO-09 (+ FOOTER-07) | Titel in twee groottes, subnavigatie, lijsten met lijnen: snel scanbaar. | INFO-01 opnieuw: dubbel met home. | Grote live status, nieuwe uren in één zin, urentabel met vandaag (FOOTER-07), afhaalregels uit Unipage. |
| Langskomen | INFO-02 | Verticale lijn met haltes: adres, bellen, levering, parkeren, cadeaubon, sluiting. | Een kaartblok: geen statische kaart beschikbaar. | Rode lijn van de bron wordt zwart; het stempellogo is het ankerpunt. Kaart vervangen door gevelfoto + knop "Route in Google Maps". |

### Allergenen (`allergenen/index.html`)

| Blok | ID | Waarom | Overwogen | Aanpassing |
|---|---|---|---|---|
| Uitleg | FAQ-03 | Eén leeskaart, geen accordeon: drie korte, eerlijke antwoorden. | FAQ-01 accordeon: verbergt de waarschuwing. | Drie kopjes met "+" (Vet + friteuse, Niet gekend + bellen, Recepten + wijzigingen). |
| Gids | ALLERGEN-09 (+ ALLERGEN-01) | Kaders met titel in de rand per dieet en per rubriek. | ALLERGEN-05 (matrix 14 kolommen): onleesbaar op gsm. | Per dieet: zonder gluten, vegan (te bevestigen), halal (namenlijst), vegetarisch. Daarna per product per rubriek met "Bevat"-regel. |

### Privacy (`privacy/index.html`)

| Blok | ID | Waarom |
|---|---|---|
| Tekst | GAT | Geen privacysectie in de bibliotheek. Gewone leeskolom, conceptekst, `noindex`, enkel gelinkt vanuit de voet. |

## Visueel systeem

- **Lettertypes:** Big Shoulders Display (koppen, knoppen) en Archivo (tekst), beide uit `design/home/fonts`, lokaal geladen. Geen van beide staat op de T1-lijst. Alles in zinsletters: geen hoofdletterkoppen, geen gespatieerde labels (T3/T5).
- **Kleur:** inkt `#15120f`, wit `#ffffff`, lichtgrijs `#ebebea` (Langskomen), geel `#f2c200` (bestellen, vandaag, voet), rood `#a32b17` enkel voor "niet gekend" en "te bevestigen", groen/rood stip enkel voor open/dicht.
- **Waarom deze kleuren:** zwart-wit komt uit het stempellogo, geel uit de studiofoto's van de burgers. Eerst had ik een crème papierkleur (`#f5f3ee`) met een roodbruine accent: dat valt onder K6/B20 (crème + terracotta) en de Impeccable-detector markeerde het als "cream palette". Daarom nu zuiver wit en blijft rood een waarschuwingskleur. Het is geen B21 (bijna zwart + één zuurkleur): de basis is wit, zwart is één van drie vlakken, en geel is een merkkleur met een vaste betekenis (bestellen, vandaag).
- **Ruimte:** schaal 4/8/12/16/24/32/48/64/96/144 px. Radius verschilt per soort ding (knop 4, tegel 14, kader 10, tabel 0).
- **Beweging:** enkel hover/active op knoppen en zegels (180-250 ms, transform), paneel Rubrieken. Geen scroll-animaties. `prefers-reduced-motion` zet alles uit.

## Gaten en twijfels (te bevestigen)

- Frituurvet en aparte friteuse: onbekend. Daarom nergens "glutenvrij", "vegan" of "halal" als veilig.
- Allergenen ontbreken bij een deel van de producten (D3/D4): overal "Allergenen niet gekend, vraag het ons." Producten met 8+ allergenen of tegenstrijdige gegevens: "Gegevens worden nagekeken".
- Dubbele producten met andere prijs (Stoofvleessaus e.a., D6): samen getoond met een noot.
- Halal-versies: allergenen niet gekend.
- Levering (dagen, zone, kosten), parkeren, terras, betaalmiddelen aan de toog, uitzonderlijke sluiting: te bevestigen.
- Google Maps-link is een zoekopdracht; de echte profiel-URL ontbreekt.
- Foto's: welke foto welk gerecht toont (Ketelbekske, schotel beenham) moet De Ketel bevestigen.
- Weggelaten: zoekveld op de kaart (geen bibliotheeksectie), statische kaart, promo "3 Bicky's".
- Privacytekst is een concept (GAT).
- Naam uitbaatster (Veerle) niet gebruikt: te bevestigen.

## Zelfcontrole

- Schermafdrukken 390 en 1440 voor alle vijf pagina's in `_shots/` (volledig en eerste scherm).
- Open-nu getest met `?nu=`: ma 12:30 "Nu open tot 21:00"; do 20:45 "Nog open tot 21:00 (nog 15 min)"; vr 12:30 "Gesloten, vandaag open vanaf 13:00"; vr 21:30 en za 15:00 "Gesloten, maandag open vanaf 12:00"; ma 09:00 "Gesloten, vandaag open vanaf 12:00". Vandaag-rij klopt telkens.
- Alle interne links en ankers werken (0 fouten). Alle Unipage-links openen in hetzelfde tabblad.
- Geen horizontale scroll op 390 px.
- Rubriekenpaneel: opent, focus op eerste link, Esc sluit en zet focus terug op "Rubrieken".
- Klikdoelen ≥ 44 px (voetlinks na fix 48 px).
- Contrast: tekst inkt op wit/geel ruim boven 7:1; grijs `#4a443c` op wit 9:1; rood op wit 6,9:1; `#ff9e85` op inkt boven 7:1.
- Impeccable detector (`detect --json`): "cream-palette" opgelost (wit). Resten, nagekeken en niet aangepast: "low-contrast wit op wit" is de hero-tekst op de foto met 62% donker filter (de detector ziet de foto niet); "cramped-padding" bij troeven, tijdlijn, uitleg en kaart__rechts zijn secties met binnenmarge `--pad` (18-64 px) of een lijn bovenaan op gsm; "border-accent-on-rounded" is de rubriekbalk zonder JS, niet afgerond.

## Regels-check (research/anti-ai-ui.md, controle voor oplevering)

Antwoorden gelden voor Home, Menu, Praktisch, Allergenen en Privacy tenzij anders vermeld.

| # | Vraag | Home | Menu | Praktisch | Allergenen | Privacy |
|---|---|---|---|---|---|---|
| 1 | Geen eyebrow-tekst? | ja | ja | ja | ja | ja |
| 2 | Geen em/en-dash (grep U+2013/U+2014 op HTML, CSS, JS, MD)? | ja | ja | ja | ja | ja |
| 3 | USP's eigen aan de zaak, geen gelijke iconkaarten? | ja: etiketten met prijzen, ongelijk gewicht | n.v.t. | n.v.t. | n.v.t. | n.v.t. |
| 4 | Gelijke 3/4-grid, bento, zigzag of mozaïek? | nee (zegels 1 groot + 2 scheef; tegels 7/5) | nee (kolom 7/4, lijsten) | nee | nee (kaders 5/7 met vrije hoogte) | nee |
| 5 | 3+ echte referenties benoemd? | ja: HERO-04, USP-01, PRODUCT-04, ALLERGEN-03, INFO-01 + design-inspiratie.md richting B/A. Staat hier, niet in de researchmap (ik mocht daar niet schrijven). | ja (MENU-01/03/02, ALLERGEN-01) | ja (INFO-09, FOOTER-07, INFO-02) | ja (FAQ-03, ALLERGEN-09/01) | nee, GAT |
| 6 | Verboden layout B1-B22? | nee | nee | nee | nee | nee |
| 7 | Volgorde uit de vragen van de bezoeker? | ja: wat eten, wat is speciaal, kaart/allergie, open en waar | ja | ja: open? hoe afhalen? waar? | ja: kan ik veilig eten? | ja |
| 8 | Eén dominant element, één primaire actie? | ja (kop, Bestel online) | ja | ja | ja (leeskaart; actie Bel) | ja |
| 9 | Eenzijdige gekleurde rand, chip, stip zonder staat? | nee (stip = echte open/dicht-staat; verticale lijn bij specials is een kolomscheiding in zwart) | nee | nee | nee | nee |
| 10 | Verboden font? | nee | nee | nee | nee | nee |
| 11 | Paars, crème + terracotta, bijna zwart + zuur? | nee (zie Kleur) | nee | nee | nee | nee |
| 12 | Glow, glas, blob, verloop-tekst, decoratieve haarlijn? | nee | nee (lijnen zijn rubriekscheiding en puntjeslijn naam-prijs) | nee (tabellijnen) | nee | nee |
| 13 | Emoji, sparkle, getinte cirkel-iconen, gemengde stijl? | nee (twee lijn-SVG's: pijl en hoorn) | nee | nee | nee | nee |
| 14 | Echte beelden? | ja (foto's uit assets/) | ja | ja | geen beelden | geen beelden |
| 15 | Verboden woord of structuur? | nee (drieluik-kop vervangen) | nee | nee | nee | nee |
| 16 | Kan een concurrent de tekst overnemen? | nee (prijzen, Ketelbekske, Dorp-Oost 42, sinds 2017) | nee | nee | nee | nee |
| 17 | Alles echt en controleerbaar? | ja, onbekend staat als "te bevestigen" | ja | ja | ja | ja |
| 18 | Kan een zin weg zonder informatieverlies? | nee | nee | nee | nee | nee |
| 19 | Beweging enkel voor staat/feedback, reduced-motion? | ja | ja | ja | ja | ja |
| 20 | Lege, fout-, hover- en focusstaten? | ja: hover/focus/active; zonder JS vaste urentekst; "niet gekend" als lege staat | ja (zonder JS staat de rubriekbalk statisch) | ja | ja | ja |
| 21 | WCAG AA-contrast tekst? | ja | ja | ja | ja | ja |
| 22 | Kan iemand zien welke AI-tool dit maakte? | nee (eigen beoordeling, niet extern getest) | nee | nee | nee | nee |

Bevestigingen: N1 geen eyebrows; N2 geen dashes (bereiken als "12-21 u" of "tot"); N3 troeven met bewijs en ongelijk gewicht; N4 geen gelijke grids; T1/T2/T3/T5 fonts en zinsletters in orde; K5/K6 lichte basis, geen crème; D1-D4 geen glow/glas/blobs/ornamenten (het stempellogo is merkmateriaal, geen versiering zonder betekenis); I1/I3/I4 één SVG-stijl, echte foto's; W1/W5/W6 geen uitlegtekst op knoppen, geen "Welkom"; M1-M5 geen fade-ups; S1-S3 staten aanwezig; P9 geen volle schermhoogte-hero op gsm.
