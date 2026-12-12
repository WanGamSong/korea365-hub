#!/usr/bin/env python3
"""허브 페이지 육안 검수용 스크린샷 (모바일 390 · 데스크톱 1280)."""
import pathlib
from playwright.sync_api import sync_playwright

BASE = pathlib.Path(__file__).resolve().parent
URL = (BASE / "index.html").as_uri()

SHOTS = [
    ("preview-v2-mobile.png", 390, 844, 2),
    ("preview-v2-desktop.png", 1280, 900, 1),
]

with sync_playwright() as pw:
    b = pw.chromium.launch()
    for name, w, h, dsf in SHOTS:
        ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=dsf,
                            is_mobile=(w < 600), has_touch=(w < 600))
        pg = ctx.new_page()
        pg.goto(URL, wait_until="networkidle")
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(400)
        pg.screenshot(path=str(BASE / name), full_page=True)
        # 접힌 화면(첫 화면)도 따로
        fold = BASE / name.replace(".png", "-fold.png")
        pg.screenshot(path=str(fold))
        print(f"✓ {name}  ({w}×{h} @{dsf}x)")
        ctx.close()
    b.close()
