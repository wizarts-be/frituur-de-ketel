# Lokaal SEO-onderzoek: Frituur De Ketel Lochristi

Onderzocht op 2026-12-16. Basis: `STRUCTUUR.md`, `content/site-info.md`, de live oude site, de Unipage-bestelsite, websites van concurrenten en gidsen.

**Wat geverifieerd is en wat niet**

- **Geverifieerd** (zelf opgehaald op 2026-12-16): HTML, titles, meta's, JSON-LD en HTTP-statussen van de oude site, Unipage en de sites van de concurrenten, plus de vermeldingen in gidsen (Handelsgids, openingsuren.vlaanderen, Spinach, Inforegio, frituur-in-de-buurt.be).
- **Niet geverifieerd**:
  - Echte Google.be-zoekresultaten en het local pack. Mijn zoektool zoekt niet vanuit België, en Google Maps kon ik niet rechtstreeks openen. Bij "wie rankt" staat dus wie in gidsen en op het web opduikt voor die zoektermen, niet de volgorde op Google.be.
  - Zoekvolumes: er was geen keyword-tool beschikbaar.
  - Core Web Vitals: de PageSpeed-API gaf "quota exceeded".
- Gissingen staan aangeduid met **[gis]**.

---

## 0. Belangrijkste bevindingen (lees dit eerst)

1. **De openingsuren spreken elkaar op drie plaatsen tegen, en Google wijkt waarschijnlijk het meest af.**
   - De oude site en Unipage zeggen allebei: ma–vr open, za–zo gesloten.
   - Spinach en Handelsgids tonen iets helemaal anders: **ma–di gesloten, wo–do 12–21, vr 13–21, za–zo 17–21**. Spinach toont die uren naast "Google Maps rating 4.6 (244 reviews)". **[gis]** Die uren komen dus waarschijnlijk uit het Google Bedrijfsprofiel.
   - Kloppen die uren niet (meer), dan staat De Ketel bij zoekopdrachten als "frituur open" en "frituur in de buurt" op maandag en dinsdag als gesloten, en in het weekend onterecht als open. Dit is het belangrijkste lokale SEO-probleem. Het moet opgelost zijn vóór de lancering (open punt 2 in README).
2. **De Ketel heeft de meeste Google-reviews die ik kon vinden** (4,6 uit ±244, volgens Spinach). Gidsen tonen weinig of niets over de concurrenten. **[gis]** Qua bekendheid zit De Ketel daarom waarschijnlijk sterk in het local pack.
3. **De concurrenten in Lochristi hebben zwakke sites.** Geen enkele heeft het menu met prijzen in HTML, en geen enkele heeft Restaurant-JSON-LD. Een snelle site met het volledige menu, correcte uren en schema loopt dus makkelijk voor.
4. **De Ketel ontbreekt in gidsen** die wel voor "frituur Lochristi" opduiken: openingsuren.vlaanderen, openingsurengids.be en frituur-in-de-buurt.be. Handelsgids en Inforegio staan er onvolledig in (geen telefoon of geen adres).

---

## 1. Concurrenten

### 1.1 Wie duikt op per zoekopdracht

| Zoekopdracht | Wat ik vond (web en gidsen, geen echte Google.be-SERP) |
|---|---|
| frituur Lochristi | Facebook-pagina "Frituur Mathys in LO", **Handelsgids-pagina van De Ketel**, **Inforegio-pagina van De Ketel**, Handelsgids-lijst frituren Lochristi, openingsurengids, frituur-in-de-buurt.be (De Lekkere Friet), Frituur PAPAS (picasso-lochristi.be), frituur-mathys.be, lochristi.frituur-mathys.be. **De eigen site deketellochristi.be stond niet in de resultaten.** |
| frituur Zaffelare | Enkel gidsen (openingsuren.vlaanderen): **De Grote Honger**, Zaffelare-Dorp. Geen eigen site gevonden. |
| frituur Beervelde | Niets relevants. In Beervelde vond ik enkel **Stefansfoodmobiel** (Magretstraat 83, Handelsgids), een foodtruck. **[gis]** Wie in Beervelde zoekt, krijgt van Google vooral frituren in de buurt via Maps. |
| frietjes Lochristi / frituur open / frituur in de buurt | Niet betrouwbaar te meten zonder Belgische locatie. Dit zijn "near me"-zoekopdrachten: Google toont daar het local pack (Maps). De volgorde hangt af van afstand, relevantie, bekendheid (reviews) en of de zaak **nu open** is volgens het bedrijfsprofiel. |

**Graag nakijken** (5 minuten): zoek in een incognitovenster op gsm, vanuit Lochristi, op de zes termen. Noteer per term de top 3 van het local pack. Na de lancering geeft Search Console de echte vertoningen per zoekterm.

### 1.2 Frituren in en rond Lochristi (geverifieerd in gidsen)

| Zaak | Adres | Eigen site | Opmerking |
|---|---|---|---|
| **Frituur De Ketel** | Dorp-Oost 42, Lochristi | deketellochristi.be | Google 4,6 (±244), via Spinach |
| Frituur Mathys (Zeveneken) | Zeveneken-Dorp 15 | frituur-mathys.be | Ook een tweede vestiging "Mathys in Lo" |
| Frituur Mathys in Lo | Dorp-West 26, Lochristi | lochristi.frituur-mathys.be | Woensdag gesloten |
| De Lekkere Friet | Antwerpsesteenweg 88a, Lochristi | delekkerefriet.be | 4,8 (56 stemmen) op frituur-in-de-buurt.be |
| Frituur PAPAS (in Café Picasso) | Dorp-West 24, Lochristi | picasso-lochristi.be/frituur-papas/ | Hamburgers op de bakplaat |
| Frituur Tweety | Dorp-West 22, Lochristi | geen gevonden | **[gis]** mogelijk een oude vermelding: Dorp-West 22/24/26 liggen naast elkaar |
| De Grote Honger | Zaffelare-Dorp, Zaffelare | geen gevonden | |
| De Smesse | Toleindestraat 1, Lochristi | geen (desmesse.be is een ander bedrijf) | |
| Stefansfoodmobiel | Magretstraat 83, Beervelde | geen gevonden | foodtruck |
| In de buurt | Destelbergen (Zoute Zonde, 't Friethoeveke, Frietcultuur), Oostakker, Sint-Amandsberg, Laarne, Wachtebeke (Wim Friet) | | uit openingsuren.vlaanderen |

### 1.3 Wat hun sites goed en slecht doen

**frituur-mathys.be (Zeveneken)**. WordPress/Elementor, de sterkste concurrent qua site.

- **Goed**:
  - title "Hét adres voor verse frietjes & schotels | Frituur Mathys" en een echte meta description
  - één H1
  - Yoast-JSON-LD (WebSite, Place, PostalAddress)
  - een eigen bestelmodule
  - uren per vestiging, betaalmiddelen vermeld (cash, Bancontact, maaltijdcheques)
  - sluitingsdagen op de pagina
  - verhaal ("Van stoofvlees tot belegde broodjes"), label "erkende frituur"
- **Slecht**:
  - geen Restaurant-schema
  - menupagina zonder prijzen in de tekst
  - de uren spreken elkaar tegen (een zomernotitie over "maandag open" terwijl maandag al als open staat)
  - alt-teksten "scar"
  - Zaffelare en Beervelde worden niet genoemd

**lochristi.frituur-mathys.be (Mathys in Lo)**. Kant-en-klaar bestelplatform.

- **Goed**: bestelknop, NAP (naam, adres, telefoon) en btw-nummer, uren in de footer.
- **Slecht**:
  - title "Frituur Mathys in Lo - OFFICIAL WEBSITE"
  - een meta description van ±450 tekens
  - kapotte og:url `http://www..nl` en og:image `http://http://www..be/...`
  - geen H1
  - lege linkteksten op de categorietegels
  - de sluiting op woensdag staat enkel in een banner

**delekkerefriet.be**. WordPress.

- **Goed**: "Lochristi" vaak in de tekst, verhaal en team (vertrouwen), "Bestel online" via order.delekkerefriet.be, adres en telefoon in de footer.
- **Slecht**:
  - title "home - De lekkere friet"
  - twee H1's
  - lorem-ipsum-teamteksten staan live
  - lege alt-teksten
  - de uren verschillen tussen het blok bovenaan en de footer
  - geen menu en geen prijzen

**Frituur PAPAS (picasso-lochristi.be)**. Subpagina van een café.

- **Goed**: title en meta description aanwezig, H1, BreadcrumbList-schema.
- **Slecht**:
  - dunne inhoud: enkel de rubrieken, geen gerechten of prijzen
  - de uren zijn die van het café (tot 01:00)
  - geen "Lochristi" in de H1
  - niet online bestellen

**De oude De Ketel-site** (ter vergelijking):

- title "Frituur de ketel Lochristi – De beste frituur in Lochristi"
- geen meta description, geen H1, geen JSON-LD, geen alt-teksten
- de WordPress-standaardpagina's staan in de sitemap
- geen menu op de site, enkel via Unipage

**Conclusie**: niemand in Lochristi heeft een indexeerbaar menu met prijzen, Restaurant-schema en consequente uren. Dat is de kans.

---

## 2. Keywordset

Vlaamse zoektermen, gegroepeerd per intentie. Volumes kon ik niet meten. De prioriteit is een inschatting **[gis]** op basis van intentie en het aanbod van De Ketel. Gebruik de termen in natuurlijke zinnen, niet als opsomming.

### 2.1 Lokaal en transactioneel (hoogste prioriteit: home, contact, bedrijfsprofiel)

| Term | Varianten | Pagina |
|---|---|---|
| frituur Lochristi | frituur in Lochristi, frietkot Lochristi, frietjes Lochristi, friet Lochristi | Home |
| frituur in de buurt | frituur dichtbij, frietkot in de buurt | (bedrijfsprofiel, home) |
| frituur open | frituur open nu, frituur open vandaag, frituur open maandag/dinsdag | Contact (urentabel), bedrijfsprofiel |
| frituur Zaffelare / Zeveneken / Beervelde | frietjes Zaffelare, frituur Hijfte | Contact ("Vlakbij voor…"), footer |
| frituur online bestellen Lochristi | frietjes afhalen Lochristi, frituur afhaal, bestellen frituur | Home, menu |
| frituur Destelbergen / Oostakker / Wachtebeke | secundair; enkel vermelden, geen aparte pagina's | Contact |

**Let op "frituur open maandag/dinsdag"**: gaat De Ketel echt ma–vr open terwijl veel frituren in de buurt maandag of woensdag dicht zijn, dan is dat een echt voordeel. Met correcte uren in het bedrijfsprofiel pakt De Ketel die zoekopdrachten.

### 2.2 Menu en product (menupagina, H2's per rubriek)

| Groep | Termen | Bron in menu |
|---|---|---|
| Stoofvlees | stoofvlees, stoofvleessaus, friet stoofvlees, stoofvlees met frietjes, varkenswangetjes | Stoofvlees (varkenswangetjes) € 8,10, Stoofvleessaus € 3,10, "Stoofvleessaus De ketel" € 4,90 |
| Kroketten | verse kroketten, ambachtelijke aardappelkroketten, kaaskroket, garnaalkroket, vleeskroket, duo van kroketten | aardappelkroketjes € 0,70/st, kaaskroket € 4,60, duo van kroketten € 17,10, broodje vleeskroket |
| Burgers | Ierse burger, hamburger Lochristi, smash burger, burger met spiegelei, Ketelburger | 24 burgers, Ketelburger plaat € 10,50 |
| Vegetarisch / vegan | vegetarische frituur, vegan frituur, vegan burger Lochristi, vegan mayonaise, veggie snacks | vegan burger € 7,40, Ketel Smash Burger Vegan € 9,70, 19 veggie snacks, vegan mayo |
| Glutenvrij | glutenvrije frituur, glutenvrije snacks, glutenvrije kaaskroket, glutenvrije frikandel | 3 producten, kaaskroket ook lactosevrij |
| Halal | halal frituur, halal snacks, halal kip | 17 halal snacks (Kipcorn H, chicken bites H, …) |
| Schotels en vers uit de ketel | schotel beenham champignonsaus, vol-au-vent, balletjes in tomatensaus, prepare | Schotel beenham € 17,80, vol au vent € 8,40 |
| Huisspecialiteiten (merk) | Ketelbekske, Julientje, Romboutje, Pens 'n Fries, Ketelsaus | eigen namen: weinig zoekvolume, wel sterk voor wie al klant is en voor uniekheid |
| Overige | frieten prijzen, frituur prijzen Lochristi, cadeaubon frituur, kip bucket, bicky burger, frikandel | Cadeaubon € 15/€ 20 |

**Wees voorzichtig met beloftes** (vraag de klant):

- **Halal**: het menu heeft halal *snacks*. Noem het "halal snacks", niet "halal frituur", zolang niet duidelijk is of het frituurvet en de friteuses gescheiden zijn.
- **Vegan en vegetarisch**: zijn de frieten vegan? Dat hangt af van het frituurvet (rundsvet of plantaardig). Vegan zoekers vragen dat expliciet. Spinach en HappyCow zetten De Ketel al als "vegan options".
- **Glutenvrij**: kruisbesmetting in de friteuse. Vermeld wat er glutenvrij is, en of er een aparte friteuse is.

### 2.3 Informatief en navigatie (contact, FAQ)

- "frituur de ketel lochristi", "de ketel lochristi openingsuren", "de ketel menu", "de ketel telefoon" (merk: daar staat de site normaal vanzelf bovenaan)
- "parking Dorp-Oost Lochristi", "frituur met terras Lochristi"
- "betalen met kaart frituur", "maaltijdcheques frituur" **[gis]**: nakijken of De Ketel die aanvaardt. Mathys vermeldt het wel.

### 2.4 Niet op richten

- "frituur zondag open" en "frituur zaterdag open", zolang De Ketel in het weekend dicht is.
- Aparte landingspagina's per deelgemeente ("frituur Zaffelare", "frituur Beervelde"): dat zijn doorway pages. Google ziet ze als spam en ze helpen een zaak met één adres niet. Noem de deelgemeenten in één natuurlijke zin op home of contact. De ranking in Maps komt van het bedrijfsprofiel.

---

## 3. On-page plan per pagina

Het voorstel in `STRUCTUUR.md` is goed (titles met merk en plaats, H1 overal, FAQ enkel met echte antwoorden). Hieronder de verbeteringen.

### Home `/`

| | Voorstel STRUCTUUR.md | Advies |
|---|---|---|
| Title | Frituur De Ketel Lochristi: verse frieten en Ierse burgers (57) | **Frituur De Ketel Lochristi \| Verse frieten, stoofvlees en burgers** (±64, mag; Google kort soms in). Stoofvlees en kroketten onderscheiden De Ketel meer dan "Ierse" (geen gangbare zoekterm **[gis]**). Alternatief met kroketten: "Frituur De Ketel Lochristi \| Verse frieten, kroketten en stoofvlees". |
| Meta | … Bestel online en haal af. | **Frituur De Ketel, Dorp-Oost 42 in Lochristi: verse frieten, ambachtelijke kroketten, eigen stoofvlees en Ierse burgers. Ook vegan, glutenvrij en halal snacks. Bestel online en haal af.** (±190: Google kapt rond 150–160 af, dus de kern staat vooraan). Geen uren in de meta zolang die niet vastliggen. |
| H1 | Frituur De Ketel in Lochristi | Goed. Behouden. "Gevaarlijk lekker" als gewone tekst of `<p>`, niet als H1. |
| H2's | | "Vers gemaakt in De Ketel" (USP's: friet, kroketten, stoofvlees, burgers) · "Onze huisspecialiteiten" · "Ook vegan, glutenvrij en halal" · "Foto's" · "Bezoek ons in Lochristi" (adres, uren, terras, "vlakbij voor Zaffelare, Zeveneken, Beervelde en Destelbergen") |
| Interne links | "Bekijk het hele menu" | Elke USP linkt naar zijn ankerlink op het menu (`/menu/#stoofvlees`, `/menu/#kroketten`, `/menu/#burgers`), de veggie-strook naar `/menu/#veggie`, `/menu/#glutenvrij` en `/menu/#halal`. "Alle foto's" naar `/fotos/`, "Route en openingsuren" naar `/contact/`. Beschrijvende linktekst, niet "lees meer". |

### Menu `/menu/`

| | Voorstel | Advies |
|---|---|---|
| Title | Menu en prijzen \| Frituur De Ketel Lochristi | Goed. |
| Meta | … met prijzen en allergenen. | Goed. Voeg "stoofvlees, kroketten" toe: **Menu en prijzen van Frituur De Ketel in Lochristi: frieten, stoofvlees, kroketten, Ierse burgers, schotels, vegan, glutenvrij en halal snacks. Met allergenen.** |
| H1 | Menu | **Menu en prijzen** (één woord extra, matcht de zoekintentie). |
| H2 per rubriek | ankerlinks | Gebruik H2's met zoekwoorden, niet enkel de Unipage-namen: "Frieten en Ketel-specialiteiten", "Burgers (Ierse burgers en vegan)", "Schotels uit De Ketel", "Vers uit de ketel: stoofvlees, vol-au-vent, balletjes", "Kroketten", "Snacks", "Vegetarisch en vegan", "Glutenvrij", "Halal snacks", "Sauzen", "Broodjes", "Salades", "Sweets", "Dranken", "Cadeaubon". Korte, stabiele ID's (`#stoofvlees`, `#kroketten`, `#halal`). |
| Inhoud | volledig menu | **Volledig menu in HTML** (geen PDF, geen afbeelding, geen iframe). Geen enkele concurrent heeft dat. Per rubriek één à twee zinnen eigen tekst (bv. bij kroketten: "Onze aardappelkroketjes maken we zelf…"), zodat het meer is dan een prijslijst. Bovenaan "Laatst bijgewerkt: [datum]". |
| Allergenen | uitklapper | `<details>`, geen JS nodig. Tekst blijft indexeerbaar. |
| Interne links | | Knop "Bestel online" bovenaan en per rubriek (extern, Unipage), link naar `/contact/` voor de uren. |

**Dubbele inhoud met Unipage**: `de-ketel.unipage.eu/menu.md` en de bestelsite zijn volledig indexeerbaar (robots.txt laat alles toe, geen canonical). Dat is geen probleem: het is een ander domein met een andere functie. Maar het menu op de eigen site moet dezelfde prijzen tonen. Het voorstel om `build.py` het menu uit één gegevensbestand te laten maken is goed. Ververs het vanuit `menu.md` bij elke prijswijziging.

### Foto's `/fotos/`

| | Advies |
|---|---|
| Title | Foto's van onze frieten, burgers en zaak \| Frituur De Ketel Lochristi (of het voorstel; beide goed) |
| Meta | Voorstel is goed. |
| H1 | **Foto's van Frituur De Ketel** in plaats van "Foto's". |
| H2's | Mogen, zonder zichtbare drukte: "Burgers", "Frieten en schotels", "Onze zaak en het terras", "Team". Dat helpt Google Afbeeldingen en de alt-context. |
| SEO-waarde | Laag. Belangrijkste winst: alt-teksten, beschrijvende bestandsnamen (staan al goed in `assets/`), lazy loading. |
| Interne links | Onder de galerij: "Zin gekregen? Bekijk het menu" naar `/menu/`. |

### Contact `/contact/`

| | Voorstel | Advies |
|---|---|---|
| Title | Contact en openingsuren \| Frituur De Ketel Lochristi | Goed. Eventueel "Openingsuren en adres \| …": "openingsuren" is de vaakst gezochte variant **[gis]**. |
| Meta | Adres, openingsuren en telefoonnummer … | Goed. |
| H1 | Contact | **Openingsuren en contact**. |
| H2's | | "Openingsuren" · "Adres en route" (met de zin "Vlakbij voor wie in Zaffelare, Zeveneken, Beervelde of Destelbergen woont") · "Bellen of bestellen" · "Veelgestelde vragen" |
| Uren | tabel | Als echte `<table>` in HTML (niet enkel via JS). Feestdagen en vakantiesluiting in een vaste regel erboven. |
| Kaart | klik om te laden | Goed (privacy en snelheid). Zet er ook een gewone link "Route in Google Maps" bij, naar de URL van het bedrijfsprofiel (niet enkel naar het adres). Zo komen klikken op het profiel terecht. |
| FAQ | | Op contact zetten, zichtbaar, met echte antwoorden van de klant. Zie 4.4 over het schema. |

### Privacy `/privacy/`

`noindex` is optioneel: ze kan gerust geïndexeerd blijven. Wel uit de hoofdnavigatie laten (staat al zo). Geen SEO-werk nodig.

### Overal

- `<html lang="nl-BE">` (de oude site had dat al).
- Canonical per pagina, absolute URL met `https://www.` en een slash achteraan, zoals nu.
- NAP in de footer, als gewone tekst (geen afbeelding), overal exact hetzelfde: **Frituur De Ketel · Dorp-Oost 42, 9080 Lochristi · 0477 94 31 16**.
- Open Graph (og:title, og:description, og:image 1200×630 met burger of friet), voor delen op Facebook en WhatsApp.
- De link "Bestel online" naar Unipage: gewone `<a>` en geen `nofollow`. Het is de eigen bestelsite.

---

## 4. Structured data (JSON-LD)

### 4.1 Wat nog nut heeft en wat achterhaald is

Dit is mijn kennis van de Google-documentatie, niet vandaag nagekeken: herbekijk het bij de bouw op developers.google.com/search/docs.

| Type | Status bij Google | Advies |
|---|---|---|
| `Restaurant` / `FastFoodRestaurant` (LocalBusiness) | Ondersteund. Helpt Google naam, adres, uren, telefoon en menu-URL te koppelen. Geen opvallend rich result, wel nuttig voor de knowledge panel en voor consistentie. | **Doen**, op home (volledig) en eventueel contact. |
| `openingHoursSpecification` | Ondersteund. **Het bedrijfsprofiel weegt zwaarder voor "nu open"**: het schema bevestigt het enkel. | **Doen**, exact gelijk met het bedrijfsprofiel. Feestdagen via `specialOpeningHoursSpecification`. |
| `Menu` / `hasMenu` | Geen eigen rich result bij Google. `hasMenu` (of `menu`) als URL wordt wel gelezen. | `hasMenu: "/menu/"` in het Restaurant-blok: **doen**. Een volledige `Menu` > `MenuSection` > `MenuItem`-boom voor 249 producten is **optioneel**: weinig bekende winst, veel onderhoud. Als het toch komt, uit hetzelfde gegevensbestand genereren (dan is het gratis). Anders enkel de rubrieken met hun specialiteiten. |
| `FAQPage` | Sinds augustus 2023 toont Google FAQ-rich results enkel nog voor bekende overheids- en gezondheidssites. **Een frituur krijgt ze niet.** | Mag (het schaadt niet en andere zoekmachines of AI-tools lezen het misschien), maar verwacht geen uitklappers in Google. Prioriteit laag. Enkel opmaken wat zichtbaar op de pagina staat. |
| `BreadcrumbList` | Ondersteund. Op gsm toont Google sinds 2025 meestal enkel het domein in plaats van het kruimelpad (volgens mij; nakijken). | Bij 4 pagina's weinig waarde. Mag, prioriteit laag. |
| `AggregateRating` / `Review` op de eigen zaak | "Self-serving reviews" (de zaak markeert zijn eigen reviews op de eigen site) komen sinds 2019 niet in aanmerking voor sterren. Google-reviews overnemen in schema mag niet. | **Niet doen.** |
| `potentialAction` / `OrderAction` | Geen rich result. Bestellen via Google loopt via de bestellink in het bedrijfsprofiel of via partners. **[gis]** Of Unipage een Google-bestelpartner is, kon ik niet verifiëren. | Optioneel en onschadelijk. De bestellink in het bedrijfsprofiel is belangrijker. |
| `WebSite` + `SearchAction` (sitelinks-zoekvak) | Het sitelinks-zoekvak is in 2024 door Google stopgezet. | `WebSite` met `name` mag. Geen `SearchAction`. |

**FastFoodRestaurant of Restaurant?** Beide zijn geldige schema.org-types onder `FoodEstablishment`. `FastFoodRestaurant` beschrijft een frituur het best. Google raadt het meest specifieke type aan. Advies: `"@type": "FastFoodRestaurant"`.

### 4.2 Voorbeeld: home (en contact)

De uren hieronder zijn die van Unipage, **voorlopig**. Vervang ze door de bevestigde uren (open punt 2). De geo-coördinaten komen van Spinach (51.097155, 3.837827): controleer ze met de speld in het bedrijfsprofiel. `sameAs` enkel met bestaande eigen profielen.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FastFoodRestaurant",
  "@id": "https://www.deketellochristi.be/#zaak",
  "name": "Frituur De Ketel",
  "alternateName": "De Ketel",
  "slogan": "Gevaarlijk lekker",
  "url": "https://www.deketellochristi.be/",
  "logo": "https://www.deketellochristi.be/assets/logo/de-ketel-logo-512.png",
  "image": [
    "https://www.deketellochristi.be/assets/images/burgers/burger-spiegelei-geel.jpg",
    "https://www.deketellochristi.be/assets/images/zaak/gevel-houten-lamellen.jpg"
  ],
  "telephone": "+32477943116",
  "email": "veerledw@hotmail.com",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "Dorp-Oost 42",
    "postalCode": "9080",
    "addressLocality": "Lochristi",
    "addressRegion": "Oost-Vlaanderen",
    "addressCountry": "BE"
  },
  "geo": { "@type": "GeoCoordinates", "latitude": 51.097155, "longitude": 3.837827 },
  "hasMap": "https://maps.google.com/?cid=VUL_IN_UIT_BEDRIJFSPROFIEL",
  "areaServed": ["Lochristi", "Zaffelare", "Zeveneken", "Beervelde", "Destelbergen"],
  "servesCuisine": ["Belgisch", "Frieten", "Burgers"],
  "priceRange": "€",
  "currenciesAccepted": "EUR",
  "paymentAccepted": "Cash, Bancontact",
  "acceptsReservations": false,
  "hasMenu": "https://www.deketellochristi.be/menu/",
  "openingHoursSpecification": [
    { "@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday"], "opens": "12:00", "closes": "21:00" },
    { "@type": "OpeningHoursSpecification", "dayOfWeek": "Thursday", "opens": "12:00", "closes": "21:15" },
    { "@type": "OpeningHoursSpecification", "dayOfWeek": "Friday", "opens": "12:00", "closes": "21:30" }
  ],
  "potentialAction": {
    "@type": "OrderAction",
    "target": {
      "@type": "EntryPoint",
      "urlTemplate": "https://de-ketel.unipage.eu/",
      "actionPlatform": ["https://schema.org/DesktopWebPlatform", "https://schema.org/MobileWebPlatform"]
    },
    "deliveryMethod": "https://purl.org/goodrelations/v1#DeliveryModePickUp"
  },
  "sameAs": [
    "https://www.facebook.com/frituurdeketel/"
  ]
}
</script>
```

Opmerkingen:

- Gesloten dagen (za, zo) **niet** opnemen: wat niet in de lijst staat, telt als gesloten.
- `paymentAccepted` en `email` enkel als de klant ze bevestigt. Het mailadres is persoonlijk (open punt 5): weglaten mag.
- Logo: liefst PNG of SVG zonder witte rand, minstens 112×112 px.
- Feestdagen of vakantie, bv.:
  ```json
  "specialOpeningHoursSpecification": [
    { "@type": "OpeningHoursSpecification", "validFrom": "2026-12-24", "validThrough": "2027-01-01", "opens": "00:00", "closes": "00:00" }
  ]
  ```
  `opens` en `closes` op 00:00 betekent: gesloten. Zet dit enkel als het echt onderhouden wordt. Een verlopen sluiting die blijft staan, doet meer kwaad dan goed.
- Op subpagina's niet het hele blok herhalen. Verwijs met `{"@id": "https://www.deketellochristi.be/#zaak"}` vanuit een `WebPage` (`about` of `mainEntity`), of zet het volledige blok enkel op home en contact (zoals STRUCTUUR.md voorstelt).

### 4.3 Menu (`/menu/`), verkort voorbeeld

```json
{
  "@context": "https://schema.org",
  "@type": "Menu",
  "@id": "https://www.deketellochristi.be/menu/#menu",
  "name": "Menu Frituur De Ketel",
  "inLanguage": "nl-BE",
  "hasMenuSection": [
    {
      "@type": "MenuSection",
      "name": "Vers uit de ketel",
      "hasMenuItem": [
        { "@type": "MenuItem", "name": "Stoofvlees (varkenswangetjes)",
          "offers": { "@type": "Offer", "price": "8.10", "priceCurrency": "EUR" } }
      ]
    },
    {
      "@type": "MenuSection",
      "name": "Glutenvrij",
      "hasMenuItem": [
        { "@type": "MenuItem", "name": "Glutenvrije kaaskroket (ook lactosevrij)",
          "suitableForDiet": "https://schema.org/GlutenFreeDiet",
          "offers": { "@type": "Offer", "price": "4.10", "priceCurrency": "EUR" } }
      ]
    }
  ]
}
```

`suitableForDiet` bestaat voor `GlutenFreeDiet`, `VeganDiet`, `VegetarianDiet` en `HalalDiet`. Gebruik het enkel als de klant het bevestigt (zie 2.2). Prijzen met een punt als decimaalteken.

### 4.4 FAQ

Zichtbare FAQ op contact: ja, want bezoekers vragen het echt (online bestellen, levering, glutenvrij/vegan/halal, kaart betalen, parking, cadeaubon, terras). `FAQPage`-JSON-LD: optioneel, geen Google-rich result (zie 4.1). Antwoorden kort en feitelijk. Enkel met de antwoorden van de klant.

---

## 5. Google Bedrijfsprofiel, reviews en consistentie

### 5.1 Huidige toestand per bron (geverifieerd, 2026-12-16)

| Bron | Naam | Adres | Telefoon | Website | Uren |
|---|---|---|---|---|---|
| Oude site | "Frituur de ketel" | Dorp-Oost 42 | 0477 94 31 16 | | ma–do 12–21, vr 13–21, za–zo dicht |
| Unipage | "De Ketel " (spatie achteraan), title "Bestel online bij De Ketel  Lochristi" (dubbele spatie) | Dorp-Oost 42, 9080 Lochristi | 0477943116 | | ma–wo 12–21, do 12–21:15, vr 12–21:30, za–zo dicht. Levering uit (`delivery: false`) |
| Google (via Spinach **[gis]**) | | | | | **ma–di dicht, wo–do 12–21, vr 13–21, za–zo 17–21**. 4,6 uit ±244 |
| Handelsgids | Frituur De Ketel | Dorp-Oost 42 | **ontbreekt** | **ontbreekt** | zelfde als Spinach. 51 reviews, laatste 2025-06-12 |
| Spinach | Frituur De Ketel | Dorp-Oost 42 | +32 477 943 116 | deketellochristi.be | zelfde als hierboven. "Outdoor seating only" |
| Inforegio | Frituur De Ketel | **ontbreekt** | **ontbreekt** | deketellochristi.be | **ontbreekt** |
| HappyCow | Frituur De Ketel | 42 Dorp-Oost | +32-477943116 | | (pagina niet leesbaar) |
| Facebook | facebook.com/frituurdeketel | | | | niet nagekeken (vraagt een login) |
| openingsuren.vlaanderen, openingsurengids.be, frituur-in-de-buurt.be | **staat er niet in** | | | | |

### 5.2 Acties bedrijfsprofiel (in volgorde)

1. **Toegang**: wie beheert het profiel? Laat de klant Wizarts als beheerder toevoegen (niet als eigenaar).
2. **Uren**: één bron van waarheid kiezen (open punt 2). Dan tegelijk zetten in het bedrijfsprofiel, Unipage, de nieuwe site en Facebook. **Speciale uren** invullen voor feestdagen en vakantie: Google vraagt daar actief naar, en "frituur open" hangt ervan af.
3. **Naam**: "Frituur De Ketel", zoals op het uithangbord. Geen "Lochristi" of "beste frituur" toevoegen als dat niet op de gevel staat: dat is tegen de richtlijnen van Google en kan schorsing opleveren.
4. **Categorie**: primaire categorie het meest specifieke dat Google voor een frituur aanbiedt. **[gis]** In het Nederlands bv. "Snackbar" of "Frituur": kijk na wat het profiel nu heeft en wat de lijst aanbiedt, en vergelijk met de categorieën van Mathys en De Lekkere Friet. Secundair: "Hamburgerrestaurant", "Afhaalrestaurant" of gelijkaardig.
5. **Links**: website `https://www.deketellochristi.be/`, menulink `https://www.deketellochristi.be/menu/`, bestellink (Order ahead) `https://de-ketel.unipage.eu/`. Een UTM-tag op de websitelink (`?utm_source=google&utm_medium=organic&utm_campaign=gbp`) maakt het verkeer meetbaar.
6. **Kenmerken**: terras, afhalen, geen levering, kaartbetaling, vegetarische en vegan opties, enkel wat klopt. Halal en glutenvrij enkel na bevestiging (2.2).
7. **Menu en producten**: de huisspecialiteiten als producten met foto en prijs (Ketelbekske, stoofvlees, Ketelburger plaat, vegan smash burger, kroketten).
8. **Foto's**: de studioreeks burgers, gevel (helpt mensen de zaak te vinden), interieur en terras, team. Liever een paar nieuwe dan 35 oude Facebook-exports. Elke maand een paar foto's erbij houdt het profiel actief **[gis: geen hard rankingsignaal, wel aanbevolen door Google]**.
9. **Updates of posts**: optioneel, bv. bij vakantiesluiting of een nieuw gerecht.

### 5.3 Reviews

- Het aantal (±244, 4,6) is al sterk vergeleken met wat ik vond van de concurrenten. Doel: een gestage stroom nieuwe reviews. Bij lokale ranking telt ook hoe recent ze zijn **[gis, gangbare praktijk]**.
- **Vragen**: QR-code met de korte reviewlink van het profiel (te vinden in het bedrijfsprofiel, "Vraag om reviews") op de toog, op een sticker op de friet- of afhaalzak en op het kasticket. Unipage: nakijken of de bevestigingsmail een eigen tekst of link toelaat **[gis]**. Unipage-data toont `has_marketing: true`.
- **Niet doen**: korting of gratis friet in ruil voor een review (tegen het beleid van Google), enkel tevreden klanten vragen (review gating), of zelf of personeel reviews laten schrijven.
- **Antwoorden** op alle reviews, ook de negatieve: kort, persoonlijk en met de naam van het gerecht ("Fijn dat het stoofvlees gesmaakt heeft!"). Dat herhaalt natuurlijke zoekwoorden.
- De slogan "Was 't lekker, vertel 't door!!" van de oude site werkt als review-call-to-action: op de site in de afsluitende sectie of footer zetten met een link naar de reviewlink.
- Geen reviewsterren als schema op de eigen site (zie 4.1). Een paar quotes als gewone tekst mag, met toestemming en bron.

### 5.4 Consistentie (NAP)

| Veld | Vaste schrijfwijze |
|---|---|
| Naam | Frituur De Ketel |
| Adres | Dorp-Oost 42, 9080 Lochristi |
| Telefoon | 0477 94 31 16 (internationaal +32 477 94 31 16) |
| Website | https://www.deketellochristi.be/ |
| Bestellen | https://de-ketel.unipage.eu/ |

Te corrigeren:

- **Unipage**: winkelnaam "De Ketel " zonder spatie achteraan, of "Frituur De Ketel". Uren gelijkzetten. Vragen of title en description in te stellen zijn.
- **Handelsgids**: telefoon en website toevoegen, uren controleren (gratis claimen **[gis]**).
- **Inforegio**: adres, telefoon en uren toevoegen.
- **Spinach en HappyCow**: uren corrigeren als Google gecorrigeerd is. Deze sites lijken uren over te nemen **[gis]**, dus ze volgen misschien vanzelf.
- **openingsuren.vlaanderen, openingsurengids.be, frituur-in-de-buurt.be**: De Ketel laten toevoegen. Deze gidsen duiken op voor "frituur Lochristi" en "frituur Zaffelare".
- **Facebook**: uren, adres en een websitelink naar de nieuwe site (nu nagaan wat er staat).
- **Instagram**: er is geen eigen account (open punt 4). `sameAs` en de footer enkel met wat bestaat. Een locatiepagina is geen eigen profiel.

---

## 6. Technisch

### 6.1 Oude URL's en redirects (geverifieerd met HTTP-statussen)

Huidig: http en het domein zonder www sturen met een 301 door naar `https://www.deketellochristi.be/`. De sitemap is `/wp-sitemap.xml` (`/sitemap.xml` stuurt daar met een 301 naartoe).

| Oude URL | Nu | Nieuwe site |
|---|---|---|
| `/` | 200 | `/` (blijft) |
| `/fotos/` | 200 | `/fotos/` (blijft) |
| `/contact/` | 200 | `/contact/` (blijft) |
| `/hello-world/` | 200, staat in de sitemap | 301 → `/` |
| `/sample-page/` | 200, staat in de sitemap | 301 → `/` |
| `/category/uncategorized/` | 200, staat in de sitemap | 301 → `/` |
| `/2024/09/` (datumarchief) | 200 | 301 → `/` |
| `/home/` | 301 → `/` | 301 → `/` |
| `/feed/` | 302 → `/` | 301 → `/` (of 410) |
| `/?p=1`, `/?page_id=2` | 301 naar hello-world of sample-page | geeft vanzelf de homepage. Geen actie nodig |
| `/wp-sitemap.xml`, `/wp-sitemap-*.xml` | 200 | 301 → `/sitemap.xml` |
| `/wp-content/uploads/2024/09/*.jpg` | 200 | 301 per bestand naar het nieuwe pad uit `_source/asset-map.tsv` (behoudt eventuele vindbaarheid in Google Afbeeldingen). Minimum: 301 naar `/fotos/`. |
| `/wp-admin/`, `/wp-login.php` | | 404 laten (niet doorsturen) |

Behoud: `https://www.` als canonieke host, de slash achteraan, en de 301's van http en zonder www.

**Hosting is nog onbekend.** Voorbeeld voor nginx (de huidige server draait nginx):

```nginx
location = /hello-world/            { return 301 /; }
location = /sample-page/            { return 301 /; }
location ^~ /category/              { return 301 /; }
location ~ ^/\d{4}/\d{2}/?$         { return 301 /; }
location = /home/                   { return 301 /; }
location = /feed/                   { return 301 /; }
location ~ ^/wp-sitemap.*\.xml$     { return 301 /sitemap.xml; }
# per foto, gegenereerd uit _source/asset-map.tsv:
location = /wp-content/uploads/2024/09/119992560_610693076290308_6966108539356034818_n.jpg { return 301 /assets/images/burgers/burger-spiegelei-geel.jpg; }
```

Wordt het later toch WordPress (wp-builder-agent): dezelfde tabel in de Redirection-plugin of in de redirects van het SEO-plugin. Dan ook de standaardberichten en -pagina's verwijderen en de categorie-archieven uitzetten.

**Na de lancering**:

- Search Console: domeineigendom (DNS) verifiëren en `sitemap.xml` indienen.
- Na een paar dagen in het rapport "Pagina's" de oude URL's nakijken.
- Search Console koppelen aan het bedrijfsprofiel is niet mogelijk, maar wel apart opvolgen.
- `robots.txt` met `Sitemap: https://www.deketellochristi.be/sitemap.xml`.
- In de sitemap enkel `/`, `/menu/`, `/fotos/`, `/contact/` en eventueel `/privacy/`.

### 6.2 Snelheid op gsm

Meting van de oude home (curl, 2026-12-16):

- HTML 74 KB, TTFB ±0,25 s
- 21 `<script>`-tags, 22 stylesheet-verwijzingen, 5 verwijzingen naar Google Fonts
- 9 afbeeldingen (±218 KB), 1 `srcset`

Core Web Vitals kon ik niet meten (PageSpeed-API-quotum). Draai PageSpeed Insights (mobiel) op de oude site als nulmeting vóór de lancering.

Voor de nieuwe site:

- **Geen pagebuilder of jQuery**: statische HTML met een paar KB CSS en JS. De open/gesloten-functie en de lightbox in vanilla JS, met `defer`.
- **Fonts**: zelf hosten (WOFF2, enkel de nodige gewichten, `font-display: swap`), het kopfont preloaden. Geen Google Fonts-CDN (dat is ook beter voor de privacy, GDPR).
- **LCP op home** is de herofoto:
  - `<img>` in de HTML, niet als CSS-achtergrond
  - `fetchpriority="high"`, geen `loading="lazy"`
  - `<link rel="preload" as="image" imagesrcset=…>` bij een responsive hero
- **CLS**: `width` en `height` (of `aspect-ratio`) op elke afbeelding, ook in de galerij. Vaste hoogte voor de open/gesloten-regel, zodat de JS niets doet verspringen.
- **Kaart**: enkel laden na een klik (staat al in de structuur). Unipage nooit als iframe op de site, enkel als link.
- **Doelen**: LCP < 2,5 s, CLS < 0,1, INP < 200 ms (de grenzen van Google). Met statische HTML en goede afbeeldingen haalbaar: verwacht LCP ruim onder 2 s **[gis]**.

### 6.3 Afbeeldingen

Gemeten in `assets/images/`: 35 JPG's, samen ±5,9 MB. Grootste: `zaak/stoepbord-krijt.jpg` 732 KB, `zaak/terras-parasols.jpg` 440 KB, `sfeer/aardappelzak-muur-sauzen.jpg` 332 KB. Bronresolutie 720 tot 1440 px (Facebook-exports).

- **Formaat**: AVIF of WebP met een JPG-fallback via `<picture>`, of enkel WebP (breed ondersteund). Doel: ±60–150 KB per foto op volle breedte, ±20–40 KB per galerijthumbnail.
- **Responsive**: `srcset` met 400, 800 en 1200 (nooit groter dan de bron, dus maximaal 1440). `sizes` juist zetten, bv. `(min-width: 900px) 33vw, 100vw` in de galerij.
- **Lazy**: `loading="lazy"` en `decoding="async"` op alles onder de vouw, niet op de hero.
- **Bestandsnamen**: de nieuwe namen in `assets/` zijn al beschrijvend (bv. `burger-spiegelei-geel.jpg`). Behouden, eventueel met "de-ketel" ervoor voor Google Afbeeldingen (niet nodig).
- **Alt-teksten**: beschrijvend, wat er te zien is, zonder keyword-stapeling. Plaatsnaam enkel waar het natuurlijk is:
  - "Ierse burger met spek en spiegelei op een geel bord"
  - "Gevel van Frituur De Ketel aan Dorp-Oost in Lochristi"
  - "Terras met parasols voor de frituur"
- **Logo**: als SVG (open punt 1). Nu enkel een JPG van 512 px met een witte achtergrond.
- **Metadata**: EXIF strippen bij het converteren. Geen invloed op ranking, wel kleiner.
- **og:image**: één aparte afbeelding van 1200×630.

---

## 7. Prioriteiten

| # | Actie | Waarom | Wie |
|---|---|---|---|
| 1 | Uren vastleggen en overal gelijk zetten (bedrijfsprofiel, Unipage, site, Facebook) | "frituur open" en "in de buurt" hangen ervan af; nu drie versies | klant + Wizarts |
| 2 | Beheertoegang tot het bedrijfsprofiel, categorie, links (site, menu, bestellen), kenmerken en foto's nakijken | grootste lokale hefboom | klant + Wizarts |
| 3 | Volledig menu in HTML met H2's per rubriek en ankerlinks | geen concurrent heeft het; dekt stoofvlees, kroketten, vegan, glutenvrij en halal | Wizarts |
| 4 | Redirects (6.1), sitemap, Search Console | geen verlies bij de overstap, WordPress-resten weg | Wizarts |
| 5 | `FastFoodRestaurant`-JSON-LD met uren en `hasMenu` | consistentie, knowledge panel | Wizarts |
| 6 | Afbeeldingen naar WebP of AVIF met responsive formaten, zelf gehoste fonts | snelheid op gsm | Wizarts |
| 7 | Review-QR aan de toog en op de zakken, antwoorden op reviews | stroom recente reviews | klant |
| 8 | Gidsen aanvullen of laten toevoegen (Handelsgids, Inforegio, openingsuren.vlaanderen, openingsurengids, frituur-in-de-buurt) | duiken op voor "frituur Lochristi/Zaffelare" | Wizarts of klant |
| 9 | Halal, vegan en glutenvrij precies omschrijven (frituurvet, aparte friteuse) | vertrouwen, juiste zoekers | klant |
| 10 | FAQ (zichtbaar), BreadcrumbList, Menu-schema | weinig rich-result-winst | Wizarts, laag |

### Extra vragen voor de klant (aanvulling op de open punten in README)

- Welke uren staan nu in het Google Bedrijfsprofiel, en wie beheert het?
- Welk frituurvet? Zijn de frieten vegetarisch of vegan? Is er een aparte friteuse voor glutenvrij of halal?
- Betaalmiddelen: Bancontact, Payconiq, maaltijdcheques?
- Is er ook binnen plaats om te eten, of enkel het terras? (Spinach zegt "outdoor seating only".)
- Vakantie- en feestdagsluitingen voor 2027?

---

## Bronnen

- Oude site: https://www.deketellochristi.be/ (HTML, robots.txt, wp-sitemap.xml, statuscodes)
- Unipage: https://de-ketel.unipage.eu/ en https://de-ketel.unipage.eu/menu.md
- Concurrenten: https://frituur-mathys.be/ · https://lochristi.frituur-mathys.be/ · https://delekkerefriet.be/ · https://www.picasso-lochristi.be/frituur-papas/
- Gidsen: https://www.handelsgids.be/sector/lochristi/frituren/ · https://www.handelsgids.be/lochristi/frituur-de-ketel-1/ · https://www.openingsuren.vlaanderen/frituren/9080-lochristi · https://spinach.guide/venues/frituur-de-ketel-114110/ · https://www.inforegio.be/frituur-de-ketel-lochristi · https://frituur-in-de-buurt.be/frituren-in-lochristi/de-lekkere-friet-lochristi-in-lochristi/ · https://www.happycow.net/reviews/frituur-de-ketel-lochristi-236706
