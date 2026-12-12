"""wgsong.pro 허브 미리보기 캡처 (로컬 chromium에 필요한 라이브러리는 .cache/chlibs 사용).

    export LD_LIBRARY_PATH=/workspace/.cache/chlibs/usr/lib/x86_64-linux-gnu
    python3 hub/korea365/.shot.py
"""
import asyncio, pathlib
from playwright.async_api import async_playwright

DIR = pathlib.Path("hub/korea365").resolve()
CHK = DIR / "check"
CHK.mkdir(exist_ok=True)


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()

        # OG 커버 1200x630
        page = await b.new_page(viewport={"width": 1200, "height": 630}, device_scale_factor=1)
        await page.goto((DIR / "og.html").as_uri())
        await page.wait_for_timeout(1500)
        await page.screenshot(path=str(DIR / "og-cover.png"))
        await page.close()

        # 데스크톱(가운데 프레임) 확인
        page = await b.new_page(viewport={"width": 1280, "height": 900}, device_scale_factor=1)
        await page.goto((DIR / "index.html").as_uri())
        await page.wait_for_timeout(1200)
        await page.screenshot(path=str(CHK / "check-desktop.png"), full_page=True)
        await page.close()

        # 모바일 390 / 430
        for w, h, name in [(390, 844, "preview-mobile.png"), (430, 932, "preview-mobile-430.png")]:
            page = await b.new_page(viewport={"width": w, "height": h}, device_scale_factor=2)
            await page.goto((DIR / "index.html").as_uri())
            await page.wait_for_timeout(1200)
            await page.screenshot(path=str(DIR / name), full_page=True)
            await page.screenshot(path=str(CHK / f"check-fold-{w}.png"))
            await page.close()

        # 스크롤 상태(상단 고정 문구) 확인
        page = await b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
        await page.goto((DIR / "index.html").as_uri())
        await page.wait_for_timeout(900)
        await page.mouse.wheel(0, 700)
        await page.wait_for_timeout(500)
        await page.screenshot(path=str(CHK / "check-scrolled.png"))
        await page.close()

        # 작은 화면 오버플로 확인
        for w in (320, 360):
            page = await b.new_page(viewport={"width": w, "height": 800})
            await page.goto((DIR / "index.html").as_uri())
            await page.wait_for_timeout(600)
            ov = await page.evaluate(
                "({sw:document.documentElement.scrollWidth, cw:document.documentElement.clientWidth})"
            )
            print(f"{w}px 오버플로:", "없음" if ov["sw"] <= ov["cw"] else ov)
            if w == 320:
                await page.screenshot(path=str(CHK / "check-320.png"), full_page=True)
            await page.close()

        await b.close()


asyncio.run(main())
