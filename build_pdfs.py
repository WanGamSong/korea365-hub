#!/usr/bin/env python3
"""wgsong.pro 무료 PDF 4종 빌드 스크립트.

pdf-src/*.html  →  assets/pdfs/*.pdf  (A4, Chromium 인쇄)
                →  assets/preview/*.jpg (쪽별 미리보기 이미지)

사용:
    python3 build_pdfs.py               # 4종 모두 빌드
    python3 build_pdfs.py 01            # 파일명에 01 이 들어간 것만
"""
import sys
import pathlib

from playwright.sync_api import sync_playwright
import fitz  # PyMuPDF

BASE = pathlib.Path(__file__).resolve().parent
SRC = BASE / "pdf-src"
PDF_DIR = BASE / "assets" / "pdfs"
PREVIEW_DIR = BASE / "assets" / "preview"

DOCS = [
    "01-airport-checklist",
    "02-winter-family-korea",
    "03-italy-9days-guide",
    "04-cancel-ticket-timing",
    "05-taxfree-refund",
    "06-customs-declaration",
]

DPI = 132          # 미리보기 해상도 (A4 폭 ≈ 1090px)
JPG_QUALITY = 84


def build(only: str | None = None):
    PDF_DIR.mkdir(parents=True, exist_ok=True)
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
    targets = [d for d in DOCS if not only or only in d]
    if not targets:
        raise SystemExit(f"빌드할 문서를 찾지 못했습니다: {only}")

    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={"width": 900, "height": 1200})
        for name in targets:
            html = SRC / f"{name}.html"
            if not html.exists():
                print(f"! 건너뜀 (원본 없음): {html}")
                continue
            page.goto(html.as_uri(), wait_until="load")
            page.emulate_media(media="print")
            page.evaluate("document.fonts.ready")
            page.wait_for_timeout(250)

            pdf_path = PDF_DIR / f"{name}.pdf"
            page.pdf(
                path=str(pdf_path),
                format="A4",
                print_background=True,
                prefer_css_page_size=True,
                margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
            )

            # 쪽별 미리보기 이미지
            doc = fitz.open(pdf_path)
            for i, pg in enumerate(doc, start=1):
                pix = pg.get_pixmap(dpi=DPI)
                out = PREVIEW_DIR / f"{name}-{i}.jpg"
                pix.pil_save(out, format="JPEG", quality=JPG_QUALITY, optimize=True)
            size_mb = pdf_path.stat().st_size / 1024 / 1024
            print(f"✓ {name}.pdf  {doc.page_count}쪽  {size_mb:.2f}MB")
            doc.close()
        browser.close()


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else None)
