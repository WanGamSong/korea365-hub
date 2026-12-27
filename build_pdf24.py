#!/usr/bin/env python3
"""24 · 신칸센 특대 수하물(160~250cm·1,000엔) · 2026 JR 운임·JR패스·Suica — 체크리스트 PDF (reportlab)."""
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
    tbl=ParagraphStyle("tbl", fontName="PT-M", fontSize=7.8, leading=11.2, textColor=INK2),
    tblb=ParagraphStyle("tblb", fontName="PT-B", fontSize=7.8, leading=11.2, textColor=INK),
    num=ParagraphStyle("num", fontName="PT-EB", fontSize=12, leading=15, textColor=ACC),
    h3=ParagraphStyle("h3", fontName="PT-EB", fontSize=11, leading=15, textColor=INK),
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
    canvas.drawRightString(W - M, H - 12 * mm, "신칸센 특대 수하물 · 2026 JR 운임·JR패스·Suica · 2026.12")
    canvas.setStrokeColor(LINE)
    canvas.setLineWidth(0.5)
    canvas.line(M, H - 14 * mm, W - M, H - 14 * mm)
    canvas.line(M, 14 * mm, W - M, 14 * mm)
    canvas.setFont("PT-M", 6.8)
    canvas.drawString(M, 10 * mm, "무료 배포용 · wgsong.pro | 국내·해외 여행 · 실전 꿀팁 비교 · @wgsong.pro")
    canvas.drawRightString(W - M, 10 * mm, f"{doc.page} / 3")
    canvas.restoreState()


def cover(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(colors.HexColor("#101B27"))
    canvas.rect(0, H - 96 * mm, W, 96 * mm, stroke=0, fill=1)
    canvas.setFillColor(colors.HexColor("#8FC1EC"))
    canvas.setFont("PT-EB", 8.4)
    canvas.drawString(M, H - 22 * mm, "W G S O N G . P R O   ·   F R E E   P D F   2 4")
    canvas.setFillColor(colors.white)
    canvas.setFont("PT-M", 10)
    canvas.drawString(M, H - 33 * mm, "신칸센 특대 수하물 160~250cm — 예약·반입 수수료 1,000엔·2026 JR 운임·JR패스·Suica")
    for i, (big, small) in enumerate([("1,000엔", "예약 없이 특대 수하물 반입 수수료 (세금 포함)"),
                                      ("160~250cm", "특대 수하물 기준 · 세 변 합 · 250cm 초과 반입 불가"),
                                      ("53,000엔", "JR패스 7일 해외 대리점 (2026-10-01부터)")]):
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
    canvas.drawString(M, 10 * mm, "무료 배포용 · wgsong.pro | 국내·해외 여행 · 실전 꿀팁 비교 · @wgsong.pro")
    canvas.drawRightString(W - M, 10 * mm, "1 / 3")
    canvas.restoreState()


def build(out="assets/pdfs/24-shinkansen-oversized-baggage.pdf"):
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=M, rightMargin=M,
                          topMargin=20 * mm, bottomMargin=18 * mm,
                          title="신칸센 큰 캐리어, 예약 없으면 1,000엔 — 특대 수하물 3단 기준·2026 JR 운임·JR패스 | wgsong.pro",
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
    # ── 1쪽 · 3단 기준
    st += [Spacer(1, 0.5 * mm),
           P("2026년 12월 27일 확인 · JR 도카이도·JR 동일본·JR 규슈 공식 안내 · JR 도카이도·JR 서일본 보도자료(2025-04-04)", "cat"),
           Spacer(1, 2 * mm),
           P("신칸센 큰 캐리어,<br/>예약 없으면 1,000엔", "h1"),
           Spacer(1, 3 * mm),
           P("일본 신칸센에서 세 변의 합이 <b>160cm를 넘는 캐리어</b>는 <b>'특대 수하물 스페이스 포함 좌석'</b>을 예약해야 합니다. "
             "예약 없이 타면 <b>반입 수수료 1,000엔(세금 포함)</b>을 내고, 승무원이 지정한 자리로 옮겨야 합니다. "
             "적용은 <b>도카이도·산요·규슈·니시큐슈 신칸센</b>이며, 추가 요금은 0원(일반 지정석과 같은 값)입니다.", "lead"),
           Spacer(1, 1.5 * mm)]
    st += section_head("01 · 신칸센 수하물 3단 기준 — 160cm·250cm·1,000엔",
                       "160cm 이하면 일반 · 160~250cm 특대 · 250cm 초과 반입 불가",
                       "JR 도카이도 「수하물 안내」·JR 동일본 「열차에 큰 수하물 반입 가이드」·JR 규슈 「특대 수하물」(2026-12-27 확인) 기준입니다.")
    st += [grid_table(["구분", "일반 수하물 (160cm 이하)", "특대 수하물 (160~250cm)"], [
        ("크기", "세 변 합 160cm 이하", "<b>세 변 합 160cm 초과 ~ 250cm 이하</b> (250cm 초과 반입 불가)"),
        ("예약", "필요 없음 — 선반·데크 이용", "<b>'특대 수하물 스페이스 포함 좌석' 필수</b> (지정석) · 자유석엔 좌석 없음"),
        ("요금", "무료", "<b>추가 0원</b> — 일반 지정석과 같은 값"),
        ("없이 타면", "—", "<b>반입 수수료 1,000엔(세금 포함)</b> + 승무원이 지정한 자리로 이동"),
        ("적용 노선", "도호쿠·홋카이도·호쿠리쿠·조에쓰 등은 예약 제도 없음", "<b>도카이도·산요·규슈·니시큐슈 신칸센만</b>"),
        ("예외", "—", "유모차·악기·스포츠용품·휠체어는 크기와 무관하게 예약 불필요"),
        ("좌석 수", "—", "16량 편성 기준 <b>노조미 57석 · 히카리 42석 · 고다마 17석</b> (고다마는 지정석이 7·11·12호차인 경우)"),
    ], [22 * mm, 60 * mm, (CW - 82 * mm)]),
           Spacer(1, 2.4 * mm),
           callout("예약 방법", "스마트EX·e5489·JR큐슈 인터넷 예약·지정석 발매기·역 창구에서 '특대 수하물 스페이스 포함 좌석'을 선택합니다. "
                   "좌석은 <b>1개월 전 10시부터</b> 예약 가능하며, <b>환승하면 모든 열차에서 각각</b> 예약해야 합니다. "
                   "무게 30kg 이내·2개까지·길이 2m 이내(수하물 규정)."),
           Spacer(1, 2.2 * mm),
           callout("2025년 7월부터 데크 수하물 칸", "2025-07-01부터 도카이도·산요 신칸센 16량 편성 6곳(3·5·7·9·13·15호차 데크)의 '수하물 코너'가 "
                   "<b>예약 불필요 수하물 칸</b>으로 시범 운영됩니다. 다만 <b>특대 수하물은 이 칸에 넣을 수 없습니다</b>(좌석 예약 필수). "
                   "공유 공간이라 빈자리가 없으면 선반 등을 이용합니다.")]

    # ── 2쪽 · 2026 철도 변경
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">02 · 2026 일본 철도 변경 — JR 동일본 운임·JR패스·Suica</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("도쿄→신주쿠 260엔(Suica 253엔) · JR패스 7일 53,000엔 · Welcome Suica 28일", "h2"),
           Spacer(1, 1.6 * mm),
           P("A. JR 동일본 운임 개정 — 2026년 3월 14일 구매분부터 (평균 7.1% 인상)", "h3"),
           Spacer(1, 1.2 * mm),
           grid_table(["구간 · 기준", "종이 승차권 (전 → 후)", "Suica 등 IC (전 → 후)"], [
               ("첫 승차 (1~3km)", "150 → 160엔", "146 → 155엔"),
               ("도쿄 → 신주쿠", "<b>210 → 260엔</b>", "<b>208 → 253엔</b>"),
               ("도쿄 → 요코하마", "490 → 530엔", "483 → 528엔"),
           ], [42 * mm, (CW - 42 * mm) / 2, (CW - 42 * mm) / 2]),
           Spacer(1, 1.8 * mm),
           checklist([
               "JR 동일본 전역에서 <b>IC 카드 운임이 종이 승차권 운임보다 비싸지 않게</b> 개편 (이전에는 승차권이 더 싼 구간이 있었음)",
               "'전차특정구간·야마노테선내' 운임 구분을 '간선'으로 통합 · 철도역 배리어프리 요금제 폐지",
               "<b>왕복 승차권·연속 승차권·왕복 할인 폐지</b> · 특급요금·그린요금은 개정 없음",
               "2026년 3월 13일까지 구매한 승차권·정기권은 3월 14일 이후에 사용해도 개정 전 운임 적용",
           ]),
           Spacer(1, 3 * mm),
           P("B. JR 패스 가격 개정 — 2026년 10월 1일 구매분부터 (해외 대리점만)", "h3"),
           Spacer(1, 1.2 * mm),
           grid_table(["종류 (보통차)", "해외 대리점 (2026-10-01 이후)", "공식 웹 (JAPAN RAIL PASS Reservation)"], [
               ("7일 · 어른", "50,000 → <b>53,000엔</b>", "50,000엔 (유지)"),
               ("14일 · 어른", "80,000 → <b>84,000엔</b>", "80,000엔 (유지)"),
               ("21일 · 어른", "100,000 → <b>105,000엔</b>", "100,000엔 (유지)"),
               ("그린차 7일 · 어른", "70,000 → <b>74,000엔</b>", "70,000엔 (유지)"),
           ], [34 * mm, (CW - 34 * mm) / 2, (CW - 34 * mm) / 2]),
           Spacer(1, 1.8 * mm),
           checklist([
               "공식 웹 가격은 <b>'일정 기간' 유지</b>(종료 시기 미정) — 구매일 현지 시간 기준, 이용 시작일이 아님",
               "노조미·미즈호는 JR 패스만으로 탑승 불가 — 별도 특급권 필요",
           ]),
           Spacer(1, 3 * mm),
           P("C. Suica·PASMO·Welcome Suica (2026-12-27 확인)", "h3"),
           Spacer(1, 1.2 * mm),
           grid_table(["항목", "내용"], [
               ("무기명 Suica·PASMO", "2025년 3월 1일부터 <b>판매 재개</b> (이전 판매 중지)"),
               ("My Suica·Suica 카드", "JR 동일본 역 다기능 발매기·미도리 창구 등 · 1,000~10,000엔(예치금 500엔 포함)"),
               ("Welcome Suica (카드)", "<b>28일 유효</b>(구매일 포함) · <b>1인 원칙 1장</b> · <b>예치금 없음</b>(1,000~10,000엔) · 잔액 환불 없음 · 충전은 현금만(최대 20,000엔)"),
               ("Welcome Suica Mobile", "iPhone·Apple Watch(영어) · 발행일부터 <b>180일</b> · Apple Pay 등록 신용카드로 충전"),
               ("Suica Light", "2026년 3월 31일 판매·발급 종료"),
           ], [34 * mm, CW - 34 * mm]),
           Spacer(1, 2.2 * mm),
           P("근거: JR 동일본 운임개정 안내(2026-03-14 시행, pamphlet) · JR 동일본 2026-03-14 보도 · JR 그룹 「JR패스 가격개정」(2026-04-09, japanrailpass.net) · "
             "JR 동일본 Welcome Suica 안내 · 도쿄메트로 무기명 Suica·PASMO 판매 재개(2025-02-18).", "note")]

    # ── 3쪽 · 체크리스트
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">03 · 출발 전 체크리스트 10 · 준비물 2종 · 자주 하는 실수</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("출발 전 체크리스트 10", "h2"),
           Spacer(1, 1.6 * mm),
           checklist([
               "세 변 합 = 가로+세로+높이. <b>160cm 이하면 일반</b> · 160cm 초과면 특대 수하물 — 줄자로 직접 재기",
               "<b>250cm가 넘으면 반입 불가</b> · 무게 30kg 이내 · 2개까지 · 길이 2m 이내",
               "노선 확인 — <b>도카이도·산요·규슈·니시큐슈 신칸센만</b> 특대 예약 대상. 도호쿠·홋카이도·호쿠리쿠·조에쓰 등은 예약 제도 없음",
               "'특대 수하물 스페이스 포함 좌석' 예약 — <b>추가 0원</b> · 자유석엔 좌석 없음 · <b>1개월 전 10시부터</b>",
               "예약 채널 — 스마트EX·e5489·JR큐슈 인터넷 예약·지정석 발매기·역 창구에서 좌석 선택",
               "<b>환승하면 모든 열차에서 각각 예약</b> (예: 도쿄→신오사카→하카타 두 열차 모두)",
               "16량 편성 좌석 수 — 노조미 57석·히카리 42석·고다마 17석(고다마는 지정석이 7·11·12호차인 경우) · 좌석 뒤 공간은 예약자끼리 공유",
               "예외 — 유모차·악기·스포츠용품·휠체어는 크기와 무관하게 <b>예약 불필요</b>",
               "데크 수하물 칸 — 2025-07-01부터 도카이도·산요 16량 6곳 시범(예약 불필요) · <b>특대 수하물은 못 넣음</b>",
               "2026 변경 — JR 동일본 운임 인상(도쿄→신주쿠 260엔·Suica 253엔) · JR패스 7일 53,000엔(공식 웹 50,000엔) · Welcome Suica 28일·1인 1장",
           ]),
           Spacer(1, 2.4 * mm),
           callout("준비물 2종 (제휴)", "스위스밀리터리 <b>여행 캐리어 20인치 기내용</b> 138,000원(로켓배송 · 쿠팡 파트너스), "
                   "카스 <b>PHS-900 자가충전 수하물 저울</b> 25,900원(네이버 쇼핑 커넥트). "
                   "프로필 허브 [039]와 블로그에서 볼 수 있으며, 해당 영역은 쿠팡 파트너스 및 네이버 쇼핑 커넥트 활동의 일환으로 "
                   "구매 시 일정액의 수수료를 제공받습니다."),
           Spacer(1, 2.6 * mm),
           P("자주 하는 실수 3가지", "h2"),
           Spacer(1, 1.4 * mm),
           grid_table(["실수", "결과", "예방"], [
               ("기내용이면 다 된다고 생각", "세 변 합 160cm 초과면 특대 수하물", "가로+세로+높이를 직접 재서 확인"),
               ("예약 없이 타도 그냥 태워 준다", "반입 수수료 1,000엔 + 승무원 지정 자리로 이동", "'특대 수하물 스페이스 포함 좌석' 예약"),
               ("도호쿠·호쿠리쿠도 같은 제도라 생각", "예약 제도 없음 — 수하물 칸 자유 이용", "노선별 규정 확인 (적용 4개 신칸센)"),
           ], [46 * mm, (CW - 46 * mm) / 2, (CW - 46 * mm) / 2]),
           Spacer(1, 2.6 * mm),
           P("이 자료는 2026년 12월 27일 기준 JR 도카이도·JR 동일본·JR 규슈 공식 안내, JR 동일본 운임개정 안내, JR 그룹 JR패스 가격개정 안내로 정리했습니다. "
             "규정·운임·요금은 시점에 따라 달라질 수 있으므로 탑승 전 공식 안내를 꼭 확인하세요. "
             "더 자세한 3단 기준표는 wgsong.pro 프로필 링크(허브) 번호 [039]에서 받을 수 있습니다.", "lead"),
           Spacer(1, 2 * mm),
           P("근거: JR 도카이도 「수하물 안내」(railway.jr-central.co.jp/oversized-baggage/) · JR 동일본 「열차에 큰 수하물 반입 가이드」(jreast.co.jp/multi/luggage-area/) · "
             "JR 규슈 「특대 수하물」 · JR 도카이도·JR 서일본 보도자료(2025-04-04) · JR 동일본 운임개정(2026-03-14) · JR패스 가격개정(2026-04-09) · japanrailpass.net · JR 동일본 Welcome Suica.", "note")]

    doc.build([NextPageTemplate("body")] + st)
    print("built", out)


if __name__ == "__main__":
    build()
