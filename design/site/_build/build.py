"""Bouwt de statische site van Frituur De Ketel in design/site/.

python3 design/site/_build/build.py

Elke sectie draagt data-section="<ID>" uit research/sectiebibliotheek.
De kaart komt uit menu.py (Unipage-menu, 16-12-2026).
"""
import html
import json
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

e = html.escape

PIJL = ('<svg class="ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
        '<path d="M4 12h15M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.4" '
        'stroke-linecap="square"/></svg>')
HOORN = ('<svg class="ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
         '<path d="M6.6 3.5 9.4 7c.4.5.4 1.2 0 1.7l-1.6 1.9a13 13 0 0 0 5.6 5.6l1.9-1.6c.5-.4 1.2-.4 1.7 0l3.5 2.8'
         'c.5.4.6 1.1.2 1.6l-1.6 2.2c-.5.6-1.3.9-2 .7C9.5 20.2 3.8 14.5 2.1 6.9c-.2-.8.1-1.6.7-2L5 3.3'
         'c.5-.4 1.2-.3 1.6.2Z" fill="none" stroke="currentColor" stroke-width="2"/></svg>')

# ---------- bibliotheek: naam en afbeelding per ID ----------
BIB = {}
for f in (LIB / "data").glob("*.json"):
    for s in json.loads(f.read_text()):
        BIB[s["id"]] = {"naam": s["name"], "img": s["images"][0].replace("img/", "")}
BIB["GAT"] = {"naam": "Geen bibliotheeksectie: gat, zie KEUZES.md", "img": None}

DAGEN = [("Maandag", 1, "12:00", "21:00"), ("Dinsdag", 2, "12:00", "21:00"),
         ("Woensdag", 3, "12:00", "21:00"), ("Donderdag", 4, "12:00", "21:00"),
         ("Vrijdag", 5, "13:00", "21:00"), ("Zaterdag", 6, None, None), ("Zondag", 0, None, None)]
UREN_KORT = "Ma-do 12:00-21:00, vr 13:00-21:00"


def sec(ids):
    ids = ids.split()
    a = f'data-section="{ids[0]}"'
    if len(ids) > 1:
        a += f' data-section-extra="{" ".join(ids[1:])}"'
    return a


def urentabel(cls="uren"):
    rijen = []
    for naam, nr, o, c in DAGEN:
        tijd = f"{o} tot {c}" if o else "Gesloten"
        rijen.append(f'<tr data-dag="{nr}"><th scope="row">{naam}</th><td>{tijd}</td></tr>')
    return (f'<table class="{cls}"><caption class="sr">Openingsuren per dag</caption>'
            f'<tbody>{"".join(rijen)}</tbody></table>')


def status_kort(extra=""):
    return (f'<span class="stip" data-status-dot aria-hidden="true"></span>'
            f'<span data-status="kort">{UREN_KORT}</span>{extra}')


# ---------- gedeelde delen ----------
def kop(r, actief, over=False):
    links = [("Kaart", "menu/index.html", "menu"), ("Praktisch", "praktisch/index.html", "praktisch"),
             ("Allergenen", "allergenen/index.html", "allergenen")]
    CUR = ' aria-current="page"'
    li = "".join(
        f'<li><a href="{r}{h}"{CUR if k == actief else ""}>{n}</a></li>'
        for n, h, k in links)
    return f'''<a class="skip" href="#inhoud">Naar de inhoud</a>
<header class="kop{' kop--over' if over else ''}" {sec("HEADER-02 HEADER-06")}>
  <div class="kop__in">
    <a class="kop__status" href="{r}praktisch/index.html#uren">{status_kort()}</a>
    <a class="kop__logo" href="{r}index.html"><img src="{r}assets/img/logo-paper.png" width="512" height="512" alt="De Ketel, naar de startpagina"></a>
    <nav class="kop__nav" aria-label="Hoofdmenu">
      <ul>{li}</ul>
      <a class="knop knop--geel kop__bestel" href="{UNIPAGE}">Bestel online</a>
    </nav>
  </div>
</header>'''


def tray(r, menu=False):
    eerste = (f'<a class="tray__knop" href="#rubrieken" data-rubrieken aria-controls="rubrieken">Rubrieken</a>'
              if menu else f'<a class="tray__knop" href="{r}menu/index.html">Kaart</a>')
    extra = " MENU-03" if menu else ""
    return f'''<nav class="tray" aria-label="Snelle acties" {sec("MOBILEBAR-01" + extra)}>
  {eerste}
  <a class="tray__knop tray__knop--bestel" href="{UNIPAGE}">Bestel online</a>
  <a class="tray__knop" href="{TEL}">{HOORN}<span>Bel</span></a>
</nav>'''


def voet(r):
    return f'''<footer class="voet" {sec("FOOTER-06")}>
  <div class="voet__groot">
    <a href="{MAPS}">Dorp-Oost 42, Lochristi.</a>
    <a href="{TEL}">{TEL_TXT}</a>
    <a href="{UNIPAGE}">Bestel online.</a>
  </div>
  <div class="voet__onder">
    <div class="voet__links">
      <p class="voet__uren">Maandag tot donderdag 12-21 u. Vrijdag 13-21 u. Weekend gesloten.</p>
      <ul>
        <li><a href="{r}menu/index.html">Kaart</a></li>
        <li><a href="{r}praktisch/index.html">Praktisch</a></li>
        <li><a href="{r}allergenen/index.html">Allergenen</a></li>
        <li><a href="{FB}">Facebook</a></li>
        <li><a href="{r}privacy/index.html">Privacy</a></li>
        <li><button class="bronknop" type="button" data-bronnen-toggle aria-pressed="false">Toon bronnen</button></li>
      </ul>
      <p class="voet__klein">© 2026 Frituur De Ketel, Dorp-Oost 42, 9080 Lochristi. Prijzen uit onze bestelmodule, {DATUM}.</p>
    </div>
    <p class="voet__merk" aria-hidden="true">De Ketel.</p>
  </div>
</footer>'''


ZAAK_LD = {
    "@context": "https://schema.org", "@type": "FastFoodRestaurant", "@id": f"{DOMEIN}/#zaak",
    "name": "Frituur De Ketel", "alternateName": "De Ketel", "slogan": "Gevaarlijk lekker",
    "url": f"{DOMEIN}/", "logo": f"{DOMEIN}/assets/img/logo-ink.png",
    "image": [f"{DOMEIN}/assets/img/friet-snacks-doos.jpg", f"{DOMEIN}/assets/img/gevel-houten-lamellen.jpg"],
    "telephone": "+32477943116",
    "address": {"@type": "PostalAddress", "streetAddress": "Dorp-Oost 42", "postalCode": "9080",
                "addressLocality": "Lochristi", "addressRegion": "Oost-Vlaanderen", "addressCountry": "BE"},
    "geo": {"@type": "GeoCoordinates", "latitude": 51.097155, "longitude": 3.837827},
    "areaServed": ["Lochristi", "Zaffelare", "Zeveneken", "Beervelde", "Destelbergen"],
    "servesCuisine": ["Belgisch", "Frieten", "Burgers"], "priceRange": "€",
    "currenciesAccepted": "EUR", "acceptsReservations": False, "hasMenu": f"{DOMEIN}/menu/",
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday"],
         "opens": "12:00", "closes": "21:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Friday", "opens": "13:00", "closes": "21:00"}],
    "potentialAction": {"@type": "OrderAction", "target": {
        "@type": "EntryPoint", "urlTemplate": UNIPAGE,
        "actionPlatform": ["https://schema.org/DesktopWebPlatform", "https://schema.org/MobileWebPlatform"]},
        "deliveryMethod": "https://purl.org/goodrelations/v1#DeliveryModePickUp"},
    "sameAs": [FB],
}


def pagina(*, r, pad, titel, meta, actief, body, ld, over=False, menu=False, noindex=False, klasse=""):
    lib = r + "../../research/sectiebibliotheek/img/"
    lds = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    doc = f'''<!doctype html>
<html lang="nl-BE" class="no-js" data-lib="{lib}">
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
<meta name="theme-color" content="#17130e">
<link rel="icon" href="{r}assets/img/logo-ink.png">
<link rel="preload" href="{r}assets/fonts/big-shoulders-display.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/css/site.css">
<script>document.documentElement.classList.replace("no-js","js")</script>
{lds}
</head>
<body class="{klasse}">
{kop(r, actief, over)}
<main id="inhoud">
{body}
</main>
{voet(r)}
{tray(r, menu)}
<button class="brontab" type="button" data-bronnen-toggle aria-pressed="false">Bronnen</button>
<script>window.BIB=__BIB__;</script>
<script src="{r}assets/js/site.js" defer></script>
</body>
</html>
'''
    import re
    used = set()
    for a, b in re.findall(r'data-section="([^"]+)"(?: data-section-extra="([^"]+)")?', doc):
        used.update([a] + b.split())
    bib = {k: BIB[k] for k in sorted(used)}
    return doc.replace("__BIB__", json.dumps(bib, ensure_ascii=False))


# ---------- home ----------
def home():
    r = ""
    zegels = [
        ("Ketelbekske", "14,50", "friet-pulled-pork-cheddar.jpg", 900, 675,
         "Friet met pulled pork en gesmolten cheddar", "Pulled pork, spek, bbq-saus en cheddar op friet.", "ketel-specials", "geel"),
        ("Ketelburger plaat", "10,50", "burger-spiegelei-geel.jpg", 900, 585,
         "Burger met spek en spiegelei op een gele achtergrond", "Ierse burger met spiegelei en beenham.", "burgerplaten", "inkt"),
        ("Schotel beenham", "17,80", "schotel-vlees-saus.jpg", 720, 960,
         "Beenham met champignonsaus en friet", "Met champignonsaus en frietjes.", "schotels", "geel"),
    ]
    STEMPEL = '<img class="zegel__stempel" src="assets/img/logo-ink.png" width="512" height="512" alt="" loading="lazy">'
    zegel_html = "".join(f'''<li class="zegel zegel--{kl}{" zegel--groot" if i == 0 else ""}">
      <a class="zegel__in" href="menu/index.html#{anker}"><span class="zegel__vlak">
        <span class="zegel__beeld"><img src="assets/img/{img}" width="{w}" height="{h}" alt="{e(alt)}" loading="lazy"></span>
        <span class="zegel__waarde">€ {prijs}</span>
        <span class="zegel__naam">{e(naam)}</span>
        {f'<span class="zegel__regel">{e(regel)}</span>' if i == 0 else ""}
      </span></a>{STEMPEL if i == 0 else ""}</li>''' for i, (naam, prijs, img, w, h, alt, regel, anker, kl) in enumerate(zegels))

    troeven = [
        ("Verse friet", "In vier maten: mini € 3,40, klein € 4,00, middel € 4,40, groot € 5,20.", "menu/index.html#friet", "etiket--hoofd"),
        ("Eigen stoofvlees", "Van varkenswangetjes, € 8,10.", "menu/index.html#stoofvlees", ""),
        ("Ambachtelijke kroketjes", "Verse aardappelkroketjes, € 0,70 per stuk.", "menu/index.html#friet", ""),
        ("Ierse burgers", "Op een plaat met sla, tomaat en saus, vanaf € 8,70.", "menu/index.html#burgerplaten", ""),
        ("Ook veggie", "Bicky veggie € 5,90, vegetarische vleeskroket € 3,40.", "allergenen/index.html#vegetarisch", ""),
    ]
    troef_html = "".join(f'''<li class="etiket {kl}">
        <h3 class="etiket__label"><a href="{h}">{t}</a></h3>
        <p class="etiket__lijf">{e(f)}</p></li>''' for t, f, h, kl in troeven)

    body = f'''
<section class="held" {sec("HERO-04")}>
  <img class="held__foto" src="assets/img/friet-snacks-doos.jpg" width="1440" height="1194" alt="" fetchpriority="high">
  <div class="held__in">
    <h1 class="held__kop"><span class="held__woorden">Verse friet en stoofvlees van het huis.</span>
      <span class="held__naam">Frituur De Ketel in Lochristi</span></h1>
    <div class="held__actie">
      <a class="knop knop--geel knop--groot" href="{UNIPAGE}">Bestel online {PIJL}</a>
      <p class="held__noot">Afhalen aan de toog, Dorp-Oost 42.</p>
    </div>
  </div>
</section>

<section class="troeven" {sec("USP-01")} aria-labelledby="troeven-kop">
  <h2 class="troeven__zin" id="troeven-kop">Gevaarlijk lekker, sinds 2017 in Lochristi.</h2>
  <ol class="troeven__stapel">{troef_html}
  </ol>
  <img class="troeven__stempel" src="assets/img/logo-paper.png" width="512" height="512" alt="" loading="lazy">
</section>

<section class="zegels" {sec("PRODUCT-04")} aria-labelledby="zegels-kop">
  <h2 class="zegels__kop" id="zegels-kop">Van het huis</h2>
  <ul class="zegels__rij">{zegel_html}
  </ul>
</section>

<section class="tegels" {sec("ALLERGEN-03")}>
  <div class="tegel tegel--geel tegel--groot">
    <h2 class="tegel__kop">De volledige kaart?</h2>
    <a class="knop knop--inkt" href="menu/index.html">Naar de kaart {PIJL}</a>
  </div>
  <div class="tegel tegel--papier">
    <h2 class="tegel__kop">Allergie of dieet?</h2>
    <a class="knop knop--lijn" href="allergenen/index.html">Allergenen en dieet {PIJL}</a>
    <img class="tegel__stempel" src="assets/img/logo-ink.png" width="512" height="512" alt="" loading="lazy">
  </div>
</section>

<section class="zaak" {sec("INFO-01")} aria-labelledby="zaak-kop">
  <div class="zaak__kader">
    <div class="zaak__info">
      <h2 class="zaak__kop" id="zaak-kop">De Ketel, Lochristi</h2>
      <p class="zaak__status">{status_kort()}<span class="zaak__aftel" data-status="aftel"></span></p>
      {urentabel("uren uren--klein")}
      <a class="knop knop--geel" href="{UNIPAGE}">Bestel online {PIJL}</a>
      <ul class="zaak__links">
        <li><a href="{MAPS}">Route naar Dorp-Oost 42</a></li>
        <li><a href="{TEL}">Bel {TEL_TXT}</a></li>
        <li><a href="praktisch/index.html#afhalen">Zo werkt afhalen</a></li>
      </ul>
    </div>
    <img class="zaak__foto" src="assets/img/gevel-houten-lamellen.jpg" width="750" height="750" alt="Gevel van De Ketel met het logo en houten lamellen" loading="lazy">
  </div>
</section>'''
    return pagina(r=r, pad="/", actief="home", over=True, klasse="p-home",
                  titel="Frituur De Ketel Lochristi | Verse frieten, stoofvlees en burgers",
                  meta="Frituur De Ketel, Dorp-Oost 42 in Lochristi: verse frieten, ambachtelijke kroketten, "
                       "eigen stoofvlees en Ierse burgers. Ook veggie en halal snacks. Bestel online en haal af.",
                  body=body, ld=[ZAAK_LD])


# ---------- kaart ----------
def prijs_html(prijzen):
    out = []
    for lab, p in prijzen:
        if not lab:
            out.append(f"€ {p}")
        elif lab == "of":
            out.append(f"<span class=\"var\">of € {p}</span>")
        else:
            out.append(f"<span class=\"var\">{e(lab)} € {p}</span>")
    return " ".join(out)


def al_regel(al):
    if al is None:
        return '<p class="al al--onbekend">Allergenen niet gekend, vraag het ons.</p>'
    return f'<p class="al">Bevat: {", ".join(al)}.</p>'


def gerecht(rw):
    if "maten" in rw:
        maten = "".join(f"<div><dt>{m}</dt><dd>€ {p}</dd></div>" for m, p in rw["maten"])
        return f'''<li class="gerecht gerecht--maten">
  <p class="gerecht__regel"><span class="gerecht__naam">{rw["naam"]}</span></p>
  <dl class="maten">{maten}</dl>
  {al_regel(None)}</li>'''
    extra = [rw["eenheid"]] if rw.get("eenheid") else []
    extra += rw["labels"]
    extra_html = f' <span class="gerecht__extra">{e(" · ".join(extra))}</span>' if extra else ""
    desc = f'<p class="gerecht__desc">{e(rw["desc"])}</p>' if rw["desc"] else ""
    noten = list(rw["noot"])
    if rw.get("halal_onbekend"):
        noten.append("Halal-versie: allergenen niet gekend.")
    noot = "".join(f'<p class="al al--noot">{e(n)}</p>' for n in noten)
    return f'''<li class="gerecht">
  <p class="gerecht__regel"><span class="gerecht__naam">{e(rw["naam"])}{extra_html}</span><span class="gerecht__lijn" aria-hidden="true"></span><span class="gerecht__prijs">{prijs_html(rw["prijzen"])}</span></p>
  {desc}{al_regel(rw["allergenen"])}{noot}</li>'''


def groep(g, h="h3"):
    gid = f' id="{g["id"]}"' if g.get("id") else ""
    kop = f'<{h} class="groep__kop"{gid}>{e(g["titel"])}</{h}>' if g["titel"] else ""
    return f'''<div class="groep">{kop}<ul class="gerechten">{"".join(gerecht(x) for x in g["rijen"])}</ul></div>'''


def naamlijst(per_prijs, sauzen=True):
    blokken = []
    for prijs, lijst in per_prijs:
        if sauzen:
            li = "".join(
                f'<li><span class="nl__naam">{e(s["naam"])}</span>'
                + (f'<span class="nl__al">{", ".join(s["allergenen"])}</span>' if s["allergenen"]
                   else '<span class="nl__al al--onbekend">allergenen niet gekend, vraag het ons</span>')
                + ('<span class="nl__al al--noot">wordt nagekeken</span>' if s["nakijken"] else "")
                + "</li>" for s in lijst)
        else:
            li = "".join(f'<li><span class="nl__naam">{e(n)}</span></li>' for n in lijst)
        blokken.append(f'<div class="nl__blok"><h4 class="nl__prijs">€ {prijs}</h4><ul class="nl__lijst">{li}</ul></div>')
    return "".join(blokken)


def menu_pagina():
    r = "../"
    R = kaart()
    byid = {x["id"]: x for x in R}

    def rubriek(x, extra=""):
        inner = "".join(groep(g) for g in x["groepen"])
        return f'''<section class="rubriek{extra}" id="{x["id"]}" aria-labelledby="{x["id"]}-kop">
  <h2 class="rubriek__kop" id="{x["id"]}-kop">{e(x["h2"])}</h2>{inner}</section>'''

    friet, spec, sauzen = byid["friet"], byid["ketel-specials"], byid["sauzen"]
    sauzen_html = f'''<section class="rubriek rubriek--sauzen" id="sauzen" aria-labelledby="sauzen-kop">
  <h2 class="rubriek__kop" id="sauzen-kop">Sauzen</h2>
  <div class="nl" {sec("MENU-02")}><h3 class="groep__kop">Koude sauzen</h3><div class="nl__rij">{naamlijst(sauzen["naamlijst"])}</div></div>
  {groep(sauzen["groepen"][0])}
</section>'''
    eerste = f'''<div class="kaart__band">
  <div class="kaart__links">{rubriek(friet)}{sauzen_html}</div>
  <div class="kaart__rechts">{rubriek(spec, " rubriek--special")}</div>
</div>'''
    rest = "".join(rubriek(byid[i]) for i in ["snacks", "burgers", "uit-de-ketel", "salades-broodjes", "voor-de-groep"])
    z = byid["zoet-drinken"]
    zoet = f'''<section class="rubriek" id="zoet-drinken" aria-labelledby="zoet-drinken-kop">
  <h2 class="rubriek__kop" id="zoet-drinken-kop">{e(z["h2"])}</h2>
  {"".join(groep(g) for g in z["groepen"])}
  <div class="groep nl" {sec("MENU-02")}><h3 class="groep__kop" id="dranken">Dranken</h3><div class="nl__rij">{naamlijst(z["dranken"], sauzen=False)}</div>
  <p class="al al--onbekend">Allergenen van dranken niet gekend, vraag het ons.</p></div>
  <div class="groep"><h3 class="groep__kop" id="cadeaubon">Cadeaubon</h3>
  <p class="bon">Van € {", ".join(z["cadeaubon"][:-1])} of {z["cadeaubon"][-1]}. <a href="{UNIPAGE}">Koop hem in onze bestelmodule</a>.</p></div>
</section>'''
    nav_items = [("friet", "Friet"), ("sauzen", "Sauzen"), ("ketel-specials", "Van De Ketel"), ("snacks", "Snacks"),
                 ("burgers", "Burgers"), ("uit-de-ketel", "Uit de ketel"), ("salades-broodjes", "Salades en broodjes"),
                 ("voor-de-groep", "Voor de groep"), ("zoet-drinken", "Zoet en drinken")]
    nav = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in nav_items)

    body = f'''
<section class="menukop" {sec("MENU-01")}>
  <h1 class="menukop__titel">Menu en prijzen</h1>
  <div class="menukop__regels">
    <p>Bij elk product staat wat erin zit. Staat er <em>niet gekend</em>? Bel ons voor je bestelt: <a href="{TEL}">{TEL_TXT}</a>.</p>
    <p>Veggie, zonder gluten of halal: lees eerst <a href="../allergenen/index.html">hoe het zit</a>.</p>
    <p class="menukop__datum">Prijzen uit onze bestelmodule, {DATUM}.</p>
    <a class="knop knop--geel" href="{UNIPAGE}">Bestel online {PIJL}</a>
  </div>
</section>

<section class="kaart" {sec("MENU-03 ALLERGEN-01 MENU-02")} aria-label="De kaart">
  {eerste}
  {rest}
  {zoet}
  <nav class="rubrieken" id="rubrieken" aria-label="Rubrieken van de kaart">
    <div class="rubrieken__kop"><p>Rubrieken</p><button type="button" class="rubrieken__sluit" data-rubrieken-sluit>Sluiten</button></div>
    <ul>{nav}</ul>
  </nav>
</section>'''

    ld_menu = {"@context": "https://schema.org", "@type": "Menu", "@id": f"{DOMEIN}/menu/#menu",
               "name": "Menu Frituur De Ketel", "inLanguage": "nl-BE", "hasMenuSection": []}
    for x in R:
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
    page = {"@context": "https://schema.org", "@type": "WebPage", "url": f"{DOMEIN}/menu/",
            "about": {"@id": f"{DOMEIN}/#zaak"}, "mainEntity": {"@id": f"{DOMEIN}/menu/#menu"}}
    return pagina(r=r, pad="/menu/", actief="menu", menu=True, klasse="p-menu",
                  titel="Menu en prijzen | Frituur De Ketel Lochristi",
                  meta="Menu en prijzen van Frituur De Ketel in Lochristi: frieten, stoofvlees, kroketten, Ierse burgers, "
                       "schotels, veggie en halal snacks. Met allergenen bij elk product.",
                  body=body, ld=[page, ld_menu]), R


# ---------- praktisch ----------
def praktisch():
    r = "../"
    body = f'''
<section class="bezoek" {sec("INFO-09 FOOTER-07")}>
  <h1 class="bezoek__titel"><span class="bezoek__groot">Openingsuren</span> <span class="bezoek__rest">en contact</span></h1>
  <nav class="bezoek__sub" aria-label="Op deze pagina">
    <ul>
      <li><a href="#uren">Openingsuren</a></li>
      <li><a href="#afhalen">Afhalen</a></li>
      <li><a href="#route">Adres en route</a></li>
      <li><a href="#bellen">Bellen</a></li>
      <li><a href="#levering">Levering</a></li>
    </ul>
  </nav>
  <div class="bezoek__raster">
    <img class="bezoek__foto" src="../assets/img/terras-parasols.jpg" width="1400" height="1866" alt="Terras van De Ketel met rode parasols" loading="lazy">
    <p class="bezoek__status">{status_kort()}</p>
    <p class="bezoek__nieuw">Nieuw sinds december 2026: open op maandag en dinsdag, gesloten in het weekend.</p>
    <div class="lijst" id="uren">
      <h2 class="lijst__kop">Openingsuren</h2>
      {urentabel()}
    </div>
    <div class="lijst" id="afhalen">
      <h2 class="lijst__kop">Afhalen</h2>
      <dl class="rijen">
        <div><dt>Bestellen</dt><dd>Online in onze bestelmodule, of bel <a href="{TEL}">{TEL_TXT}</a>.</dd></div>
        <div><dt>Wanneer</dt><dd>Kies een dag, tot 5 dagen vooruit, en een tijdslot van 5 minuten.</dd></div>
        <div><dt>Betalen</dt><dd>Online, of bij het afhalen.</dd></div>
        <div><dt>Servicekost</dt><dd>€ 0,70 per online bestelling.</dd></div>
        <div><dt>Afhalen</dt><dd>Aan de toog, Dorp-Oost 42.</dd></div>
      </dl>
      <p class="tb">Zoals onze bestelmodule het op {DATUM} toonde. Te bevestigen.</p>
      <a class="knop knop--geel" href="{UNIPAGE}">Bestel online {PIJL}</a>
    </div>
  </div>
</section>

<section class="tijdlijn" {sec("INFO-02")} aria-labelledby="tijdlijn-kop">
  <h2 class="tijdlijn__titel" id="tijdlijn-kop">Langskomen</h2>
  <div class="tijdlijn__raster">
    <div class="tijdlijn__beeld">
      <img src="../assets/img/gevel-houten-lamellen.jpg" width="750" height="750" alt="Gevel van De Ketel met het logo en houten lamellen" loading="lazy">
      <a class="knop knop--lijn" href="{MAPS}">Route in Google Maps {PIJL}</a>
    </div>
    <div class="tijdlijn__lijn">
      <img class="tijdlijn__anker" src="../assets/img/logo-ink.png" width="512" height="512" alt="">
      <div class="halte" id="route">
        <h3>Adres</h3>
        <p>Frituur De Ketel<br>Dorp-Oost 42<br>9080 Lochristi</p>
        <p>Vlakbij voor Zaffelare, Zeveneken, Beervelde en Destelbergen.</p>
      </div>
      <div class="halte" id="bellen">
        <h3>Bellen</h3>
        <p><a class="halte__tel" href="{TEL}">{TEL_TXT}</a></p>
        <p>Voor een grote bestelling, een allergie of een wijziging.</p>
      </div>
      <div class="halte" id="levering">
        <h3>Levering</h3>
        <p>Leveren gaat via een <a href="{DELIVERY}">aparte bestelwinkel</a>.</p>
        <p class="tb">Dagen, zone en kosten: te bevestigen.</p>
      </div>
      <div class="halte">
        <h3>Parkeren, terras en betalen</h3>
        <p class="tb">Te bevestigen.</p>
      </div>
      <div class="halte" id="cadeaubon">
        <h3>Cadeaubon</h3>
        <p>Van € 15 tot € 50, te koop in <a href="{UNIPAGE}">onze bestelmodule</a>.</p>
      </div>
      <div class="halte">
        <h3>Uitzonderlijk gesloten</h3>
        <p>Vakantie en feestdagen staan hier. <span class="tb">Nu niets gepland, te bevestigen.</span></p>
      </div>
    </div>
  </div>
</section>'''
    page = {"@context": "https://schema.org", "@type": "ContactPage", "url": f"{DOMEIN}/praktisch/",
            "about": {"@id": f"{DOMEIN}/#zaak"}}
    return pagina(r=r, pad="/praktisch/", actief="praktisch", klasse="p-praktisch",
                  titel="Openingsuren en adres | Frituur De Ketel Lochristi",
                  meta="Openingsuren, adres en telefoon van Frituur De Ketel, Dorp-Oost 42, 9080 Lochristi. "
                       "Open maandag tot donderdag 12-21 u, vrijdag 13-21 u. Online bestellen en afhalen.",
                  body=body, ld=[ZAAK_LD, page])


# ---------- allergenen ----------
def allergenen(R):
    r = "../"
    alle = [(x, g, rw) for x in R for g in x["groepen"] for rw in g["rijen"]]

    def item(rw, noot=None):
        al = rw.get("allergenen")
        t = al_regel(al) if "maten" not in rw else al_regel(None)
        noten = ([noot] if noot else []) + [n for n in rw.get("noot", []) if n != noot]
        n = "".join(f'<p class="al al--noot">{e(x)}</p>' for x in noten)
        return f'<li><span class="kader__naam">{e(rw["naam"])}</span>{t}{n}</li>'

    zg = [rw for _, _, rw in alle if "zonder gluten" in rw.get("labels", [])]
    veg = [rw for _, _, rw in alle if "veggie" in rw.get("labels", [])]
    hal = [rw for _, _, rw in alle if "ook halal" in rw.get("labels", []) or "halal" in rw.get("labels", [])]
    vegan_namen = {"Falafel", "Vlammetjes", "Vegan burger", "Ketel Smash Burger Vegan"}
    vegan = [rw for _, _, rw in alle if rw["naam"] in vegan_namen]

    def kader(titel, kid, items, klasse="", noot=""):
        nt = f'<p class="kader__noot">{noot}</p>' if noot else ""
        return f'''<section class="kader{klasse}" id="{kid}" aria-labelledby="{kid}-kop">
  <h3 class="kader__titel" id="{kid}-kop">{titel}</h3>{nt}<ul class="kader__lijst">{"".join(items)}</ul></section>'''

    dieet = "".join([
        kader("Zonder gluten", "glutenvrij", [item(x) for x in zg], " kader--zg",
              "Zonder gluten als ingrediënt. Niet veilig bij coeliakie zolang de friteuse niet bevestigd is."),
        kader("Vegan volgens de bestelmodule", "vegan",
              [item(x, "Gegevens spreken elkaar tegen, vraag het ons." if x["naam"] == "Ketel Smash Burger Vegan" else None) for x in vegan]
              + ['<li><span class="kader__naam">Vegan mayonnaise</span><p class="al al--noot">Gegevens spreken elkaar tegen, vraag het ons.</p></li>'],
              " kader--vegan", "Te bevestigen, net als het frituurvet."),
        kader("Halal snacks", "halal", [f'<li><span class="kader__naam">{e(x["naam"])}</span></li>' for x in hal], " kader--halal",
              'Halal vlees, geen halal frituur zolang het vet niet bevestigd is. <span class="al--onbekend">Allergenen van de halal-versies niet gekend, vraag het ons.</span>'),
        kader("Vegetarisch", "vegetarisch", [item(x) for x in veg], " kader--breed", "Volgens de rubriek veggie in onze bestelmodule."),
    ])

    per_rub = []
    for x in R:
        items = [item(rw) for g in x["groepen"] for rw in g["rijen"]]
        if x["id"] == "sauzen":
            for _, lijst in x["naamlijst"]:
                for s in lijst:
                    items.append(item({"naam": s["naam"], "allergenen": s["allergenen"]},
                                      "Wordt nagekeken, vraag het ons." if s["nakijken"] else None))
        if x["id"] == "zoet-drinken":
            items.append('<li><span class="kader__naam">Dranken</span><p class="al al--onbekend">Allergenen niet gekend, vraag het ons.</p></li>')
        per_rub.append(kader(x["h2"], "tabel-" + x["id"], items, " kader--breed"))

    body = f'''
<section class="uitleg" {sec("FAQ-03")} aria-labelledby="uitleg-kop">
  <div class="uitleg__kaart">
    <h1 class="uitleg__titel" id="uitleg-kop">Allergenen en dieet</h1>
    <h2 class="uitleg__vraag">Vet <span>+</span> friteuse</h2>
    <p>In welk vet we bakken en of er een aparte friteuse is, bevestigen we nog. <span class="tb">Te bevestigen.</span> Tot dan beloven we niets glutenvrij, vegan of halal zonder voorbehoud.</p>
    <h2 class="uitleg__vraag">Niet gekend <span>+</span> bellen</h2>
    <p>Bij sommige producten staat <em>Allergenen niet gekend, vraag het ons</em>. Dat betekent niet dat er niets in zit. Bel voor je bestelt: <a href="{TEL}">{TEL_TXT}</a>.</p>
    <h2 class="uitleg__vraag">Recepten <span>+</span> wijzigingen</h2>
    <p>Recepten en leveranciers kunnen wijzigen. Twijfel je, vraag het aan de toog of aan de telefoon.</p>
  </div>
</section>

<section class="gids" {sec("ALLERGEN-09 ALLERGEN-01")} aria-labelledby="gids-kop">
  <h2 class="gids__titel" id="gids-kop">Allergenengids</h2>
  <p class="gids__veertien">De 14 allergenen: {", ".join(VOLGORDE_14)}.</p>
  <h3 class="gids__deel">Per dieet</h3>
  <div class="gids__raster gids__raster--dieet">{dieet}</div>
  <h3 class="gids__deel" id="tabel">Per product, in de volgorde van de kaart</h3>
  <div class="gids__raster">{"".join(per_rub)}</div>
</section>'''
    page = {"@context": "https://schema.org", "@type": "WebPage", "url": f"{DOMEIN}/allergenen/",
            "about": {"@id": f"{DOMEIN}/#zaak"}}
    return pagina(r=r, pad="/allergenen/", actief="allergenen", klasse="p-allergenen",
                  titel="Allergenen en dieet | Frituur De Ketel Lochristi",
                  meta="Allergenen per product bij Frituur De Ketel in Lochristi, plus wat er zonder gluten, "
                       "vegetarisch of halal is. Twijfel je? Bel 0477 94 31 16.",
                  body=body, ld=[page])


def privacy():
    r = "../"
    body = f'''
<section class="tekst" {sec("GAT")} aria-labelledby="privacy-kop">
  <h1 class="tekst__titel" id="privacy-kop">Privacy</h1>
  <p class="tb">Concepttekst, te laten nakijken.</p>
  <h2>Wie</h2>
  <p>Frituur De Ketel, Dorp-Oost 42, 9080 Lochristi. Vragen: <a href="{TEL}">{TEL_TXT}</a>.</p>
  <h2>Wat deze site bijhoudt</h2>
  <p>Niets over jou. Geen cookies, geen statistieken, geen advertenties. Lettertypes en foto's staan op onze eigen server.</p>
  <h2>Bestellen</h2>
  <p>Online bestellen gebeurt bij Unipage, onze bestelmodule. Wat je daar invult, valt onder het privacybeleid van Unipage.</p>
  <h2>Kaarten en sociale media</h2>
  <p>De links naar Google Maps en Facebook openen pas iets bij die diensten als je erop tikt.</p>
</section>'''
    return pagina(r=r, pad="/privacy/", actief="privacy", noindex=True, klasse="p-privacy",
                  titel="Privacy | Frituur De Ketel Lochristi",
                  meta="Hoe Frituur De Ketel in Lochristi met je gegevens omgaat: geen cookies, geen tracking.",
                  body=body, ld=[])


if __name__ == "__main__":
    (SITE / "index.html").write_text(home())
    m, R = menu_pagina()
    (SITE / "menu/index.html").write_text(m)
    (SITE / "praktisch/index.html").write_text(praktisch())
    (SITE / "allergenen/index.html").write_text(allergenen(R))
    (SITE / "privacy/index.html").write_text(privacy())
    print("ok")
