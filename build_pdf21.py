#!/usr/bin/env python3
"""21 · 숨은 료칸(토모노야 시그니처 료칸 남해) — 4인 비교표·예약 체크리스트 PDF (reportlab)."""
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
    canvas.drawRightString(W - M, H - 12 * mm, "숨은 료칸 — 일본 4인 71만 vs 국내 43만 · 토모노야 시그니처 료칸 남해 · 2026.12")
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
    canvas.drawString(M, H - 22 * mm, "W G S O N G . P R O   ·   F R E E   P D F   2 1")
    canvas.setFillColor(colors.white)
    canvas.setFont("PT-M", 10)
    canvas.drawString(M, H - 33 * mm, "숨은 료칸 — 일본 4인 71만 원 vs 국내 43만 원, 숙소 공개와 예약 체크리스트")
    for i, (big, small) in enumerate([("432,244원", "국내 4인 1박 2식 (2인 룸 + 성인 2인 추가·쿠폰가)"),
                                      ("70.8만~78만 원", "일본 하코네 4인 1박 2식 (환율 100엔=824원)"),
                                      ("28만~35만 원", "같은 조건 차이 · 항공·공항 이동 별도")]):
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


def build(out="assets/pdfs/21-hidden-ryokan-namhae.pdf"):
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=M, rightMargin=M,
                          topMargin=20 * mm, bottomMargin=18 * mm,
                          title="숨은 료칸 — 일본 4인 71만 원 vs 국내 43만 원 · 숙소 공개와 예약 체크리스트 | wgsong.pro",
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
    # ── 1쪽 · 숙소 공개
    st += [Spacer(1, 2 * mm),
           P("2026년 12월 25일 확인 · 여기어때 2027-01-12 예약 화면 · 숙소 공식 홈페이지 · 라쿠텐 트래블(일본 비교)", "cat"),
           Spacer(1, 2 * mm),
           P("숨은 료칸의 이름 —<br/>토모노야 시그니처 료칸 남해", "h1"),
           Spacer(1, 3 * mm),
           P("영상에서는 이름을 숨기고 <b>경상도 남해안 · 전 객실 히노끼탕 · 다다미 더블</b>만 알려 드렸습니다. "
             "이름은 <b>토모노야 시그니처 료칸 남해</b>(Tomonoya Signature Ryokan Namhae), "
             "경상남도 남해군 창선면 서부로 1503-26, 1503-28(대벽리 178-16)입니다. "
             "삼천포터미널에서 차로 약 10분, 사천 케이블카 차로 4분, 주차 무료입니다.", "lead"),
           Spacer(1, 1.5 * mm)]
    st += section_head("01 · 숙소 정보 — 토모노야 시그니처 료칸 남해",
                       "전 객실 히노끼 욕조 · 남해 바다 전망 · 조식·석식 2인 포함",
                       "공식 홈페이지 tomonoyanh.co.kr(전화 055-867-1988)와 여기어때 숙소 정보(2026-12-25)에서 확인한 내용입니다.")
    st += [grid_table(["항목", "내용 (2026-12-25 확인)"], [
        ("숙소명", "토모노야 시그니처 료칸 남해 (Tomonoya Signature Ryokan Namhae) · 여기어때 '블랙' 등급 · 평점 8.9(리뷰 447개)"),
        ("위치", "경상남도 남해군 창선면 서부로 1503-26, 1503-28(대벽리 178-16) · 삼천포터미널 차량 10분 · 사천 케이블카 초양정류장 차량 4분 · 연태산 차량 7분"),
        ("객실", "<b>다다미 더블(Tatami Double)</b> — 전 객실 <b>히노끼 욕조</b> · 바다 전망 · 기준 2인 · 최대 4인(유료) · 금연"),
        ("식사", "<b>조식·석식 2인 포함</b> — 지정된 시간에 <b>객실 룸서비스</b>로 제공 (방문 후기: 소고기 샤브샤브·죽 등)"),
        ("부대시설", "노천 자쿠지 <b>22,000원</b>(1층 · 15:00~20:00 · 예약 후 이용 · 현장 결제) · 효소 찜질실 <b>1인 40,000원</b>(09:00~10:00, 15:00~21:00 · 사전 예약 필수 · 현장 결제)"),
        ("편의", "무료 주차 · 미니스토어(음료·주류) 룸서비스 18:00~21:00 · 엘리베이터 · 금연"),
        ("예약 링크", "여기어때 숙소 페이지 — https://www.yeogi.com/domestic-accommodations/72138 (아래 QR·링크는 허브 [036] 카드에서도 연결)"),
    ], [24 * mm, (CW - 24 * mm)]),
           Spacer(1, 2.4 * mm),
           callout("이름을 숨긴 이유", "영상·캡션·댓글에는 숙소명을 쓰지 않았습니다(장소 숨김형). "
                   "이름·실시간 할인가·예약 링크는 <b>프로필 허브 번호 [036]</b>과 블로그(it-concierge00.tistory.com)에서 확인할 수 있습니다."),
           Spacer(1, 3 * mm),
           P("근거: 토모노야 시그니처 료칸 남해 공식 홈페이지(about.php · facilities.php · facilities_steamed_room.php · facilities_restaurant.php · location.php · terms_of_use.php) · 여기어때 숙소 페이지(72138, 2026-12-25 확인).", "note")]

    # ── 2쪽 · 비교표
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">02 · 4인 1박 2식 비교 — 일본 하코네 료칸 vs 국내 숨은 료칸</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("일본 료칸 71만 원 vs 국내 43만 원, 차이 28만~35만 원", "h2"),
           Spacer(1, 1.6 * mm),
           grid_table(["구분", "일본 하코네 료칸", "국내 숨은 료칸 (경남 남해)"], [
               ("4인 1박 2식", "85,880~94,680엔<br/>(약 70.8만~78만 원)", "<b>432,244원</b> (정가 484,000원)"),
               ("1인당", "약 17.7만~19.5만 원", "108,061원"),
               ("객실", "히노끼 반노천탕 다다미방<br/>(강변 · 세미 오픈에어 히노끼 욕조)", "다다미 더블 · 전 객실 히노끼탕<br/>남해 바다 전망 · 최대 4인"),
               ("식사", "가이세키 석식 · 조식", "석식·조식 2인 포함<br/>객실 룸서비스"),
               ("이동", "항공 · 공항 이동 별도", "무료 주차 · 삼천포 터미널 차 10분"),
               ("차이", "—", "<b>28만~35만 원 절약</b> (항공값 별도)"),
           ], [22 * mm, 64 * mm, (CW - 86 * mm)]),
           Spacer(1, 2.4 * mm),
           P("계산 근거 — 이렇게 나온 숫자입니다", "h3"),
           Spacer(1, 1.2 * mm),
           checklist([
               "일본: 라쿠텐 트래블 하코네 파크스 요시노 스페셜 플랜(1박 2식, 2026-12-01~2027-03-18) · 히노끼 반노천탕 다다미방 · <b>4인 1실 · 세금 포함 21,470~23,670엔/인</b> → 4인 85,880~94,680엔",
               "국내: 여기어때 2027-01-12(화)~13(수) 1박 · 다다미 더블 [2인 조식&석식 제공] · 정가 308,000원 → 8% 쿠폰가 <b>256,244원</b>",
               "4인: 2인 룸 256,244원 + 성인 추가 2인 × 88,000원(석식·조식·침구 포함, 현장 결제) = <b>432,244원</b> (정가 기준 484,000원)",
               "환율: 100엔 = 824원 (2026-12-25 기준, 1엔 = 8.24247원) — 원·엔 환율에 따라 일본 요금 원화 환산액은 달라집니다",
               "요금은 날짜·객실·프로모션·환율에 따라 달라지므로 예약 화면에서 다시 확인하세요.",
           ]),
           Spacer(1, 2.4 * mm),
           callout("다른 가격대도 있습니다", "토모노야 남해 2인 기준 2027년 1월 여기어때 달력 — 쿠폰 전 요금: 평일 23만~27.7만 원(1/3~7 23만, 1/10~15·17~22·24~29·31 27.7만) · 금요일 27.7만 원(1/8·15·22·29) · "
                   "토요일 41.4만 원(1/9·16·23·30) · 1/1~2 41.8만 원 · 12/27~30 25.5만 원."),
           Spacer(1, 3 * mm),
           P("근거: 라쿠텐 트래블 하코네 파크스 요시노 플랜 페이지(2026-12-25 확인) · 여기어때 토모노야 시그니처 료칸 남해(72138) 2027-01-12 검색 결과·2027년 1월 요금 달력 · exchangerate-api(2026-12-25).", "note")]

    # ── 3쪽 · 예약 체크리스트
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">03 · 예약 전 체크리스트 10 · 준비물 2종 · 자주 하는 실수</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("예약 전 체크리스트 10", "h2"),
           Spacer(1, 1.6 * mm),
           checklist([
               "인원 — 기준 2인, <b>최대 4인</b>. 3~4인은 <b>성인 1인 88,000원/1박</b>(석식·조식·침구 포함 · 현장 결제), 소인(36개월~13세) 55,000원, 36개월 미만 무료",
               "날짜 — 주중·금요일이 저렴합니다. 1/12(화) 2인 쿠폰가 256,244원, 토요일은 41.4만 원대",
               "객실 — 다다미 더블 [2인 조식&석식 제공] · 전 객실 히노끼 욕조 · 바다 전망 · 금연",
               "식사 — 조식·석식 2인 포함, 지정된 시간에 <b>객실 룸서비스</b>. 4인은 추가 인원 식사 포함",
               "무료 취소 — 체크인 7일 전 23:59까지 (1/12 숙박 → 1/5 23:59까지). 이후 취소는 객실 상세 규정 확인",
               "체크인 15:00 · 체크아웃 10:30",
               "노천 자쿠지 22,000원 — 1층 · 15:00~20:00 · 예약 후 이용 · 현장 결제 (여기어때 안내는 15:00~21:00로 표기, 공식 홈페이지 기준으로 확인)",
               "효소 찜질실 1인 40,000원 — 09:00~10:00, 15:00~21:00 · <b>사전 예약 필수</b> · 현장 결제",
               "주차 무료 · 삼천포터미널 차 10분 · 사천 케이블카 차 4분 · 연태산 차 7분 · 미니스토어 룸서비스 18:00~21:00",
               "겨울 남해안은 바닷바람이 강합니다 — 방한 외투, 미끄럼 방지 신발, 부모님 무릎 담요·온열용품을 챙기세요",
           ]),
           Spacer(1, 2.4 * mm),
           callout("준비물 2종 (제휴)", "스마일마더 <b>온열 무릎 찜질기 42,680원</b>(로켓배송 · 쿠팡 파트너스), "
                   "마이워니 <b>접이식 메모리폼 목베개 19,400원</b>(정가 28,400원 → 31% 할인 · 배송비 3,000원 · 네이버 브랜드 커넥트). "
                   "프로필 허브 [036]과 블로그에서 볼 수 있으며, 해당 영역은 쿠팡 파트너스 및 네이버 브랜드 커넥트 활동의 일환으로 "
                   "구매 시 일정액의 수수료를 제공받습니다."),
           Spacer(1, 2.6 * mm),
           P("자주 하는 실수 3가지", "h2"),
           Spacer(1, 1.4 * mm),
           grid_table(["실수", "결과", "예방"], [
               ("2인 요금만 보고 4인 예약", "성인 2인 추가 176,000원이 현장 결제", "4인 총액 432,244원으로 계산하기"),
               ("자쿠지·효소 찜질을 당일 생각", "예약·시간이 맞지 않으면 이용 불가", "체크인 전 사전 예약(효소 찜질은 필수)"),
               ("취소 마감을 체크인 전날로 착각", "무료 취소 마감은 체크인 7일 전 23:59", "1/12 숙박이면 1/5 23:59까지"),
           ], [46 * mm, (CW - 46 * mm) / 2, (CW - 46 * mm) / 2]),
           Spacer(1, 2.6 * mm),
           P("이 자료는 2026년 12월 25일 기준 여기어때 예약 화면, 토모노야 시그니처 료칸 남해 공식 홈페이지, "
             "라쿠텐 트래블(일본 비교)으로 정리했습니다. 요금·혜택·운영시간은 시점에 따라 달라지므로 예약 화면을 꼭 확인하세요. "
             "더 자세한 비교표는 wgsong.pro 프로필 링크(허브) 번호 [036]에서 받을 수 있습니다.", "lead"),
           Spacer(1, 2 * mm),
           P("근거: 여기어때 숙소 페이지(72138, 2026-12-25) · 토모노야 시그니처 료칸 남해 공식 홈페이지(tomonoyanh.co.kr) · "
             "라쿠텐 트래블 하코네 파크스 요시노 플랜(2026-12-25) · exchangerate-api(2026-12-25).", "note")]

    doc.build([NextPageTemplate("body")] + st)
    print("built", out)


if __name__ == "__main__":
    build()
