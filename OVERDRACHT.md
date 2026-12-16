# Overdracht Frituur De Ketel (stand 16-12-2026, einde dag)

## Waar we staan
| Versie | Map | Oordeel Jasper |
|---|---|---|
| Wireframe | `wireframe/` | Afgekeurd: generieke AI-secties, slecht menu. Niet meer gebruiken. |
| Structuurkaart | `structuur/index.html` | Basis van de structuur. Bijgestuurd: home is niet het menu, bestellen gaat naar Unipage, leveren is geen apart kanaal. |
| v1 | `design/site/` | Afgekeurd: labels, postzegels, tegels, chaotisch. |
| v2 | `design/site-v2/` | Afgekeurd als te druk en chaotisch. **Had wel karakter en originaliteit, en was achteraf beter dan v3.** |
| v3 | `design/site-v3/` | Afgekeurd: saai, geen karakter, "een wit document". |

Lokaal bekijken: `python3 -m http.server 8140` in de projectmap, daarna http://localhost:8140/design/site-v3/ (of site-v2).
Gedeelde link voor het team: https://wizarts-be.github.io/frituur-de-ketel/ (toont v2, branch `gh-pages`).

## Feedback op v3 (Jasper, letterlijk samengevat)
- **Hero-foto:** lelijk. Gebruik een **menselijke foto, waar een mens op staat**.
- **Navbar:** trekt op niks, en de bestelknop is weg (verborgen zolang de hero in beeld is). Die knop moet altijd zichtbaar zijn. "Zelfs de navigatie is fout."
- **"Van het huis":** de burgerfoto staat niet tegen de linkerrand, terwijl de foto bij "Wat je bij ons haalt" wel tegen de rand staat. De foto moet tegen de rand staan, of de kant afwisselen zodat de twee secties elkaars spiegelbeeld zijn.
- **Algemeen:** super saai, geen karakter. v2 was beter omdat daar karakter en originaliteit in zat.

## Les uit v1 tot v3
- v2 was te luid en te druk, v3 is te rustig en te leeg.
- **Doel voor v4:** het karakter en de originaliteit van v2 (merkkleuren geel en groen, een sterke letter, durf), met de rust en de duidelijkheid van v3:
  - één blikvanger per sectie;
  - een rustige hero;
  - geen gimmicks.
- **Vaste afspraken:**
  - geen eyebrows;
  - geen em-dashes;
  - geen AI-lay-outs (regelboek `~/.claude/design-rules/anti-ai-ui.md`);
  - elke sectie gaat terug op een sectie uit `research/sectiebibliotheek/`.
- **Afgekeurde behandelingen, nooit meer:**
  - labels over elkaar, postzegels, twee tegels naast elkaar;
  - stickers, tickets, polaroids, alles scheef;
  - groene statusbolletjes;
  - een dikke navbar of een navbar die niet sticky is;
  - bannerbalken op subpagina's;
  - een uitgesneden foto vóór een reuzetitel;
  - een zin met fotootjes in de tekst;
  - een groot woordmerk onderaan de footer;
  - een vierkante foto links tegen een menulijst;
  - rijen van vier met een lijn eronder.

## Anti-ai-ui-controle op v3 (onderbroken)
Gevonden, maar niet opgelost:
- **Home:** vier gelijke USP-regels, met het adres nog eens herhaald.
- **Home:** twee secties na elkaar met de foto links en de tekst rechts.
- **Navbar:** een lege plek rechts in de desktopnav zolang de hero in beeld is.
- **Labels:** kleine grijze labels boven grote tekst ("Adres", "Bellen", de labels op Praktisch op gsm), wat als eyebrow leest.
- **Herhaling:** "Vandaag" herhaalt zijn eigen regel.
- **Gsm:** de rubrieken in "De kaart" plooien te smal op 390.
- **Typografie:** een tekstmaat van 19 px valt buiten de schaal.

De controle-agent paste enkel `design/site-v3/_build/build.py` aan: "Wat je bij ons haalt" werd één kop met één zin. De build is niet opnieuw gedraaid. Back-ups staan in `design/site-v3/_backup-audit-2026-12-16/`.

## Voorstel voor morgen
0. **Eerst de branding van De Ketel in kaart brengen.** Er is nog geen duidelijk overzicht van wat de branding is. Verzamel alles wat er bestaat:
   - het logo en zijn varianten;
   - de kleuren van de zaak, de gevel, de verpakking en de socials;
   - de letters op de borden en de menukaart;
   - de fotostijl van de studioreeks en Facebook/Instagram;
   - de toon ("Gevaarlijk lekker");
   - verpakkingen, papier en uithangbord.

   Maak er één brandingoverzicht in HTML van: wat er is, wat ontbreekt en wat sterk is. Pas daarna de designrichting en versie 4 bepalen.
1. **Samen kiezen.** Kies met Jasper een richting tussen v2 en v3, eventueel met 2 of 3 snelle varianten van enkel de hero en de navbar, voor er een volledige v4 gebouwd wordt.
2. **Foto's.** Kijk welke foto's met mensen er zijn in `assets/images/team/` en `assets/images/zaak/`. Zijn ze te zwak, dan is een fotoshoot bij de klant (team aan de toog, handen, friet) misschien de grootste winst.
3. **Navbar opnieuw.** Hou de bestelknop altijd zichtbaar en kies de referentie samen uit de sectiebibliotheek (filter "Header").
4. **Pas daarna bouwen,** met een plan als checkpoint en daarna de anti-ai-ui-agent als controle.

## Onderzoek en hulpmiddelen
- **Research:**
  - `research/seo-onderzoek.md`
  - `research/ux-onderzoek-en-testplan.md` (met een testplan met 12 persona's, nog niet uitgevoerd)
  - `research/design-inspiratie.html`
  - `research/sectiebibliotheek/index.html` (141 secties, filterbaar)
  - `research/anti-ai-ui.md`
- **Agents:**
  - `anti-ai-ui` (global, `~/.claude/agents/anti-ai-ui.md`) controleert en herontwerpt.
  - Het regelboek met 132 regels staat in `~/.claude/design-rules/anti-ai-ui.md`.

## Open bij de klant (via de projectmanager)
- **Uren in Google en Unipage:** het Google-profiel moet naar de nieuwe uren (ma tot do 12u tot 21u, vr 13u tot 21u, weekend dicht), en Unipage moet gelijkgezet worden.
- **Frituurvet en aparte frituurketel:** daarvan hangt af wat we glutenvrij, vegan of halal mogen noemen.
- **Allergeneninfo:** ontbreekt voor ongeveer 51 producten. De vegan burger vermeldt ei en de vleeskroket pinda's.
- **Dubbele prijzen:** Mini loempia's, Kaaskroket, Kaassoufflé.
- **Praktisch:** leveren, parking, terras en betalen aan de toog.
- **Materiaal:**
  - het logo in vector;
  - de originele foto's en foto's met mensen;
  - studiofoto's van het Ketelbekske en de Fish & chips;
  - mogen we de naam en een foto van de uitbaatster gebruiken?
- **Privacytekst:** nog een ontwerp.

## Nog te beslissen door Jasper
- **De volledige projectrepo:** die staat enkel lokaal gecommit. Naar de publieke repo pushen, of de repo eerst op privé zetten? De repo bevat screenshots van derden, een concurrentieanalyse en klantgegevens.
- **9 regels in het regelboek met bron "User":** B29, B30, B33 tot B35, B38 tot B40, B43. Behouden met bron Jasper, of schrappen?
- **Globale verwijzing naar het regelboek:** toevoegen aan `~/.claude/CLAUDE.md` en aan de site-remake-agent?
