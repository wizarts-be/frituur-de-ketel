"""20 hero-varianten voor De Ketel, elk op basis van een voorbeeld uit het UI-onderzoek.

python3 site/_build/heros.py  ->  site/heros.html
Bronnen: research/sectiebibliotheek/data/HERO.json (HERO-01 tot 12) en research/design-inspiratie.html (1 tot 15).
De nav is overal die van de site. Elke hero heeft twee knoppen: Bestel online en de kaart.
"""
import html
from pathlib import Path

from build import BESTEL, ROUTE, logocirkel

ROOT = Path(__file__).resolve().parents[1]
E = html.escape


def im(naam, w, alt, cls="", pos=""):
    st = f' style="object-position:{pos}"' if pos else ""
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="assets/img/{naam}-{w}.webp" alt="{E(alt)}"{st} loading="lazy" decoding="async">'


NAV = f'''<header class="nav">
  <a class="logo" href="./"><img src="assets/img/woordmerk.svg" alt="De Ketel" width="104" height="48"></a>
  <nav class="links" aria-label="Hoofdmenu"><a href="./#over">Over ons</a><a href="./#kaart">Kaart</a><a href="./#contact">Contact</a><a href="{ROUTE}">Route</a></nav>
  <a class="bestel" href="{BESTEL}">Bestel online</a>
</header>'''

B1 = f'<a class="knop knop-geel" href="{BESTEL}">Bestel online</a>'
B2 = '<a class="knop knop-lijn" href="./#kaart">Bekijk de kaart</a>'
B2W = '<a class="knop knop-lijnwit" href="./#kaart">Bekijk de kaart</a>'
B1D = f'<a class="knop knop-donker" href="{BESTEL}">Bestel online</a>'
STATUS = '<span data-status>Vandaag open van 12 tot 21 uur.</span>'
LOOP = "Verse friet / Kroketjes van echte aardappelen / Stoofvlees van varkenswangetjes / 31 sauzen / Anno 2017 / "

HEROS = [
    ("Russ &amp; Daughters", "https://www.russanddaughters.com/", "HERO-01",
     "Het woordmerk als affiche over de volle breedte, de acties als grote labels op de foto.",
     f'''<div class="h01">
  <img class="h01-merk" src="assets/img/woordmerk.svg" alt="De Ketel">
  <div class="h01-foto">{im("friet-doos", 1440, "Friet en snacks in een doos met het logo van De Ketel", pos="50% 60%")}
    <nav class="h01-labels" aria-label="Snel naar"><a href="{BESTEL}">Bestel online ›</a><a href="./#kaart">De kaart ›</a><a href="./#contact">Openingsuren ›</a><a href="{ROUTE}">Route ›</a></nav>
  </div>
</div>'''),

    ("Burger &amp; Beyond", "https://burgerandbeyond.co.uk/", "HERO-02",
     "Eén donkere studiofoto over het hele scherm, de naam als reuzenletters op de onderrand.",
     f'''<div class="h02">{im("zwart-bord", 1440, "Burger met spek en spiegelei op een donker bord", pos="50% 35%")}
  <div class="h02-onder"><div class="h02-rij"><p>Gevaarlijk lekker, in Lochristi sinds 2017.</p><div class="knoppen">{B1}{B2W}</div></div>
  <img class="h02-merk" src="assets/img/woordmerk.svg" alt="De Ketel"></div>
</div>'''),

    ("Pizza Pilgrims", "https://www.pizzapilgrims.co.uk/", "HERO-03",
     "Tafel van bovenaf, een vette kop in het midden en twee schuine lopende linten onderaan.",
     f'''<div class="h03">{im("terras-tafel", 960, "Een tafel vol friet, burgers en snacks op het terras", pos="50% 50%")}
  <div class="h03-midden"><h2>Schuif<br>maar aan</h2><div class="knoppen">{B1}{B2W}</div></div>
  <div class="h03-lint l1"><span>{LOOP * 4}</span></div>
  <div class="h03-lint l2"><span>{LOOP * 4}</span></div>
</div>'''),

    ("Sunbeam Bagels &amp; Coffee", "https://sunbeambagels.com/", "HERO-04 en inspiratie 6",
     "De uren van vandaag in de hero zelf, drie woorden die zeggen wat je krijgt, een sfeerfoto met donker filter.",
     f'''<div class="h04">{im("interieur", 1152, "De toog van De Ketel met het logo op de zwarte muur", pos="50% 38%")}
  <div class="h04-boven"><span>{STATUS}</span><span>Dorp-Oost 42, Lochristi</span></div>
  <div class="h04-tekst"><h2>Friet.<br>Kroketten.<br>Stoofvlees.</h2><div class="knoppen">{B1}{B2W}</div></div>
</div>'''),

    ("Stack Shack", "https://stackshack.co.uk/", "HERO-05 en inspiratie 1",
     "Drie beelden naast elkaar en één zware kapitalenregel die ze samenhoudt.",
     f'''<div class="h05"><div class="h05-drie">{im("ketelburger", 1100, "De Ketelburger")}{im("sauzen", 1100, "De sausrij")}{im("ketelbekske", 1100, "Het Ketelbekske")}</div>
  <div class="h05-tekst"><h2>Vandaag is een frietdag</h2><p>Verse friet, Ierse burgers en 31 sauzen aan Dorp-Oost.</p><div class="knoppen">{B1}{B2W}</div></div>
</div>'''),

    ("Thunderbuns", "https://thunderbuns.nl/", "HERO-06 en inspiratie 2",
     "Een warme foto met handen, een zware kop en de bestelknop als schuin geplakt etiket over de kop.",
     f'''<div class="h06">{im("terras-tafel", 960, "Handen aan een tafel vol friet en burgers", pos="50% 45%")}
  <svg class="h06-lijn a" viewBox="0 0 120 60" aria-hidden="true"><path d="M4 40 30 14l16 26 24-30 18 30 28-24"/></svg>
  <svg class="h06-lijn b" viewBox="0 0 120 60" aria-hidden="true"><path d="M4 40 30 14l16 26 24-30 18 30 28-24"/></svg>
  <div class="h06-tekst"><h2>Gevaarlijk<br>lekker,<br>echt waar.</h2><a class="h06-etiket" href="{BESTEL}">Bestel online</a><a class="h06-link" href="./#kaart">Bekijk de kaart</a></div>
</div>'''),

    ("Omsom", "https://omsom.com/", "HERO-07",
     "Geen tekstblok: de boodschap staat in een gele ster naast het eten op een verzadigde foto.",
     f'''<div class="h07">{im("friet-salade", 1100, "Friet en een salade op een rode achtergrond", pos="40% 50%")}
  <div class="h07-ster"><svg viewBox="0 0 200 200" aria-hidden="true"><path d="M100 4l14 30 32-14-2 35 34 6-22 27 24 24-33 10 8 34-34-6-12 33-23-26-26 23-8-34-34 5 10-33-30-17 28-21-16-31 35-2 0-35 31 15z"/></svg>
    <p><b>Gevaarlijk lekker!</b><span>Verse friet en kroketjes van echte aardappelen, sinds 2017.</span></p></div>
  <div class="h07-knoppen knoppen">{B1}{B2W}</div>
</div>'''),

    ("Tony's Chocolonely", "https://tonyschocolonely.com/nl/en", "HERO-08",
     "Eén vlakke merkkleur, links een studiofoto in een wit kader, rechts een affichekop in twee groottes.",
     f'''<div class="h08"><figure class="h08-kader">{im("burger-groen", 1100, "Burger met spek op groen")}</figure>
  <div class="h08-tekst"><h2><span>Friet. Vers.</span><small>Elke weekdag aan Dorp-Oost</small></h2><div class="knoppen">{B1}{B2W}</div></div>
</div>'''),

    ("deVOL Kitchens", "https://www.devolkitchens.co.uk/", "HERO-09",
     "Een rustige foto zonder tekst erop, alleen een rond zegel in de hoek. De zin staat onder de foto.",
     f'''<div class="h09"><div class="h09-foto">{im("muur", 1100, "De muurtekening met verse bijgerechten in kommetjes", pos="50% 45%")}<div class="h09-zegel">{logocirkel()}</div></div>
  <div class="h09-onder"><h2>Gevaarlijk lekker, sinds 2017 aan Dorp-Oost.</h2><div class="knoppen">{B1D}{B2}</div></div>
</div>'''),

    ("Lune Croissanterie", "https://lunecroissanterie.com/", "HERO-10",
     "De kop is de actie. Eén product scherp op donker, bijna niets anders.",
     f'''<div class="h10"><div class="h10-tekst"><h2>Bestel<br><span>nu</span></h2><p>Afhalen in Lochristi. {STATUS}</p><div class="knoppen">{B1}{B2W}</div></div>
  <figure class="h10-product">{im("ketelbekske", 1100, "Het Ketelbekske met de Ketel-sticker")}</figure>
</div>'''),

    ("VanMoof", "https://www.vanmoof.com/en-GB", "HERO-11",
     "De hero als kaart met afgeronde hoeken, een close-up, één enorm getal en één zin.",
     f'''<div class="h11"><div class="h11-kaart">{im("sauzen", 1100, "Close-up van de sausflessen", pos="50% 30%")}
  <p class="h11-getal">31</p><div class="h11-zin"><p>Sauzen aan de rij. Vier ervan maken we zelf.</p><div class="knoppen">{B1}{B2W}</div></div></div>
</div>'''),

    ("Graza", "https://www.graza.co/", "HERO-12",
     "Een sfeerbeeld over het hele scherm, een groot woordmerk als kop en één zin met een brede knop.",
     f'''<div class="h12">{im("friet-doos", 1440, "Een doos met friet, snacks en sausjes", pos="50% 55%")}
  <img class="h12-merk" src="assets/img/woordmerk.svg" alt="De Ketel">
  <div class="h12-onder"><p>Verse friet maakt elke weekdag beter.</p><div class="knoppen"><a class="knop knop-mint" href="{BESTEL}">Bestel online</a>{B2W}</div></div>
</div>'''),

    ("Crav Burgers", "https://crav.be/", "inspiratie 3",
     "Een vlak in de kleur van de foto, een reuzenkop over twee regels en het gerecht ertussen.",
     f'''<div class="h13"><p class="h13-woord w1">Ketel</p>{im("ketelburger", 1100, "De Ketelburger met spiegelei")}<p class="h13-woord w2">burger</p>
  <p class="h13-zij links">Ierse burger, spiegelei, beenham en een licht pittige saus.</p><p class="h13-zij rechts">€ 10,50, ook online te bestellen.</p>
  <div class="h13-knoppen knoppen">{B1D}{B2}</div>
</div>'''),

    ("Pizza Amici", "https://pizza-amici.nl/", "inspiratie 5",
     "Het team als held van de pagina, met een kaart vol praktische info ernaast.",
     f'''<div class="h14">{im("team", 1440, "Het team van De Ketel achter de toog", pos="50% 30%")}
  <div class="h14-kaart"><h2>Achter de toog sinds 2017</h2><p>Verse friet, kroketjes van echte aardappelen en een babbel erbij. {STATUS}</p><div class="knoppen">{B1D}{B2}</div></div>
</div>'''),

    ("Banh Mi World", "https://banhmiworld.com/", "inspiratie 7",
     "Een volle merkkleur, een reuzenkop en het product dat over de letters schuift.",
     f'''<div class="h15"><h2>Vers uit<br>de ketel</h2><figure class="h15-product">{im("ketelbekske", 1100, "Het Ketelbekske")}</figure>
  <div class="h15-onder"><p>Ketelbekske: friet met pulled pork, spek, cheddar en bbq-saus.</p><div class="knoppen">{B1D}{B2}</div></div>
</div>'''),

    ("Frites Atelier", "https://fritesatelier.com/", "inspiratie 11",
     "Friet van dichtbij met een donker filter, een ingetogen kop in dunne kapitalen in het midden.",
     f'''<div class="h16">{im("friet-doos", 1440, "Friet van dichtbij", pos="40% 80%")}
  <div class="h16-tekst"><h2>Friet zoals<br>het hoort</h2><div class="knoppen">{B1}{B2W}</div></div>
</div>'''),

    ("Bucks Sauce", "https://buckssauce.com/", "inspiratie 9",
     "Donkere grond, een zware kop van drie regels in het midden, het product op een kleurschijf eronder.",
     f'''<div class="h17"><h2>31 sauzen.<br>Geen enkele<br>is saai.</h2><div class="knoppen">{B1}{B2W}</div>
  <div class="h17-schijf"></div><figure class="h17-product">{im("sauzen", 1100, "De sausflessen met potjes saus")}</figure>
</div>'''),

    ("Tacos Aquí", "https://tacosaqui.com/", "inspiratie 10",
     "Een sfeerfoto van de zaak over het hele scherm en een gekleurde band onderaan met wat er vandaag is.",
     f'''<div class="h18">{im("saladbar", 1440, "De saladbar aan de toog met verse groenten", pos="50% 60%")}
  <div class="h18-tekst"><h2>Vandaag aan de toog</h2><div class="knoppen">{B1}{B2W}</div></div>
  <div class="h18-band"><span>{STATUS} Ketelbekske € 14,50. Bestel online en haal warm af. </span><span>{STATUS} Ketelbekske € 14,50. Bestel online en haal warm af. </span></div>
</div>'''),

    ("Bavet", "https://bavet.eu/", "inspiratie 12",
     "Herhaalde naam als typografische achtergrond, één persoon in een ovaal in het midden.",
     f'''<div class="h19"><div class="h19-achter" aria-hidden="true">{"<p>De Ketel De Ketel De Ketel De Ketel</p>" * 5}</div>
  <figure class="h19-ovaal">{im("portret", 900, "De uitbaatster van De Ketel", pos="50% 20%")}</figure>
  <div class="h19-knoppen knoppen">{B1D}{B2}</div>
</div>'''),

    ("Maison Dandoy", "https://www.maisondandoy.com/", "inspiratie 14",
     "Een smalle gekleurde balk met één praktisch bericht en het ronde stempellogo groot naast de foto.",
     f'''<div class="h20"><p class="h20-balk">Online bestellen en warm afhalen in Lochristi</p>
  <div class="h20-raster"><div class="h20-links">{logocirkel()}<h2>Verse friet, met de hand van de toog.</h2><div class="knoppen">{B1D}{B2}</div></div>
  <figure class="h20-foto">{im("interieur", 1152, "Het logo van De Ketel op de zwarte muur binnen", pos="50% 40%")}</figure></div>
</div>'''),
]

CSS = '''
body{background:#d9dcdf}
.intro{max-width:1100px;margin:0 auto;padding:72px 32px 40px}
.intro h1{font-size:clamp(48px,6vw,88px)}
.intro p{max-width:62ch;margin-top:18px;color:var(--tekst-2)}
.inhoud{display:flex;flex-wrap:wrap;gap:6px 18px;margin-top:24px;font-size:14px}
.inhoud a{text-decoration:none;color:var(--groen-d);font-weight:600}
.variant{padding:56px 32px 0}
.uitleg{max-width:1440px;margin:0 auto 14px;display:grid;grid-template-columns:72px 1fr auto;gap:16px;align-items:baseline}
.uitleg .nr{font:500 44px/1 var(--serif)}
.uitleg h2{font:700 19px/1.3 var(--sans);letter-spacing:0}
.uitleg p{color:var(--tekst-2);font-size:15px;margin-top:4px;max-width:80ch}
.uitleg .bron{font-size:14px;color:var(--tekst-2);text-align:right}
.uitleg .bron a{color:var(--antraciet)}
.frame{max-width:1440px;margin:0 auto;background:#fff;box-shadow:0 24px 60px -30px rgba(0,0,0,.4);overflow:hidden}
.frame .nav{position:relative}
.scene{position:relative;height:min(824px,calc(100svh - 76px));min-height:600px;overflow:hidden}
.scene > div{position:absolute;inset:0}
.scene img{display:block}
.knoppen{display:flex;flex-wrap:wrap;gap:12px}
.knop-lijnwit{border-color:#fff;color:#fff}.knop-lijnwit:hover{background:#fff;color:var(--antraciet)}
.knop-mint{background:var(--mint);color:var(--antraciet);min-width:240px}
.cover{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.scene > div > img:first-child:not([class]){position:absolute;inset:0;width:100%;height:100%;object-fit:cover}

/* 01 Russ & Daughters */
.h01{background:#fff;display:flex;flex-direction:column}
.h01-merk{width:calc(100% - 48px);height:26%;margin:18px 24px 14px;object-fit:contain;object-position:left center}
.h01-foto{position:relative;flex:1}
.h01-foto img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.h01-labels{position:absolute;left:24px;right:24px;bottom:28px;display:flex;flex-wrap:wrap;gap:12px}
.h01-labels a{background:#fff;color:var(--antraciet);text-decoration:none;font:800 clamp(22px,2.6vw,40px)/1 var(--sans);text-transform:uppercase;letter-spacing:-.02em;padding:14px 20px 12px}
.h01-labels a:first-child{background:var(--geel)}
/* 02 Burger & Beyond */
.h02 img:first-child{filter:brightness(.62)}
.h02-onder{position:absolute;left:0;right:0;bottom:0;padding:0 24px 18px;color:#fff}
.h02-rij{display:flex;justify-content:space-between;align-items:end;gap:24px;margin-bottom:8px}
.h02-rij p{font-weight:600;font-size:18px}
.h02-merk{width:100%;height:auto;max-height:48vh;object-fit:contain;object-position:left bottom;filter:invert(1)}
/* 03 Pizza Pilgrims */
.h03 img:first-child{filter:brightness(.72) saturate(1.15)}
.h03-midden{position:absolute;inset:0;display:grid;place-content:center;justify-items:center;text-align:center;gap:28px}
.h03 h2{font:900 clamp(72px,10vw,150px)/.86 var(--sans);text-transform:uppercase;color:var(--mint);letter-spacing:-.03em;text-shadow:6px 6px 0 var(--antraciet)}
.h03-lint{position:absolute;left:-5%;width:110%;white-space:nowrap;overflow:hidden;padding:12px 0;font:800 20px/1 var(--sans);text-transform:uppercase}
.h03-lint span{display:inline-block;animation:lint 40s linear infinite}
.h03-lint.l1{bottom:70px;background:var(--antraciet);color:var(--mint);transform:rotate(-3deg)}
.h03-lint.l2{bottom:22px;background:var(--mint);color:var(--antraciet);transform:rotate(2deg)}
.h03-lint.l2 span{animation-direction:reverse}
@keyframes lint{to{transform:translateX(-50%)}}
/* 04 Sunbeam */
.h04 img:first-child{filter:brightness(.42)}
.h04-boven{position:absolute;top:22px;left:32px;right:32px;display:flex;justify-content:space-between;color:#fff;font:600 14px/1 ui-monospace,Menlo,monospace}
.h04-tekst{position:absolute;left:clamp(24px,6vw,96px);top:50%;transform:translateY(-50%);color:#fff}
.h04 h2{font-size:clamp(64px,8vw,132px);line-height:.92}
.h04 .knoppen{margin-top:36px}
/* 05 Stack Shack */
.h05-drie{position:absolute;inset:0;display:grid;grid-template-columns:repeat(3,1fr)}
.h05-drie img{width:100%;height:100%;object-fit:cover;filter:brightness(.6)}
.h05-tekst{position:absolute;inset:0;display:grid;place-content:center;justify-items:center;text-align:center;color:#fff;gap:20px;padding:0 24px}
.h05 h2{font:900 clamp(56px,7.6vw,128px)/.9 var(--sans);text-transform:uppercase;letter-spacing:-.035em}
.h05 p{font-size:19px}
/* 06 Thunderbuns */
.h06 img:first-child{filter:brightness(.58) saturate(1.2)}
.h06-lijn{position:absolute;width:200px;fill:none;stroke:var(--mint);stroke-width:5;stroke-linecap:round;stroke-linejoin:round}
.h06-lijn.a{left:6%;top:14%;transform:rotate(-20deg)}.h06-lijn.b{right:6%;bottom:16%;transform:rotate(160deg)}
.h06-tekst{position:absolute;inset:0;display:grid;place-content:center;justify-items:center;text-align:center}
.h06 h2{font:900 clamp(64px,9vw,148px)/.86 var(--sans);text-transform:uppercase;color:#fff;letter-spacing:-.035em}
.h06-etiket{margin-top:-26px;transform:rotate(-6deg);background:var(--geel);color:var(--antraciet);font:900 24px/1 var(--sans);text-transform:uppercase;padding:16px 28px;text-decoration:none;box-shadow:4px 4px 0 var(--antraciet)}
.h06-link{margin-top:26px;color:#fff;font-weight:700}
/* 07 Omsom */
.h07 img:first-child{filter:saturate(1.1)}
.h07-ster{position:absolute;right:9%;top:16%;width:min(380px,36vw);aspect-ratio:1;display:grid;place-items:center;transform:rotate(8deg)}
.h07-ster svg{position:absolute;inset:0;width:100%;fill:var(--geel)}
.h07-ster p{position:relative;text-align:center;max-width:62%;color:var(--antraciet)}
.h07-ster b{display:block;font:900 clamp(24px,2.6vw,38px)/.95 var(--sans);text-transform:uppercase}
.h07-ster span{display:block;font-size:14px;margin-top:8px;font-weight:600}
.h07-knoppen{position:absolute;left:32px;bottom:32px}
/* 08 Tony's */
.h08{background:var(--groen-d);display:grid;grid-template-columns:1fr 1fr;align-items:center;gap:48px;padding:0 6%}
.h08-kader{background:#fff;padding:14px 14px 56px;transform:rotate(-4deg);box-shadow:0 30px 50px -20px rgba(0,0,0,.4)}
.h08-kader img{width:100%;aspect-ratio:4/3;object-fit:cover}
.h08 h2{font:900 clamp(64px,7.4vw,124px)/.88 var(--sans);text-transform:uppercase;color:#fff;letter-spacing:-.03em}
.h08 h2 small{display:block;font:800 clamp(22px,2.2vw,34px)/1.1 var(--sans);letter-spacing:0;margin-top:14px;color:var(--antraciet)}
.h08 .knoppen{margin-top:32px}
/* 09 deVOL */
.h09{background:#fff;display:flex;flex-direction:column}
.h09-foto{position:relative;flex:1}
.h09-foto img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.h09-zegel{position:absolute;right:5%;top:8%;width:200px;transform:rotate(-8deg)}
.h09-zegel .cirkel svg{color:#fff}
.h09-zegel image{filter:invert(1)}
.h09-onder{padding:24px 24px 28px;text-align:center;display:grid;justify-items:center;gap:22px}
.h09 h2{font-size:clamp(28px,2.6vw,40px);font-weight:400}
/* 10 Lune */
.h10{background:#0f1012;display:grid;grid-template-columns:1fr 1fr;align-items:center;color:#fff}
.h10-tekst{padding-left:8%}
.h10 h2{font:900 clamp(80px,10vw,168px)/.84 var(--sans);text-transform:uppercase;letter-spacing:-.04em}
.h10 h2 span{display:inline-block;margin-left:.9em}
.h10 p{margin:24px 0 30px;color:rgba(255,255,255,.7)}
.h10-product{height:100%;position:relative}
.h10-product img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;-webkit-mask-image:radial-gradient(70% 70% at 60% 50%,#000 40%,transparent 75%);mask-image:radial-gradient(70% 70% at 60% 50%,#000 40%,transparent 75%)}
/* 11 VanMoof */
.h11{background:#fff;padding:20px}
.h11-kaart{position:relative;height:100%;border-radius:28px;overflow:hidden;color:#fff}
.h11-kaart img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transform:scale(1.35);filter:brightness(.5) grayscale(.35)}
.h11-getal{position:absolute;left:5%;top:4%;font:400 clamp(200px,28vw,420px)/1 var(--serif);letter-spacing:-.04em}
.h11-zin{position:absolute;right:5%;bottom:7%;max-width:420px}
.h11-zin p{font-size:22px;line-height:1.3;margin-bottom:22px}
/* 12 Graza */
.h12 img:first-child{filter:brightness(.66)}
.h12-merk{position:absolute;left:32px;top:28px;width:min(520px,44vw);height:auto;filter:invert(1)}
.h12-onder{position:absolute;left:32px;bottom:56px;color:#fff}
.h12-onder p{font:400 clamp(40px,4.6vw,72px)/1 var(--serif);max-width:14ch;margin-bottom:28px}
/* 13 Crav */
.h13{background:#d9aa02;display:grid;place-items:center;overflow:hidden}
.h13 > img{position:absolute;left:50%;top:52%;width:min(820px,62%);transform:translate(-50%,-50%);-webkit-mask-image:radial-gradient(60% 60% at 50% 50%,#000 55%,transparent 72%);mask-image:radial-gradient(60% 60% at 50% 50%,#000 55%,transparent 72%)}
.h13-woord{position:absolute;left:0;right:0;text-align:center;font:900 clamp(110px,15vw,240px)/.8 var(--sans);text-transform:uppercase;letter-spacing:-.05em;color:var(--antraciet)}
.h13-woord.w1{top:4%}.h13-woord.w2{bottom:17%;z-index:2;color:#fff;mix-blend-mode:normal}
.h13-zij{position:absolute;bottom:5%;max-width:24ch;font-weight:600;font-size:15px}
.h13-zij.links{left:32px}.h13-zij.rechts{right:32px;text-align:right}
.h13-knoppen{position:absolute;bottom:5%;left:50%;transform:translateX(-50%);z-index:3}
/* 14 Pizza Amici */
.h14 img:first-child{filter:brightness(.9)}
.h14-kaart{position:absolute;right:32px;bottom:32px;background:#fff;padding:32px;max-width:440px;border-radius:4px}
.h14 h2{font-size:42px}
.h14-kaart p{margin:14px 0 22px}
/* 15 Banh Mi World */
.h15{background:var(--mint)}
.h15 h2{position:absolute;left:4%;top:6%;font:900 clamp(110px,15vw,240px)/.82 var(--sans);text-transform:uppercase;letter-spacing:-.05em;color:#fff}
.h15-product{position:absolute;right:4%;top:34%;width:min(520px,38%);transform:rotate(-6deg)}
.h15-product img{width:100%;border-radius:24px;box-shadow:0 40px 60px -30px rgba(0,0,0,.45)}
.h15-onder{position:absolute;left:4%;bottom:6%;display:flex;gap:28px;align-items:center;flex-wrap:wrap}
.h15-onder p{max-width:34ch;font-weight:600}
/* 16 Frites Atelier */
.h16 img:first-child{filter:brightness(.45) contrast(1.05)}
.h16-tekst{position:absolute;inset:0;display:grid;place-content:center;justify-items:center;text-align:center;color:#fff;gap:36px}
.h16 h2{font:400 clamp(56px,7vw,112px)/1 var(--serif);text-transform:uppercase;letter-spacing:.04em}
/* 17 Bucks */
.h17{background:var(--antraciet);color:#fff;display:flex;flex-direction:column;align-items:center;text-align:center;padding-top:6%}
.h17 h2{font:900 clamp(52px,6.4vw,104px)/.9 var(--sans);text-transform:uppercase;letter-spacing:-.03em;color:#f3ead8}
.h17 .knoppen{margin-top:28px;justify-content:center}
.h17-schijf{position:absolute;left:50%;bottom:-30%;width:min(620px,50vw);aspect-ratio:1;border-radius:50%;background:var(--geel);transform:translateX(-50%)}
.h17-product{position:absolute;left:50%;bottom:-4%;width:min(360px,30vw);transform:translateX(-50%) rotate(-4deg)}
.h17-product img{width:100%;aspect-ratio:1;object-fit:cover;border-radius:18px}
/* 18 Tacos Aquí */
.h18 img:first-child{filter:brightness(.6)}
.h18-tekst{position:absolute;left:32px;bottom:110px;color:#fff}
.h18 h2{font-size:clamp(64px,8vw,128px);margin-bottom:28px}
.h18-band{position:absolute;left:0;right:0;bottom:0;height:56px;background:var(--groen-d);color:#fff;display:flex;align-items:center;white-space:nowrap;overflow:hidden;font:800 16px/1 var(--sans);text-transform:uppercase}
.h18-band span{padding-right:40px;animation:lint 30s linear infinite}
/* 19 Bavet */
.h19{background:var(--grond)}
.h19-achter{position:absolute;inset:-4% -10%;display:flex;flex-direction:column;justify-content:space-around;transform:rotate(-6deg)}
.h19-achter p{font:900 clamp(80px,11vw,180px)/1 var(--sans);text-transform:uppercase;white-space:nowrap;color:transparent;-webkit-text-stroke:2px var(--groen);letter-spacing:-.03em}
.h19-ovaal{position:absolute;left:50%;top:46%;width:min(440px,40vw);aspect-ratio:3/4;transform:translate(-50%,-50%);border-radius:50%;overflow:hidden}
.h19-ovaal img{width:100%;height:100%;object-fit:cover}
.h19-knoppen{position:absolute;left:50%;bottom:6%;transform:translateX(-50%)}
/* 20 Maison Dandoy */
.h20{background:#fff;display:flex;flex-direction:column}
.h20-balk{background:var(--groen-d);color:#fff;text-align:center;padding:10px;font-weight:600;font-size:15px}
.h20-raster{flex:1;display:grid;grid-template-columns:5fr 6fr}
.h20-links{padding:5% 6%;display:flex;flex-direction:column;justify-content:center;gap:28px}
.h20-links .cirkel{width:min(300px,24vw);margin-left:-6px}
.h20 h2{font:italic 400 clamp(32px,3.2vw,52px)/1.05 var(--serif)}
.h20-foto{position:relative}
.h20-foto img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}

@media (max-width:800px){
  .variant{padding:40px 0 0}
  .uitleg{grid-template-columns:48px 1fr;padding:0 16px}.uitleg .bron{grid-column:2;text-align:left}
  .uitleg .nr{font-size:32px}
  .links{display:none}
  .scene{height:760px;min-height:0}
  .h08,.h10,.h20-raster{grid-template-columns:1fr}
  .h08{padding:32px 20px;align-content:center;gap:28px}
  .h10-tekst{padding:40px 20px 0}.h10-product{height:340px}
  .h04-boven{flex-direction:column;gap:8px;left:20px}
  .h04-tekst,.h12-onder,.h18-tekst{left:20px;right:20px}
  .h07-ster{width:72vw;right:4%;top:6%}
  .h13 > img{width:96%}
  .h13-zij{display:none}
  .h14-kaart{left:16px;right:16px;bottom:16px;padding:22px}
  .h15-product{width:80%;top:34%}
  .h15 h2{font-size:22vw}
  .h17-schijf{width:90vw}.h17-product{width:60vw}
  .h19-ovaal{width:70vw}
  .h20-links .cirkel{width:44vw}.h20-foto{min-height:300px}
  .knoppen .knop{flex:1 1 auto}
  .h02-rij{flex-direction:column;align-items:flex-start}
  .h06 h2{font-size:14vw}
  .h13-woord{font-size:21vw}.h13-woord.w2{bottom:22%}.h13-knoppen{width:calc(100% - 40px)}
  .h15-product{width:64%;top:auto;bottom:31%;right:6%}.h15 h2{font-size:19vw}
  .h03-lint{font-size:15px}
}
@media (prefers-reduced-motion:reduce){.h03-lint span,.h18-band span{animation:none}}
'''


def pagina():
    inhoud = "".join(f'<a href="#h{i + 1:02d}">{i + 1:02d} {n}</a>' for i, (n, *_r) in enumerate(HEROS))
    blokken = []
    for i, (naam, url, ref, wat, inner) in enumerate(HEROS):
        blokken.append(f'''<section class="variant" id="h{i + 1:02d}">
  <div class="uitleg"><span class="nr">{i + 1:02d}</span><div><h2>Naar {naam}</h2><p>{wat}</p></div>
    <p class="bron"><a href="{url}">{url.split("//")[1].rstrip("/")}</a><br>{ref}</p></div>
  <div class="frame">{NAV}<div class="scene">{inner}</div></div>
</section>''')
    return f'''<!DOCTYPE html>
<html lang="nl-BE">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>20 hero's voor De Ketel</title>
<meta name="robots" content="noindex">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/css/site.css">
<style>{CSS}</style>
<script src="assets/js/site.js" defer></script>
</head>
<body>
<header class="intro">
  <h1>20 hero's voor De Ketel</h1>
  <p>Elke variant vertrekt van een hero uit het UI-onderzoek: de sectiebibliotheek (HERO-01 tot 12) en de inspiratiesites (1 tot 15). De nav is die van de site, de tekst en de foto's zijn van De Ketel. Overal twee knoppen: Bestel online en de kaart. Kies er een paar, dan werken we die verder uit.</p>
  <nav class="inhoud" aria-label="Varianten">{inhoud}</nav>
</header>
{"".join(blokken)}
<p style="padding:56px 32px;text-align:center;color:var(--tekst-2)">Huidige hero op de site: het portret op geel. Bekijk <a href="./">de site</a>.</p>
</body>
</html>
'''


if __name__ == "__main__":
    (ROOT / "heros.html").write_text(pagina())
    print("gebouwd:", ROOT / "heros.html")
