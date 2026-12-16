# Keuzes site v2, Frituur De Ketel

Bekijken: http://localhost:8140/design/site-v2/
Met bronnen per sectie (review): voeg `?bronnen=1` toe. Status testen: `?nu=2026-12-18T20:45`.
Opnieuw bouwen: `python3 design/site-v2/_build/build.py`. Schermafdrukken: `python3 design/site-v2/_build/shots.py` (in `_shots/`).

Gebouwd volgens het goedgekeurde `PLAN.md` (en `plan.html`). v1 in `design/site/` is niet aangeraakt.

## Richting

- **Idee.** "Gevaarlijk lekker" wordt getoond, niet uitgelegd. Hun eigen studiofoto van de burger met het mes staat vóór de slogan: de letters zitten achter het mes en vóór de achtergrond (drie lagen: foto, kop, uitgeknipte burger met mes). De site is de studioachtergrond van die fotoreeks: hele vlakken geel en groen, inkt en wit om te lezen.
- **Letter.** Besley (zware Clarendon, denk aan Belgische winkelborden en oude frituurletters) voor titels en prijzen, groot en strak. Schibsted Grotesk voor tekst en knoppen. Zinsletters, geen kapitalen-labels. Lokaal geladen, variabel.
- **Kleur.** Studiogeel #E6B90A en studiogroen #36BE56, gemeten uit hun foto's. Altijd als volle vlakken, nooit samen in één onderdeel. Inkt #15120E en wit. Geen alarmrood op eten: "niet gekend" staat schuin in grijs. Rechte hoeken (ook de filterknoppen), geen kaders, geen schaduwen, geen kaarten.
- **Ruimte.** Zijmarge 16 tot 32 px, foto's van rand tot rand.
- **Beweging.** Eén geschreven moment en een paar kleine onthullingen, allemaal CSS en een kleine observer:
  - de hero zet zich bij het laden (foto van 1,035 naar 1, het mes zakt 12 px), alles is zichtbaar vanaf het eerste beeld;
  - de foto's in de zin openen van smal naar vol bij het scrollen;
  - de drie kolommen van "Van het huis" schuiven open van onder naar boven, licht verspringend;
  - de kaart-index kleurt geel van links bij hover en wisselt de foto ernaast;
  - de bestelknop in de kop schuift binnen zodra de hero voorbij is.
  - Geen scroll-jacking, geen vastgepinde secties, geen cursor-effect. `prefers-reduced-motion` zet alles uit en toont alles meteen.

## De 11 feedbackpunten

| # | Feedback | Wat er veranderde |
|---|---|---|
| 1 | Groene statusstip weg | Geen stip meer, nergens. De status is tekst: "**Open** tot 21u", "**Nog open** tot 21u", "**Gesloten**, maandag vanaf 12u". In de kop (desktop), de gsm-balk, het blok Uren en op Praktisch als grote kop. Eén keer per scherm. |
| 2 | Nav sticky | De kop blijft bovenaan staan (56 px, 52 op gsm). Op de kaart blijft ook de rubriekbalk eronder staan. |
| 3 | "Gevaarlijk lekker sinds 2017 / Lochristi" lelijk, onduidelijk | Weg. De slogan is nu de hero zelf, met het mes ervoor. Wat het is staat er meteen onder: "Frituur in Lochristi. Bestel online en haal af aan Dorp-Oost 42." 2017 komt één keer terug, als ondertekening onder de zin. |
| 4 | "Van het huis" leeg en willekeurig | Nu een groen vlak met drie hoge foto's van ongelijke breedte (5/4/3): Ketelbekske, Ketelburger plaat, Schotel beenham, met naam, wat erin zit en prijs. Op gsm een veegstrook. Elke kolom linkt naar de juiste plek op de kaart. |
| 5 | Marges dichter bij de rand, foto's full-bleed | Zijmarge van 16 tot 32 px. Hero, "Van het huis", de index-foto, het zaakblok, de rubriekfoto's en de beeldband op Praktisch lopen tot tegen de rand. |
| 6 | Footer lelijk en onduidelijk | Inktvlak met vier duidelijke groepen (adres met route, telefoon, uren in woorden, links), dan het woordmerk "De Ketel" over de hele breedte in geel, dan één kleine regel. |
| 7 | Menupagina goedkoop, te veel uitleg, rubriekenlijst niet mooi | Kop van twee regels en meteen het eten. Een slanke balk met de negen rubrieken in Besley, de huidige in geel. Per rubriek een titel, een zin en een echte foto links (blijft staan terwijl je scrollt), de lijst rechts met puntlijnen en prijzen in Besley. De frietmaten als schaal: de prijs wordt groter met het bakje. Allergenen staan klein onder elk product. |
| 8 | Banner subpagina's niet clean | Geen banner meer. Een titel in Besley aan de linkerrand en één zin rechts. Dat is alles. |
| 9 | Navbar te dik en dominant | 56 px, inktzwart, woordmerk klein, drie links, status als tekst, één gele bestelknop die tegen de rand vastzit. |
| 10 | Home chic, premium, karakter, animatie, duidelijk | Vijf blokken, elk met een eigen vorm: de hero met het mes vóór de letters, één grote zin met foto's erin, het groene vlak met drie kolommen, de kaart als index met wisselende foto, het gele zaakblok met uren. Beweging zie Richting. |
| 11 | Bestel online naar Unipage | Elke bestelknop gaat naar https://de-ketel.unipage.eu in hetzelfde tabblad. Gecontroleerd op alle pagina's. |

## De auditpunten uit v1

| Punt | Opgelost |
|---|---|
| USP-labels waren vermomde icoonkaartjes (C9, B2) | Vervangen door één zin met foto's erin (STORY-08). Geen iconen, geen labels. |
| Mobiel was desktop gestapeld (B46) | Gsm heeft eigen vormen: de hero met de tekst onder het beeld, de veegstrook voor "Van het huis", de vaste balk onderaan met status, Bel en Bestel online, de horizontale rubriekbalk. |
| Gevelfoto was een Instagram-screenshot van derden | Niet gebruikt. Ook de foto met logo- en hartje-overlay niet. Alleen eigen foto's van de klant. |
| Te veel gelijke bestelknoppen (P6) | Eén hoofdknop per scherm. Op home zit de knop in de hero, de kopknop verschijnt pas na de hero. Op gsm staat de knop alleen in de balk onderaan. |
| Kaders overal op Allergenen | Geen enkele kader. Lijnen en witruimte. |
| Logo-PNG met haarlijntje | Opnieuw getekend als SVG (`assets/img/woordmerk.svg`, `stempel.svg`, `favicon.svg`), zonder artefact. |
| "Alles een beetje scheef" als tic | Niets staat scheef. |
| Eyebrow op Privacy | Weg. Geen enkele eyebrow op de site. |
| Verboden woord "ambachtelijk" | Komt niet voor, ook niet uit de bestelmodule (één productomschrijving wordt in de build ingekort). |
| "X + Y" drieslag op Allergenen | Weg. Drie gewone vragen met een kort antwoord. |
| Geen 404 | `404.html` met "Deze pagina staat niet op de kaart." en de weg terug. |
| Tab "Bronnen" was build-lekkage (W4) | Geen zichtbare tab. Alleen met `?bronnen=1` verschijnen de bibliotheek-ID's per sectie. |

Ook weg op vraag van de coördinator: USP-01 (gestapelde labels), PRODUCT-04 (postzegels), ALLERGEN-03 (twee tegels), en elk stickers-, stempel-, ticket-, polaroid- of labelformaat. De ronde stempel wordt niet als versiering gebruikt.

## Pagina → blok → bibliotheek-ID

| Pagina | Blok | ID |
|---|---|---|
| Alle | Kop (sticky) | HEADER-08 |
| Alle | Gsm-balk | MOBILEBAR-01 |
| Alle | Voet | FOOTER-04 |
| Home | Hero met type achter het onderwerp | HERO-02 + USP-12 |
| Home | Zin met foto's | STORY-08 |
| Home | Van het huis | PRODUCT-02 |
| Home | De kaart (index) | MENU-01 |
| Home | Uren en adres | INFO-08 + FOOTER-07 |
| Kaart | Paginakop | MENU-01 |
| Kaart | Rubriekbalk | MENU-03 |
| Kaart | Rubrieken met puntlijnen, allergenen | MENU-03 + ALLERGEN-01 |
| Kaart | Naamlijsten sauzen en dranken | MENU-02 |
| Praktisch | Paginakop | INFO-08 |
| Praktisch | Nu en uren | INFO-08 + FOOTER-07 |
| Praktisch | Afhalen, route, bellen | INFO-08 |
| Praktisch | Beeldband | INFO-06 |
| Praktisch | Overige info | INFO-08 |
| Allergenen | Paginakop | MENU-01 |
| Allergenen | Drie vragen | FAQ-04 |
| Allergenen | Filter | ALLERGEN-02 + ALLERGEN-01 |
| Allergenen | Per dieet | FAQ-03 + ALLERGEN-01 |
| Privacy | Kop en tekst | MENU-02 |
| 404 | Weg terug | HERO-10 |

Elke sectie draagt `data-section` (en `data-section-extra` bij een tweede ID).

## Technische controle

- Status getest op woensdag 12:30, 20:45 en 9:00, vrijdag 12:30 en 21:30, zaterdag 15:00: telkens de juiste tekst. Zonder JS staat "Ma tot do 12 tot 21u, vr 13 tot 21u".
- Allergenenfilter: pindanoten en noten aangetikt geeft 136 zonder, 11 bevatten het, 40 niet gekend. "Verberg wat het bevat" haalt de 11 echt weg. De korte uitkomst blijft bovenaan staan tijdens het scrollen. Ontbrekende gegevens worden nooit leeg getoond.
- Glutenvrij, vegan en halal worden nergens als veilig voorgesteld: elk dieetblok begint met de waarschuwing.
- Contrast (AA gehaald, de meeste AAA): grijze tekst op wit 9,2:1, donkere tekst op geel 7,1:1, inkt op groen 7,7:1, donkergroene tekst op groen 6,4:1, witte tekst op inkt 9,4 tot 11,5:1.
- Geen horizontale scroll op 390 px. Tikdoelen minstens 44 px.
- Geen kapotte links, alle ankers bestaan.
- Geen em- of en-dash in HTML, CSS, JS of deze tekst.
- `prefers-reduced-motion`: geen animatie, alle beelden meteen zichtbaar.
- impeccable detect, gerenderd op 390 en 1440 voor alle pagina's: na de polish blijft er één melding over, "oversized-h1" op home. Dat is bewust: de reuzekop met het mes ervoor is het idee. De statische scan meldt ook strakke regelafstand op de displaykoppen en "geen binnenmarge" op de hero en het groene vlak: ook bewust (display-letter, full-bleed).

## Critique, audit en polish (impeccable)

- **Critique.** Twee gescheiden beoordelingen: een onafhankelijke ontwerpreview (aparte agent, zonder mijn bevindingen) en de detector. Score van de review: 31/40 (Goed). Oordeel: "authored, not interchangeable". De sterktes: de hero met het mes door de slogan, de frietprijzen die meegroeien met het bakje, de eerlijke allergeneninfo met de gsm-balk.
- **Wat ik daarna veranderde:**
  1. Allergenen: het filter staat nu bovenaan. Er is een knop "Verberg wat het bevat", een vaste korte uitkomst tijdens het scrollen, en een uitleg dat noten en pindanoten apart zijn. De drie vragen staan nu onder het filter.
  2. De nullen in de Besley-prijzen waren dunner. De oorzaak: de tabular-cijfers in deze variabele font missen gewichtsvariatie. Die staan nu uit.
  3. "Niet gekend" staat niet meer in alarmrood. Het staat nu schuin in grijs. De dubbele halal-regel valt weg als alles al "niet gekend" is.
  4. Home-index: "Friet vanaf € 3,40" in plaats van de prijs van één kroketje. De omschrijvingen zijn groter.
  5. "Van het huis": de foto's staan op één lijn en de omschrijvingen zijn groter.
  6. De inline foto's zijn groter op gsm, zodat ze niet als emoji lezen.
  7. De status staat nog maar één keer per scherm (de herhaling in de hero is weg).
  8. Kleine punten: het telefoonnummer breekt niet meer af, de filterknoppen hebben rechte hoeken, en de naad onder de gsm-hero is zachter.
- **Audit (technisch):**

  | Onderdeel | Score | Toelichting |
  |---|---|---|
  | Toegankelijkheid | 4/4 | AA overal. Echte knoppen met `aria-pressed`, `aria-live` op de uitkomst, skiplink, eigen focusring. |
  | Prestaties | 3/4 | WebP met srcset, lazy loading onder de vouw, alleen transform en clip-path bewegen. Geen framework. |
  | Theming | 3/4 | Tokens voor kleur, maat en ruimte. Licht thema alleen, bewust (de studiovlakken). |
  | Responsive | 4/4 | Geen overloop, tikdoelen van 44 px, eigen gsm-vormen. |
  | Integriteit | 4/4 | Elke sectie heeft een bibliotheek-ID, alleen eigen foto's, de detector is schoon op één bewuste melding na. |
  | **Totaal** | **18/20** | |

## 30 vragen uit het regelboek (eerlijk)

Gecontroleerd voor alle pagina's. Waar een pagina afwijkt, staat dat erbij.

| # | Vraag (kort) | Moet | Antwoord |
|---|---|---|---|
| 1 | Is elke sectie terug te voeren op een echte referentie? | ja | Ja, elke sectie draagt een bibliotheek-ID (tabel hierboven). |
| 2 | Heeft de site een eigen idee dat je in één zin zegt? | ja | Ja: het mes staat vóór "Gevaarlijk lekker". |
| 3 | Zijn de lettertypes bewust gekozen en niet verboden? | ja | Ja, Besley en Schibsted Grotesk. |
| 4 | Staat er ergens een eyebrow? | nee | Nee. |
| 5 | Is de typografische hiërarchie duidelijk? | ja | Ja, van 136 px tot 13 px in vaste stappen. |
| 6 | Zijn er em- of en-dashes? | nee | Nee (gecontroleerd met grep). |
| 7 | Komen de kleuren uit het merk of de foto's? | ja | Ja, gemeten uit de studiofoto's. |
| 8 | Zijn de foto's echt en van de klant? | ja | Ja. Gevelfoto en logo-overlayfoto zijn weggelaten. |
| 9 | Icoonkaartjes in een rij van drie? | nee | Nee. Er staan maar twee iconen op de hele site (telefoon en pijl, in knoppen). |
| 10 | Een generieke hero (tekst links, beeld rechts, twee knoppen)? | nee | Nee. |
| 11 | Een gekleurde zijrand of accentstreep op blokken? | nee | Nee. |
| 12 | Chips of pillen als versiering? | nee | Nee. De enige knoppen in die vorm zijn echte filters, met rechte hoeken. |
| 13 | Een gradient als achtergrond of op tekst? | nee | Nee. Alleen een smalle overgang van 5% onder de gsm-hero, om een kleurnaad weg te werken. |
| 14 | Heeft elke pagina één duidelijke hoofdactie? | ja | Ja, Bestel online (op Allergenen en Privacy staat Bellen even sterk via de balk). |
| 15 | Meerdere gelijkwaardige knoppen naast elkaar? | nee | Nee. Op home is de kopknop verborgen zolang de hero in beeld is. |
| 16 | Een stereotiepe lay-out (bento, features-grid, testimonials-carrousel)? | nee | Nee. |
| 17 | Is de mobiele versie eigen ontworpen? | ja | Ja (zie auditpunt B46). |
| 18 | Een gimmickformaat (sticker, stempel, ticket, polaroid, label)? | nee | Nee. De stempel staat niet op de pagina's. |
| 19 | Is de beweging doelgericht en zuinig? | ja | Ja, één hero-moment en drie onthullingen. |
| 20 | Wordt `prefers-reduced-motion` gerespecteerd? | ja | Ja, getest. |
| 21 | Is alles bruikbaar zonder JS? | ja | Ja. De status valt terug op de uren, het filter is dan een gewone lijst met "Bevat" bij elk product. |
| 22 | Scroll-jacking, vastgepinde secties of cursoreffecten? | nee | Nee. Sticky zijn alleen de kop, de rubriekbalk en de filteruitkomst, en dat is navigatie. |
| 23 | Klopt het contrast (AA)? | ja | Ja. |
| 24 | Zijn de tikdoelen minstens 44 px? | ja | Ja (gemeten). |
| 25 | Is de tekst concreet en in de toon van de klant? | ja | Ja: prijzen, uren, wat erin zit. |
| 26 | Wordt onzekere info eerlijk benoemd? | ja | Ja: "niet gekend", "bevestigen we nog". |
| 27 | Verboden woorden ("ambachtelijk", "naadloos", "crafted")? | nee | Nee, ook niet uit de bestelmodule. |
| 28 | Een drieslag of "X + Y"-formule in de copy? | nee | Nee. Eén twijfelgeval: "Uren en adres" is een gewone paginatitel. |
| 29 | Zou dit zonder de naam herkenbaar zijn als De Ketel? | ja | Ja: hun foto's, hun geel en groen, hun slogan. |
| 30 | Zou een ontwerper dit trots tonen? | ja | Ja voor home en de kaart. Allergenen is eerlijk en bruikbaar, maar blijft door de 187 producten een lange lijst. |

## Nog te bevestigen met de klant

- Frituurvet en of er een aparte friteuse is (bepaalt glutenvrij, vegan en halal).
- Leveringsvoorwaarden (dagen, zone, kosten).
- Parkeren, terras, betalen aan de toog.
- De foto van de Schotel beenham ligt op inpakpapier met "BITE ME" van een leverancier: komt uit hun eigen fotobibliotheek, maar beter een eigen studiofoto. Er bestaat ook geen studiofoto van het Ketelbekske.
- De naam van de eigenaar (Veerle?), niet gebruikt op de site.
- De privacytekst is een ontwerp, nog na te kijken.
- 40 producten zonder allergeneninfo in de bestelmodule. Wie die aanvult, ziet ze meteen correct op de site bij de volgende build.

## Werkwijze

- impeccable: richting, bouw, critique (met een aparte reviewer), audit en polish. Geen concept-seed en geen interview: concept-seed schrijft buiten `site-v2/`, en dat mocht niet. De richting is dus vastgelegd uit de brief, in `_design/direction.md` en `_design/PRODUCT.md`.
- Schermafdrukken: `_shots/<pagina>-390.png`, `-1440.png` en `-eerste-scherm.png`, telkens met de status vast op woensdag 12:30.
