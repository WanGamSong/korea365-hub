#!/usr/bin/env python3
"""Live check for the English hub at /en/ — HTTP status, console errors, screenshots."""
import pathlib, urllib.request
from playwright.sync_api import sync_playwright

BASE = pathlib.Path(__file__).resolve().parent
URL = "https://wangamsong.github.io/korea365-hub/en/"
OUT = BASE / "verify"
OUT.mkdir(exist_ok=True)

req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(req) as r:
    print("HTTP", r.status, r.headers.get("content-type"), r.headers.get("content-length"), r.geturl())

with sync_playwright() as pw:
    b = pw.chromium.launch()

    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                        is_mobile=True, has_touch=True,
                        user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
    pg = ctx.new_page()
    failed, errors = [], []
    pg.on("requestfailed", lambda r: failed.append(f"{r.url} :: {r.failure}"))
    pg.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    pg.goto(URL, wait_until="networkidle")
    pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(800)
    print("title:", pg.title())
    print("h1:", pg.eval_on_selector("h1", "e => e.innerText"))
    print("scrollWidth/clientWidth:", pg.evaluate("[document.documentElement.scrollWidth, document.documentElement.clientWidth]"))
    print("failed requests:", failed)
    print("console errors:", errors)
    pg.screenshot(path=str(OUT / "en-live-mobile-fold.png"))
    pg.screenshot(path=str(OUT / "en-live-mobile-full.png"), full_page=True)

    ctx2 = b.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
    pg2 = ctx2.new_page()
    pg2.goto(URL, wait_until="networkidle")
    pg2.evaluate("document.fonts.ready")
    pg2.wait_for_timeout(800)
    pg2.screenshot(path=str(OUT / "en-live-desktop-fold.png"))
    b.close()
print("shots:", OUT)
