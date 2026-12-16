"""Schermafdrukken van site-v3 op 390 en 1440 px.

python3 design/site-v3/_build/shots.py [pagina ...]
Verwacht een server op http://localhost:8140 die de projectmap serveert.
Status vast op woensdag 16-12-2026 12:30 (?nu=), zodat de schermen vergelijkbaar zijn.
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE = "http://localhost:8140/design/site-v3/"
OUT = Path(__file__).resolve().parents[1] / "_shots"
PAGES = {"home": "", "menu": "menu/", "praktisch": "praktisch/", "allergenen": "allergenen/",
         "privacy": "privacy/", "404": "404.html"}
NU = "?nu=2026-12-16T12:30"


def run(names):
    OUT.mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        for w, h, mobile in ((390, 844, True), (1440, 900, False)):
            ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=2 if mobile else 1,
                                is_mobile=mobile, has_touch=mobile)
            pg = ctx.new_page()
            errs = []
            pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            pg.on("pageerror", lambda e: errs.append(str(e)))
            for name in names:
                pg.goto(BASE + PAGES[name] + NU, wait_until="networkidle")
                pg.add_style_tag(content="html{scroll-behavior:auto!important}")
                pg.wait_for_timeout(1600)
                pg.screenshot(path=str(OUT / f"{name}-{w}-eerste-scherm.png"))
                # scrol door de pagina zodat onthullingen afgaan
                H = pg.evaluate("document.body.scrollHeight")
                y = 0
                while y < H:
                    pg.evaluate(f"window.scrollTo(0,{y})")
                    pg.wait_for_timeout(120)
                    y += h // 2
                pg.wait_for_timeout(1300)
                pg.evaluate("window.scrollTo(0,0)")
                pg.wait_for_timeout(400)
                pg.screenshot(path=str(OUT / f"{name}-{w}.png"), full_page=True)
                ov = pg.evaluate("document.documentElement.scrollWidth > window.innerWidth")
                print(name, w, "overflow-x" if ov else "", errs)
                errs.clear()
            ctx.close()
        b.close()


if __name__ == "__main__":
    run(sys.argv[1:] or list(PAGES))
