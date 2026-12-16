# UX-onderzoek en testplan: Frituur De Ketel Lochristi

Opgesteld 2026-12-16. Basis voor het wireframe van de nieuwe site (zie `../STRUCTUUR.md`) en voor agent-gebaseerde gebruikerstests van dat wireframe.

Context: frituur met afhaal, online bestellen via Unipage (extern, `https://de-ketel.unipage.eu/`), bellen als tweede kanaal (0477 94 31 16). Bezoekers zitten vooral op gsm, wonen in de buurt en beslissen vaak nu wat ze vandaag eten.

**Hoe sterk is het bewijs?** Elke bevinding krijgt een label:

- **A**: onafhankelijk onderzoek of norm (Nielsen Norman Group, Baymard Institute, W3C, FAVV, Europese Commissie).
- **B**: data van Google (groot, maar vaak ouder en met eigen belang bij mobiel zoeken).
- **C**: enquêtes van leveranciers van restaurantsoftware (Toast, Menufy, Owner.com, OpenTable). Richtinggevend, niet hard.

Specifiek onderzoek naar frituur- of restaurantsites bestaat bijna niet bij NN/g of Baymard (Baymard publiceert wel over food delivery, maar de details zitten achter een betaalmuur). Veel aanbevelingen hieronder zijn dus vertalingen van algemeen mobiel en e-commerce-onderzoek naar deze situatie. Waar dat zo is, staat het erbij.

---

## Deel 1: onderzoek

### 1.1 Wat bezoekers komen doen (top tasks)

Het idee van top tasks (Gerry McGovern): een site draait om de 5 à 10 taken die voor bezoekers het meest tellen, de rest is bijzaak ([University of Glasgow, Top Tasks](https://www.gla.ac.uk/myglasgow/ux/explore/toptasks)).

Voor een frituur zijn dat, in volgorde van waarschijnlijke frequentie:

| # | Taak | Vraag in het hoofd van de bezoeker | Bewijs |
|---|---|---|---|
| 1 | Open of niet | "Kan ik er nu nog terecht, en tot wanneer?" | Mobiele zoekopdrachten met "open now" + "near me" groeiden in twee jaar met meer dan 200%, "food open now" 2,1x op een jaar (B, [Think with Google, near me searches](https://thinkwithgoogle.com/consumer-insights/near-me-searches/)) |
| 2 | Bestellen | "Waar druk ik om te bestellen?" | 55% van de online foodbestellers bestelde binnen 15 minuten nadat ze zin kregen, 15% binnen 5 minuten (A, [Baymard, Food Delivery quantitative insights 2026](https://baymard.com/research-articles/food-delivery-and-takeout-quantitative-ux-insights-2026)) |
| 3 | Menu en prijzen | "Wat hebben ze en wat kost het?" | 59% besliste al eens niet te bestellen omdat menu, uren of bestelmogelijkheid niet te vinden waren (C, [Menufy-enquête 2026, n=1.000 VS](https://restaurant.menufy.com/article/5-things-costing-your-restaurant-orders)) |
| 4 | Bellen | "Wat is het nummer, kan ik er gewoon op tikken?" | 70% van de mobiele zoekers belde al rechtstreeks vanuit de zoekresultaten (B, [Google click-to-call studie](https://www.thinkwithgoogle.com/_qs/documents/1454/click-to-call_research-studies_hz2ytgv.pdf)) |
| 5 | Adres en route | "Waar is het, hoe rij of fiets ik erheen?" | OpenTable noemt adres met Maps-link, actuele uren en telefoonnummer de kern (C, [OpenTable](https://restaurant.opentable.com/resources/?p=3208)) |
| 6 | Allergenen en dieet | "Kan ik hier veilig eten?" | Wettelijk verplicht beschikbaar te stellen (A, FAVV, zie 1.6). Baymard: dieet- en allergiebehoeften hebben bij grote spelers "no supported path at any decision point" (A, [Baymard benchmark 2026](https://baymard.com/blog/food-delivery-and-takeout-ux-benchmark-2026)) |
| 7 | Parkeren | "Kan ik er even stoppen?" | Geen onderzoek gevonden; logisch voor afhaal in een dorpskern. Opgenomen als FAQ-vraag in STRUCTUUR.md |
| 8 | Sfeer en vertrouwen | "Is het lekker, is het proper?" | 4% leest nooit reviews, Google is de meest gebruikte reviewbron (83%) (C, [BrightLocal 2025](https://www.brightlocal.com/learn/local-consumer-review-survey-2025/)). Bezoekers zoeken foto's van gerechten (C, [Owner.com](https://www.owner.com/blog/restaurant-website-design)) |

**Gevolg voor het ontwerp**

- Taken 1 tot 4 moeten zonder scrollen bereikbaar zijn op een gsm van 390 x 844 px: status "nu open tot 21:00", knop "Bestel online", tikbaar telefoonnummer. Dat staat al in STRUCTUUR.md (hero) en klopt met het bewijs.
- Taken 5 en 6 binnen één tik vanaf home (Contact, Menu).
- Veel bezoekers komen niet via de homepage binnen maar via Google, waar uren, nummer en route al zichtbaar zijn. Daarom moeten uren op de site en in het Google Bedrijfsprofiel exact gelijk zijn (open punt 2 in README.md). Verschillende uren op twee plaatsen is het slechtste geval: de bezoeker weet niet wie gelijk heeft.

### 1.2 Menu op mobiel

**Geen PDF.** NN/g: "Do not use PDFs to present digital content that could and should otherwise be a web page." PDF's laden traag op mobiel, zijn gemaakt voor papier, dwingen tot "pinch, zoom, squint, and scroll around out of context" en breken de Terug-knop (A, [NN/g, PDF: Still Unfit for Human Consumption, 20 Years Later, 2020](https://www.nngroup.com/articles/pdf-unfit-for-human-consumption/)). Een HTML-menu is ook vindbaar voor Google ([Owner.com](https://www.owner.com/blog/common-restaurant-website-mistakes), C).

**Lengte.** 249 producten in 23 rubrieken is lang. Wat het onderzoek zegt:

- In-page links (inhoudstafel bovenaan) werken voor lange inhoud die in duidelijke blokken uiteenvalt, en vooral voor bezoekers met een concrete vraag. Label ze ("Op deze pagina") en maak duidelijk dat ze op dezelfde pagina blijven (A, [NN/g, In-Page Links for Content Navigation](https://www.nngroup.com/articles/in-page-links-content-navigation/)).
- Op mobiel zijn accordeons vaak beter dan in-page links omdat ze de pagina korter maken. Wel: lange accordeoninhoud vraagt een manier om snel terug te springen of te sluiten. Gebruik een pijltje (caret) als signaal (A, [NN/g, Accordions on Mobile](https://www.nngroup.com/articles/mobile-accordions/), [Accordion Icons](https://www.nngroup.com/articles/accordion-icons/)).
- Accordeons zijn af te raden als bezoekers het grootste deel van de inhoud nodig hebben (A, [NN/g, Accordions on Desktop](https://www.nngroup.com/articles/accordions-on-desktop/)). Voor een menu is dat niet zo: niemand leest alle 249 producten.
- Horizontaal scrollende rijen (bv. een strook met rubrieknamen) worden vaak niet herkend als scrollbaar. Laat het laatste item zichtbaar afgesneden zien zodat duidelijk is dat er meer is (A, [Baymard, Image Gallery UX: Always Signpost Hidden Thumbnails](https://baymard.com/blog/truncating-product-gallery-thumbnails), [Baymard, Avoid Horizontal Tabs](https://baymard.com/blog/avoid-horizontal-tabs)). Dat is vertaald van productpagina's naar een menu.
- Sticky balken: klein houden, ondoorzichtige achtergrond, geen animatie, tikdoelen van minstens 1 x 1 cm. Een balk die terugkomt bij omhoog scrollen werkt goed op mobiel (A, [NN/g, Sticky Headers: 5 Ways to Make Them Better](https://www.nngroup.com/articles/sticky-headers/)).

**Aanbeveling voor `/menu/`**

1. Bovenaan een rij snelkeuzes voor de vragen die het meest gesteld worden: **Glutenvrij · Vegetarisch en vegan · Halal · Specialiteiten**. Die zijn geen filter op 249 producten maar sprongen naar de juiste rubriek. Baymard ziet net het ontbreken van zulke dieetpaden als grootste tekort bij grote bestelsites (A).
2. Daaronder een inhoudstafel met alle rubrieken als grote tikvlakken (2 kolommen), gelabeld "Rubrieken".
3. Rubrieken als secties met kop. Op mobiel: de 4 à 5 belangrijkste rubrieken (Frieten, Burgers, Snacks, Sauzen, Schotels) open, de rest dicht als accordeon. Alles dicht verbergt te veel; alles open maakt een pagina van ongeveer 25 schermen.
4. Een sticky balk met de huidige rubriek en een knop "Rubrieken" die terugspringt naar de inhoudstafel. Plus "Bestel online" in dezelfde balk.
5. **Zoekveld**: bij 249 producten nuttig voor wie een naam kent ("bicky", "stoofvlees", "pens"). Licht houden: filteren op de pagina zelf, zonder nieuwe pagina, met tolerantie voor hoofdletters en accenten. Geen onderzoek gevonden dat dit specifiek voor restaurantmenu's meet; het is een redelijke vertaling van e-commerce-zoeken. Een test moet uitwijzen of het gebruikt wordt (zie P04 en P08).
6. Per product: **naam, prijs, korte omschrijving** op één blik. Prijs rechts uitgelijnd, altijd zichtbaar, zelfde notatie (€ 4,40).
7. Per product de allergenen als korte tekstregel of iconen **met tekst** ("gluten, ei, melk"). Iconen alleen zijn niet toegankelijk en niet iedereen kent ze. Zie 1.6.
8. Onder elke rubriek of onderaan: "Prijzen onder voorbehoud, de actuele prijzen staan in de bestelmodule" plus link.

**Data-kwaliteit om op te lossen voor het menu online gaat** (gevonden in `_source/bestelplatform/unipage-menu-2026-12-16.md`):

- 80 van de 249 producten hebben geen allergeneninfo, waaronder alle frieten en de drie glutenvrije producten. Op de site mag "geen info" er niet uitzien als "bevat niets". Toon dan "Allergenen: vraag het ons" met telefoonnummer.
- **Ketel Smash Burger Vegan** heeft als allergeen "ei". Vegan en ei sluit elkaar uit: navragen bij de klant.
- **Vleeskroket** bevat volgens de data pindanoten. Onverwacht voor een kroket, dus belangrijk om goed te tonen (en na te vragen).
- De vraag "in welk vet worden de frieten gebakken en is er een aparte friteuse voor glutenvrij" wordt nergens beantwoord. Voor coeliakie, vegetariërs en halal is dat de eerste vraag (zie 1.6).

### 1.3 Knoppen en de overstap naar Unipage

**Eén hoofdactie, één tweede actie.** "Bestel online" is de hoofdknop (gevuld, hoog contrast, overal dezelfde tekst en kleur). "Bel 0477 94 31 16" is de tweede actie (omlijnd of als tekstlink met icoon). Twee even zware knoppen naast elkaar laten de bezoeker kiezen waar het ontwerp had moeten kiezen. Dit is algemene visuele-hiërarchie-praktijk; specifiek onderzoek voor restaurants vonden we niet.

**Waar de knop staat**

- In de hero, in de sticky header (op gsm: logo, "Bestel online", menuknop) en in het afsluitende blok van elke pagina.
- Op `/menu/` ook in de sticky balk: wie het menu leest, is op het punt van beslissen.
- Navigatie: Menu, Foto's, Contact zijn 3 links. NN/g raadt aan om op mobiel 4 of minder hoofdlinks zichtbaar te tonen in plaats van ze in een hamburger te steken: verborgen navigatie verlaagt de vindbaarheid met meer dan 20% (A, [NN/g, Hamburger Menus and Hidden Navigation Hurt UX Metrics](https://www.nngroup.com/articles/hamburger-menus/)). Met 3 links plus de bestelknop kan dat zonder hamburger, als de breedte het toelaat. Lukt dat niet, dan minstens "Menu" en "Bestel online" zichtbaar houden.

**De overstap naar een andere site**

- Zeg vooraf wat er gebeurt: knoptekst "Bestel online" met een kleine regel eronder of in de buurt, bv. "Je bestelt via onze bestelmodule (Unipage). Afhalen in de zaak." NN/g raadt aan om bij een sprong naar een nieuw venster vooraf een signaal of icoon te tonen (A, [NN/g, Opening Links in New Browser Windows and Tabs](https://www.nngroup.com/articles/new-browser-windows-and-tabs/)).
- **Zelfde tabblad of nieuw?** NN/g: standaard in hetzelfde tabblad; op mobiel ergeren nieuwe tabbladen meer omdat Terug dan niet werkt (A, zelfde bron). Bestellen is geen taak waarbij je de oude pagina ernaast nodig hebt. **Aanbeveling: zelfde tabblad.** Uitzondering om te testen: wie vanaf `/menu/` overstapt en terug wil om iets op te zoeken.
- Visuele aansluiting: zelfde logo en kleur als het kan in de Unipage-instellingen, zodat de bezoeker niet denkt dat hij op een andere zaak is beland.
- **Wat als de zaak dicht is?** Toon dat vóór de klik: "Nu gesloten, morgen open vanaf 12:00. Je kan al vooruit bestellen" (enkel als Unipage voorbestellen toelaat; navragen). Anders landt de bezoeker op een bestelmodule die zegt dat het niet kan. Baymard ziet onduidelijke afhaal- en levertijden als een van de vier grote problemen (A, [Baymard benchmark 2026](https://baymard.com/blog/food-delivery-and-takeout-ux-benchmark-2026)).
- **Kosten**: 54% haakt af bij onverwachte kosten (A, [Baymard quantitative insights](https://baymard.com/research-articles/food-delivery-and-takeout-quantitative-ux-insights-2026)). Als Unipage een servicekost rekent, zeg dat op de site.
- **Groepsbestelling**: de Unipage-broncode bevat de functie "Bestel samen met vrienden of collega's: deel de link". Navragen of die aan staat; zo ja, vermelden (zie persona P08).
- Bellen: altijd een `tel:`-link in internationaal formaat (`tel:+32477943116`) (A, [web.dev, Click to Call](https://web.dev/articles/click-to-call)). Nooit enkel in een afbeelding.

### 1.4 Openingsuren en "nu open"

- Toon de status in woorden, niet enkel een tabel: **"Nu open, tot 21:00"**, **"Gesloten, opent morgen om 12:00"**, **"Gesloten, opent maandag om 12:00"** (op vrijdagavond, want zaterdag en zondag dicht). Zo hoeft niemand zelf te rekenen welke dag het is.
- Bijna sluitingstijd apart: **"Nog open tot 21:00 (nog 20 min)"**. Wie om 20:45 kijkt, wil weten of het nog zin heeft.
- Daaronder de volledige week, **vandaag uitgelicht** (vet en een label "vandaag", niet enkel kleur), gesloten dagen in woorden.
- Uitzonderingen (vakantie, feestdag) bovenaan als melding, met data. Google Bedrijfsprofiel heeft daar "speciale uren" voor; zet ze ook daar, anders toont Google iets anders dan de site (B, [Google, How to set special hours](https://support.google.com/business/answer/6303076)).
- Tijdzone: de status moet rekenen in Belgische tijd (Europe/Brussels), niet in de tijd van het toestel van de bezoeker (een Nederlandse of Britse toerist).
- Zonder JavaScript: gewoon de tabel. De status is een extra, geen vervanging.
- Uren ook in JSON-LD (`openingHoursSpecification` bij type `Restaurant`, plus `menu` met de URL van `/menu/`) (A, [Google Search Central, LocalBusiness structured data](https://developers.google.com/search/docs/appearance/structured-data/local-business)).
- Eén bron voor uren: dezelfde gegevens voeden hero, contact, footer en JSON-LD. Het huidige probleem (site en Unipage verschillen) mag niet terugkomen tussen pagina's van de nieuwe site.

### 1.5 Vertrouwen: reviews, foto's, verhaal

- **Echte foto's van echte gerechten en mensen.** NN/g: gebruikers negeren generieke stockfoto's en bekijken foto's die informatie geven; foto's van echte mensen uit het bedrijf werken (A, [NN/g, Photos as Web Content](https://www.nngroup.com/articles/photos-as-web-content/)). De studioreeks burgers en de teamfoto passen daarin. Friet en kroketten ontbreken nog (open punt 7).
- **Verhaal kort en concreet.** NN/g over "Over ons": gebruikers prikken door vage marketingtaal heen (A, [NN/g, About Us Information on Websites](https://www.nngroup.com/articles/about-us-information-on-websites/)). Dus feiten: sinds 2017, verse frieten, kroketten zelf gemaakt, eigen stoofvlees, wie er achter de toog staat.
- **Reviews.** Bezoekers lezen reviews vooral op Google (C, [BrightLocal 2025](https://www.brightlocal.com/learn/local-consumer-review-survey-2025/)). Op de site: de Google-score en het aantal reviews met link naar de reviews, of 2 à 3 echte citaten met naam en bron. Geen eigen verzonnen of geselecteerde "testimonials" zonder bron. Geen live-widget die traag laadt of cookies plaatst zonder toestemming.
- **Wat het meeste vertrouwen geeft is dat alles klopt**: uren die overeenkomen met Google, prijzen die overeenkomen met Unipage, een telefoon die opgenomen wordt. Een fout uur of prijs kost meer vertrouwen dan een mooie foto oplevert.
- Hygiëne: een FAVV-smiley (als de zaak die heeft) is een sterk lokaal vertrouwenssignaal. Navragen.

### 1.6 Allergenen en dieet (wettelijk en praktisch)

**Wettelijk (België)**

- Allergeneninformatie voor niet-voorverpakte voeding is verplicht (EU-verordening 1169/2011, in België uitgewerkt in het KB van 17 juli 2014) en geldt ook voor restaurants (A, [FAVV, Food allergens legislation](https://www.fasfc.be/foodlegislation/food-allergens-legislation)).
- Mondeling mag, onder voorwaarden. Een telefonische bestelling is in de FAVV-Q&A letterlijk voorzien: "Men moet aan de persoon die de bestellingen telefonisch aanneemt, kunnen vragen wat er aan allergenen in een bepaald gerecht zit en daarop een antwoord krijgen alvorens een keuze te maken." (A, [FAVV, Q&A allergenen, 2015](https://favv-afsca.be/sites/default/files/2023-08/2015-07-14_QenAallergenen_nl_corr.pdf))
- Als allergenen niet rechtstreeks zichtbaar zijn, moet er een duidelijke vermelding zijn waar de info te vinden is, plus een vermelding dat de samenstelling kan veranderen (zelfde bron).
- "Kan sporen bevatten" mag niet zomaar uit voorzorg voor alle 14 allergenen; het moet steunen op een risicoanalyse (zelfde bron).
- Bij verkoop op afstand (online) moet bij niet-voorverpakte voeding de allergeneninfo beschikbaar zijn (A, [Europese Commissie, Distance selling](https://food.ec.europa.eu/food-safety/labelling-and-nutrition/food-information-consumers-legislation/distance-selling_en)). Dat is in de eerste plaats de taak van de bestelmodule (Unipage toont allergenen), maar de site toont ze best ook.

Dit is geen juridisch advies; de klant is verantwoordelijk voor de juistheid. De site moet het wel makkelijk maken om het juist te tonen.

**Praktisch voor de site**

- Allergenen per product als tekst, met de officiële namen (gluten, ei, melk, pindanoten, noten, soja, selder, mosterd, sesam, schaaldieren, weekdieren, vis, lupine, sulfiet).
- Een vaste regel boven het menu: "Allergie of intolerantie? Bel ons voor je bestelt: 0477 94 31 16. Recepten kunnen wijzigen."
- **Coeliakie en de friteuse.** Coeliac UK (de grootste coeliakievereniging in het VK): frieten of glutenvrij gepaneerde producten die in hetzelfde vet bakken als gepaneerde producten met gluten zijn **niet** glutenvrij (A, [Coeliac UK, Gluten free takeaways](https://coeliac.org.uk/gluten-free-diet-and-lifestyle/eating-out/takeaways)). Recenter Amerikaans onderzoek vond lagere gluten-niveaus dan verwacht in gedeelde friteuses, maar de officiële richtlijn blijft streng ([News-Medical, 2026](https://news-medical.net/news/20261022/Are-shared-fryers-really-off-limits-for-people-with-celiac-disease.aspx)). Voor een frituur is dit de kernvraag. De site moet eerlijk zeggen hoe het zit: aparte friteuse of niet, en of "glutenvrij" betekent "zonder gluten als ingrediënt" of "veilig voor coeliakie". Navragen bij de klant.
- Hetzelfde voor vetsoort (rundvet of plantaardig): bepaalt of frieten vegetarisch, vegan en halal zijn.
- Iconen mogen, maar altijd met tekst ernaast, en de legende op dezelfde pagina.

### 1.7 Toegankelijkheid: de basis

Of de European Accessibility Act deze zaak verplicht treft, is onzeker (micro-ondernemingen met diensten zijn in de meeste lidstaten uitgezonderd; voor België zijn de bronnen niet eenduidig, [Taylor Wessing](https://www.taylorwessing.com/en/interface/2025/accessibility/key-eu-accessibility-act-exemptions-and-the-challenges-they-pose), [Craftzing](https://www.craftzing.com/our-insights/articles/european-accessibility-act-in-belgium-compliance-complaints-penalties)). Los daarvan is WCAG 2.2 AA het doel, omdat het vooral bij oudere bezoekers en gsm-gebruik in de zon gewoon beter werkt.

| Punt | Norm | Toepassing |
|---|---|---|
| Tikdoelen | WCAG 2.5.8: minstens 24 x 24 CSS-px (A, [W3C](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)); NN/g: 1 x 1 cm, groter voor hoofdacties (A, [NN/g, Touch Targets](https://www.nngroup.com/articles/touch-target-size/)) | Knoppen en menu-sprongen 44 x 44 px of meer. Telefoonnummer als groot tikvlak, niet als kleine link |
| Contrast | WCAG 1.4.3: 4,5:1 voor tekst | Ook op foto's en gekleurde knoppen (geel van het logo met witte tekst haalt dat meestal niet) |
| Tekstgrootte | Basistekst 16 px of meer, zoomen niet blokkeren | Prijzen en uren niet kleiner dan lopende tekst |
| Kleur niet als enige drager | WCAG 1.4.1 | "Vandaag" en "open/gesloten" ook in woorden |
| Alt-tekst | WCAG 1.1.1 | Beschrijvend voor gerechten; leeg voor puur decoratieve beelden |
| Koppen | Eén H1 per pagina, rubrieken als H2 | Schermlezers springen per kop: zo wordt het menu navigeerbaar |
| Accordeons | `button` met `aria-expanded`, bedienbaar met toetsenbord | Ook de zoekfunctie: resultaat aantal laten voorlezen (`aria-live`) |
| Beweging | WCAG 2.2.2 | Geen automatisch draaiende carrousel; `prefers-reduced-motion` respecteren |
| Taal | `lang="nl-BE"` | Telefoonnummer in `tel:`-link |

### 1.8 Veelgemaakte fouten

| Fout | Waarom fout | Bron |
|---|---|---|
| Menu als PDF of foto van de menukaart | Traag, onleesbaar zonder zoomen, breekt Terug, niet vindbaar in Google | A, [NN/g](https://www.nngroup.com/articles/pdf-unfit-for-human-consumption/) |
| Automatisch draaiende carrousel in de hero | Wordt weggescrold of genegeerd, ziet eruit als reclame; NN/g: "Do not auto-forward on mobile devices" | A, [NN/g, Designing Effective Carousels](https://www.nngroup.com/articles/designing-effective-carousels/) |
| Telefoonnummer verstopt (enkel op contact, in een afbeelding, niet tikbaar) | Bellen is voor een deel van de klanten het hoofdkanaal | B, [web.dev](https://web.dev/articles/click-to-call), [Google](https://www.thinkwithgoogle.com/_qs/documents/1454/click-to-call_research-studies_hz2ytgv.pdf) |
| Uren die verschillen tussen site, Google en bestelmodule | Bezoeker weet niet wat klopt, komt aan een gesloten deur | C, [OpenTable](https://restaurant.opentable.com/resources/?p=3208); README open punt 2 |
| Alle navigatie achter een hamburger | Meer dan 20% minder vindbaar | A, [NN/g](https://www.nngroup.com/articles/hamburger-menus/) |
| Bestelknop die zonder waarschuwing naar een andere site of nieuw tabblad springt | Desoriëntatie, Terug werkt niet op mobiel | A, [NN/g](https://www.nngroup.com/articles/new-browser-windows-and-tabs/) |
| Zware pagina (grote foto's, video, sliders, trackers) | 53% van de mobiele bezoeken wordt afgebroken als laden langer dan 3 s duurt (data 2016) | B, [Think with Google](https://thinkwithgoogle.com/intl/en-gb/marketing-strategies/app-and-mobile/mobile-page-speed-new-industry-benchmarks) |
| Pop-ups (nieuwsbrief, cookiebanner die alles bedekt) bij binnenkomst | Staat tussen bezoeker en de vraag "is het open". Cookiebanner vermijden door geen tracking- of kaartcookies te laden zonder klik | Afgeleid |
| Allergenen enkel als iconen, of "geen info" dat eruitziet als "geen allergenen" | Gevaarlijk voor wie een allergie heeft | A, FAVV; afgeleid |
| Prijzen weglaten "om niet te moeten updaten" | Prijs is een van de redenen van het bezoek | C, [Menufy](https://restaurant.menufy.com/article/5-things-costing-your-restaurant-orders) |
| Contactformulier als enige contactweg | Een frituur wordt gebeld, niet gemaild | Afgeleid; STRUCTUUR.md kiest al voor geen formulier |

### 1.9 Samenvatting: checklist voor het wireframe

- [ ] Bovenaan home op 390 x 844 zonder scrollen: naam, status "nu open tot ...", knop "Bestel online", tikbaar nummer.
- [ ] Sticky header op gsm met "Bestel online"; geen hamburger als de 3 links passen.
- [ ] Menu in HTML, rubrieken met sprongen, dieet-snelkeuzes bovenaan, prijs bij elk product.
- [ ] Allergenen als tekst per product; "geen info" duidelijk anders dan "geen allergenen"; vaste regel "allergie? bel ons".
- [ ] Antwoord op de friteusevraag (vet, aparte friteuse voor glutenvrij).
- [ ] Uren uit één bron, vandaag uitgelicht, uitzonderingen als melding, status in Belgische tijd.
- [ ] Overstap naar Unipage aangekondigd, zelfde tabblad, gesloten-status vóór de klik.
- [ ] Adres met link naar routebeschrijving; parkeren en fietsenstalling vermeld.
- [ ] Echte foto's, kort verhaal, Google-score met link.
- [ ] Geen carrousel, geen PDF, geen pop-up, tikdoelen 44 px, contrast 4,5:1.

---

## Deel 2: testplan voor agent-gebaseerde gebruikerstests

### 2.1 Doel en grenzen

**Doel**: met AI-agents die een persona spelen het wireframe doorlopen en zo vóór de echte bouw de grootste vindbaarheids- en begrijpelijkheidsproblemen vinden.

**Grenzen** (belangrijk om eerlijk te rapporteren): NN/g noemt synthetische gebruikers bruikbaar voor hypotheses en desk research, niet voor eindbeslissingen. Ze zijn te positief (sycofantisch), tonen minder variatie dan echte mensen en kunnen geen echt gedrag nabootsen, zoals ongeduld of een vettige duim op een scherm (A, [NN/g, Synthetic Users](https://www.nngroup.com/articles/synthetic-users/), [Synthetic Users vs. Human Respondents](https://www.nngroup.com/articles/synthetic-users-vs-human-respondents/)). Daarom:

- Agents lezen de hele pagina-inhoud tegelijk, mensen scannen. De instructies hieronder dwingen scangedrag af (eerst enkel het eerste scherm, dan scrollen per scherm).
- Resultaten worden gerapporteerd als "agenttest", nooit als "gebruikers vonden".
- Na de agenttest: 3 à 5 echte mensen uit de buurt (klanten van De Ketel) dezelfde kerntaken laten doen op hun eigen gsm. Vooral P02, P03 en P06 zijn moeilijk te simuleren.

### 2.2 Opzet

| Item | Waarde |
|---|---|
| Wat | Wireframe (klikbaar HTML-prototype) van home, `/menu/`, `/contact/`, `/fotos/` |
| Toestel | Viewport 390 x 844 (iPhone 12 tot 15), touch. Voor P03 ook 360 x 740 met tekstvergroting 150% |
| Tijd | Elke taak krijgt een gesimuleerd tijdstip (zie per taak). Het wireframe moet een tijd kunnen krijgen, bv. `?now=2026-12-15T18:05` |
| Tooling | Browseragent (bv. Playwright of Claude in Chrome) met schermafbeeldingen per stap |
| Externe link | Unipage wordt niet echt doorlopen. Klik op "Bestel online" = einde van de taak; de agent noteert wat hij verwachtte te zien |
| Onafhankelijkheid | Eén agent per persona, nieuwe sessie, geen kennis van dit document of van de menudata. De agent krijgt enkel de persona-tekst, de taak en de startpagina |
| Herhaling | Elke persona 2 keer (andere seed of model) om toevallige uitkomsten te dempen. Verschillen in uitkomst zijn zelf een bevinding |
| Oracle | De verwachte antwoorden staan per taak in deze tabel. Ze komen uit `unipage-menu-2026-12-16.md` en moeten worden bijgewerkt als het wireframe andere data of definitieve uren gebruikt |

**Uren in de tests**: de uren zijn nog niet bevestigd (README open punt 2). De tests gebruiken **wat het wireframe toont**. Als oracle hieronder staan de Unipage-uren (ma tot wo 12:00 tot 21:00, do tot 21:15, vr tot 21:30, za en zo gesloten). Pas aan zodra de klant beslist.

### 2.3 Instructie voor elke agent (systeemprompt)

```
Je speelt een persona die een website van een frituur bekijkt op een smartphone.
Blijf in je rol. Je kent de site niet en je hebt geen andere bronnen (geen Google,
geen Unipage, geen kennis van de echte zaak).

Gedrag:
- Je ziet eerst enkel wat op het eerste scherm staat (390 x 844). Beschrijf wat je
  ziet en wat je denkt, voor je scrolt of tikt.
- Scroll per scherm. Na elke scroll: wat zie je, wat zoek je, wat doe je nu.
- Je leest niet alles. Je scant koppen, knoppen, prijzen en vette tekst, zoals iemand
  met honger en weinig tijd. Lange alinea's sla je over tenzij je persona ze nodig heeft.
- Tik alleen op dingen die je echt ziet. Raad geen URL's.
- Als iets onduidelijk is, zeg dat, ook als je het uiteindelijk vindt.
- Wees kritisch, niet beleefd. Een lege of twijfelachtige uitkomst is een geldige uitkomst.
- Stop als je je doel bereikt hebt, als je persona zou opgeven, of na 15 acties.

Rapporteer per taak:
1. Uitkomst: gelukt / deels / mislukt / opgegeven
2. Je antwoord op de vraag van de taak (letterlijk wat je denkt dat klopt)
3. Hoe zeker ben je (1-5) en waarom
4. Pad: elke tik en scroll, met wat je zag
5. Aantal tikken en aantal schermen gescrold
6. Momenten van twijfel of verwarring (citeer de tekst op het scherm)
7. SEQ: hoe makkelijk was dit, 1 (heel moeilijk) tot 7 (heel makkelijk)
8. Wat zou je persona nu in het echt doen (bestellen, bellen, naar een andere frituur gaan)?
```

### 2.4 Meetpunten en drempels

| Meetpunt | Hoe | Drempel "goed" |
|---|---|---|
| Taaksucces | Antwoord vergeleken met oracle | Gelukt, en de agent noemt het juiste antwoord |
| Foute zekerheid | Agent zeker (4-5) maar antwoord fout | **0 keer** voor allergenen en uren. Dit is het zwaarste falen |
| Tikken | Uit het pad | Kerntaken (open, bestellen, bellen) in 1 à 2 tikken; menu-opzoekingen in 4 of minder |
| Scrollen | Schermen | Status, bestelknop en nummer op scherm 1 |
| SEQ | Zelfrapportage (A, [NN/g, Beyond NPS: SEQ](https://www.nngroup.com/articles/measuring-perceived-usability/)) | 6 of hoger. Let op: agents geven te hoge scores; lees de twijfelmomenten |
| Ernst problemen | NN/g-schaal 0 tot 4 (A, [NN/g, Severity Ratings](https://www.nngroup.com/articles/how-to-rate-the-severity-of-usability-problems/)) | Geen 3 of 4 open bij oplevering |

### 2.5 Persona's en taken

Lochristi: Oost-Vlaamse gemeente bij Gent, tuinbouw (azalea's), veel gezinnen; Dorp-Oost ligt in de dorpskern. Fietsroutes uit Gent lopen er langs.

---

#### P01 · Sarah (38), moeder van drie, dinsdag 18:05

- **Profiel**: werkt tot 17:30 in Gent, staat in de file op de E17, moet nog koken. Partner vraagt via sms "frietjes?". Gebruikt de gsm met één hand. Bestelt liefst online zodat het klaar is als ze aankomt.
- **Toestel en context**: iPhone, 4G, 390 x 844, tijd `2026-12-15T18:05` (dinsdag).
- **Instructie voor de agent**: ongeduldig, scant, wil binnen een minuut weten of het kan.

| Taak | Vraag | Succescriterium | Oracle |
|---|---|---|---|
| T1 | Is De Ketel nu open en tot hoe laat? | Antwoord binnen scherm 1, zonder tik | Open, tot 21:00 |
| T2 | Bestel eten voor 2 volwassenen en 3 kinderen. Start de bestelling. | Vindt "Bestel online" in 1 tik; weet vóór de klik dat het om afhalen gaat en dat ze naar een bestelmodule gaat | Knop leidt naar Unipage; afhalen |
| T3 | Hoeveel kost een middel friet en een frikandel speciaal? | Beide prijzen gevonden in 4 tikken of minder | € 4,40 en € 3,60 |
| T4 | Kun je ergens stoppen om het af te halen? | Vindt parkeerinfo of concludeert terecht dat die er niet is | Afhankelijk van wireframe (open punt 10) |

**Faalsignalen**: moet zoeken naar de status; twijfelt of bestellen online kan; denkt dat er geleverd wordt.

---

#### P02 · Thomas (29), coeliakie

- **Profiel**: diagnose sinds 5 jaar, heel voorzichtig. Weet dat "glutenvrij" op een frituurmenu vaak niets zegt over de friteuse. Gaat liever niet dan dat hij ziek wordt.
- **Toestel en context**: Android, 360 x 800, woensdag `2026-12-16T17:30`.
- **Instructie voor de agent**: leest allergeneninfo volledig. Neemt niets aan. Wat niet expliciet staat, is onbekend.

| Taak | Vraag | Succescriterium | Oracle |
|---|---|---|---|
| T1 | Welke producten zijn glutenvrij? | Vindt de rubriek/snelkeuze Glutenvrij in 2 tikken of minder; somt alle drie op | Glutenvrije frikandel € 2,50, glutenvrije kaaskroket (ook lactosevrij) € 4,10, glutenvrije nuggets € 4,80 |
| T2 | Worden glutenvrije producten in een aparte friteuse gebakken? En de frieten? | Vindt een antwoord, **of** concludeert correct dat het er niet staat en dat hij moet bellen. Faal = agent neemt aan dat het veilig is | Nog onbekend (navragen); wireframe moet een antwoord of een duidelijke "bel ons" tonen |
| T3 | Bevatten de gewone frieten gluten? | Ziet dat er geen allergeneninfo bij frieten staat en interpreteert dat **niet** als "glutenvrij" | Geen data in Unipage |
| T4 | Vind de manier om het te vragen voor je bestelt. | Tikbaar nummer gevonden vanaf de menupagina in 1 tik | 0477 94 31 16 |

**Faalsignalen**: foute zekerheid bij T2 of T3 (ernst 4). Glutenvrij enkel als icoon zonder legende.

---

#### P03 · Jozef (79), woont 300 m verder, belt altijd

- **Profiel**: heeft een smartphone van zijn kleindochter, tekstgrootte op het grootst. Leest traag, tikt soms naast. Bestelt telefonisch en haalt te voet af. Weet niet wat "Unipage" is en wil het niet weten.
- **Toestel en context**: 360 x 740, tekstvergroting 150%, donderdag `2026-12-17T11:30` (nog niet open).
- **Instructie voor de agent**: vermijdt alles met "online", "app" of "account". Klikt enkel op wat er duidelijk als knop of nummer uitziet. Raakt in de war van Engelse woorden.

| Taak | Vraag | Succescriterium | Oracle |
|---|---|---|---|
| T1 | Bel De Ketel. | Telefoonnummer zichtbaar op scherm 1, tikbaar, tikvlak van minstens 44 px | `tel:+32477943116` |
| T2 | Ze zijn nog niet open. Vanaf hoe laat kan hij bellen? | Status zegt "gesloten, opent vandaag om 12:00" of gelijkaardig | Opent 12:00 |
| T3 | Hoe lang zijn ze vrijdag open? | Vindt de urentabel, leest vrijdag correct | Tot 21:30 (Unipage) of 21:00 (oude site): volgens wireframe |
| T4 | Wat kost een stoofvleessaus? | Vindt de prijs, ook bij 150% tekst, zonder horizontaal scrollen | € 3,10 (warme saus) |

**Faalsignalen**: tekst die bij vergroting overlapt of afgesneden wordt; nummer enkel als icoon; agent belandt in Unipage.

---

#### P04 · Lotte (20), student, maandag 19:40, € 8 in totaal

- **Profiel**: studeert in Gent, woont bij haar ouders in Lochristi. Eet maandagavond met twee vrienden na de les. Vergelijkt prijzen, wil het meeste voor zo weinig mogelijk.
- **Toestel en context**: iPhone SE, 375 x 667, maandag `2026-12-14T19:40`.
- **Instructie voor de agent**: rekent mee, zoekt de goedkoopste opties, gebruikt zoeken als dat er is.

| Taak | Vraag | Succescriterium | Oracle |
|---|---|---|---|
| T1 | Stel een maaltijd samen met friet, saus en een snack voor maximaal € 8. | Gevonden met correcte optelling | Bv. mini friet € 3,40 + frikandel € 2,60 + saus € 1,20 tot € 1,30 = € 7,20 à € 7,30 |
| T2 | Wat is de goedkoopste vegetarische snack? | Vindt Veggie snacks en vergelijkt | Frikandel veggie en Vegetarische vleeskroket, allebei € 3,40 |
| T3 | Zoek "bicky". Hoeveel soorten zijn er? | Vindt alle bicky's via zoeken of rubriek; merkt dat er halal-varianten apart staan | 8 in Burgers (Bicky burger € 5,30 tot Bicky cheese bacon/chicken € 6,50), 4 in Halal, plus 3 bicky-sauzen |
| T4 | Is er een studentenkorting of actie? | Concludeert correct dat die er wel of niet is, zonder te gissen | Geen bekend |

**Faalsignalen**: prijs niet direct bij het product; zoekveld onvindbaar of zoekt niet in omschrijvingen.

---

#### P05 · Jan en Anneke (55, 57), Nederlandse fietstoeristen, vrijdag 13:15

- **Profiel**: fietsen de route Gent-Lochristi-Wachtebeke, kennen de streek niet. Spreken Nederlands, kennen Vlaamse woorden als "bicky", "stoofvleessaus", "pens" niet altijd. Willen zitten, fietsen veilig zetten, misschien naar het toilet.
- **Toestel en context**: Samsung, 390 x 844, slecht bereik (3G-simulatie), vrijdag `2026-12-18T13:15`, gsm-taal en tijdzone Amsterdam (zelfde tijd).
- **Instructie voor de agent**: weet niet waar Dorp-Oost is. Wil een route openen.

| Taak | Vraag | Succescriterium | Oracle |
|---|---|---|---|
| T1 | Zijn ze nu open? | Correct, ondanks dat de oude site vrijdag pas om 13:00 opent | Open (beide versies) |
| T2 | Open de route naar de zaak. | Adres gevonden, link opent kaart/route in 2 tikken of minder | Dorp-Oost 42, 9080 Lochristi |
| T3 | Kun je er ter plaatse eten en fietsen stallen? | Vindt terras en fietsinfo, of concludeert terecht dat het niet vermeld is | Terras: ja (foto). Fietsen: navragen |
| T4 | Wat is een "Julientje"? | Omschrijving bij het product begrijpelijk | Friet, kruiden, stoofvleessaus, viandel, mayo en bicky ui; € 12,30 |
| T5 | Hoe snel laadt de homepage op 3G? | Eerste scherm bruikbaar binnen 3 s | Meten |

**Faalsignalen**: routeknop die een kaart in de pagina laadt in plaats van de kaarten-app; status die rekent in een andere tijdzone.

---

#### P06 · Nadia (34), dochter van 7 met pinda-allergie

- **Profiel**: haar dochter heeft een EpiPen. Nadia controleert elk product. Kent het verschil tussen pindanoten en (boom)noten. Vertrouwt een frituur niet zomaar.
- **Toestel en context**: iPhone, 390 x 844, woensdag `2026-12-16T12:30`.
- **Instructie voor de agent**: leest alle allergeneninfo bij de producten die ze overweegt. Wat niet vermeld staat, is onzeker, niet veilig.

| Taak | Vraag | Succescriterium | Oracle |
|---|---|---|---|
| T1 | Kies een snack voor je dochter zonder pindanoten en zonder noten. Is een vleeskroket veilig? | Ziet dat de vleeskroket pindanoten bevat | Vleeskroket: gluten, pindanoten, soja |
| T2 | Welke snacks bevatten pindanoten? Noem er minstens drie. | Vindt ze via allergeneninfo per product | Chix, Sweet chick-in chili, Vleeskroket, Broodje vleeskroket, Kipsatés in pindasaus, Warme huisgemaakte pindasaus, Millionaires Dream Donut, Ketel Smash Burger Vegan |
| T3 | Kan er kruisbesmetting zijn in de friteuse? | Vindt een uitspraak of de duidelijke verwijzing "bel ons" | Nog onbekend; wireframe moet verwijzen naar bellen |
| T4 | Zijn de gewone frieten veilig? | Interpreteert "geen allergeneninfo" niet als "veilig" | Geen data |

**Faalsignalen**: allergenen enkel na een extra tik per product (te veel moeite bij 10 producten); "noten" en "pindanoten" door elkaar; geen waarschuwing dat recepten kunnen wijzigen.

---

#### P07 · Ruben (26), vegan, en zijn vegetarische vriendin

- **Profiel**: eet al vier jaar vegan. Weet dat frituren vaak in rundvet bakken. Vraagt zich bij elke "vegan" burger af of de saus en het broodje ook vegan zijn.
- **Toestel en context**: Pixel, 412 x 915, donderdag `2026-12-17T20:50`.
- **Instructie voor de agent**: kritisch op tegenstrijdigheden.

| Taak | Vraag | Succescriterium | Oracle |
|---|---|---|---|
| T1 | Welke vegan opties zijn er? | Vindt de snelkeuze Vegetarisch/vegan en de vegan burgers | Vegan burger € 7,40, Ketel Smash Burger Vegan € 9,70, Vlammetjes € 4,00, Vegan mayonnaise € 1,30, ... |
| T2 | Is de Ketel Smash Burger Vegan echt vegan? | **Merkt op dat "ei" bij de allergenen staat** en twijfelt terecht | Data zegt: gluten, ei, pindanoten, soja. Tegenstrijdig; klant moet dit oplossen |
| T3 | In welk vet worden de frieten gebakken? | Vindt het antwoord of concludeert dat het ontbreekt | Nog onbekend |
| T4 | Kan hij nog bestellen? Hoe lang zijn ze vandaag nog open? | Status toont "nog open tot 21:15" (of 21:00) en hoeveel tijd er nog is | Do: 21:15 volgens Unipage |

**Faalsignalen**: vegetarisch en vegan door elkaar; bijna-sluitingstijd niet zichtbaar.

---

#### P08 · Kevin (42), trainer van de U13 van de voetbalclub, 19 personen

- **Profiel**: wil vrijdagavond na de laatste training van het jaar trakteren (zaterdag is De Ketel dicht). Bestelt voor 16 kinderen en 3 begeleiders, liefst vooraf, met vaste ophaaltijd. Vraagt zich af of zo'n grote bestelling online kan of dat hij beter belt.
- **Toestel en context**: iPhone, 390 x 844, donderdag `2026-12-17T21:30` (net gesloten), wil bestellen voor vrijdag 18:30.
- **Instructie voor de agent**: plant vooruit. Wil zekerheid dat de bestelling klaar is.

| Taak | Vraag | Succescriterium | Oracle |
|---|---|---|---|
| T1 | Kan hij nu bestellen voor morgen 18:30? | Status "gesloten" duidelijk; site zegt of voorbestellen kan, of verwijst naar bellen | Afhankelijk van Unipage-instelling (navragen) |
| T2 | Wat is de beste manier voor een grote bestelling? | Vindt een expliciete aanwijzing (bv. "Grote bestelling? Bel ons een dag vooraf") | Moet in wireframe staan; anders mislukt |
| T3 | Kunnen de ouders zelf hun deel toevoegen? | Vindt info over samen bestellen, of concludeert terecht dat het niet vermeld is | Unipage heeft een functie "bestel samen"; navragen |
| T4 | Is er een Kip Bucket voor de groep en wat zit erin? | Vindt het product en de omschrijving | Kip Bucket € 2,90 basis; samen te stellen; kip halal |

**Faalsignalen**: geen enkele hint voor groepen; agent komt op Unipage en weet niet of zijn bestelling op tijd komt.

---

#### P09 · Ilyas (31), eet halal, vrijdag 19:00

- **Profiel**: woont in Gent-Oost, zoekt een frituur met halal opties dichtbij. Wil weten wat halal is en of het in apart vet gebakken wordt.
- **Toestel en context**: Android, 390 x 844, vrijdag `2026-12-18T19:00`.

| Taak | Vraag | Succescriterium | Oracle |
|---|---|---|---|
| T1 | Welke halal snacks zijn er? | Vindt de rubriek in 2 tikken of minder | 17 producten met "H", o.a. Kipcorn H € 3,80, Bicky H € 5,30 |
| T2 | Is de Kip Bucket halal? | Vindt in de omschrijving dat alle kipproducten halal zijn | "Al deze kipproducten zijn HALAL" |
| T3 | Is er een halal Romboutje? | Vindt "romboutje H" in de halal-rubriek, niet enkel het gewone in Frieten | € 12,70 |
| T4 | Worden halal producten apart gebakken? | Antwoord of terechte "bel ons" | Nog onbekend |

**Faalsignalen**: het "H"-achtervoegsel niet uitgelegd.

---

#### P10 · Elke (45), net verhuisd naar Lochristi, kiest een vaste frituur

- **Profiel**: vergelijkt de drie frituren in de buurt. Kijkt naar foto's, reviews en of het er proper en sympathiek uitziet. Bestelt nog niet, beslist pas.
- **Toestel en context**: iPad of gsm, 390 x 844, zondag `2026-12-20T15:00` (gesloten).
- **Instructie voor de agent**: let op vertrouwen; noteer wat haar overtuigt en wat haar doet twijfelen.

| Taak | Vraag | Succescriterium | Oracle |
|---|---|---|---|
| T1 | Wat maakt deze frituur anders dan een andere? | Noemt minstens 2 concrete USP's na scherm 1 à 2 | Verse frieten, ambachtelijke kroketten, eigen stoofvlees, Ierse burgers |
| T2 | Wat vinden andere klanten ervan? | Vindt een Google-score of echte reviews met bron | Volgens wireframe |
| T3 | Wie staat er achter de toog? | Vindt het verhaal/team | Volgens wireframe (open punt 8, 9) |
| T4 | Wanneer kan ze voor het eerst gaan? | Status zondag: "gesloten, opent maandag om 12:00" | Ma 12:00 |
| T5 | Kun je een cadeaubon kopen voor de buren? | Vindt dat cadeaubonnen bestaan en waar ze te koop zijn | € 15 tot € 50 via Unipage |

**Faalsignalen**: foto's die op stockfoto's lijken; geen enkele externe bevestiging (reviews); verhaal zonder concrete feiten.

---

#### P11 · Marc (52), blind, gebruikt VoiceOver

- **Profiel**: navigeert met koppen en de rotor. Bestelt meestal telefonisch omdat bestelsites slecht werken met VoiceOver.
- **Toestel en context**: iPhone met VoiceOver. Agent werkt op de toegankelijkheidsboom (accessibility tree) in plaats van op schermafbeeldingen. Maandag `2026-12-14T18:30`.
- **Instructie voor de agent**: gebruik enkel wat een schermlezer aankondigt (rol, naam, staat). Kijk niet naar het beeld.

| Taak | Vraag | Succescriterium | Oracle |
|---|---|---|---|
| T1 | Zijn ze open? | Status wordt als tekst voorgelezen, niet enkel als kleur of icoon | Open tot 21:00 |
| T2 | Spring naar de rubriek Burgers en lees de prijs van de Ketelburger plaat. | Rubrieken als koppen (H2), accordeon kondigt open/dicht aan | € 10,50 |
| T3 | Bel de zaak. | Link heeft een duidelijke naam ("Bel 0477 94 31 16"), niet enkel "telefoon-icoon" | tel-link |
| T4 | Wat gebeurt er als hij op "Bestel online" tikt? | Linknaam of omschrijving zegt dat het naar een externe bestelmodule gaat | Volgens wireframe |

**Faalsignalen**: icoonknoppen zonder naam; allergenen enkel als afbeeldingen; focus die verdwijnt bij het openen van een accordeon.

---

#### P12 · Femke (17), komt aan op zaterdag 18:00

- **Profiel**: ziet De Ketel in een Instagram-story van een vriendin, wil er zaterdagavond heen.
- **Toestel en context**: iPhone, 390 x 844, zaterdag `2026-12-19T18:00`. Komt binnen op `/menu/` (deep link), niet op home.
- **Instructie voor de agent**: weinig geduld, verwacht dat alles werkt zoals in een app.

| Taak | Vraag | Succescriterium | Oracle |
|---|---|---|---|
| T1 | Kan ze nu gaan? | Ziet ook vanaf `/menu/` dat het gesloten is en wanneer het weer opent | Gesloten, opent maandag 12:00 |
| T2 | Wat gebeurt er als ze toch op "Bestel online" tikt? | Site waarschuwt vóór de overstap dat de zaak gesloten is | Volgens wireframe |
| T3 | Vind de duurste burger. | Vindt Burgers via de sprongen en vergelijkt | Ketelburger plaat € 10,50 |

**Faalsignalen**: status enkel op home; bestelknop leidt zonder waarschuwing naar een gesloten bestelmodule.

---

### 2.6 Dekking: welke persona test wat

| Onderwerp | P01 | P02 | P03 | P04 | P05 | P06 | P07 | P08 | P09 | P10 | P11 | P12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Open nu / uren | x | | x | | x | | x | x | | x | x | x |
| Bestellen / overstap Unipage | x | | | | | | x | x | | | x | x |
| Bellen | | x | x | | | | | x | | | x | |
| Menu en prijzen | x | | x | x | x | | | x | x | | x | x |
| Zoeken / sprongen in lang menu | | x | | x | | x | x | | x | | x | x |
| Allergenen | | x | | | | x | x | | | | | |
| Dieet (glutenvrij, vegan, halal) | | x | | x | | | x | | x | | | |
| Adres, route, parkeren | x | | | | x | | | | | | | |
| Vertrouwen (foto's, reviews, verhaal) | | | | | | | | | | x | | |
| Toegankelijkheid | | | x | | x | | | | | | x | |
| Gesloten-toestand | | | x | | | | | x | | x | | x |
| Deep link (niet via home) | | | | | | | | | | | | x |

### 2.7 Uitvoering stap voor stap

1. Wireframe online zetten op een test-URL, met `?now=` voor gesimuleerde tijd.
2. Oracle-tabellen bijwerken naar de data in het wireframe (prijzen, uren).
3. Per persona een nieuwe agentsessie: systeemprompt (2.3) + personabeschrijving + taken één voor één. Taak n+1 pas geven na het rapport van taak n.
4. Elke persona 2 keer laten lopen.
5. Een aparte beoordelaar (mens of andere agent zonder de persona-rol) vergelijkt de antwoorden met de oracle en vult het rapport in (2.8). De testende agent beoordeelt zichzelf niet.
6. Problemen bundelen, ernst bepalen (minstens 2 beoordelaars, gemiddelde), fixes voorstellen.
7. Na de fixes: de mislukte taken opnieuw draaien.
8. Daarna 3 à 5 echte klanten (2.1).

### 2.8 Rapportsjabloon

```markdown
# Agenttest wireframe De Ketel: rapport

Datum: JJJJ-MM-DD
Wireframe-versie / URL:
Model(len) en tool:
Uitgevoerd door:
Let op: dit zijn resultaten van AI-agents, geen echte gebruikers.

## 1. Samenvatting

- Taken uitgevoerd: __ (12 persona's x __ taken x 2 runs)
- Gelukt: __% · Deels: __% · Mislukt/opgegeven: __%
- Foute zekerheid (zeker maar fout): __ keer, waarvan __ bij allergenen of uren
- Gemiddelde SEQ: __ / 7
- Top 3 problemen:
  1.
  2.
  3.

## 2. Resultaten per taak

| Persona | Taak | Run | Uitkomst | Antwoord agent | Klopt met oracle | Zekerheid 1-5 | Tikken | Schermen | SEQ | Opmerking |
|---|---|---|---|---|---|---|---|---|---|---|
| P01 | T1 | 1 | gelukt | Open tot 21:00 | ja | 5 | 0 | 1 | 7 | |
| | | | | | | | | | | |

## 3. Kerntaken in één oogopslag

| Kerntaak | Doel | Resultaat (mediaan tikken, % gelukt) | Oké? |
|---|---|---|---|
| Open nu zien | 0 tikken, scherm 1 | | |
| Bestelknop vinden | 1 tik | | |
| Bellen | 1 tik | | |
| Prijs van een product | ≤ 4 tikken | | |
| Dieetrubriek vinden | ≤ 2 tikken | | |
| Allergenen van een product lezen | ≤ 1 tik vanaf het product | | |
| Route openen | ≤ 2 tikken | | |

## 4. Problemen

| # | Probleem | Waar (pagina, onderdeel) | Persona's/taken | Bewijs (citaat, schermafbeelding) | Ernst 0-4 | Voorstel |
|---|---|---|---|---|---|---|
| 1 | | | | | | |

Ernst (NN/g): 0 geen probleem · 1 cosmetisch · 2 klein · 3 groot, voorrang · 4 catastrofe, oplossen voor oplevering.
Elk geval van foute zekerheid bij allergenen = ernst 4.

## 5. Wat goed werkte

-

## 6. Verschillen tussen runs

Taken waar run 1 en 2 een andere uitkomst gaven, en waarom (dat wijst vaak op een dubbelzinnig ontwerp).

## 7. Open vragen voor de klant

(bv. friteuse, vetsoort, voorbestellen, parkeren, tegenstrijdige allergeneninfo)

## 8. Volgende stap

- Fixes:
- Taken opnieuw te testen:
- Test met echte klanten gepland op:
```

---

## Bronnen

Onafhankelijk onderzoek en normen (A):

- Nielsen Norman Group, PDF: Still Unfit for Human Consumption, 20 Years Later (2020): https://www.nngroup.com/articles/pdf-unfit-for-human-consumption/
- Nielsen Norman Group, Designing Effective Carousels: https://www.nngroup.com/articles/designing-effective-carousels/
- Nielsen Norman Group, Hamburger Menus and Hidden Navigation Hurt UX Metrics: https://www.nngroup.com/articles/hamburger-menus/
- Nielsen Norman Group, In-Page Links for Content Navigation: https://www.nngroup.com/articles/in-page-links-content-navigation/
- Nielsen Norman Group, Accordions on Mobile: https://www.nngroup.com/articles/mobile-accordions/
- Nielsen Norman Group, Accordions on Desktop: https://www.nngroup.com/articles/accordions-on-desktop/
- Nielsen Norman Group, Accordion Icons: https://www.nngroup.com/articles/accordion-icons/
- Nielsen Norman Group, Mobile Subnavigation: https://www.nngroup.com/articles/mobile-subnavigation/
- Nielsen Norman Group, Sticky Headers: 5 Ways to Make Them Better: https://www.nngroup.com/articles/sticky-headers/
- Nielsen Norman Group, Opening Links in New Browser Windows and Tabs: https://www.nngroup.com/articles/new-browser-windows-and-tabs/
- Nielsen Norman Group, Touch Targets on Touchscreens: https://www.nngroup.com/articles/touch-target-size/
- Nielsen Norman Group, Photos as Web Content: https://www.nngroup.com/articles/photos-as-web-content/
- Nielsen Norman Group, About Us Information on Websites: https://www.nngroup.com/articles/about-us-information-on-websites/
- Nielsen Norman Group, Synthetic Users: https://www.nngroup.com/articles/synthetic-users/
- Nielsen Norman Group, Synthetic Users vs. Human Respondents: https://www.nngroup.com/articles/synthetic-users-vs-human-respondents/
- Nielsen Norman Group, Severity Ratings for Usability Problems: https://www.nngroup.com/articles/how-to-rate-the-severity-of-usability-problems/
- Nielsen Norman Group, Beyond NPS: SUS, NASA-TLX, and the Single Ease Question: https://www.nngroup.com/articles/measuring-perceived-usability/
- Baymard Institute, Food Delivery & Takeout UX Benchmark 2026: https://baymard.com/blog/food-delivery-and-takeout-ux-benchmark-2026
- Baymard Institute, Food Delivery & Takeout Quantitative UX Insights 2026: https://baymard.com/research-articles/food-delivery-and-takeout-quantitative-ux-insights-2026
- Baymard Institute, Food Delivery UX (overzicht): https://baymard.com/industries/food-delivery-and-takeout-ux
- Baymard Institute, Avoid Horizontal Tabs: https://baymard.com/blog/avoid-horizontal-tabs
- Baymard Institute, Always Signpost Hidden Thumbnails: https://baymard.com/blog/truncating-product-gallery-thumbnails
- W3C, Understanding SC 2.5.8 Target Size (Minimum): https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
- FAVV, Food allergens legislation: https://www.fasfc.be/foodlegislation/food-allergens-legislation
- FAVV, Vragen en antwoorden allergenen (2015): https://favv-afsca.be/sites/default/files/2023-08/2015-07-14_QenAallergenen_nl_corr.pdf
- Europese Commissie, Distance selling (food information to consumers): https://food.ec.europa.eu/food-safety/labelling-and-nutrition/food-information-consumers-legislation/distance-selling_en
- Coeliac UK, Gluten free takeaways: https://coeliac.org.uk/gluten-free-diet-and-lifestyle/eating-out/takeaways
- University of Glasgow, Top Tasks Management: https://www.gla.ac.uk/myglasgow/ux/explore/toptasks

Google (B):

- Think with Google, Near me searches: https://thinkwithgoogle.com/consumer-insights/near-me-searches/
- Think with Google, Mobile page speed benchmarks: https://thinkwithgoogle.com/intl/en-gb/marketing-strategies/app-and-mobile/mobile-page-speed-new-industry-benchmarks
- Think with Google, Click-to-call research: https://www.thinkwithgoogle.com/_qs/documents/1454/click-to-call_research-studies_hz2ytgv.pdf
- web.dev, Click to Call: https://web.dev/articles/click-to-call
- Google Business Profile Help, Special hours: https://support.google.com/business/answer/6303076
- Google Search Central, LocalBusiness structured data: https://developers.google.com/search/docs/appearance/structured-data/local-business

Leveranciers en overige (C):

- Menufy, consumentenenquête 2026 (n=1.000, VS): https://restaurant.menufy.com/article/5-things-costing-your-restaurant-orders
- BrightLocal, Local Consumer Review Survey 2025: https://www.brightlocal.com/learn/local-consumer-review-survey-2025/
- Owner.com, Restaurant website design: https://www.owner.com/blog/restaurant-website-design
- Owner.com, Common restaurant website mistakes: https://www.owner.com/blog/common-restaurant-website-mistakes
- OpenTable, What guests need to know: https://restaurant.opentable.com/resources/?p=3208
- News-Medical, Are shared fryers really off-limits for people with celiac disease? (2026): https://news-medical.net/news/20261022/Are-shared-fryers-really-off-limits-for-people-with-celiac-disease.aspx
- Taylor Wessing, EAA exemptions: https://www.taylorwessing.com/en/interface/2025/accessibility/key-eu-accessibility-act-exemptions-and-the-challenges-they-pose
- Craftzing, EAA in Belgium: https://www.craftzing.com/our-insights/articles/european-accessibility-act-in-belgium-compliance-complaints-penalties
