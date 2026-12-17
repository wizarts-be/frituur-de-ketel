"""Bouwt site/index.html en site/privacy/index.html.

python3 site/_build/build.py
Menu: _source/bestelplatform/unipage-menu-2026-12-16.md via menu.py.
Huisstijl: brand/index.html. Elke sectie komt uit iets van De Ketel zelf:
de logocirkel (held), het krijtbord (kaart), de studiokleuren (van het huis), de sausrij (sauzen).
De vorige versie, dicht tegen rumbekeplatse.be, staat in design/site-v4-referentie/.
"""
import html
import json
from pathlib import Path

import menu

ROOT = Path(__file__).resolve().parents[1]
E = html.escape

BESTEL = "https://de-ketel.unipage.eu/"
ROUTE = "https://www.google.com/maps/search/?api=1&query=Frituur+De+Ketel+Dorp-Oost+42+9080+Lochristi"
TEL, TEL_TOON = "+32477943116", "0477 94 31 16"
FB = "https://www.facebook.com/frituurdeketel/"
UREN = [("Maandag", "12:00", "21:00"), ("Dinsdag", "12:00", "21:00"), ("Woensdag", "12:00", "21:00"),
        ("Donderdag", "12:00", "21:00"), ("Vrijdag", "13:00", "21:00")]
VOLGORDE = ["friet", "ketel-specials", "snacks", "sauzen", "burgers", "uit-de-ketel", "salades-broodjes",
            "voor-de-groep", "zoet-drinken"]
TITEL = {"friet": "Friet", "ketel-specials": "Ketelspecials", "sauzen": "Sauzen", "snacks": "Snacks",
         "burgers": "Burgers", "uit-de-ketel": "Stoofvlees en schotels", "salades-broodjes": "Salades en broodjes",
         "voor-de-groep": "Voor de groep", "zoet-drinken": "Zoet en drinken"}
PIJL = '<svg class="pijl" viewBox="0 0 20 20" aria-hidden="true"><path d="M3 10h13m-5-5 5 5-5 5"/></svg>'

def img(naam, alt, ws=(700, 1100), sizes="(max-width: 700px) 92vw, 46vw", cls="", eager=False):
    src = ", ".join(f"assets/img/{naam}-{w}.webp {w}w" for w in ws)
    lazy = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="assets/img/{naam}-{ws[0]}.webp" srcset="{src}" sizes="{sizes}" '
            f'alt="{E(alt)}" {lazy} decoding="async">')


def logocirkel(base="", klein=False):
    """Het logo als SVG: met de hand getrokken cirkel, tekst langs de rand, woordmerk in het midden."""
    k = " klein" if klein else ""
    return f'''<div class="cirkel{k}" aria-hidden="true">
  <svg viewBox="0 0 600 600">
    <defs>
      <path id="boog-boven{k}" d="M95 300a205 205 0 0 1 410 0"/>
      <path id="boog-onder{k}" d="M118 300a182 182 0 0 0 364 0"/>
    </defs>
    <path class="ring" pathLength="1" d="M318 50c128 8 230 112 230 246 0 140-110 252-250 252C158 548 52 440 52 300 52 172 148 66 274 52"/>
    <text class="rand"><textPath href="#boog-boven{k}" startOffset="17%" text-anchor="middle">ANNO</textPath></text>
    <text class="rand"><textPath href="#boog-boven{k}" startOffset="83%" text-anchor="middle">2017</textPath></text>
    <text class="rand"><textPath href="#boog-onder{k}" startOffset="50%" text-anchor="middle">GEVAARLIJK LEKKER</textPath></text>
    <text class="frituur" x="300" y="196" text-anchor="middle">frituur</text>
    <image class="woord" href="{base}assets/img/woordmerk.svg" x="112" y="232" width="376" height="174"/>
  </svg>
</div>'''


# ---------------------------------------------------------------- kaart (het krijtbord)
def prijzen(r):
    pp = [p for p in r.get("prijzen", []) if p[0] != "of"]  # 'of' = dubbele Unipage-prijs, te bevestigen
    return "".join(f'<span>{f"<i>{E(l)}</i> " if l else ""}€&nbsp;{p}</span>' for l, p in pp)


def rij(r):
    labs = "".join(f'<em>{E(l)}</em>' for l in r.get("labels", []))
    eh = f' <small>{E(r["eenheid"])}</small>' if r.get("eenheid") else ""
    desc = f'<p class="d">{E(r["desc"])}</p>' if r.get("desc") else ""
    return (f'<li><div class="r1"><span class="n">{E(r["naam"])}{eh}</span>{labs}<span class="pt"></span>'
            f'<span class="pr">{prijzen(r)}</span></div>{desc}</li>')


def rubriek(r):
    rid = r["id"]
    out = [f'<details class="rub" id="k-{rid}" open data-rub><summary><h3>{E(TITEL[rid])}</h3>'
           f'<span class="plus" aria-hidden="true"></span></summary><div class="rub-in">']
    if rid == "friet":
        verse = r["groepen"][0]["rijen"][0]
        out.append('<ul>' + "".join(
            f'<li><div class="r1"><span class="n">{E(m)}</span><span class="pt"></span><span class="pr"><span>€&nbsp;{p}</span></span></div></li>'
            for m, p in verse["maten"]) + "".join(rij(x) for x in r["groepen"][0]["rijen"][1:]) + "</ul>")
    else:
        for g in r["groepen"]:
            if g.get("titel"):
                out.append(f'<h4>{E(g["titel"])}</h4>')
            out.append("<ul>" + "".join(rij(x) for x in g["rijen"]) + "</ul>")
    if rid == "sauzen":
        out.append('<h4>Koud</h4><ul>')
        for p, namen in r["naamlijst"]:
            out.append(f'<li class="lijst"><div class="r1"><span class="n">{E(", ".join(x["naam"] for x in namen))}</span>'
                       f'<span class="pt"></span><span class="pr"><span>€&nbsp;{p}</span></span></div></li>')
        out.append("</ul>")
    if rid == "zoet-drinken":
        out.append('<h4>Drinken</h4><ul>')
        for p, namen in r["dranken"]:
            out.append(f'<li class="lijst"><div class="r1"><span class="n">{E(", ".join(namen))}</span>'
                       f'<span class="pt"></span><span class="pr"><span>€&nbsp;{p}</span></span></div></li>')
        out.append("</ul>")
    out.append("</div></details>")
    return "".join(out)


def kaart_html(R):
    rail = "".join(f'<li><a href="#k-{k}" data-rail="{k}">{E(TITEL[k])}</a></li>' for k in VOLGORDE)
    bons = R["zoet-drinken"]["cadeaubon"]
    return f'''<section class="bord" id="kaart" aria-labelledby="kaart-titel">
  <div class="bord-kop">
    <h2 id="kaart-titel">De kaart</h2>
    <p>Alles wat aan de toog ligt, met de prijzen van 16 december 2026. Allergenen vind je per product in de webshop, of vraag het ons.</p>
  </div>
  <div class="bord-raster">
    <nav class="rail" aria-label="Rubrieken van de kaart"><ol>{rail}</ol>
      <a class="knop knop-geel" href="{BESTEL}">Bestel online</a>
      <p class="rail-bon">Cadeaubon van € {bons[0]} tot € {bons[-1]}, <a href="{BESTEL}">online te koop</a>.</p>
    </nav>
    <div class="bord-lijst">{"".join(rubriek(R[k]) for k in VOLGORDE)}</div>
  </div>
</section>'''


def sauzen_html(R):
    s = R["sauzen"]
    koud = [x["naam"] for _, l in s["naamlijst"] for x in l]
    warm = [r["naam"] for g in s["groepen"] for r in g["rijen"]]
    eigen = {"Ketelsaus", "Stoofvleessaus De Ketel", "Champignonsaus", "Pindasaus"}
    namen = sorted(set(koud + warm), key=lambda n: n.lower())
    woorden = "".join(f'<li{" class=eigen" if n in eigen else ""}>{E(n)}</li>' for n in namen)
    return f'''<section class="sauzen" id="sauzen" aria-labelledby="sauzen-titel">
  <figure class="sauzen-foto">{img("sauzen", "De rij sausflessen aan de toog met potjes saus ervoor", sizes="(max-width: 900px) 100vw, 42vw")}</figure>
  <div class="sauzen-tekst reveal">
    <h2 id="sauzen-titel"><span class="getal">{len(namen)}</span> sauzen aan de rij</h2>
    <p>Van gewone mayonaise tot samurai. De vier in het groen maken we zelf.</p>
    <ul class="sausmuur">{woorden}</ul>
  </div>
</section>'''


# ---------------------------------------------------------------- stukken
def uren_rijen():
    rij = [("Maandag tot donderdag", "12 tot 21 uur", "0,1,2,3"), ("Vrijdag", "13 tot 21 uur", "4"),
           ("Zaterdag en zondag", None, "5,6")]
    return "".join(f'<li data-dagen="{d}"><span>{n}</span><b{"" if u else " class=dicht"}>{u or "Gesloten"}</b></li>'
                   for n, u, d in rij)


def jsonld():
    dagen = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    spec = [{"@type": "OpeningHoursSpecification", "dayOfWeek": d, "opens": UREN[i][1], "closes": UREN[i][2]}
            for i, d in enumerate(dagen)]
    data = {"@context": "https://schema.org", "@type": "Restaurant", "name": "Frituur De Ketel",
            "slogan": "Gevaarlijk lekker", "servesCuisine": "Frituur", "priceRange": "€",
            "telephone": TEL, "url": "https://www.deketellochristi.be/",
            "image": "https://www.deketellochristi.be/assets/img/og.jpg",
            "address": {"@type": "PostalAddress", "streetAddress": "Dorp-Oost 42", "postalCode": "9080",
                        "addressLocality": "Lochristi", "addressCountry": "BE"},
            "openingHoursSpecification": spec, "hasMenu": "https://www.deketellochristi.be/#kaart",
            "potentialAction": {"@type": "OrderAction", "target": BESTEL}, "sameAs": [FB]}
    return json.dumps(data, ensure_ascii=False)


def kop(base=""):
    return f'''<a class="skip" href="#inhoud">Naar de inhoud</a>
<header class="nav" data-nav>
  <a class="logo" href="{base}./#top" aria-label="De Ketel, naar boven"><img src="{base}assets/img/woordmerk.svg" alt="" width="104" height="48"></a>
  <nav class="links" aria-label="Hoofdmenu">
    <a href="{base}./#over">Over ons</a><a href="{base}./#kaart">Kaart</a><a href="{base}./#contact">Contact</a><a href="{ROUTE}">Route</a>
  </nav>
  <a class="bestel" href="{BESTEL}">Bestel online</a>
  <button class="menuknop" type="button" aria-expanded="false" aria-controls="gsm-menu" data-menuknop>Menu</button>
</header>
<div class="gsm-menu" id="gsm-menu" hidden data-gsm>
  <a href="{base}./#over">Over ons</a><a href="{base}./#kaart">Kaart</a><a href="{base}./#contact">Contact</a><a href="{ROUTE}">Route</a>
  <a class="knop knop-geel" href="{BESTEL}">Bestel online</a>
</div>'''


def voet(base=""):
    return f'''<footer class="voet" id="contact" aria-labelledby="bezoek-titel">
  <div class="voet-raster">
    <div class="voet-kop">
      <h2 id="bezoek-titel">Kom langs</h2>
      <a class="voet-groot" href="{ROUTE}">Dorp-Oost 42<br>9080 Lochristi {PIJL}</a>
      <a class="voet-groot" href="tel:{TEL}">{TEL_TOON}</a>
    </div>
    <div class="voet-uren">
      <h3>Openingsuren</h3>
      <ul class="uren" data-uren>{uren_rijen()}</ul>
      <p>Afhalen aan de toog, of online bestellen en warm afhalen op het uur dat je kiest.</p>
    </div>
    <div class="voet-merk">{logocirkel(base, klein=True)}</div>
  </div>
  <div class="voet-onder">
    <span>© 2026 Frituur De Ketel</span>
    <a href="{FB}">Facebook</a><a href="{BESTEL}">Bestel online</a><a href="{base}privacy/">Privacy</a>
  </div>
</footer>'''


HEAD = '''<!DOCTYPE html>
<html lang="nl-BE">
<head>
<meta charset="utf-8">
<script>document.documentElement.classList.add("js")</script>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#1d2024">
<link rel="icon" href="{base}assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{base}assets/fonts/boska-500.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{base}assets/css/site.css">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://www.deketellochristi.be/assets/img/og.jpg">
<meta property="og:locale" content="nl_BE">
{extra}
<script src="{base}assets/js/site.js" defer></script>
</head>
'''


def home():
    R = {r["id"]: r for r in menu.kaart()}
    head = HEAD.format(title="Frituur De Ketel Lochristi | Gevaarlijk lekker", base="",
                       desc="Frituur in Lochristi, aan Dorp-Oost 42. Verse friet, kroketjes van verse aardappelen, "
                            "Ierse burgers, eigen stoofvlees en 31 sauzen. Bestel online en haal warm af.",
                       extra=f'<link rel="canonical" href="https://www.deketellochristi.be/">\n'
                             f'<script type="application/ld+json">{jsonld()}</script>')

    def gerecht(rid, naam):
        for g in R[rid]["groepen"]:
            for r in g["rijen"]:
                if r["naam"] == naam:
                    return r
        raise KeyError(naam)

    huis = [("ketelburger", "#d9aa02", gerecht("burgers", "Ketelburger plaat"), "Ketelburger",
             "De Ketelburger plaat met spiegelei op een gele achtergrond"),
            ("ketelbekske", "#a96fc3", gerecht("ketel-specials", "Ketelbekske"), "Ketelbekske",
             "Het Ketelbekske in een kartonnen beker op paars"),
            ("burger-groen", "#27bb49", gerecht("burgers", "Bacon cheese burger plaat"), "Bacon cheese",
             "Burger met spek en cheddar op een groene achtergrond")]
    tabs = "".join(f'<button type="button" role="tab" aria-selected="{str(i == 0).lower()}" data-huis="{i}" '
                   f'data-kleur="{k}">{E(kort)}</button>' for i, (_, k, _r, kort, _a) in enumerate(huis))
    teksten = "".join(f'<div class="huis-item" data-hi="{i}"{"" if i == 0 else " hidden"}><h3>{E(r["naam"])}</h3>'
                      f'<p>{E(r["desc"])}</p><p class="huis-prijs">€&nbsp;{r["prijzen"][0][1]}</p></div>'
                      for i, (_n, _k, r, _kort, _a) in enumerate(huis))
    beelden = "".join(f'<div class="huis-beeld{" is-aan" if i == 0 else ""}" data-hb="{i}">'
                      f'{img(n, a, sizes="(max-width: 900px) 100vw, 60vw")}</div>'
                      for i, (n, _k, _r, _kort, a) in enumerate(huis))

    body = f'''<body id="top">
{kop()}
<main id="inhoud">

<section class="held" aria-labelledby="held-titel">
  {img("zwart-bord", "Burger met spek, cheddar en spiegelei op een donker bord", ws=(900, 1440), sizes="100vw", cls="held-foto", eager=True)}
  <div class="held-onder">
    <h1 class="held-merk" id="held-titel"><img src="assets/img/woordmerk.svg" alt="Frituur De Ketel" width="1040" height="480"></h1>
    <div class="held-zij">
      <p>Gevaarlijk lekker, in Lochristi sinds 2017.</p>
      <div class="held-knoppen">
        <a class="knop knop-geel" href="{BESTEL}">Bestel online</a>
        <a class="knop knop-wit" href="#kaart">Bekijk de kaart</a>
      </div>
    </div>
  </div>
</section>
<div class="held-balk"><a class="knop knop-geel" href="{BESTEL}">Bestel online</a><a class="knop knop-licht" href="#kaart">De kaart</a></div>

<section class="over" id="over" aria-labelledby="over-titel">
  <div class="over-tekst reveal">
    <h2 id="over-titel">Welkom aan de toog</h2>
    <p>Sinds 2017 bakken we aan Dorp-Oost elke weekdag verse friet. De kroketjes draaien we van verse aardappelen, het stoofvlees maken we van varkenswangetjes, en de champignonsaus en de pindasaus komen uit onze eigen ketel.</p>
    <p class="citaat">Een goede puntzak, een saus naar keuze en een babbel aan de toog. Meer moet dat niet zijn.</p>
    <p class="klein">#deketel, good vibes</p>
  </div>
  <div class="over-fotos">
    <figure class="f-team">{img("team", "Het team van De Ketel achter de toog met een bordje good vibes", ws=(800, 1200), sizes="(max-width: 900px) 100vw, 50vw")}</figure>
    <figure class="f-muur">{img("muur", "De muurtekening van een zak aardappelen met verse bijgerechten in kommetjes", sizes="(max-width: 900px) 50vw, 22vw")}</figure>
  </div>
</section>

<section class="huis" aria-labelledby="huis-titel" data-huis-sectie style="--kleur:{huis[0][1]}">
  <div class="huis-tekst">
    <h2 id="huis-titel">Van het huis</h2>
    <div class="huis-tabs" role="tablist" aria-label="Huisspecialiteiten">{tabs}</div>
    {teksten}
    <a class="knop knop-donker" href="{BESTEL}">Bestel online</a>
  </div>
  <div class="huis-beelden">{beelden}</div>
</section>

{sauzen_html(R)}

{kaart_html(R)}

</main>
{voet()}
</body>
</html>
'''
    return head + body


def privacy():
    head = HEAD.format(title="Privacy | Frituur De Ketel Lochristi", base="../",
                       desc="Hoe Frituur De Ketel omgaat met je gegevens.",
                       extra='<meta name="robots" content="noindex">')
    body = f'''<body class="p-privacy">
{kop("../")}
<main id="inhoud" class="tekstpagina">
  <h1>Privacy</h1>
  <p class="intro">Deze site verzamelt zelf geen gegevens. Er is geen formulier, er zijn geen advertentiecookies en we volgen je niet.</p>
  <h2>Online bestellen</h2>
  <p>Bestellen gebeurt via Unipage, op een aparte site. Je naam, telefoonnummer en bestelling gaan naar Unipage en naar ons, enkel om je bestelling klaar te maken. Lees ook het privacybeleid van Unipage op hun site.</p>
  <h2>Bellen of een bericht sturen</h2>
  <p>Bel je ons of stuur je een bericht via Facebook, dan gebruiken we je gegevens alleen om je te antwoorden.</p>
  <h2>Kaart en route</h2>
  <p>De link naar de route opent Google Maps. Vanaf dan geldt het privacybeleid van Google.</p>
  <h2>Vragen</h2>
  <p>Frituur De Ketel, Dorp-Oost 42, 9080 Lochristi. Bel <a href="tel:{TEL}">{TEL_TOON}</a>.</p>
</main>
{voet("../")}
</body>
</html>
'''
    return head + body


if __name__ == "__main__":
    (ROOT / "index.html").write_text(home())
    (ROOT / "privacy").mkdir(exist_ok=True)
    (ROOT / "privacy/index.html").write_text(privacy())
    print("gebouwd:", ROOT / "index.html")
