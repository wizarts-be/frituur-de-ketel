"""Schermen van site/ op 1440 en 390. Server: python3 -m http.server 8140 in de projectmap."""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "_shots")
OUT.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    for w, h, mob in ((1440, 900, False), (390, 844, True)):
        ctx = b.new_context(viewport={"width": w, "height": h}, is_mobile=mob, has_touch=mob, device_scale_factor=1)
        pg = ctx.new_page(); errs = []
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda e: errs.append(str(e)))
        for naam, url in (("home", ""), ("privacy", "privacy/")):
            pg.goto(f"http://localhost:8140/site/{url}?nu=2026-12-17T12:30", wait_until="networkidle")
            pg.wait_for_timeout(1600)
            pg.screenshot(path=str(OUT / f"{naam}-{w}-eerste.png"))
            H = pg.evaluate("document.body.scrollHeight")
            for y in range(0, H, h // 2):
                pg.evaluate(f"scrollTo(0,{y})"); pg.wait_for_timeout(120)
            pg.wait_for_timeout(900)
            pg.evaluate("scrollTo(0,0)"); pg.wait_for_timeout(300)
            pg.screenshot(path=str(OUT / f"{naam}-{w}.png"), full_page=True)
            sw = pg.evaluate("document.documentElement.scrollWidth")
            print(naam, w, "hoogte", H, "overflow" if sw > w else "ok", errs)
