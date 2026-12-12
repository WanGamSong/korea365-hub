#!/usr/bin/env python3
"""배포된 GitHub Pages 사이트 기능 검증 + 증빙 스크린샷."""
import pathlib
from playwright.sync_api import sync_playwright

BASE = pathlib.Path(__file__).resolve().parent
URL = "https://wangamsong.github.io/korea365-hub/"
OUT = BASE / "verify"

with sync_playwright() as pw:
    b = pw.chromium.launch()

    # ── 모바일 390 ──
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                        is_mobile=True, has_touch=True, accept_downloads=True)
    pg = ctx.new_page()
    failed = []
    pg.on("requestfailed", lambda r: failed.append(f"{r.url} :: {r.failure}"))
    errors = []
    pg.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)

    pg.goto(URL, wait_until="networkidle")
    pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(600)
    print("title:", pg.title())
    pg.screenshot(path=str(OUT / "live-mobile-full.png"), full_page=True)
    pg.screenshot(path=str(OUT / "live-mobile-fold.png"))

    # 필터 동작
    pg.get_by_role("button", name="온천").click()
    pg.wait_for_timeout(400)
    visible = pg.eval_on_selector_all("#dealList .deal:not([hidden]) .title", "els => els.map(e => e.textContent.trim())")
    print("온천 필터 결과:", len(visible), visible)
    pg.locator("#deals").scroll_into_view_if_needed()
    pg.wait_for_timeout(300)
    pg.screenshot(path=str(OUT / "live-mobile-filter-onsen.png"))
    pg.get_by_role("button", name="전체").click()

    # PDF 다운로드
    with pg.expect_download() as dl_info:
        pg.get_by_role("link", name="PDF 다운로드").first.click()
    dl = dl_info.value
    saved = OUT / "download-test.pdf"
    dl.save_as(str(saved))
    print("download:", dl.suggested_filename, saved.stat().st_size, "bytes")

    # 미리보기(새 탭)
    with ctx.expect_page() as new_page_info:
        pg.get_by_role("link", name="미리보기").first.click()
    pv = new_page_info.value
    pv.wait_for_load_state("networkidle")
    pv.wait_for_timeout(600)
    print("preview title:", pv.title())
    pv.screenshot(path=str(OUT / "live-preview-mobile.png"), full_page=True)
    pv.close()

    print("failed requests:", failed)
    print("console errors:", errors)
    ctx.close()

    # ── 데스크톱 1280 ──
    ctx2 = b.new_context(viewport={"width": 1280, "height": 900})
    pg2 = ctx2.new_page()
    pg2.goto(URL, wait_until="networkidle")
    pg2.evaluate("document.fonts.ready")
    pg2.wait_for_timeout(600)
    pg2.screenshot(path=str(OUT / "live-desktop-full.png"), full_page=True)
    pg2.screenshot(path=str(OUT / "live-desktop-fold.png"))
    ctx2.close()
    b.close()
