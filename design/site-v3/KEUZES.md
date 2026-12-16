# Keuzes site v3, Frituur De Ketel

Bekijken: http://localhost:8140/design/site-v3/
Vergelijken met v2: http://localhost:8140/design/site-v2/
Status testen: `?nu=2026-12-18T20:45`. Bibliotheek-ID's per sectie: `?bronnen=1`.
Opnieuw bouwen: `python3 design/site-v3/_build/build.py`. Schermafdrukken: `python3 design/site-v3/_build/shots.py`.
Beelden opnieuw maken: `_build/prep_images.py` (heeft numpy en scipy nodig).

Gebouwd volgens het goedgekeurde `PLAN.md` en `plan.html`. Alle interne links zijn relatief, dus de site werkt onder een subpad op GitHub Pages.

## Richting

- **Rustig, modern, premium.** Per sectie één ding om naar te kijken. Veel witruimte, weinig elementen, geen trucjes.
- **Kleur.** Warm gebroken wit #F7F4EE als ondergrond, inkt #1A1712, grijs #5C564C voor tweede tekst. Studiogeel #E6B90A is het enige accent: elke knop Bestel online (ook in de hero, één vorm voor de hoofdactie) en de lijn onder de actieve rubriek op de kaart. Groen komt enkel via de foto's. Eén zacht vlak (#EFEBE3) voor het allergenenpaneel. Inkt voor de voet.
- **Letter.** Eén familie: Schibsted Grotesk, lokaal geladen. Titels in 500 met lichte krimp, tekst in 400. Schaal 13, 15, 17, 21, 28, 40 en 64 px. Geen system-ui in de fallback.
- **Foto's.** Alleen scherpe foto's, nooit groter dan hun resolutie toelaat. De hero is hun groene studiofoto: de groene achtergrond is links verlengd (zelfde kleurverloop, geen opschaling van de burger), zodat de titel rustig op leeg groen staat en de burger op ware grootte rechts.
- **Beweging.** Bewust bijna niets. Geen intro-animatie op de hero (die staat er meteen, regel M7) en geen fade-up per sectie (regel M1). Wat beweegt, reageert op jou: de haarlijn onder de kop als je scrolt, de gele lijn onder de actieve rubriek, pijlen die 4 px opschuiven bij hover, de schakelaar en vakjes van het filter. Geen scroll-jacking, geen vastgepinde secties. Bij reduced motion zijn ook die overgangen uit (getest).

## De 7 feedbackpunten op v2

| # | Feedback | In v3 |
|---|---|---|
| 1 | Hero te druk | Eén foto, titel "Gevaarlijk lekker.", één zin en één knop (HERO-12). Geen mes vóór de letters. Zolang de hero in beeld is, verbergt de kop zijn eigen bestelknop: er is maar één knop. |
| 2 | Sectie 2 typisch AI | Nu USP-11 met INFO-08: de foto van de saustoog op de halve breedte, ernaast "Wat je bij ons haalt" als één lijst van vier regels (Verse friet, Kroketjes, Sauzen, Sinds 2017), het ding links en het detail rechts. Geen lijnen, geen iconen, geen raster van vier. |
| 3 | Reuzewoordmerk in de voet | Weg. Rustige voet op inkt: naam, adres en telefoon links, vijf links rechts, één regel copyright (FOOTER-07 met FOOTER-06). |
| 4 | Kaart: vierkante foto links per rubriek | Weg. De lijststructuur blijft (titel links, die blijft staan tijdens het scrollen, producten rechts). Alleen bij Van de Ketel, Burgers en Salades staat één brede, scherpe studiofoto bovenaan de lijst (MENU-04). De andere rubrieken hebben geen foto. De sauzen staan nu ook als gewone regels met puntlijn en prijs, in twee kolommen. |
| 5 | Praktisch: rijen van vier met een lijn | Eén lijst, label links en antwoord rechts, alleen witruimte ertussen (INFO-09). |
| 6 | "Wat vermijd je?" onaf | Afgewerkt paneel op een zacht vlak met 14 echte keuzevakjes (7 kolommen op desktop, 2 op gsm) en meteen de waarschuwing: bij een ernstige allergie eerst bellen, friteuse en vet nog niet bevestigd. Daaronder een regel met de uitkomst die onder de kop blijft staan tijdens het scrollen, de schakelaar "Toon alleen wat het zeker niet bevat" (verbergt ook wat onzeker is) en "Wis keuze". Wat je vermijdt wordt doorgestreept met "Bevat ..." erbij; bij onzekere producten wordt het antwoord vet. Eén tabel per rubriek, onder elkaar. |
| 7 | Navbar voelt slecht | Lichte balk van 64 px op het gebroken wit, met een haarlijn eronder zodra je scrolt. Klein woordmerk in inkt, drie links in grijs, status als tekst, één compacte gele knop. |

## De bevindingen van de anti-AI-auditor op v2

| Bevinding | In v3 |
|---|---|
| Praktisch: gelijke rasters van 3 en 4 met kop en dikke lijn | Eén lijst met label links en antwoord rechts. |
| Adres en telefoon 4 keer herhaald | Op Praktisch één keer, plus de voet. Op home in het blok Uren en adres, plus de voet. |
| Placeholder "Dat zetten we hier zodra het bevestigd is" | Weg. Parkeren, terras en betalen aan de toog staan onder "Nog te bevestigen" hieronder. |
| Vage cactusfoto met kraan | Niet gebruikt. |
| Bouwnotities zichtbaar ("twee prijzen, te bevestigen", "twee versies", "wordt nagekeken") | Niet meer op de site. Eén vaste zin: "Allergenen: vraag het ons." Producten waarvan de gegevens nagekeken worden, krijgen die zin ook (nooit een onzekere "Bevat"). Alle notities staan hieronder. |
| Footer herhaalt het gele infoblok | De voet heeft geen uren meer en is geen geel vlak. |
| Index-kolommen scheef, "per product" in de prijskolom | Vaste kolommen (naam, uitleg, prijs, pijl). Allergenen is een gewone link onder de lijst. |
| Vage frietfoto | Niet gebruikt. |
| Hero-zin herhaalt "Bestel online" | De zin zegt waar en wanneer, de knop zegt wat je doet. |
| Beenham op BITE ME-papier | Niet gebruikt. "Van het huis" is nu één beeld (de gele studiofoto van de Ketelburger plaat) met daarnaast twee specialiteiten als tekst: Ketelbekske en Fish & chips. Hun foto's waren gsm-kwaliteit naast studiowerk. |
| "Van De Ketel" | "Van de Ketel". |
| Puntlijn alleen op gsm | Op gsm geen puntlijn, de prijs staat rechts van de naam. |
| Uren breken slecht in de voet op 390 | Geen uren in de voet. |
| system-ui in de fallback | Weg: Helvetica Neue, Helvetica, Arial. |
| "bestelmodule" (intern woord) | Op de site heet het nu "onze webshop". |

Ook nog steeds niet gebruikt: labels, stempels, postzegels, tickets, polaroids, stickers, scheve elementen, statusstip, twee gelijke tegels, zin met miniatuurfoto's.

## Pagina → blok → bibliotheek-ID

| Pagina | Blok | ID |
|---|---|---|
| Alle | Kop (sticky) | HEADER-07 |
| Alle | Gsm-balk | MOBILEBAR-01 |
| Alle | Voet | FOOTER-07 + FOOTER-06 |
| Home | Hero | HERO-12 |
| Home | Wat je bij ons haalt | USP-11 + INFO-08 |
| Home | Van het huis | PRODUCT-09 |
| Home | De kaart | MENU-01 |
| Home | Uren en adres | INFO-08 + FOOTER-07 |
| Kaart | Paginakop | MENU-01 |
| Kaart | Rubriekbalk | MENU-03 |
| Kaart | Rubrieken | MENU-03 + MENU-04 + ALLERGEN-01 |
| Praktisch | Paginakop | INFO-09 |
| Praktisch | Lijst | INFO-09 + INFO-08 + FAQ-08 |
| Allergenen | Paginakop | MENU-01 |
| Allergenen | Wat vermijd je? | ALLERGEN-02 + ALLERGEN-05 |
| Allergenen | Tabel per product | ALLERGEN-05 + ALLERGEN-01 |
| Allergenen | Vragen en diëten | FAQ-08 |
| Privacy | Tekst | MENU-02 |
| 404 | Weg terug | HERO-10 |

## Technische controle

- Status getest op woensdag 12:30, 20:45 en 9:00, vrijdag 12:30 en 21:30, zaterdag 15:00: telkens de juiste tekst. Zonder JS: "Ma tot do 12 tot 21u, vr 13 tot 21u".
- Filter: noten en pindanoten aangevinkt geeft 129 zonder, 7 bevatten het, 51 niet zeker. "Toon alleen wat het zeker niet bevat" laat enkel de 129 staan, "Wis keuze" zet alles terug. Het zijn echte keuzevakjes, dus ze werken met toetsenbord en schermlezer.
- Geen horizontale scroll op 390 px, tikdoelen minstens 44 px (gemeten), geen kapotte links, alle ankers bestaan, alle bestelknoppen gaan naar de-ketel.unipage.eu in hetzelfde tabblad.
- Geen em- of en-dash in HTML, CSS of JS. Geen "ambachtelijk" (ook niet uit de bestelmodule).
- Contrast: inkt op gebroken wit 16,3:1, grijs op gebroken wit 6,6:1, grijs op het paneel 6,1:1, inkt op geel 9,6:1, inkt op het groen achter de hero-tekst rond 6,4:1 (gemeten op de schermafdruk), wit op inkt 17,9:1.
- 404: GitHub Pages toont alleen een 404.html in de hoofdmap van de repo. Deze 404 zet zelf zijn basis op de map `site-v3/`, zodat de links ook vanuit een diep pad kloppen.

## Bouwnotities uit de bestelmodule (niet op de site)

Deze notities stonden in v2 zichtbaar voor klanten. Op de site staat nu enkel "Allergenen: vraag het ons." waar het onzeker is.

| Rubriek | Product | Notitie uit de bestelmodule |
|---|---|---|
| Friet van De Ketel | Romboutje | Halal-versie: allergenen niet gekend. |
| Friet van De Ketel | Julientje | Halal-versie: allergenen niet gekend. |
| Sauzen | Stoofvleessaus | Twee versies met andere gegevens: we tonen ze samen. |
| Sauzen | Stoofvleessaus | Gegevens worden nagekeken, vraag het ons. |
| Sauzen | Curry (koud) | Gegevens worden nagekeken (op de site: vraag het ons). |
| Sauzen | Vegan mayonnaise | Gegevens worden nagekeken (op de site: vraag het ons). |
| Snacks | Paardenlookworst | Gegevens worden nagekeken, vraag het ons. |
| Snacks | Mini loempia's | Twee prijzen in de bestelmodule, te bevestigen. |
| Snacks | Viandel | Halal-versie: allergenen niet gekend. |
| Snacks | Mexicano | Halal-versie: allergenen niet gekend. |
| Snacks | Boulet | Halal-versie: allergenen niet gekend. |
| Snacks | Crizly | Halal-versie: allergenen niet gekend. |
| Snacks | Kipcorn | Halal-versie: allergenen niet gekend. |
| Snacks | Nuggets | Halal-versie: allergenen niet gekend. |
| Snacks | Hotwings krokant | Halal-versie: allergenen niet gekend. |
| Snacks | Kaaskroket | Twee prijzen in de bestelmodule, te bevestigen. |
| Snacks | Kaaskroket | Gegevens worden nagekeken, vraag het ons. |
| Snacks | Garnaalkroket | Gegevens worden nagekeken, vraag het ons. |
| Snacks | Vleeskroket | Gegevens worden nagekeken, vraag het ons. |
| Snacks | Kaassoufflé | Twee prijzen in de bestelmodule, te bevestigen. |
| Snacks | Sitostick | Halal-versie: allergenen niet gekend. |
| Burgers | Bicky burger | Halal-versie: allergenen niet gekend. |
| Burgers | Bicky cheese | Halal-versie: allergenen niet gekend. |
| Burgers | Bicky chicken | Halal-versie: allergenen niet gekend. |
| Burgers | Bicky mexicano | Halal-versie: allergenen niet gekend. |
| Burgers | Fish burger | Gegevens worden nagekeken, vraag het ons. |
| Burgers | Ketel Smash Burger Vegan | Gegevens worden nagekeken, vraag het ons. |
| Uit de ketel en schotels | Stoofvlees | Gegevens worden nagekeken, vraag het ons. |
| Salades en broodjes | Broodje vleeskroket | Gegevens worden nagekeken, vraag het ons. |


Ook niet op de site: de tweede prijs bij Mini loempia's, Kaaskroket en Kaassoufflé (de webshop toont twee prijzen zonder uitleg). We tonen de eerste prijs. Graag bevestigen welke klopt.

## Critique, audit en polish (impeccable)

- **Critique.** Een aparte reviewer (zonder mijn bevindingen) plus de detector. Score 27/40. Zijn oordeel: de kaart is "genuinely premium", de hero doet wat de klant vroeg, de kop is licht en rustig. Zijn kritiek en wat ik deed:
  1. Allergenen (P1): de uitkomst scrolde weg, onzekere producten zagen eruit als veilige, de waarschuwing stond helemaal onderaan. Opgelost: de uitkomst blijft onder de kop staan, onzeker wordt vet, "toon alleen wat het zeker niet bevat" verbergt ook het onzekere, de waarschuwing staat in het paneel, en de tabellen staan onder elkaar in plaats van in twee kolommen.
  2. "Wat je bij ons haalt" (P1) was een raster van twee op twee. Nu één lijst, zoals gepland.
  3. "Van het huis" (P2) had een lege kolom en twee gsm-foto's. Nu één studiofoto met de tekst ernaast, verticaal gecentreerd.
  4. Twee vormen van de hoofdknop (P2). Nu overal geel.
  5. Gsm (P2) was te lang met vijf foto's. Nu drie foto's op home, altijd foto eerst.
  6. Sauzen (P2) stonden in kolommen per prijs met gaten. Nu regels met puntlijn en prijs.
  7. Beweging (P2): fade-in op de hero en op elke sectie brak M7 en M1. Weg.
  8. Kleine punten: de spatie voor "vandaag", "Dorp-Oost" dat afbreekt, het label naast de urentabel, "bestelmodule", de tweede prijs zonder uitleg. Allemaal opgelost.
- **Detector (gerenderd op 390 en 1440, alle pagina's).** Eén melding blijft: "cream-palette" (een warm gebroken wit als ondergrond is een veelgebruikte AI-keuze). Bewust zo gelaten: de klant koos #F7F4EE, en het regelboek verbiedt de combinatie crème + schreefletter + terracotta of salie (B20, K6). Die combinatie is er niet: één schreefloze letter en het geel uit hun eigen foto's. Wil je die melding weg, dan is #FAFAF7 (bijna wit) de wissel van één regel in `site.css`.
- **Audit (technisch).**

  | Onderdeel | Score | Toelichting |
  |---|---|---|
  | Toegankelijkheid | 4/4 | AA overal, echte keuzevakjes en schakelaar, `aria-live` op de uitkomst, skiplink, focusring. |
  | Prestaties | 4/4 | WebP met srcset, lazy loading onder de vouw, geen intro-animatie, geen framework, één lettertypebestand vooraf geladen. |
  | Theming | 3/4 | Tokens voor kleur, maat en ruimte. Alleen licht thema, bewust. |
  | Responsive | 4/4 | Geen overloop op 390, tikdoelen 44 px, gsm-balk, foto eerst op gsm. |
  | Integriteit | 4/4 | Elke sectie draagt een bibliotheek-ID, alleen scherpe eigen foto's, geen bouwnotities voor klanten. |
  | **Totaal** | **19/20** | |

## 30 vragen uit het regelboek (eerlijk)

| # | Vraag (kort) | Moet | Antwoord |
|---|---|---|---|
| 1 | Elke sectie terug te voeren op een echte referentie? | ja | Ja, zie de tabel met bibliotheek-ID's. |
| 2 | Een eigen idee in één zin? | ja | Ja: hun studiofoto's in rust laten spreken, één ding per sectie. |
| 3 | Lettertype bewust gekozen en niet verboden? | ja | Ja, Schibsted Grotesk. |
| 4 | Ergens een eyebrow? | nee | Nee. |
| 5 | Duidelijke typografische hiërarchie? | ja | Ja, schaal van 13 tot 64 px. |
| 6 | Em- of en-dashes? | nee | Nee (grep). |
| 7 | Kleuren uit het merk of de foto's? | ja | Ja, geel uit de studiofoto's. Het gebroken wit is een keuze van de klant, zie de detectormelding. |
| 8 | Echte foto's van de klant? | ja | Ja, alleen de scherpe. |
| 9 | Icoonkaartjes in een rij van drie? | nee | Nee. Alleen een telefoon- en een pijlicoon, in knoppen en links. |
| 10 | Generieke hero (tekst links, beeld rechts, twee knoppen)? | nee | Nee: één volle foto met één knop, de tekst staat op de foto zelf. |
| 11 | Gekleurde zijrand of accentstreep op blokken? | nee | Nee. |
| 12 | Chips of pillen als versiering? | nee | Nee. |
| 13 | Gradient als achtergrond of op tekst? | nee | Nee. (De verlengde groene studioachtergrond is het verloop uit de foto zelf.) |
| 14 | Eén duidelijke hoofdactie per pagina? | ja | Ja, Bestel online. Op home verbergt de kop zijn knop zolang de hero in beeld is. |
| 15 | Meerdere gelijkwaardige knoppen naast elkaar? | nee | Nee. |
| 16 | Stereotiepe lay-out (bento, features-grid, testimonials)? | nee | Nee. |
| 17 | Mobiel eigen ontworpen? | ja | Ja: foto eerst, gsm-balk, minder foto's, puntlijn weg, filter in 2 kolommen. |
| 18 | Gimmickformaat (sticker, stempel, ticket, polaroid, label)? | nee | Nee. |
| 19 | Beweging doelgericht en zuinig? | ja | Ja, alleen reactie op hover, scroll en filter. |
| 20 | `prefers-reduced-motion` gerespecteerd? | ja | Ja, getest. |
| 21 | Bruikbaar zonder JS? | ja | Ja: uren als tekst, elk product toont wat erin zit. |
| 22 | Scroll-jacking, vastgepinde secties, cursoreffecten? | nee | Nee. Sticky zijn alleen kop, rubriekbalk en filteruitkomst. |
| 23 | Contrast AA? | ja | Ja, zie hierboven. |
| 24 | Tikdoelen 44 px? | ja | Ja, gemeten. |
| 25 | Concrete tekst in de toon van de klant? | ja | Ja. |
| 26 | Onzekere info eerlijk benoemd? | ja | Ja: "vraag het ons", friteuse en vet nog te bevestigen. |
| 27 | Verboden woorden? | nee | Nee, ook "ambachtelijk" uit de webshop is eruit gehaald. |
| 28 | Drieslag of "X + Y"-formule? | nee | Nee. |
| 29 | Herkenbaar als De Ketel zonder naam? | ja | Ja, door hun studiofoto's en het woordmerk. Eerlijk: minder uitgesproken dan v2. Dat is de prijs van rust. |
| 30 | Zou een ontwerper dit trots tonen? | ja | Ja: de hero, de kaart en het allergenenpaneel. |

## Nog te bevestigen met de klant

- Frituurvet en of er een aparte friteuse is (bepaalt glutenvrij, vegan, halal).
- Leveringsvoorwaarden, parkeren, terras, betalen aan de toog (staan niet op de site tot ze bevestigd zijn).
- Welke prijs klopt bij Mini loempia's, Kaaskroket en Kaassoufflé.
- 51 producten zonder zekere allergeneninfo in de webshop.
- Studiofoto's van het Ketelbekske en de Fish & chips zouden "Van het huis" sterker maken.
- De privacytekst is een ontwerp.
