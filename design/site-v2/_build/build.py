"""Bouwt site-v2 van Frituur De Ketel (statische HTML).

python3 design/site-v2/_build/build.py

Elke sectie draagt data-section="<ID>" uit research/sectiebibliotheek; een tweede ID
in data-section-extra is een detail dat uit die tweede bron komt.
De kaart komt uit menu.py (Unipage-export van 16-12-2026, ongewijzigd overgenomen uit v1).
Met ?bronnen=1 achter de URL toont elke sectie haar bibliotheek-ID (enkel voor review).
"""
import html
import json
import re
from pathlib import Path

from menu import kaart, VOLGORDE_14

SITE = Path(__file__).resolve().parents[1]
ROOT = SITE.parents[1]
LIB = ROOT / "research/sectiebibliotheek"

UNIPAGE = "https://de-ketel.unipage.eu/"
DELIVERY = "https://de-ketel-delivery.unipage.eu/"
TEL = "tel:+32477943116"
TEL_TXT = "0477 94 31 16"
MAPS = "https://www.google.com/maps/search/?api=1&query=Frituur+De+Ketel+Dorp-Oost+42+9080+Lochristi"
FB = "https://www.facebook.com/frituurdeketel/"
DOMEIN = "https://www.deketellochristi.be"
DATUM = "16 december 2026"
UREN_KORT = "Ma tot do 12 tot 21u, vr 13 tot 21u"

e = html.escape

PIJL = ('<svg class="ico" viewBox="0 0 20 20" aria-hidden="true" focusable="false">'
        '<path d="M3 10h13M11 5l5 5-5 5" fill="none" stroke="currentColor" stroke-width="2"/></svg>')
HOORN = ('<svg class="ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
         '<path d="M6.6 3.5 9.4 7c.4.5.4 1.2 0 1.7l-1.6 1.9a13 13 0 0 0 5.6 5.6l1.9-1.6c.5-.4 1.2-.4 1.7 0l3.5 2.8'
         'c.5.4.6 1.1.2 1.6l-1.6 2.2c-.5.6-1.3.9-2 .7C9.5 20.2 3.8 14.5 2.1 6.9c-.2-.8.1-1.6.7-2L5 3.3'
         'c.5-.4 1.2-.3 1.6.2Z" fill="none" stroke="currentColor" stroke-width="2"/></svg>')

BIB = {}
for f in (LIB / "data").glob("*.json"):
    for s in json.loads(f.read_text()):
        BIB[s["id"]] = {"naam": s["name"], "site": s["site"], "img": s["images"][0].replace("img/", "")}

DAGEN = [("Maandag", 1, 12, 21), ("Dinsdag", 2, 12, 21), ("Woensdag", 3, 12, 21), ("Donderdag", 4, 12, 21),
         ("Vrijdag", 5, 13, 21), ("Zaterdag", 6, None, None), ("Zondag", 0, None, None)]


def sec(ids):
    ids = ids.split()
    a = f'data-section="{ids[0]}"'
    if len(ids) > 1:
        a += f' data-section-extra="{" ".join(ids[1:])}"'
    return a


def img(r, name, widths, alt, cls="", sizes="100vw", lazy=True, extra=""):
    """<img> met srcset uit assets/img/<name>-<w>.webp; maten uit het bestand."""
    from PIL import Image
    ws = sorted(widths)
    src = SITE / f"assets/img/{name}-{ws[-1]}.webp"
    w, h = Image.open(src).size
    srcset = ", ".join(f"{r}assets/img/{name}-{x}.webp {x}w" for x in ws)
    load = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="{r}assets/img/{name}-{ws[-1]}.webp" srcset="{srcset}" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{e(alt)}"{load}{extra}>')


def urentabel(cls="uren"):
    rijen = []
    for naam, nr, o, c in DAGEN:
        tijd = f"{o} tot {c}u" if o else "Gesloten"
        rijen.append(f'<tr data-dag="{nr}"><th scope="row">{naam}</th><td>{tijd}</td></tr>')
    return (f'<table class="{cls}"><caption class="sr">Openingsuren per dag</caption>'
            f'<tbody>{"".join(rijen)}</tbody></table>')


# ---------- gedeelde delen ----------
def kop(r, actief):
    links = [("Kaart", "menu/", "menu"), ("Praktisch", "praktisch/", "praktisch"),
             ("Allergenen", "allergenen/", "allergenen")]
    CUR = ' aria-current="page"'
    li = "".join(f'<li><a href="{r}{h}"{CUR if k == actief else ""}>{n}</a></li>'
                 for n, h, k in links)
    return f'''<a class="skip" href="#inhoud">Naar de inhoud</a>
<header class="kop" {sec("HEADER-08")}>
  <a class="kop__merk" href="{r}" aria-label="De Ketel, naar de startpagina"><span class="woordmerk" aria-hidden="true"></span></a>
  <nav class="kop__nav" aria-label="Hoofdmenu"><ul>{li}</ul></nav>
  <p class="kop__status" data-status="kop">{UREN_KORT}</p>
  <a class="kop__bestel" href="{UNIPAGE}">Bestel online</a>
</header>'''


def tray():
    return f'''<nav class="tray" aria-label="Bestellen of bellen" {sec("MOBILEBAR-01")}>
  <p class="tray__status" data-status="tray">{UREN_KORT}</p>
  <a class="tray__bel" href="{TEL}">{HOORN}<span>Bel</span></a>
  <a class="tray__bestel" href="{UNIPAGE}">Bestel online</a>
</nav>'''


def voet(r):
    return f'''<footer class="voet" {sec("FOOTER-04")}>
  <h2 class="sr">Adres, uren en links</h2>
  <div class="voet__raster">
    <p class="voet__adres"><a href="{MAPS}">Dorp-Oost 42<br>9080 Lochristi</a></p>
    <p class="voet__tel"><a href="{TEL}">{TEL_TXT}</a></p>
    <p class="voet__uren">Maandag tot donderdag<br>12 tot 21u<br>Vrijdag 13 tot 21u<br>Weekend gesloten</p>
    <ul class="voet__links">
      <li><a href="{r}menu/">Kaart</a></li>
      <li><a href="{r}praktisch/">Praktisch</a></li>
      <li><a href="{r}allergenen/">Allergenen</a></li>
      <li><a href="{FB}">Facebook</a></li>
    </ul>
  </div>
  <p class="voet__merk"><span class="woordmerk" role="img" aria-label="De Ketel"></span></p>
  <p class="voet__klein">© 2026 Frituur De Ketel. Prijzen uit onze bestelmodule op {DATUM}. <a href="{r}privacy/">Privacy</a></p>
</footer>'''


ZAAK_LD = {
    "@context": "https://schema.org", "@type": "FastFoodRestaurant", "@id": f"{DOMEIN}/#zaak",
    "name": "Frituur De Ketel", "alternateName": "De Ketel", "slogan": "Gevaarlijk lekker",
    "url": f"{DOMEIN}/", "logo": f"{DOMEIN}/assets/img/stempel.svg",
    "image": [f"{DOMEIN}/assets/img/og-de-ketel.jpg"],
    "telephone": "+32477943116",
    "address": {"@type": "PostalAddress", "streetAddress": "Dorp-Oost 42", "postalCode": "9080",
                "addressLocality": "Lochristi", "addressRegion": "Oost-Vlaanderen", "addressCountry": "BE"},
    "areaServed": ["Lochristi", "Zaffelare", "Zeveneken", "Beervelde", "Destelbergen"],
    "servesCuisine": ["Belgisch", "Frieten", "Burgers"], "priceRange": "€",
    "acceptsReservations": False, "hasMenu": f"{DOMEIN}/menu/",
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday"],
         "opens": "12:00", "closes": "21:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Friday", "opens": "13:00", "closes": "21:00"}],
    "potentialAction": {"@type": "OrderAction", "target": {"@type": "EntryPoint", "urlTemplate": UNIPAGE},
                        "deliveryMethod": "https://purl.org/goodrelations/v1#DeliveryModePickUp"},
    "sameAs": [FB],
}


def pagina(*, r, pad, titel, meta, actief, body, ld, noindex=False, klasse=""):
    lds = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    doc = f'''<!doctype html>
<html lang="nl-BE" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(titel)}</title>
<meta name="description" content="{e(meta)}">
{'<meta name="robots" content="noindex">' if noindex else ''}
<link rel="canonical" href="{DOMEIN}{pad}">
<meta property="og:type" content="website">
<meta property="og:locale" content="nl_BE">
<meta property="og:title" content="{e(titel)}">
<meta property="og:description" content="{e(meta)}">
<meta property="og:url" content="{DOMEIN}{pad}">
<meta property="og:image" content="{DOMEIN}/assets/img/og-de-ketel.jpg">
<meta name="theme-color" content="#15120e">
<link rel="icon" href="{r}assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{r}assets/fonts/besley-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{r}assets/fonts/schibsted-grotesk-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/css/site.css">
<script>document.documentElement.className="js";window.R="{r}";</script>
{lds}
</head>
<body class="{klasse}">
{kop(r, actief)}
<main id="inhoud">
{body}
</main>
{voet(r)}
{tray()}
<script>window.BIB=__BIB__;</script>
<script src="{r}assets/js/site.js" defer></script>
</body>
</html>
'''
    used = set()
    for a, b in re.findall(r'data-section="([^"]+)"(?: data-section-extra="([^"]+)")?', doc):
        used.update([a] + b.split())
    bib = {k: BIB[k] for k in sorted(used) if k in BIB}
    return doc.replace("__BIB__", json.dumps(bib, ensure_ascii=False))


# ---------- kaartgegevens ----------
R_MENU = kaart()
BYID = {x["id"]: x for x in R_MENU}


def euro(p):
    return float(p.replace(",", "."))


def rubriek_stats(x):
    prijzen, n = [], 0
    heeft_maten = any("maten" in rw for g in x["groepen"] for rw in g["rijen"])
    for g in x["groepen"]:
        for rw in g["rijen"]:
            n += 1
            if "maten" in rw:
                prijzen += [euro(p) for _, p in rw["maten"]]
            else:
                if not heeft_maten:
                    prijzen += [euro(p) for lab, p in rw["prijzen"] if lab in ("", "of")]
    for _, lijst in x.get("naamlijst", []):
        n += len(lijst)
    for p, lijst in x.get("naamlijst", []):
        prijzen.append(euro(p))
    for p, lijst in x.get("dranken", []):
        prijzen.append(euro(p))
        n += len(lijst)
    lo = min(prijzen)
    return n, f"{lo:.2f}".replace(".", ",")


RUBRIEKEN = [
    # id, kort, titel, regel, foto
    ("friet", "Friet", "Friet", "Vier maten en verse aardappelkroketjes", "r-friet"),
    ("sauzen", "Sauzen", "Sauzen", "Koud of warm, van mayonaise tot stoofvleessaus", "r-sauzen"),
    ("ketel-specials", "Van De Ketel", "Van De Ketel", "Ketelbekske, Romboutje, Julientje, Pens 'n Fries", "r-ketel"),
    ("snacks", "Snacks", "Snacks", "Frikandel, kroketten, kip, vis en veggie", "r-snacks"),
    ("burgers", "Burgers", "Burgers", "Ierse burgerplaten en bicky's", "r-burgers"),
    ("uit-de-ketel", "Uit de ketel", "Uit de ketel", "Stoofvlees, vol-au-vent en schotels", "r-uitdeketel"),
    ("salades-broodjes", "Salades", "Salades en broodjes", "Tien salades, zes broodjes", "r-salades"),
    ("voor-de-groep", "Voor de groep", "Voor de groep", "Kip bucket en borrelplanken", "r-groep"),
    ("zoet-drinken", "Zoet en drinken", "Zoet en drinken", "Donuts, muffins, cheesecake en frisdrank", "r-zoet"),
]
FOTO_W = {"r-friet": [800, 1140], "r-sauzen": [800, 1440], "r-ketel": [800, 960], "r-snacks": [800, 960],
          "r-burgers": [800, 1125], "r-uitdeketel": [720], "r-salades": [800, 1080], "r-groep": [800, 1125],
          "r-zoet": [720], "r-allergenen": [800, 1440]}
FOTO_ALT = {"r-friet": "Bak verse friet met een frikandel speciaal en sausjes",
            "r-sauzen": "Sausflessen en potjes saus op de toog",
            "r-ketel": "Friet met vlees, gesmolten cheddar en saus",
            "r-snacks": "Frikandellen, kroketten en friet op een terrastafel",
            "r-burgers": "Burger met spek en cheddar op een groene achtergrond",
            "r-uitdeketel": "Schotel met calamares, kroket, friet en tartaarsaus",
            "r-salades": "Salade in een kom met ei, tomaat en walnoten",
            "r-groep": "Bakje friet en een salade op een rode achtergrond",
            "r-zoet": "Wafel en een beker vers fruit",
            "r-allergenen": "Tekening van een aardappelzak op de muur met potjes saus"}


# ---------- home ----------
def home():
    r = ""
    held = f'''
<section class="held" {sec("HERO-02 USP-12")} aria-labelledby="held-kop">
  <div class="held__beeld">
    {img(r, "held-mes", [800, 1125], "Ierse burger met een mes erin, op een oranje bord voor een gele achtergrond", "held__foto", "100vw", lazy=False)}
    <h1 class="held__kop" id="held-kop"><span class="sr">Frituur De Ketel in Lochristi. </span><span class="held__r1">Gevaarlijk</span> <span class="held__r2">lekker.</span></h1>
    {img(r, "held-mes-uit", [800, 1125], "", "held__uit", "100vw", lazy=False, extra=' aria-hidden="true"')}
  </div>
  <div class="held__info">
    <p class="held__zin">Frituur in Lochristi. Bestel online en haal af aan Dorp-Oost 42.</p>
    <p class="held__acties"><a class="knop" href="{UNIPAGE}">Bestel online</a> <a class="tekstlink" href="menu/">Bekijk de kaart</a></p>
  </div>
</section>'''

    def inl(name, alt):
        return f'<span class="inl">{img(r, name, [480], alt, "", "12rem")}</span>'

    zin = f'''
<section class="zin" {sec("STORY-08")} aria-labelledby="zin-kop">
  <h2 class="sr" id="zin-kop">Wat er bij De Ketel op tafel komt</h2>
  <p class="zin__tekst" data-reveal>Verse friet {inl("in-friet", "Friet in een kartonnen doos")} in vier maten, van € 3,40 tot € 5,20.
  Stoofvlees van varkenswangetjes. Een Ierse burger {inl("in-burger", "Burger met een mes erin")} met een mes erin.
  Kroketjes van verse aardappelen aan € 0,70 per stuk. En 31 sauzen {inl("in-sauzen", "Sausflessen en potjes saus")} om in te dippen.</p>
  <p class="zin__onder">In Lochristi sinds 2017. Team De Ketel.</p>
</section>'''

    huis_items = [
        ("Ketelbekske", "14,50", "huis-ketelbekske", [720, 960], "Friet met vlees, gesmolten cheddar en saus in een bakje",
         "Friet met pulled pork en spek, bbq-saus, cheddar en hempsaus.", "ketel-specials", "breed"),
        ("Ketelburger plaat", "10,50", "huis-ketelburger", [720, 1125], "Ierse burger met spiegelei en beenham op een gele achtergrond",
         "Ierse burger met sla, tomaat, rode ui, spiegelei, beenham en een licht pittige saus.", "burgerplaten", "mid"),
        ("Schotel beenham", "17,80", "huis-beenham", [720], "Beenham met champignonsaus, friet en salade",
         "Met frietjes, frisse salade en champignonsaus.", "schotels", "smal"),
    ]
    huis_li = "".join(f'''
    <li class="gerecht-kol gerecht-kol--{k}">
      <a href="menu/#{anker}">
        <h3 class="gerecht-kol__naam">{e(naam)}</h3>
        <span class="gerecht-kol__foto" data-reveal>{img(r, fn, ws, alt, "", "(min-width: 960px) 40vw, 80vw")}</span>
        <span class="gerecht-kol__onder"><span class="gerecht-kol__desc">{e(desc)}</span><span class="gerecht-kol__prijs">€ {prijs}</span></span>
      </a>
    </li>''' for naam, prijs, fn, ws, alt, desc, anker, k in huis_items)
    huis = f'''
<section class="huis" {sec("PRODUCT-02")} aria-labelledby="huis-kop">
  <h2 class="huis__kop" id="huis-kop">Van het huis</h2>
  <ul class="huis__rij" data-reveal-list>{huis_li}
  </ul>
</section>'''

    rows = []
    for i, (rid, kort, titel, regel, foto) in enumerate(RUBRIEKEN):
        n, lo = rubriek_stats(BYID[rid])
        rows.append(f'''<li><a href="menu/#{rid}" data-foto="{i}">
        <span class="index__naam">{e(titel)}</span><span class="index__regel">{e(regel)}</span><span class="index__prijs">vanaf € {lo}</span></a></li>''')
    rows.append(f'''<li class="index__allergeen"><a href="allergenen/" data-foto="{len(RUBRIEKEN)}">
        <span class="index__naam">Allergenen</span><span class="index__regel">Wat erin zit, per product. En wat we nog niet weten.</span><span class="index__prijs">per product</span></a></li>''')
    fotos = "".join(
        f'<span class="index__foto{" is-aan" if i == 0 else ""}" data-i="{i}">{img(r, f, FOTO_W[f], FOTO_ALT[f], "", "30vw")}</span>'
        for i, f in enumerate([x[4] for x in RUBRIEKEN] + ["r-allergenen"]))
    totaal = sum(rubriek_stats(BYID[x[0]])[0] for x in RUBRIEKEN)
    index = f'''
<section class="index" {sec("MENU-01")} aria-labelledby="index-kop">
  <div class="index__kop">
    <h2 id="index-kop">De kaart</h2>
    <p>{totaal} producten, met wat erin zit. Prijzen van {DATUM}.</p>
  </div>
  <div class="index__raster">
    <ul class="index__lijst">{"".join(rows)}
    </ul>
    <div class="index__fotos" aria-hidden="true">{fotos}</div>
  </div>
</section>'''

    zaak = f'''
<section class="zaak" {sec("INFO-08 FOOTER-07")} aria-labelledby="zaak-kop">
  <div class="zaak__foto">{img(r, "zaak-toog", [800, 1152], "De toog van De Ketel met het logo op de zwarte muur en een cactus", "", "(min-width: 960px) 42vw, 100vw")}</div>
  <div class="zaak__info">
    <h2 class="zaak__kop" id="zaak-kop" data-status="zaak">Open maandag tot vrijdag.</h2>
    <p class="zaak__nieuw">Nieuw sinds december: open op maandag en dinsdag, gesloten in het weekend.</p>
    <div class="zaak__kolommen">
      <div>
        <h3>Openingsuren</h3>
        {urentabel()}
      </div>
      <div class="zaak__adres">
        <h3>Adres</h3>
        <p>Frituur De Ketel<br>Dorp-Oost 42<br>9080 Lochristi</p>
        <p><a class="tekstlink" href="{MAPS}">Route in Google Maps</a></p>
        <h3>Bellen</h3>
        <p><a class="zaak__tel" href="{TEL}">{TEL_TXT}</a></p>
        <p><a class="tekstlink" href="praktisch/">Afhalen, levering en cadeaubon</a></p>
      </div>
    </div>
  </div>
</section>'''

    return pagina(r=r, pad="/", actief="home", klasse="p-home",
                  titel="Frituur De Ketel Lochristi | Friet, stoofvlees en Ierse burgers",
                  meta="Frituur De Ketel, Dorp-Oost 42 in Lochristi: verse friet, stoofvlees van varkenswangetjes, "
                       "kroketjes en Ierse burgers. Open ma tot do 12 tot 21u, vr 13 tot 21u. Bestel online en haal af.",
                  body=held + zin + huis + index + zaak, ld=[ZAAK_LD])


# ---------- kaart ----------
def prijs_html(prijzen):
    out = []
    for lab, p in prijzen:
        if not lab:
            out.append(f"€ {p}")
        elif lab == "of":
            out.append(f'<span class="var">of € {p}</span>')
        else:
            out.append(f'<span class="var">{e(lab)} € {p}</span>')
    return " ".join(out)


def al_regel(al):
    if al is None:
        return '<p class="al al--onbekend">Allergenen nog niet gekend, vraag het ons.</p>'
    return f'<p class="al">Bevat {", ".join(al)}.</p>'


def gerecht(rw):
    if "maten" in rw:
        maten = "".join(f'<li class="maat maat--{i}"><span class="maat__prijs">€ {p}</span><span class="maat__naam">{m}</span></li>'
                        for i, (m, p) in enumerate(rw["maten"]))
        return f'''<li class="item item--maten">
  <p class="item__naam">Verse friet</p>
  <ol class="maten" aria-label="Maten en prijzen">{maten}</ol>
  {al_regel(None)}</li>'''
    extra = [rw["eenheid"]] if rw.get("eenheid") else []
    extra += rw["labels"]
    extra_html = f' <span class="item__extra">{e(", ".join(extra))}</span>' if extra else ""
    desc = f'<p class="item__desc">{e(rw["desc"])}</p>' if rw["desc"] else ""
    noten = list(rw["noot"])
    if rw.get("halal_onbekend") and rw["allergenen"] is not None:
        noten.append("Halal-versie: allergenen niet gekend.")
    noot = "".join(f'<p class="al al--noot">{e(n)}</p>' for n in noten)
    return f'''<li class="item">
  <p class="item__regel"><span class="item__naam">{e(rw["naam"])}{extra_html}</span><span class="item__lijn" aria-hidden="true"></span><span class="item__prijs">{prijs_html(rw["prijzen"])}</span></p>
  {desc}{al_regel(rw["allergenen"])}{noot}</li>'''


def groep(g):
    gid = f' id="{g["id"]}"' if g.get("id") else ""
    kop = f'<h3 class="groep__kop"{gid}>{e(g["titel"])}</h3>' if g["titel"] else ""
    return f'<div class="groep">{kop}<ul class="items">{"".join(gerecht(x) for x in g["rijen"])}</ul></div>'


def naamlijst(per_prijs, sauzen=True):
    blokken = []
    for prijs, lijst in per_prijs:
        if sauzen:
            li = "".join(
                f'<li><span class="nl__naam">{e(s["naam"])}</span>'
                + (f'<span class="nl__al">{", ".join(s["allergenen"])}</span>' if s["allergenen"]
                   else '<span class="nl__al al--onbekend">niet gekend, vraag het ons</span>')
                + ('<span class="nl__al al--noot">wordt nagekeken</span>' if s["nakijken"] else "")
                + "</li>" for s in lijst)
        else:
            li = "".join(f'<li><span class="nl__naam">{e(n)}</span></li>' for n in lijst)
        blokken.append(f'<div class="nl__blok"><h4 class="nl__prijs">€ {prijs}</h4><ul class="nl__lijst">{li}</ul></div>')
    return "".join(blokken)


def menu_pagina():
    r = "../"
    nav = "".join(f'<li><a href="#{rid}">{e(kort)}</a></li>' for rid, kort, *_ in RUBRIEKEN)
    secties = []
    for i, (rid, kort, titel, regel, foto) in enumerate(RUBRIEKEN):
        x = BYID[rid]
        inner = ""
        if rid == "sauzen":
            inner = (f'<div class="groep nl" {sec("MENU-02")}><h3 class="groep__kop">Koude sauzen</h3>'
                     f'<div class="nl__rij">{naamlijst(x["naamlijst"])}</div></div>' + groep(x["groepen"][0]))
        elif rid == "zoet-drinken":
            inner = "".join(groep(g) for g in x["groepen"])
            inner += (f'<div class="groep nl" {sec("MENU-02")}><h3 class="groep__kop" id="dranken">Dranken</h3>'
                      f'<div class="nl__rij">{naamlijst(x["dranken"], sauzen=False)}</div>'
                      f'<p class="al al--onbekend">Allergenen van dranken niet gekend, vraag het ons.</p></div>'
                      f'<div class="groep"><h3 class="groep__kop" id="cadeaubon">Cadeaubon</h3>'
                      f'<p class="bon">Van € {", ".join(x["cadeaubon"][:-1])} of {x["cadeaubon"][-1]}. '
                      f'<a class="tekstlink" href="{UNIPAGE}">Koop hem in onze bestelmodule</a></p></div>')
        else:
            inner = "".join(groep(g) for g in x["groepen"])
        secties.append(f'''
<section class="rubriek" id="{rid}" aria-labelledby="{rid}-kop">
  <div class="rubriek__kop">
    <h2 id="{rid}-kop">{e(titel)}</h2>
    <p>{e(regel)}.</p>
    <span class="rubriek__foto">{img(r, foto, FOTO_W[foto], FOTO_ALT[foto], "", "(min-width: 960px) 30vw, 100vw")}</span>
  </div>
  <div class="rubriek__lijst">{inner}</div>
</section>''')

    body = f'''
<header class="paginakop paginakop--kaart" {sec("MENU-01")}>
  <h1>De kaart</h1>
  <p>Prijzen van {DATUM}. Bij elk product staat wat erin zit.</p>
</header>
<nav class="rubriekbalk" aria-label="Rubrieken" {sec("MENU-03")}>
  <ul>{nav}</ul>
</nav>
<div class="kaart" {sec("MENU-03 ALLERGEN-01")}>
{"".join(secties)}
  <p class="kaart__slot">Twijfel je over een allergie? Bel <a href="{TEL}">{TEL_TXT}</a> voor je bestelt, of lees <a href="../allergenen/">hoe het zit</a>.</p>
</div>'''

    ld_menu = {"@context": "https://schema.org", "@type": "Menu", "@id": f"{DOMEIN}/menu/#menu",
               "name": "Menu Frituur De Ketel", "inLanguage": "nl-BE", "hasMenuSection": []}
    for x in R_MENU:
        items = []
        for g in x["groepen"]:
            for rw in g["rijen"]:
                if "maten" in rw:
                    for m, p in rw["maten"]:
                        items.append({"@type": "MenuItem", "name": f"Friet {m.lower()}",
                                      "offers": {"@type": "Offer", "price": p.replace(",", "."), "priceCurrency": "EUR"}})
                    continue
                it = {"@type": "MenuItem", "name": rw["naam"],
                      "offers": {"@type": "Offer", "price": rw["prijzen"][0][1].replace(",", "."), "priceCurrency": "EUR"}}
                if rw["desc"]:
                    it["description"] = rw["desc"]
                items.append(it)
        ld_menu["hasMenuSection"].append({"@type": "MenuSection", "name": x["h2"], "hasMenuItem": items})
    return pagina(r=r, pad="/menu/", actief="menu", klasse="p-menu",
                  titel="De kaart | Frituur De Ketel Lochristi",
                  meta="De kaart van Frituur De Ketel in Lochristi: friet, sauzen, snacks, Ierse burgers, stoofvlees, "
                       "schotels en salades, met prijzen en allergenen bij elk product.",
                  body=body, ld=[ld_menu])


# ---------- praktisch ----------
def praktisch():
    r = "../"
    body = f'''
<header class="paginakop" {sec("INFO-08")}>
  <h1>Uren en adres</h1>
  <p>Dorp-Oost 42, 9080 Lochristi. Bel <a href="{TEL}">{TEL_TXT}</a>.</p>
</header>
<section class="nu" {sec("INFO-08 FOOTER-07")} aria-labelledby="uren">
  <div class="nu__status">
    <h2 class="nu__kop" id="uren" data-status="zaak">Open maandag tot vrijdag.</h2>
    <p>Nieuw sinds december 2026: open op maandag en dinsdag, gesloten in het weekend.</p>
  </div>
  {urentabel("uren uren--groot")}
</section>
<div class="feiten" {sec("INFO-08")}>
  <section class="feit" id="afhalen" aria-labelledby="afhalen-kop">
    <h2 id="afhalen-kop">Afhalen</h2>
    <dl class="rijen">
      <div><dt>Bestellen</dt><dd>Online in onze bestelmodule, of bel <a href="{TEL}">{TEL_TXT}</a>.</dd></div>
      <div><dt>Wanneer</dt><dd>Kies een dag, tot 5 dagen vooruit, en een tijdslot van 5 minuten.</dd></div>
      <div><dt>Betalen</dt><dd>Online, of bij het afhalen.</dd></div>
      <div><dt>Servicekost</dt><dd>€ 0,70 per online bestelling.</dd></div>
      <div><dt>Afhalen</dt><dd>Aan de toog, Dorp-Oost 42.</dd></div>
    </dl>
    <p><a class="knop" href="{UNIPAGE}">Bestel online</a></p>
  </section>
  <section class="feit" id="route" aria-labelledby="route-kop">
    <h2 id="route-kop">Adres en route</h2>
    <p class="feit__groot"><a href="{MAPS}">Dorp-Oost 42<br>9080 Lochristi</a></p>
    <p>Vlakbij voor Zaffelare, Zeveneken, Beervelde en Destelbergen.</p>
    <p><a class="tekstlink" href="{MAPS}">Route in Google Maps</a></p>
  </section>
  <section class="feit" id="bellen" aria-labelledby="bellen-kop">
    <h2 id="bellen-kop">Bellen</h2>
    <p class="feit__groot"><a href="{TEL}">{TEL_TXT}</a></p>
    <p>Voor een grote bestelling, een allergie of een wijziging.</p>
  </section>
</div>
<figure class="beeldband" {sec("INFO-06")}>
  {img(r, "zaak-toog", [800, 1152], "De toog van De Ketel met het logo op de zwarte muur en een cactus", "", "100vw")}
</figure>
<div class="feiten feiten--klein" {sec("INFO-08")}>
  <section class="feit" id="levering" aria-labelledby="levering-kop">
    <h2 id="levering-kop">Levering</h2>
    <p>Leveren gaat via een <a href="{DELIVERY}">aparte bestelwinkel</a>. Dagen, zone en kosten bevestigen we nog.</p>
  </section>
  <section class="feit" id="cadeaubon" aria-labelledby="bon-kop">
    <h2 id="bon-kop">Cadeaubon</h2>
    <p>Van € 15 tot € 50, te koop in <a href="{UNIPAGE}">onze bestelmodule</a>.</p>
  </section>
  <section class="feit" aria-labelledby="ter-plaatse-kop">
    <h2 id="ter-plaatse-kop">Parkeren, terras en betalen aan de toog</h2>
    <p>Dat zetten we hier zodra het bevestigd is. Tot dan: bel ons gerust.</p>
  </section>
  <section class="feit" aria-labelledby="dicht-kop">
    <h2 id="dicht-kop">Uitzonderlijk gesloten</h2>
    <p>Vakantie en feestdagen komen hier. Nu staat er niets gepland.</p>
  </section>
</div>'''
    page = {"@context": "https://schema.org", "@type": "ContactPage", "url": f"{DOMEIN}/praktisch/",
            "about": {"@id": f"{DOMEIN}/#zaak"}}
    return pagina(r=r, pad="/praktisch/", actief="praktisch", klasse="p-praktisch",
                  titel="Uren en adres | Frituur De Ketel Lochristi",
                  meta="Openingsuren, adres en telefoon van Frituur De Ketel, Dorp-Oost 42, 9080 Lochristi. "
                       "Open maandag tot donderdag 12 tot 21u, vrijdag 13 tot 21u. Online bestellen en afhalen.",
                  body=body, ld=[ZAAK_LD, page])


# ---------- allergenen ----------
def allergenen():
    r = "../"
    alle = [(x, g, rw) for x in R_MENU for g in x["groepen"] for rw in g["rijen"]]

    def prod(rw, noot=None):
        al = rw.get("allergenen") if "maten" not in rw else None
        data = "?" if al is None else " ".join(al)
        noten = ([noot] if noot else []) + [n for n in rw.get("noot", []) if n != noot]
        n = "".join(f'<p class="al al--noot">{e(x)}</p>' for x in noten)
        return (f'<li class="prod" data-al="{e(data)}"><span class="prod__naam">{e(rw["naam"])}</span>'
                f'{al_regel(al)}{n}<p class="prod__vlag" hidden></p></li>')

    zg = [rw for _, _, rw in alle if "zonder gluten" in rw.get("labels", [])]
    veg = [rw for _, _, rw in alle if "veggie" in rw.get("labels", [])]
    hal = [rw for _, _, rw in alle if "ook halal" in rw.get("labels", []) or "halal" in rw.get("labels", [])]
    vegan_namen = ["Falafel", "Vlammetjes", "Vegan burger", "Ketel Smash Burger Vegan"]

    def namen(lst):
        return ", ".join(e(x["naam"]) for x in lst) + "."

    dieet = f'''
<section class="dieet" {sec("FAQ-03 ALLERGEN-01")} aria-labelledby="dieet-kop">
  <h2 class="dieet__kop" id="dieet-kop">Per dieet</h2>
  <div class="dieet__raster">
    <div class="dieet__blok" id="glutenvrij">
      <h3>Zonder gluten</h3>
      <p class="dieet__waarschuwing">Zonder gluten als ingrediënt. Niet veilig bij coeliakie zolang de friteuse niet bevestigd is.</p>
      <p>{namen(zg)}</p>
    </div>
    <div class="dieet__blok" id="vegetarisch">
      <h3>Vegetarisch</h3>
      <p class="dieet__waarschuwing">Volgens de rubriek veggie in onze bestelmodule. Het frituurvet bevestigen we nog.</p>
      <p>{namen(veg)}</p>
    </div>
    <div class="dieet__blok" id="vegan">
      <h3>Vegan</h3>
      <p class="dieet__waarschuwing">Te bevestigen. Bij de Ketel Smash Burger Vegan en de vegan mayonaise spreken de gegevens elkaar tegen.</p>
      <p>{", ".join(vegan_namen)}.</p>
    </div>
    <div class="dieet__blok" id="halal">
      <h3>Halal</h3>
      <p class="dieet__waarschuwing">Halal vlees, geen halal frituur zolang het vet niet bevestigd is. Allergenen van de halal-versies zijn niet gekend.</p>
      <p>{namen(hal)}</p>
    </div>
  </div>
</section>'''

    per_rub = []
    for x in R_MENU:
        items = [prod(rw) for g in x["groepen"] for rw in g["rijen"]]
        if x["id"] == "sauzen":
            for _, lijst in x["naamlijst"]:
                for s in lijst:
                    items.append(prod({"naam": s["naam"], "allergenen": s["allergenen"]},
                                      "Wordt nagekeken, vraag het ons." if s["nakijken"] else None))
        if x["id"] == "zoet-drinken":
            items.append('<li class="prod" data-al="?"><span class="prod__naam">Dranken</span>'
                         '<p class="al al--onbekend">Allergenen niet gekend, vraag het ons.</p><p class="prod__vlag" hidden></p></li>')
        per_rub.append(f'''<section class="alrub" aria-labelledby="al-{x["id"]}">
      <h3 id="al-{x["id"]}">{e(x["h2"])}</h3><ul class="alrub__lijst">{"".join(items)}</ul></section>''')

    knoppen = "".join(f'<li><button type="button" class="filter__knop" aria-pressed="false" data-al="{a}">{a}</button></li>'
                      for a in VOLGORDE_14)
    body = f'''
<header class="paginakop" {sec("MENU-01")}>
  <h1>Allergenen</h1>
  <p>Twijfel je? Bel <a href="{TEL}">{TEL_TXT}</a> voor je bestelt.</p>
</header>
<section class="filter" {sec("ALLERGEN-02 ALLERGEN-01")} aria-labelledby="filter-kop">
  <div class="filter__balk">
    <h2 id="filter-kop">Wat vermijd je?</h2>
    <ul class="filter__knoppen">{knoppen}</ul>
    <p class="filter__uitkomst" data-filter-uitkomst>Tik aan wat je vermijdt. Wat het bevat, wordt doorgestreept. Noten en pindanoten zijn twee aparte allergenen: vermijd je beide, tik dan beide aan.</p>
  </div>
  <div class="filter__stand" data-filter-stand hidden>
    <p class="filter__kort" aria-live="polite" data-filter-kort></p>
    <button type="button" class="filter__verberg" aria-pressed="false" data-filter-verberg>Verberg wat het bevat</button>
  </div>
  <div class="filter__lijst">{"".join(per_rub)}</div>
</section>
<section class="uitleg" {sec("FAQ-04")} aria-label="Wat je moet weten">
  <div class="uitleg__vraag">
    <h2>Bakken jullie glutenvrij of vegan apart?</h2>
    <p>Dat weten we nog niet zeker. In welk vet we bakken en of er een aparte friteuse is, bevestigen we nog. Tot dan noemen we niets veilig glutenvrij, vegan of halal.</p>
  </div>
  <div class="uitleg__vraag">
    <h2>Wat betekent "niet gekend"?</h2>
    <p>Dat we het van dat product niet weten. Het betekent niet dat er niets in zit. Bel ons voor je bestelt.</p>
  </div>
  <div class="uitleg__vraag">
    <h2>Kloppen deze gegevens altijd?</h2>
    <p>Ze komen uit onze bestelmodule ({DATUM}). Recepten en leveranciers kunnen wijzigen. Vraag het gerust aan de toog of aan de telefoon.</p>
  </div>
</section>
{dieet}'''
    page = {"@context": "https://schema.org", "@type": "WebPage", "url": f"{DOMEIN}/allergenen/",
            "about": {"@id": f"{DOMEIN}/#zaak"}}
    return pagina(r=r, pad="/allergenen/", actief="allergenen", klasse="p-allergenen",
                  titel="Allergenen en dieet | Frituur De Ketel Lochristi",
                  meta="Allergenen per product bij Frituur De Ketel in Lochristi, met een filter per allergeen. "
                       "Plus wat er zonder gluten, vegetarisch of halal is. Twijfel je? Bel 0477 94 31 16.",
                  body=body, ld=[page])


def privacy():
    r = "../"
    body = f'''
<header class="paginakop" {sec("MENU-02")}>
  <h1>Privacy</h1>
</header>
<article class="drukwerk" {sec("MENU-02")}>
  <h2>Wie</h2>
  <p>Frituur De Ketel, Dorp-Oost 42, 9080 Lochristi. Vragen over deze tekst: bel <a href="{TEL}">{TEL_TXT}</a>.</p>
  <h2>Wat deze site bijhoudt</h2>
  <p>Niets over jou. Geen cookies, geen statistieken, geen advertenties. Lettertypes en foto's staan op onze eigen server.</p>
  <h2>Bestellen</h2>
  <p>Online bestellen gebeurt bij Unipage, onze bestelmodule. Wat je daar invult, valt onder het privacybeleid van Unipage.</p>
  <h2>Kaarten en sociale media</h2>
  <p>De links naar Google Maps en Facebook doen pas iets bij die diensten als je erop tikt.</p>
</article>'''
    return pagina(r=r, pad="/privacy/", actief="privacy", noindex=True, klasse="p-privacy",
                  titel="Privacy | Frituur De Ketel Lochristi",
                  meta="Hoe Frituur De Ketel in Lochristi met je gegevens omgaat: geen cookies, geen tracking.",
                  body=body, ld=[])


def niet_gevonden():
    r = "/design/site-v2/"
    body = f'''
<section class="weg" {sec("HERO-10")} aria-labelledby="weg-kop">
  <h1 id="weg-kop">Deze pagina staat niet op de kaart.</h1>
  <p>Misschien zocht je een van deze:</p>
  <ul class="weg__links">
    <li><a href="{r}menu/">De kaart</a></li>
    <li><a href="{r}praktisch/">Uren en adres</a></li>
    <li><a href="{r}allergenen/">Allergenen</a></li>
    <li><a href="{UNIPAGE}">Bestel online</a></li>
  </ul>
</section>'''
    return pagina(r=r, pad="/404", actief="", noindex=True, klasse="p-404",
                  titel="Niet gevonden | Frituur De Ketel Lochristi",
                  meta="Deze pagina bestaat niet. Ga naar de kaart, de uren of bestel online bij Frituur De Ketel.",
                  body=body, ld=[])


if __name__ == "__main__":
    def nb(h):
        import re
        h = h.replace("€ ", "€\u00a0").replace("0477 94 31 16", "0477\u00a094\u00a031\u00a016")
        h = re.sub(r"Ambachtelijk, (\w)", lambda m: m.group(1).upper(), h)
        return re.sub(r"(\d) (tot|of) €", lambda m: m.group(1) + " " + m.group(2) + "\u00a0€", h)
    W = lambda f, h: (SITE / f).write_text(nb(h))
    W("index.html", home())
    W("menu/index.html", menu_pagina())
    W("praktisch/index.html", praktisch())
    W("allergenen/index.html", allergenen())
    W("privacy/index.html", privacy())
    W("404.html", niet_gevonden())
    print("ok")
