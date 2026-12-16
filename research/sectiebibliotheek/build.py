#!/usr/bin/env python3
"""Compile data/*.json into index.html (filterable section library). Run: python3 -I build.py"""
import json, html
from pathlib import Path

here = Path(__file__).resolve().parent
ORDER = ["HEADER", "HERO", "USP", "PRODUCT", "MENU", "STORY", "GALLERY", "REVIEW", "INFO", "ALLERGEN", "FAQ", "CTA", "MOBILEBAR", "FOOTER"]
LABEL = {"HEADER": "Header / navigatie", "HERO": "Hero", "USP": "USP's", "PRODUCT": "Specialiteiten", "MENU": "Menukaart",
         "STORY": "Over ons / verhaal", "GALLERY": "Foto's / galerij", "REVIEW": "Reviews / bewijs", "INFO": "Praktisch / uren / locatie",
         "ALLERGEN": "Allergenen / dieet", "FAQ": "FAQ", "CTA": "Afsluitende CTA", "MOBILEBAR": "Mobiele actiebalk", "FOOTER": "Footer"}

items = []
for f in sorted((here / "data").glob("*.json")):
    try:
        items += json.loads(f.read_text(encoding="utf-8"))
    except Exception as e:
        print("SKIP", f.name, e)
types = [t for t in ORDER if any(i.get("type") == t for i in items)] + sorted({i.get("type") for i in items} - set(ORDER))
items.sort(key=lambda i: (types.index(i.get("type")), i.get("id", "")))

esc = lambda s: html.escape(str(s or ""))
cards = []
for i in items:
    imgs = "".join(f'<img loading="lazy" src="{esc(p)}" alt="{esc(i.get("id"))} {"mobiel" if p.endswith("-m.jpg") else "desktop"}" class="{"m" if p.endswith("-m.jpg") else "d"}">'
                   for p in i.get("images", []) if (here / p).exists())
    tags = i.get("tags", [])
    top = "topkeuze" in tags
    works = "".join(f"<li>{esc(w)}</li>" for w in i.get("what_works", []))
    award = f'<a href="{esc(i["award_url"])}" target="_blank" rel="noopener">{esc(i.get("platform"))}</a>' if i.get("award_url") else esc(i.get("platform"))
    fit = int(i.get("fit_ketel") or 0)
    cards.append(f'''<article class="card{' top' if top else ''}" data-type="{esc(i.get('type'))}" data-fit="{fit}" data-top="{int(top)}" data-text="{esc(' '.join([str(i.get(k, '')) for k in ('id', 'name', 'site', 'industry', 'fit_why', 'adapt')] + tags).lower())}">
<div class="shots">{imgs or '<div class="noimg">geen beeld</div>'}</div>
<div class="meta"><div class="idrow"><span class="id">{esc(i.get('id'))}</span>{'<span class="badge">topkeuze</span>' if top else ''}{'<span class="badge c">concept</span>' if i.get('concept') else ''}<span class="fit" title="Past bij De Ketel">{'●' * fit}{'○' * (5 - fit)}</span></div>
<h3>{esc(i.get('name'))}</h3>
<p class="src"><a href="{esc(i.get('url'))}" target="_blank" rel="noopener">{esc(i.get('site'))}</a> · {esc(i.get('industry'))} · {award}</p>
<details><summary>Waarom goed · hoe toepassen</summary>
<h4>Wat werkt</h4><ul>{works}</ul>
<h4>Past bij De Ketel</h4><p>{esc(i.get('fit_why'))}</p>
<h4>Zo voor De Ketel</h4><p>{esc(i.get('adapt'))}</p>
<h4>Opgelet</h4><p>{esc(i.get('watch_out'))}</p>
<p class="tags">{' '.join(f'<span>{esc(t)}</span>' for t in tags)}</p></details></div></article>''')

counts = {t: sum(1 for i in items if i.get("type") == t) for t in types}
btns = '<button class="on" data-f="ALL">Alles <b>' + str(len(items)) + '</b></button>' + "".join(
    f'<button data-f="{t}">{esc(LABEL.get(t, t))} <b>{counts[t]}</b></button>' for t in types)

page = f'''<!DOCTYPE html><html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Sectiebibliotheek · Frituur De Ketel</title><style>
*{{box-sizing:border-box}}body{{margin:0;font:14px/1.5 system-ui,sans-serif;color:#111;background:#f4f3ef}}
header{{padding:28px 28px 10px}}h1{{margin:0;font-size:28px}}header p{{margin:6px 0 0;color:#555;max-width:900px}}
.bar{{position:sticky;top:0;z-index:5;background:#f4f3efee;backdrop-filter:blur(6px);padding:10px 28px;border-bottom:1px solid #ddd;display:flex;flex-wrap:wrap;gap:6px;align-items:center}}
.bar button{{border:1px solid #ccc;background:#fff;border-radius:4px;padding:6px 10px;font:inherit;cursor:pointer}}.bar button b{{color:#888;font-weight:500}}
.bar button.on{{background:#111;color:#fff;border-color:#111}}.bar button.on b{{color:#bbb}}
.bar input[type=search]{{padding:6px 10px;border:1px solid #ccc;border-radius:4px;font:inherit;min-width:200px}}.bar label{{display:flex;gap:4px;align-items:center;margin-left:8px}}
main{{padding:20px 28px 80px;display:grid;grid-template-columns:repeat(auto-fill,minmax(420px,1fr));gap:20px}}
.card{{background:#fff;border:1px solid #ddd;border-radius:8px;overflow:hidden;display:flex;flex-direction:column}}.card.top{{outline:2px solid #111}}.card[hidden]{{display:none}}
.shots{{display:flex;gap:6px;background:#e9e7e1;padding:8px;align-items:flex-start;max-height:420px;overflow:hidden}}
.shots img{{display:block;cursor:zoom-in;border-radius:3px;object-fit:cover;object-position:top}}.shots img.d{{flex:3;min-width:0;max-height:400px}}.shots img.m{{flex:1;min-width:0;max-height:400px}}
.noimg{{padding:40px;color:#999}}.meta{{padding:12px 14px 14px}}.idrow{{display:flex;gap:6px;align-items:center}}
.id{{font:600 13px ui-monospace,monospace;background:#111;color:#fff;padding:2px 7px;border-radius:3px}}
.badge{{font-size:11px;border:1px solid #111;padding:1px 6px;border-radius:3px}}.badge.c{{border-color:#999;color:#666}}.fit{{margin-left:auto;letter-spacing:2px}}
h3{{margin:8px 0 2px;font-size:17px}}.src{{margin:0;color:#555;font-size:13px}}a{{color:#0b57d0}}
details{{margin-top:8px}}summary{{cursor:pointer;font-weight:600}}h4{{margin:10px 0 2px;font-size:13px}}details p,details ul{{margin:0}}details ul{{padding-left:18px}}
.tags span{{display:inline-block;font-size:11px;color:#555;background:#f1f1f1;padding:1px 6px;border-radius:3px;margin:6px 4px 0 0}}
#lb{{position:fixed;inset:0;background:#000d;display:none;align-items:flex-start;justify-content:center;overflow:auto;z-index:10;padding:30px}}#lb img{{max-width:min(1600px,95vw)}}#lb.on{{display:flex}}
@media(max-width:600px){{main{{grid-template-columns:1fr;padding:12px}}header,.bar{{padding-left:12px;padding-right:12px}}}}
</style></head><body>
<header><h1>Sectiebibliotheek · Frituur De Ketel</h1>
<p>Echte secties van sterke sites (alle sectoren), per soort. Elke sectie heeft een vaste ID (bv. HERO-03): gebruik die in feedback en bij het bouwen. ● = hoe goed het bij De Ketel past (1–5). Zwarte rand = topkeuze van de onderzoeker. Klik op een beeld om te vergroten.</p></header>
<div class="bar">{btns}<input type="search" id="q" placeholder="Zoek (site, sector, tag…)"><label><input type="checkbox" id="top"> enkel topkeuzes</label><label><input type="checkbox" id="fit4"> past ≥ 4</label></div>
<main>{''.join(cards)}</main><div id="lb"><img alt=""></div>
<script>
let f='ALL';const cs=[...document.querySelectorAll('.card')],q=document.getElementById('q'),top_=document.getElementById('top'),fit4=document.getElementById('fit4');
function run(){{const s=q.value.toLowerCase();cs.forEach(c=>{{c.hidden=!((f==='ALL'||c.dataset.type===f)&&(!s||c.dataset.text.includes(s))&&(!top_.checked||c.dataset.top==='1')&&(!fit4.checked||+c.dataset.fit>=4))}})}}
document.querySelectorAll('.bar button').forEach(b=>b.onclick=()=>{{document.querySelectorAll('.bar button').forEach(x=>x.classList.remove('on'));b.classList.add('on');f=b.dataset.f;run();history.replaceState(null,'','#'+f)}});
[q,top_,fit4].forEach(e=>e.oninput=run);const h=location.hash.slice(1);if(h){{const b=document.querySelector(`.bar button[data-f="${{h}}"]`);b&&b.click()}}
const lb=document.getElementById('lb');document.querySelectorAll('.shots img').forEach(i=>i.onclick=()=>{{lb.firstChild.src=i.src;lb.classList.add('on')}});lb.onclick=()=>lb.classList.remove('on');
document.onkeydown=e=>{{if(e.key==='Escape')lb.classList.remove('on')}};
</script></body></html>'''
(here / "index.html").write_text(page, encoding="utf-8")
print(f"ok: {len(items)} secties, types: {counts}")
