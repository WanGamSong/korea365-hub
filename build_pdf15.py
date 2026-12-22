#!/usr/bin/env python3
"""15 · 해외여행 전압·플러그 체크리스트 PDF (reportlab)."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                                Spacer, Table, TableStyle, PageBreak, NextPageTemplate)

FD = "/workspace/instagram/assets/fonts"
pdfmetrics.registerFont(TTFont("PT-B", os.path.join(FD, "Pretendard-Bold.ttf")))
pdfmetrics.registerFont(TTFont("PT-M", os.path.join(FD, "Pretendard-Medium.ttf")))
pdfmetrics.registerFont(TTFont("PT-EB", os.path.join(FD, "Pretendard-ExtraBold.ttf")))
pdfmetrics.registerFont(TTFont("PT-L", os.path.join(FD, "Pretendard-Regular.ttf")))

INK = colors.HexColor("#111A24")
INK2 = colors.HexColor("#42505F")
ACC = colors.HexColor("#1D4E7A")
LINE = colors.HexColor("#D5E1EE")
BG = colors.HexColor("#EDF3F9")

W, H = A4
M = 18 * mm
CW = W - 2 * M

S = dict(
    h1=ParagraphStyle("h1", fontName="PT-EB", fontSize=24, leading=32, textColor=INK),
    cat=ParagraphStyle("cat", fontName="PT-B", fontSize=9.5, leading=14, textColor=ACC),
    lead=ParagraphStyle("lead", fontName="PT-M", fontSize=9.4, leading=14.2, textColor=INK2),
    h2=ParagraphStyle("h2", fontName="PT-EB", fontSize=14, leading=19.5, textColor=INK),
    eb=ParagraphStyle("eb", fontName="PT-B", fontSize=8, leading=11, textColor=ACC),
    body=ParagraphStyle("body", fontName="PT-M", fontSize=9, leading=13.4, textColor=INK2),
    small=ParagraphStyle("small", fontName="PT-M", fontSize=7.6, leading=11.2, textColor=INK2),
    note=ParagraphStyle("note", fontName="PT-M", fontSize=7, leading=10.2, textColor=colors.HexColor("#6E7A87")),
    tbl=ParagraphStyle("tbl", fontName="PT-M", fontSize=8.1, leading=11.8, textColor=INK2),
    tblb=ParagraphStyle("tblb", fontName="PT-B", fontSize=8.1, leading=11.8, textColor=INK),
    num=ParagraphStyle("num", fontName="PT-EB", fontSize=12, leading=15, textColor=ACC),
)


def P(t, st="body"):
    return Paragraph(t, S[st])


def section_head(eb, title, lead=None):
    out = [Spacer(1, 3.5 * mm), P(eb, "eb"), P(title, "h2")]
    if lead:
        out += [Spacer(1, 1.5 * mm), P(lead, "lead")]
    out += [Spacer(1, 2.2 * mm)]
    return out


def grid_table(header, rows, widths):
    data = [[P(c, "tblb") for c in header]]
    for r in rows:
        data.append([P(c, "tblb" if i == 0 else "tbl") for i, c in enumerate(r)])
    t = Table(data, colWidths=widths, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BACKGROUND", (0, 0), (-1, 0), BG),
        ("LINEBELOW", (0, 0), (-1, -1), 0.5, LINE),
        ("TOPPADDING", (0, 0), (-1, -1), 3.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2),
    ]))
    return t


def callout(label, text):
    inner = [P(f'<font color="#1D4E7A"><b>{label}</b></font>  ' + text, "body")]
    t = Table([[inner]], colWidths=[CW], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), BG),
        ("BOX", (0, 0), (-1, -1), 0.4, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 6.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6.5),
    ]))
    return t


def checklist(items):
    rows = [[P("□", "tblb"), P(t, "tbl")] for t in items]
    t = Table(rows, colWidths=[7 * mm, CW - 7 * mm], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.8),
        ("TOPPADDING", (0, 0), (-1, -1), 2.8),
        ("LINEBELOW", (0, 0), (-1, -2), 0.4, colors.HexColor("#E3EBF4")),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
    ]))
    return t


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("PT-B", 8)
    canvas.setFillColor(INK2)
    canvas.drawString(M, H - 12 * mm, "wgsong.pro")
    canvas.setFont("PT-M", 7.4)
    canvas.setFillColor(colors.HexColor("#7B8794"))
    canvas.drawRightString(W - M, H - 12 * mm, "해외여행 전압·플러그 체크리스트 · 2026.12")
    canvas.setStrokeColor(LINE)
    canvas.setLineWidth(0.5)
    canvas.line(M, H - 14 * mm, W - M, H - 14 * mm)
    canvas.line(M, 14 * mm, W - M, 14 * mm)
    canvas.setFont("PT-M", 6.8)
    canvas.drawString(M, 10 * mm, "무료 배포용 · wgsong.pro | 국내·해외 여행 · 숙소 · 실전 꿀팁 비교 · @wgsong.pro")
    canvas.drawRightString(W - M, 10 * mm, f"{doc.page} / 3")
    canvas.restoreState()


def cover(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(colors.HexColor("#101B27"))
    canvas.rect(0, H - 96 * mm, W, 96 * mm, stroke=0, fill=1)
    canvas.setFillColor(colors.HexColor("#8FC1EC"))
    canvas.setFont("PT-EB", 8.4)
    canvas.drawString(M, H - 22 * mm, "W G S O N G . P R O   ·   F R E E   P D F   1 5")
    canvas.setFillColor(colors.white)
    canvas.setFont("PT-M", 10)
    canvas.drawString(M, H - 33 * mm, "해외여행 전압·플러그 — 어댑터 vs 변압기")
    for i, (big, small) in enumerate([("220V", "한국 기준 전압"),
                                      ("100V", "일본 전국 (동 50·서 60Hz)"),
                                      ("1/5", "220V 1600W → 100V 331W")]):
        x = M + i * (CW / 3)
        canvas.setFillColor(colors.HexColor("#A8D2F5"))
        canvas.setFont("PT-EB", 13)
        canvas.drawString(x, H - 74 * mm, big)
        canvas.setFillColor(colors.HexColor("#B9C7D6"))
        canvas.setFont("PT-M", 7.8)
        canvas.drawString(x, H - 80 * mm, small)
    canvas.setStrokeColor(colors.HexColor("#2C3B4C"))
    canvas.setLineWidth(0.6)
    canvas.line(M, 14 * mm, W - M, 14 * mm)
    canvas.setFont("PT-M", 6.8)
    canvas.setFillColor(colors.HexColor("#7B8794"))
    canvas.drawString(M, 10 * mm, "무료 배포용 · wgsong.pro | 국내·해외 여행 · 숙소 · 실전 꿀팁 비교 · @wgsong.pro")
    canvas.drawRightString(W - M, 10 * mm, "1 / 3")
    canvas.restoreState()


def build(out="assets/pdfs/15-voltage-plug-check.pdf"):
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=M, rightMargin=M,
                          topMargin=20 * mm, bottomMargin=18 * mm,
                          title="해외여행 전압·플러그 체크리스트 | wgsong.pro",
                          author="wgsong.pro")
    frame1 = Frame(M, 18 * mm, CW, H - 18 * mm - 104 * mm, id="f1",
                   leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    frame_n = Frame(M, 18 * mm, CW, H - 38 * mm, id="fn",
                    leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([
        PageTemplate(id="cover", frames=[frame1], onPage=cover),
        PageTemplate(id="body", frames=[frame_n], onPage=header_footer),
    ])

    st = []
    # ── 1쪽 · 나라별 전압·플러그
    st += [Spacer(1, 2 * mm),
           P("2026년 12월 22일 기준 · JNTO 플러그·전기 안내 · IEC 플러그 규격 확인", "cat"),
           Spacer(1, 2 * mm),
           P("해외여행 전압·플러그<br/>어디까지 어댑터만 쓰면 되나", "h1"),
           Spacer(1, 3 * mm),
           P("일본 호텔에서 한국 드라이어를 꽂으면 출력이 5분의 1입니다. 돼지코(어댑터)는 꽂는 모양만 바꾸고 "
             "전압은 바꾸지 않기 때문입니다. 나라별 전압·플러그와 어댑터·변압기 판정 기준을 정리했습니다.", "lead"),
           Spacer(1, 1.5 * mm)]
    st += section_head("01 · 나라별 전압·주파수·플러그 — 한 표", "가는 나라의 전압과 콘센트 모양",
                       "한국은 220V·60Hz, 둥근 C/F형입니다. 같은 220~230V라도 플러그 모양이 다르면 어댑터가 필요합니다.")
    st += [grid_table(["국가·지역", "전압 (주파수)", "플러그 타입", "한국 플러그", "준비물"], [
        ("한국", "220V · 60Hz", "C / F (둥근 2핀)", "기준", "—"),
        ("일본", "<b>100V</b> (동 50Hz · 서 60Hz)", "A / B (납작 2핀)", "안 맞음", "<b>A형 어댑터</b> · 220V 전용 열기기 주의"),
        ("미국·괌·사이판", "120V · 60Hz", "A / B", "안 맞음", "A형 어댑터"),
        ("대만", "110V · 60Hz", "A / B", "안 맞음", "A형 어댑터"),
        ("유럽 (독일·프랑스·이탈리아·스페인)", "230V · 50Hz", "C / F", "그대로 맞음", "전압 OK · 어댑터·변압기 불필요"),
        ("영국·홍콩·싱가포르", "230V · 50Hz", "G (3핀)", "안 맞음", "<b>G형 어댑터</b>"),
        ("호주·뉴질랜드", "230V · 50Hz", "I", "안 맞음", "<b>I형 어댑터</b>"),
        ("태국·베트남", "220V · 50Hz", "A·B·C / A·C·G", "대체로 맞음", "A형 콘센트도 있어 멀티어댑터 권장"),
        ("중국", "220V · 50Hz", "A / C / I", "일부", "I형·A형 어댑터"),
    ], [30 * mm, 27 * mm, 25 * mm, 16 * mm, (CW - 98 * mm)]),
           Spacer(1, 3.5 * mm),
           callout("핵심", "어댑터(돼지코)는 <b>플러그 모양만</b> 바꾸고 <b>전압은 바꾸지 않습니다</b>. 전압이 다른 나라에서는 "
                   "기기 라벨의 <b>INPUT 100-240V</b> 표기(프리볼트)를 먼저 확인하세요. 프리볼트면 어댑터만으로 충분하고, "
                   "220V 전용 열기기는 어댑터로 해결되지 않습니다."),
           Spacer(1, 1.2 * mm),
           P("근거: JNTO 「일본의 전기 콘센트」(전국 100V·동부 50Hz·서부 60Hz), IEC 플러그 타입(A~N), 각국 전원 규격 대조표(2026-12-22 확인). 숙소·시설별 예외는 방문 도시 안내 확인.", "note")]

    # ── 2쪽 · 기기 라벨 읽는 법
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">02 · 기기 라벨 읽는 법 — 어댑터 vs 변압기</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("INPUT 라벨 하나로 결정 — 출력은 전압의 제곱에 비례", "h2"),
           Spacer(1, 1.6 * mm),
           P("충전기·노트북은 대부분 프리볼트라 어댑터만 있으면 됩니다. 반대로 드라이어·고데기·전기포트처럼 "
             "열을 내는 기기는 220V 단일 전압이 대부분이라, 전압이 낮은 나라에서는 출력이 크게 떨어집니다.", "lead"),
           Spacer(1, 3 * mm),
           grid_table(["기기 라벨", "예", "100~120V 국가 (일본·미국 등)", "220V 국가 (한국·유럽)"], [
               ("<b>INPUT 100-240V</b><br/>50/60Hz", "폰·태블릿·노트북·카메라 충전기, 전동면도기", "어댑터만 있으면 OK", "그대로 사용 OK"),
               ("<b>INPUT 220V only</b><br/>(60Hz 등 단일 표기)", "한국 정식 드라이어·고데기·전기포트·매직기·다리미", "어댑터로는 출력 저하·미작동 — 변압기 필요", "그대로 사용"),
               ("<b>INPUT 110~120V only</b>", "미국·일본에서 산 가전", "그대로 사용", "과열·고장 — 꽂지 말 것"),
           ], [30 * mm, 42 * mm, (CW - 72 * mm) / 2, (CW - 72 * mm) / 2]),
           Spacer(1, 3 * mm),
           P("전력 계산 — 저항이 일정하면 전력은 전압의 제곱에 비례 (P = V² / R)", "h2"),
           Spacer(1, 1.6 * mm),
           grid_table(["기기", "정격", "저항 R", "100V에서", "120V에서", "220V에서"], [
               ("드라이어", "220V · 1600W", "30.25Ω", "<b>331W</b> (약 1/5)", "476W (약 30%)", "1600W"),
               ("110V 기기", "110V · 1200W", "10.08Ω", "1200W (110V)", "—", "<b>이론상 4배</b> · 과열·고장"),
           ], [20 * mm, 24 * mm, 18 * mm, (CW - 62 * mm) / 3, (CW - 62 * mm) / 3, (CW - 62 * mm) / 3]),
           Spacer(1, 3 * mm),
           P("변압기(승압·감압) 용량과 무게", "h2"),
           Spacer(1, 1.6 * mm),
           grid_table(["구분", "용량", "무게", "드라이어 1600W에는"], [
               ("여행용 소형 변압기", "보통 100~500W", "—", "용량 부족 — 사용 불가"),
               ("1000W 초과 변압기", "1600W 제품엔 <b>2000W급</b> 권장", "<b>1~3kg</b>", "가능하지만 무겁고 부피가 큼"),
           ], [34 * mm, 46 * mm, 18 * mm, (CW - 98 * mm)]),
           Spacer(1, 3.5 * mm),
           callout("현실적인 답", "일본 비즈니스호텔은 <b>대개 객실에 드라이어를 갖춰 둡니다</b>(욕실 벽면·책상 서랍 등). "
                   "예약한 숙소의 <b>객실 비품 목록</b>에서 헤어드라이어 항목을 확인하세요. 민박·아파트형 숙소는 없는 곳도 있습니다."),
           Spacer(1, 2 * mm),
           P("근거: JNTO 「일본의 전기 콘센트」, IEC 플러그 규격, 전력 공식 P=V²/R로 계산한 이론값(2026-12-22). "
             "실제 출력은 기기 회로·제어 방식에 따라 달라질 수 있으며, 정격전압 밖 사용은 제조사 사용 조건을 벗어납니다.", "note")]

    # ── 3쪽 · 체크리스트
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">03 · 출발 전 체크리스트</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("가방에 넣기 전에 라벨부터 — 체크리스트 10", "h2"),
           Spacer(1, 1.6 * mm),
           P("현지에서 '왜 안 되지?' 싶은 순간은 대부분 전압이나 플러그 모양을 확인하지 않아서 생깁니다. "
             "출발 전에 아래 10가지만 확인하세요.", "lead"),
           Spacer(1, 3 * mm),
           checklist([
               "가는 나라 <b>전압</b> 확인 — 일본 <b>100V</b> · 미국·대만 110~120V · 유럽·영국·호주 230V · 한국 220V",
               "가는 나라 <b>플러그 타입</b> 확인 — 일본·미국·대만 A, 영국·홍콩·싱가포르 G, 호주 I, 유럽 C/F(한국 호환)",
               "충전기·노트북 라벨 <b>INPUT 100-240V · 50/60Hz</b> 확인 — 프리볼트면 어댑터만으로 OK",
               "<b>220V 단일 전압</b> 열기기(드라이어·고데기·전기포트·매직기·다리미)는 가져가지 않기",
               "일본 숙소 <b>드라이어 비치 여부</b> 확인 — 객실 비품 목록(민박·아파트형은 별도)",
               "미국·일본에서 산 <b>110V 기기</b>를 한국 220V 콘센트에 꽂지 않기 — 과열·고장",
               "변압기가 꼭 필요하면 <b>2000W급</b> — 무게 1~3kg, 여행용 소형(100~500W)은 용량 부족",
               "어댑터 몸통의 <b>허용 전력(W)</b> 확인 — 고출력 열기기를 무리하게 꽂지 않기",
               "일본 <b>동부 50Hz · 서부 60Hz</b> — 모터가 들어간 구형 기기는 주파수 표기 확인",
               "여러 기기를 한 번에 충전할 <b>포트 수</b> — USB 4개 + C타입 1개처럼 멀티 포트 어댑터",
           ]),
           Spacer(1, 3 * mm),
           callout("준비물", "여행용 <b>멀티 어댑터 5포트 45W(23,900원 · 정가 40,000원 → 40% 할인)</b>은 허용전력 2000W, "
                   "EU·UK·US·AUS 플러그 내장, USB 4개 + C타입 1개 구성입니다. 허브(프로필 링크)의 '여행 필수품 추천' "
                   "섹션에서 볼 수 있으며, 이 영역의 링크는 네이버 브랜드 커넥트 활동의 일환으로 구매 시 일정액의 "
                   "수수료를 제공받습니다."),
           Spacer(1, 3.5 * mm),
           P("자주 하는 실수 3가지", "h2"),
           Spacer(1, 1.6 * mm),
           grid_table(["실수", "결과", "예방"], [
               ("돼지코만 끼면 전압도 바뀐다고 생각", "100V 그대로 — 220V 1600W 드라이어가 331W", "라벨 INPUT 100-240V 확인 · 열기기는 호텔 비치 사용"),
               ("일본 호텔에도 드라이어가 없을 거라 짐에 넣음", "무게·부피만 늘고 현지에서 약하게 작동", "예약 숙소 비품 목록에서 헤어드라이어 확인"),
               ("멀티 어댑터에 고출력 드라이어 연결", "허용 전력 초과 — 과열·손상 위험", "어댑터 몸통 허용 전력(W) 확인"),
           ], [46 * mm, (CW - 46 * mm) / 2, (CW - 46 * mm) / 2]),
           Spacer(1, 3.5 * mm),
           P("이 자료는 2026년 12월 22일 기준 공식 자료와 전력 공식으로 정리했습니다. 국가·숙소별 전압·플러그 사정은 "
             "달라질 수 있으니 출발 전에 방문할 나라와 숙소의 안내를 다시 확인하세요. 더 자세한 자료는 wgsong.pro "
             "프로필 링크(허브)에서 무료로 받을 수 있습니다.", "lead"),
           Spacer(1, 2.5 * mm),
           P("근거: JNTO 「일본의 전기 콘센트」(japan.travel), IEC 플러그 타입(A~N), 국가별 전원 규격 대조표 — "
             "2026-12-22 확인. 전력 계산 P=V²/R(220V 1600W → R=30.25Ω → 100V 331W · 120V 476W).", "note")]

    doc.build([NextPageTemplate("body")] + st)
    print("built", out)


if __name__ == "__main__":
    build()
