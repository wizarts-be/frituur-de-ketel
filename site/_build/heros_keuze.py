"""De drie gekozen hero's (04, 02, 06 uit heros.html), uitgewerkt op schermvullende grootte.

python3 site/_build/heros_keuze.py  ->  site/heros-keuze.html
"""
from pathlib import Path

from build import BESTEL, ROUTE

ROOT = Path(__file__).resolve().parents[1]

NAV = f'''<header class="nav">
  <a class="logo" href="./"><img src="assets/img/woordmerk.svg" alt="De Ketel" width="104" height="48"></a>
  <nav class="links" aria-label="Hoofdmenu"><a href="./#over">Over ons</a><a href="./#kaart">Kaart</a><a href="./#contact">Contact</a><a href="{ROUTE}">Route</a></nav>
  <a class="bestel" href="{BESTEL}">Bestel online</a>
</header>'''


def foto(naam, ws, alt, pos="50% 50%"):
    src = ", ".join(f"assets/img/{naam}-{w}.webp {w}w" for w in ws)
    return (f'<img class="hk-foto" src="assets/img/{naam}-{ws[-1]}.webp" srcset="{src}" sizes="100vw" '
            f'alt="{alt}" style="object-position:{pos}" fetchpriority="high">')


STATUS = '<span class="hk-status"><i aria-hidden="true"></i><span data-status>Vandaag open van 12 tot 21 uur.</span></span>'


def regels(*rs):
    return "".join(f'<span class="regel"><span style="--i:{i}">{r}</span></span>' for i, r in enumerate(rs))


A = f'''<section class="hk hk-a" id="a" aria-label="Variant 04">
  {NAV}
  <div class="scene">
    {foto("interieur", (700, 1152), "De toog van De Ketel met het logo op de zwarte muur", "50% 36%")}
    <div class="a-balk">{STATUS}<a href="{ROUTE}">Dorp-Oost 42, Lochristi <span aria-hidden="true">→</span></a></div>
    <div class="a-tekst">
      <h1>{regels("Friet<b>.</b>", "Kroketten<b>.</b>", "Stoofvlees<b>.</b>")}</h1>
      <p class="a-zin">Elke weekdag vers aan Dorp-Oost. Kom langs of bestel online en haal warm af.</p>
      <div class="knoppen"><a class="knop knop-geel" href="{BESTEL}">Bestel online</a><a class="knop knop-wit" href="./#kaart">Bekijk de kaart</a></div>
    </div>
  </div>
</section>'''

B = f'''<section class="hk hk-b" id="b" aria-label="Variant 02">
  {NAV}
  <div class="scene">
    {foto("zwart-bord", (900, 1440), "Burger met spek en spiegelei op een donker bord", "50% 30%")}
    <div class="b-onder">
      <div class="b-merk"><img src="assets/img/woordmerk.svg" alt="De Ketel" width="1040" height="480"></div>
      <div class="b-zij">
        <p>Gevaarlijk lekker, in Lochristi sinds 2017.</p>
        {STATUS}
        <div class="knoppen"><a class="knop knop-geel" href="{BESTEL}">Bestel online</a><a class="knop knop-wit" href="./#kaart">Bekijk de kaart</a></div>
      </div>
    </div>
  </div>
  <div class="b-balk"><a class="knop knop-geel" href="{BESTEL}">Bestel online</a><a class="knop knop-donker" href="./#kaart">De kaart</a></div>
</section>'''

RING = "M318 50c128 8 230 112 230 246 0 140-110 252-250 252C158 548 52 440 52 300 52 172 148 66 274 52"
C = f'''<section class="hk hk-c" id="c" aria-label="Variant 06">
  {NAV}
  <div class="scene">
    {foto("terras-tafel", (700, 960), "Handen aan een tafel vol friet, burgers en snacks op het terras", "50% 45%")}
    <div class="c-midden">
      <h1>{regels("Gevaarlijk", "lekker,", "echt waar.")}</h1>
      <a class="c-stempel" href="{BESTEL}" aria-label="Bestel online">
        <svg viewBox="0 0 600 600" aria-hidden="true">
          <defs><path id="c-boog" d="M300 300m-196 0a196 196 0 1 1 392 0a196 196 0 1 1-392 0"/></defs>
          <circle cx="300" cy="300" r="262" class="schijf"/>
          <path class="ring" d="{RING}"/>
          <g class="draai"><text><textPath href="#c-boog" textLength="1220" lengthAdjust="spacing">BESTEL ONLINE · WARM AFHALEN ·</textPath></text></g>
          <path class="pijl" d="M236 364 364 236M260 236h104v104"/>
        </svg>
      </a>
      <a class="knop knop-wit c-kaart" href="./#kaart">Bekijk de kaart</a>
    </div>
    <p class="c-voet">{STATUS}<a href="{ROUTE}">Dorp-Oost 42, Lochristi</a></p>
  </div>
</section>'''

CSS = '''
body{background:var(--antraciet)}
.hk-label{background:#fff;color:var(--antraciet);padding:22px var(--g);display:flex;gap:18px;align-items:baseline;flex-wrap:wrap}
.hk-label b{font:500 40px/1 var(--serif)}
.hk-label span{color:var(--tekst-2)}
.hk-label a{margin-left:auto;font-weight:600;color:var(--antraciet)}
.hk{position:relative;background:#121315;color:#fff}
.hk .nav{position:relative}
.scene{position:relative;height:calc(100svh - var(--nav-h,76px));min-height:620px;overflow:hidden}
.hk-foto{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transform:scale(1.08);transition:transform 2.6s cubic-bezier(.2,.7,.2,1)}
.aan .hk-foto{transform:scale(1)}
.knoppen{display:flex;flex-wrap:wrap;gap:12px}
.knop-wit{border-color:rgba(255,255,255,.8);color:#fff}
.knop-wit:hover{background:#fff;color:var(--antraciet)}
.hk-status{display:inline-flex;align-items:center;gap:10px}
.hk-status i{width:9px;height:9px;border-radius:50%;background:rgba(255,255,255,.5)}
.is-open .hk-status i{background:var(--mint);box-shadow:0 0 0 0 rgba(130,232,202,.7);animation:puls 2s infinite}
@keyframes puls{70%{box-shadow:0 0 0 10px rgba(130,232,202,0)}100%{box-shadow:0 0 0 0 rgba(130,232,202,0)}}

/* regels schuiven omhoog uit een masker */
.regel{display:block;overflow:hidden;padding-bottom:.06em;margin-bottom:-.06em}
.regel > span{display:block;transform:translateY(105%);transition:transform 1s cubic-bezier(.2,.8,.2,1);transition-delay:calc(.25s + var(--i) * .12s)}
.aan .regel > span{transform:none}
.uit{opacity:0;transform:translateY(14px);transition:opacity .8s ease,transform .8s ease;transition-delay:var(--d,.7s)}
.aan .uit{opacity:1;transform:none}

/* A: Sunbeam, uren in de kop */
.hk-a .scene::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(14,15,17,.86) 0%,rgba(14,15,17,.6) 45%,rgba(14,15,17,.25) 100%)}
.a-balk{position:absolute;z-index:2;top:0;left:0;right:0;display:flex;justify-content:space-between;gap:16px;padding:20px var(--g);border-bottom:1px solid rgba(255,255,255,.16);font-size:15px;font-weight:600}
.a-balk a{color:#fff;text-decoration:none}
.a-balk a:hover{color:var(--mint)}
.a-tekst{position:absolute;z-index:2;left:var(--g);right:var(--g);top:54%;transform:translateY(-50%)}
.hk-a h1{font:400 clamp(64px,9vw,148px)/.94 var(--serif);letter-spacing:-.02em}
.hk-a h1 b{color:var(--geel);font-weight:400}
.a-zin{max-width:38ch;margin:30px 0 30px;font-size:19px;line-height:1.5;color:rgba(255,255,255,.82)}

/* B: Burger & Beyond, de naam als bodemlijn */
.hk-b .scene::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,15,17,.15) 30%,rgba(14,15,17,.78) 100%)}
.b-onder{position:absolute;z-index:2;left:var(--g);right:var(--g);bottom:0;display:flex;align-items:flex-end;gap:clamp(24px,4vw,64px)}
.b-merk{flex:0 1 auto;width:min(100%,118svh);clip-path:inset(100% 0 0 0);transition:clip-path 1.3s cubic-bezier(.7,0,.2,1) .3s}
.aan .b-merk{clip-path:inset(0 0 0 0)}
.b-merk img{display:block;width:100%;height:auto;filter:invert(1);transform:translateY(9%)}
.b-zij{flex:1 1 280px;padding-bottom:clamp(32px,5vh,56px);display:grid;gap:18px;justify-items:start}
.b-zij p{font:400 clamp(26px,2.3vw,36px)/1.1 var(--serif)}
.b-zij .hk-status{font-size:15px;color:rgba(255,255,255,.8)}
.b-zij .knoppen{flex-direction:column;align-items:stretch;width:100%;max-width:260px}
.b-zij > *{opacity:0;transform:translateY(14px);transition:opacity .8s,transform .8s}
.aan .b-zij > *{opacity:1;transform:none}
.aan .b-zij > :nth-child(1){transition-delay:1.1s}.aan .b-zij > :nth-child(2){transition-delay:1.2s}.aan .b-zij > :nth-child(3){transition-delay:1.3s}
.b-balk{display:none}

/* C: Thunderbuns, maar de knop is het Ketel-stempel */
.hk-c .scene::after{content:"";position:absolute;inset:0;background:radial-gradient(80% 70% at 50% 50%,rgba(14,15,17,.62),rgba(14,15,17,.82))}
.c-midden{position:absolute;z-index:2;inset:0;display:grid;place-content:center;justify-items:center;text-align:center;padding:0 var(--g)}
.hk-c h1{font:900 clamp(64px,9.6vw,164px)/.86 var(--sans);text-transform:uppercase;letter-spacing:-.04em}
.c-stempel{position:absolute;left:calc(50% + min(33vw,480px));top:calc(50% - 150px);width:clamp(150px,15vw,220px);transform:translate(-50%,-50%) rotate(-12deg) scale(1.6);opacity:0;transition:transform .45s cubic-bezier(.3,1.6,.5,1) 1.1s,opacity .15s 1.1s;color:var(--antraciet)}
.aan .c-stempel{transform:translate(-50%,-50%) rotate(-12deg) scale(1);opacity:1}
.c-stempel svg{display:block;width:100%;overflow:visible}
.c-stempel .schijf{fill:var(--geel)}
.c-stempel .ring{fill:none;stroke:var(--antraciet);stroke-width:7;stroke-linecap:round}
.c-stempel .draai{transform-origin:300px 300px;animation:draai 24s linear infinite}
.c-stempel text{font:800 50px/1 var(--sans);letter-spacing:.07em;fill:var(--antraciet)}
.c-stempel .pijl{fill:none;stroke:var(--antraciet);stroke-width:26;stroke-linecap:round;stroke-linejoin:round;transition:transform .3s}
.c-stempel:hover .pijl{transform:translate(14px,-14px)}
.c-stempel:hover .draai{animation-duration:8s}
.c-stempel:focus-visible{outline:3px solid var(--mint);outline-offset:8px;border-radius:50%}
@keyframes draai{to{transform:rotate(360deg)}}
.c-kaart{margin-top:44px;opacity:0;transition:opacity .8s 1.3s}
.aan .c-kaart{opacity:1}
.c-voet{position:absolute;z-index:2;left:var(--g);right:var(--g);bottom:24px;display:flex;justify-content:space-between;gap:16px;font-size:15px;font-weight:600}
.c-voet a{color:#fff}

@media (max-width:1000px){
  .c-stempel{left:auto;right:var(--g);top:auto;bottom:-10px;transform:rotate(-12deg) scale(1.6)}
  .aan .c-stempel{transform:rotate(-12deg) scale(1)}
}
@media (max-width:800px){
  .scene{height:calc(100svh - var(--nav-h,64px));min-height:560px}
  .a-balk{flex-direction:column;gap:6px;font-size:14px;padding:16px 20px}
  .a-tekst{top:auto;bottom:40px;transform:none;left:20px;right:20px}
  .hk-a .scene::after{background:linear-gradient(180deg,rgba(14,15,17,.55),rgba(14,15,17,.85))}
  .hk-a h1{font-size:17vw}
  .a-zin{font-size:17px;margin:20px 0 24px}
  .knoppen .knop{flex:1 1 0;padding:0 16px}
  .scene:has(.b-onder){height:calc(100svh - var(--nav-h,64px) - 86px)}
  .b-onder{flex-direction:column-reverse;align-items:stretch;gap:12px}
  .b-zij{padding-bottom:0;gap:10px;flex:none}
  .b-zij .knoppen{display:none}
  .b-merk{width:100%}
  .b-balk{display:flex;gap:10px;padding:16px 20px;background:#121315}
  .b-balk .knop{flex:1}
  .knop-donker{background:#fff;color:var(--antraciet)}
  .hk-c h1{font-size:13.6vw}
  .c-midden{place-content:center;padding-bottom:80px}
  .c-stempel{width:150px;right:20px;bottom:104px}
  .c-voet{flex-direction:column;gap:6px;left:20px;bottom:18px}
}
@media (prefers-reduced-motion:reduce){
  .hk-foto,.regel > span,.b-merk,.b-zij > *,.c-stempel,.c-kaart,.uit{transition:none!important;transform:none;opacity:1;clip-path:none}
  .c-stempel{transform:rotate(-12deg)}
  @media (min-width:1001px){.c-stempel{transform:translate(-50%,-50%) rotate(-12deg)}}
  .c-stempel .draai,.hk-status i{animation:none!important}
}
'''

JS = '''
(() => {
  const s = document.querySelector('[data-status]');
  if (s && s.textContent.startsWith('Nu open')) document.documentElement.classList.add('is-open');
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('aan'); io.unobserve(e.target); }
  }), {threshold: .35});
  document.querySelectorAll('.hk').forEach(h => io.observe(h));
})();
'''


def label(nr, naam, bron):
    return f'<div class="hk-label"><b>{nr}</b><span>{naam}, naar {bron}</span><a href="heros.html#h{nr}">Schets bekijken</a></div>'


def pagina():
    return f'''<!DOCTYPE html>
<html lang="nl-BE">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Drie hero's voor De Ketel</title>
<meta name="robots" content="noindex">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/css/site.css">
<style>{CSS}</style>
<script src="assets/js/site.js" defer></script>
<script defer>document.addEventListener('DOMContentLoaded',()=>setTimeout(()=>{{{JS}}},0))</script>
</head>
<body>
{label("04", "De uren in de kop", "Sunbeam Bagels")}
{A}
{label("02", "De naam als bodemlijn", "Burger &amp; Beyond")}
{B}
{label("06", "Het stempel als bestelknop", "Thunderbuns")}
{C}
</body>
</html>
'''


if __name__ == "__main__":
    (ROOT / "heros-keuze.html").write_text(pagina())
    print("gebouwd:", ROOT / "heros-keuze.html")
