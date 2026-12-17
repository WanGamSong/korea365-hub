#!/usr/bin/env python3
"""무료 PDF 미리보기 페이지 + 목록 썸네일 생성.

assets/preview/{id}-{n}.jpg  →  preview/{id}.html
assets/preview/{id}-1.jpg    →  assets/thumbs/{id}.jpg

사용: python3 build_previews.py
"""
import pathlib
import glob

import pymupdf
from PIL import Image

BASE = pathlib.Path(__file__).resolve().parent
PREVIEW = BASE / "assets" / "preview"
THUMBS = BASE / "assets" / "thumbs"
OUT = BASE / "preview"
PDF = BASE / "assets" / "pdfs"

DOCS = [
    {
        "id": "01-airport-checklist",
        "no": "01",
        "cat": "출국",
        "title": "출국 전 3분 짐싸기 체크리스트",
        "lead": "보조배터리·액체류·기내 보관 — 공항에서 버려지는 3가지를 2025년 3월 표준안 기준으로 정리했습니다.",
        "file": "wgsong.pro-출국-짐싸기-체크리스트.pdf",
    },
    {
        "id": "02-winter-family-korea",
        "no": "02",
        "cat": "겨울",
        "title": "겨울, 아이랑 어디 가지",
        "lead": "온천 3곳 · 초등 스키장 3곳 · 기차 눈꽃 3곳. 가격과 운영 조건까지 같은 기준으로 비교했습니다.",
        "file": "wgsong.pro-겨울-아이랑-국내여행.pdf",
    },
    {
        "id": "03-italy-9days-guide",
        "no": "03",
        "cat": "이탈리아",
        "title": "로맨틱 이탈리아 9일",
        "lead": "2월 출발 7박 9일 — 핵심 동선, 항공·가격·포함 내역, 2월 준비물과 현지 경비.",
        "file": "wgsong.pro-이탈리아-9일-가이드.pdf",
    },
    {
        "id": "04-cancel-ticket-timing",
        "no": "04",
        "cat": "연말",
        "title": "연말 KTX·숙소 취소표 타이밍",
        "lead": "결제기한 10분 · 주말 3시간 전 · 연말 반환 폭증 — 매진이어도 잡는 세 가지 순간.",
        "file": "wgsong.pro-취소표-타이밍.pdf",
    },
    {
        "id": "05-taxfree-refund",
        "no": "05",
        "cat": "쇼핑",
        "title": "일본·유럽 면세 환급 체크리스트",
        "lead": "공항 동선 4단계 · 나라별 최소 구매액 · 환급금을 날리는 3가지 실수 · 출국 전 체크리스트.",
        "file": "wgsong.pro-면세환급-체크리스트.pdf",
    },
]

TPL = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title} 미리보기 | wgsong.pro 무료 PDF {no}</title>
<meta name="description" content="{lead}">
<meta name="theme-color" content="#FBF8F3">
<meta name="robots" content="noindex">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%23D2592A'/%3E%3Ctext x='32' y='45' font-family='Helvetica,Arial,sans-serif' font-size='34' font-weight='bold' fill='%23fff' text-anchor='middle'%3EK%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<style>
  :root{{--bg:#FBF8F3;--ink:#1C1A17;--ink2:#57534A;--muted:#7D766A;--line:#EEE7DB;--accent:#D2592A;--accent-deep:#B44A20;--accent-soft:#FBEEE4}}
  *{{box-sizing:border-box}}
  body{{
    margin:0;color:var(--ink);background:linear-gradient(180deg,#FDFAF5 0%,var(--bg) 26%,var(--bg) 100%);
    font-family:"Pretendard Variable",Pretendard,-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Malgun Gothic",system-ui,sans-serif;
    font-size:15px;line-height:1.5;letter-spacing:-0.01em;word-break:keep-all;-webkit-font-smoothing:antialiased;
  }}
  a{{color:inherit}}
  .bar{{
    position:sticky;top:0;z-index:20;display:flex;align-items:center;justify-content:space-between;gap:10px;
    padding:11px max(14px,env(safe-area-inset-left)) 11px max(14px,env(safe-area-inset-right));
    background:rgba(253,250,245,.94);border-bottom:1px solid rgba(232,223,208,.8);
    -webkit-backdrop-filter:saturate(150%) blur(8px);backdrop-filter:saturate(150%) blur(8px);
  }}
  .brand{{display:flex;align-items:center;gap:8px;text-decoration:none}}
  .mark{{width:30px;height:30px;border-radius:9px;background:linear-gradient(148deg,#F2A463,#D2592A 58%,#B0441C);display:grid;place-items:center}}
  .mark svg{{width:17px;height:17px}}
  .wm{{font-size:16px;font-weight:800;letter-spacing:-0.05em}}
  .wm em{{font-style:normal;color:var(--accent)}}
  .bar .no{{font-size:10px;font-weight:700;color:var(--accent-deep);background:var(--accent-soft);border:1px solid #F0D8C4;border-radius:999px;padding:3px 9px}}
  .head{{max-width:760px;margin:0 auto;padding:22px 16px 8px}}
  .cat{{display:inline-block;font-size:10px;font-weight:800;letter-spacing:.14em;color:var(--accent)}}
  h1{{margin:7px 0 0;font-size:24px;font-weight:800;letter-spacing:-0.045em;line-height:1.28}}
  .lead{{margin:9px 0 0;font-size:13px;color:var(--ink2);line-height:1.6}}
  .meta{{margin:10px 0 0;font-size:11.5px;color:var(--muted)}}
  .cta{{display:flex;gap:8px;margin:16px 0 0}}
  .btn{{flex:1 1 0;display:flex;align-items:center;justify-content:center;min-height:46px;border-radius:12px;text-decoration:none;font-size:13.5px;font-weight:750;letter-spacing:-0.02em}}
  .btn.solid{{background:var(--accent);color:#fff;box-shadow:0 10px 20px -12px rgba(210,89,42,.85)}}
  .btn.ghost{{background:#fff;border:1px solid #E4DACA;color:#6B6458}}
  .pages{{max-width:760px;margin:0 auto;padding:18px 16px 0}}
  .page{{margin:0 0 14px;border-radius:10px;overflow:hidden;border:1px solid #E9DFCF;box-shadow:0 10px 26px -20px rgba(38,30,20,.45);background:#fff}}
  .page img{{display:block;width:100%;height:auto}}
  .page .pn{{display:block;padding:5px 10px;font-size:10px;color:#A79E8E;text-align:right;border-top:1px solid #F1E9DD}}
  .bottom{{max-width:760px;margin:0 auto;padding:6px 16px calc(38px + env(safe-area-inset-bottom))}}
  .box{{margin-top:10px;padding:16px;border-radius:16px;background:#fff;border:1px solid var(--line);text-align:center}}
  .box h2{{margin:0;font-size:15px;font-weight:800;letter-spacing:-0.03em}}
  .box p{{margin:6px 0 0;font-size:12px;color:var(--muted);line-height:1.6}}
  .box .btn{{margin-top:12px}}
  .back{{display:inline-block;margin-top:14px;font-size:12px;color:#8B8374;text-decoration:none}}
  .fine{{margin:18px 0 0;font-size:10px;color:#B0A798;text-align:center;line-height:1.6}}
</style>
</head>
<body>
<div class="bar">
  <a class="brand" href="../index.html">
    <span class="mark"><svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M20.4 3.6 3.7 10.3c-.72.29-.68 1.33.06 1.56l5.4 1.68 1.62 5.36c.22.73 1.24.8 1.56.11L20.4 3.6Z" fill="#fff"/></svg></span>
    <span class="wm">Korea<em>365</em></span>
  </a>
  <span class="no">무료 PDF {no}</span>
</div>

<div class="head">
  <span class="cat">{cat} · 미리보기</span>
  <h1>{title}</h1>
  <p class="lead">{lead}</p>
  <p class="meta">총 {npages}쪽 · A4 · 2026년 12월 기준</p>
  <div class="cta">
    <a class="btn solid" href="../assets/pdfs/{pid}.pdf" download="{file}">PDF 다운로드</a>
    <a class="btn ghost" href="../index.html">목록으로</a>
  </div>
</div>

<div class="pages">
{pages}
</div>

<div class="bottom">
  <div class="box">
    <h2>휴대폰에 저장해 두세요</h2>
    <p>다운로드한 PDF는 '파일' 앱에서 열립니다. 여행 전날·공항에서 바로 꺼내 보세요.</p>
    <a class="btn solid" href="../assets/pdfs/{pid}.pdf" download="{file}">PDF 다운로드 ({size}MB)</a>
  </div>
  <a class="back" href="../index.html">← 무료 PDF 5종 전체 보기</a>
  <p class="fine">wgsong.pro · 국내·해외 여행 · 숙소 · 실전 꿀팁 비교 · @wgsong.pro</p>
</div>
</body>
</html>
"""


def main():
    THUMBS.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    for doc in DOCS:
        imgs = sorted(glob.glob(str(PREVIEW / f"{doc['id']}-*.jpg")),
                      key=lambda p: int(p.rsplit("-", 1)[1].split(".")[0]))
        if not imgs:
            print(f"! 미리보기 이미지 없음: {doc['id']}")
            continue

        # 썸네일
        th = Image.open(imgs[0])
        w = 480
        th = th.resize((w, round(th.size[1] * w / th.size[0])), Image.LANCZOS)
        th.convert("RGB").save(THUMBS / f"{doc['id']}.jpg", "JPEG", quality=82, optimize=True, progressive=True)

        # 쪽 이미지 블록
        blocks = []
        for i, p in enumerate(imgs, start=1):
            blocks.append(
                f'  <div class="page"><img src="../assets/preview/{doc["id"]}-{i}.jpg" '
                f'alt="{doc["title"]} {i}쪽" loading="{"eager" if i == 1 else "lazy"}" '
                f'width="1091" height="1544"><span class="pn">{doc["no"]} · {i} / {len(imgs)}</span></div>'
            )

        size = round((PDF / f"{doc['id']}.pdf").stat().st_size / 1024 / 1024, 1)
        html = TPL.format(
            title=doc["title"], no=doc["no"], cat=doc["cat"], lead=doc["lead"],
            pid=doc["id"], file=doc["file"], npages=len(imgs), size=size,
            pages="\n".join(blocks),
        )
        (OUT / f"{doc['id']}.html").write_text(html, encoding="utf-8")
        print(f"✓ preview/{doc['id']}.html  ({len(imgs)}쪽, {size}MB)")


if __name__ == "__main__":
    main()
