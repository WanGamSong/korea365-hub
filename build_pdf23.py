#!/usr/bin/env python3
"""23 · 숨은 스키 호텔(하이원 그랜드 호텔 컨벤션타워) — 4인 비교표·예약 체크리스트 PDF (reportlab)."""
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
    canvas.drawRightString(W - M, H - 12 * mm, "숨은 스키 호텔 — 니세코 4인 122만 vs 강원 5성 58만 · 하이원 그랜드 호텔 컨벤션타워 · 2026.12")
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
    canvas.drawString(M, H - 22 * mm, "W G S O N G . P R O   ·   F R E E   P D F   2 3")
    canvas.setFillColor(colors.white)
    canvas.setFont("PT-M", 10)
    canvas.drawString(M, H - 33 * mm, "숨은 스키 호텔 — 니세코 4인 122만 원 vs 강원 5성 58만 원, 숙소 공개와 예약 체크리스트")
    for i, (big, small) in enumerate([("584,480원", "강원 4인 1박 + 리프트 4인 (1인 146,120원)"),
                                      ("122.4만~160.8만 원", "니세코 4인 1박 리프트·조식 (엔화 기준)"),
                                      ("64만~102만 원", "같은 조건 차이 · 항공비 별도")]):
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


def build(out="assets/pdfs/23-hidden-ski-hotel-jeongseon.pdf"):
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=M, rightMargin=M,
                          topMargin=20 * mm, bottomMargin=18 * mm,
                          title="숨은 스키 호텔 — 니세코 4인 122만 원 vs 강원 5성 58만 원 · 숙소 공개와 예약 체크리스트 | wgsong.pro",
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
    st += [Spacer(1, 0.5 * mm),
           P("2026년 12월 26일 확인 · 여기어때 2027-01-13 예약 화면 · 하이원리조트 공식 홈페이지 · 라쿠텐 트래블(일본 비교)", "cat"),
           Spacer(1, 2 * mm),
           P("숨은 스키 호텔의 이름 —<br/>하이원 그랜드 호텔 컨벤션타워", "h1"),
           Spacer(1, 3 * mm),
           P("영상에서는 이름을 숨기고 <b>강원 정선 · 5성급 · 온천수 인피니티풀 · 스키장</b>만 알려 드렸습니다. "
             "이름은 <b>하이원 그랜드 호텔 컨벤션타워</b>(High1 Grand Hotel Convention Tower · 5성급 · 평점 9.6 · 545개 평가), "
             "강원특별자치도 정선군 사북읍 하이원길 265(사북리 424)입니다. 워터월드 차량 2분, 스키장·리조트 내, 주차 무료.", "lead"),
           Spacer(1, 1.5 * mm)]
    st += section_head("01 · 숙소 정보 — 하이원 그랜드 호텔 컨벤션타워",
                       "사계절 온수 인피니티풀(블루스카이) · 워터월드 2분 · 스키장·조식 뷔페",
                       "하이원리조트 공식 홈페이지(high1.com)와 여기어때 숙소 정보(2026-12-26)에서 확인한 내용입니다.")
    st += [grid_table(["항목", "내용 (2026-12-26 확인)"], [
        ("숙소명", "하이원 그랜드 호텔 컨벤션타워 (High1 Grand Hotel Convention Tower) · 5성급 · 평점 9.6(545개 평가)"),
        ("위치", "강원특별자치도 정선군 사북읍 하이원길 265(사북리 424) · 워터월드 차량 2분 · 하이원 스키장(리조트 내) · 사북석탄역사체험관 차량 4분"),
        ("객실 (4인)", "<b>슈페리어 더블온돌</b> — 12.73평 · 기준 4인·최대 4인 · 더블침대 1 + 침구세트 1 · 금연 · TV·미니냉장고·금고·전기포트·헤어드라이어·비데"),
        ("인피니티풀", "<b>블루스카이</b>(7층) — 컨벤션타워 투숙객 전용·<b>무료</b> · 사계절 온수(메인 36.5도·스파풀 38도) · 해발 800m 뷰 · 10:00~12:40 / 13:00~17:40 / 18:00~20:00(성인 전용) · 메인풀 140cm 이상 · 수영복 무료 대여(수량 한정)"),
        ("워터월드", "하이원 워터월드(차량 2분) · 동계성수기(12-18~3-1) 실내 물놀이 <b>12:00~20:00</b> · 종일 대인 54,000원·소인 46,000원 · 오후권(14시) 42,000원/36,000원"),
        ("조식", "<b>그랜드테이블</b>(메인타워 4층) 06:00~10:00(입장 09:30까지) · 뷔페 <b>성인 59,000원·어린이 29,000원</b> · 일품 21,000~23,000원 · 패키지와 별도"),
        ("리프트·스키", "하이원 스키장(2026-27 시즌 11-24 개장) · 7시간권 <b>88,000원</b>(대인·소인 동일) · 종일 111,000원 · 온라인 성수기 7시간권 61,600원(30% 할인) · 운탄고도 케이블카 08:30~23:00(동계 무료)"),
        ("주차·예약", "주차 무료(지하 3층 투숙객 전용) · 여기어때 https://www.yeogi.com/domestic-accommodations/51753 (허브 [038] 카드에서도 연결)"),
    ], [24 * mm, (CW - 24 * mm)]),
           Spacer(1, 2.4 * mm),
           callout("이름을 숨긴 이유", "영상·캡션·댓글에는 숙소명을 쓰지 않았습니다(장소 숨김형). "
                   "이름·실시간 요금·예약 링크는 <b>프로필 허브 번호 [038]</b>과 블로그(it-concierge00.tistory.com)에서 확인할 수 있습니다. "
                   "(근거: 하이원리조트 공식 홈페이지 · 여기어때 51753, 2026-12-26 확인)")]

    # ── 2쪽 · 비교표
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">02 · 4인 1박 비교 — 홋카이도 니세코 vs 강원 정선(숨김)</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("니세코 4인 1박 122만 원 vs 강원 58만 원, 차이 64만~102만 원", "h2"),
           Spacer(1, 1.6 * mm),
           grid_table(["구분", "홋카이도 니세코 (힐튼 니세코 빌리지)", "강원 정선 (숨김 · 하이원 그랜드 호텔 컨벤션타워)"], [
               ("4인 1박 (리프트 포함)", "148,344~194,928엔<br/>(약 122.4만~160.8만 원)", "<b>584,480원</b> (408,480원 + 88,000원×2)"),
               ("1인당", "37,086~48,732엔 (약 30.6만~40.2만 원)", "146,120원"),
               ("객실", "디럭스 패밀리룸 28㎡ (트윈 + 엑스트라 2)<br/>1~4인", "슈페리어 더블온돌 12.73평<br/>기준 4인 · 최대 4인"),
               ("리프트", "니세코유나이티드 전산 1일권 × 4인", "7시간권 × 4인 (패키지 2인 + 2인 추가)"),
               ("조식", "뷔페 포함 (바&그릴 멜트)", "별도 · 성인 59,000원 / 어린이 29,000원"),
               ("온천·물놀이", "노천 온천(엄선 가케나가시) 무료 · 피트니스", "인피니티풀 무료 · 워터월드(별도) · 사우나·스파"),
               ("차이", "—", "<b>64만~102만 원 절약</b> (항공비 별도)"),
           ], [26 * mm, 66 * mm, (CW - 92 * mm)]),
           Spacer(1, 2.4 * mm),
           P("계산 근거 — 이렇게 나온 숫자입니다", "h3"),
           Spacer(1, 1.2 * mm),
           checklist([
               "일본: 라쿠텐 트래블 힐튼 니세코 빌리지 · <b>파우더 파라다이스 패키지</b>(2027-01-04~03-13, 전산 리프트 1일권 1박당 1일분 + 조식 뷔페 + 노천 온천) · 디럭스 패밀리룸 야테이산 뷰 트윈(1~4인) · <b>4인 이용 시 세금 포함 37,086~48,732엔/인</b> → 4인 148,344~194,928엔",
               "환율: 100엔 = 825.04원 (2026-12-26, exchangerate-api · 1엔 = 8.250379원) → 1,223,894~1,608,230원",
               "국내: 여기어때 2027-01-13(수)~14(목) 1박 · 슈페리어 더블온돌 <b>[리프트권 7시간권 2인]</b> · 기준 4인 · <b>408,480원</b>",
               "4인 리프트: 패키지 2인 외 2장 추가 × 88,000원(하이원 공식 7시간권 요금) = 176,000원 → 합계 <b>584,480원</b>",
               "차이: 1,223,894 − 584,480 = 639,414원 ~ 1,608,230 − 584,480 = 1,023,750원 (<b>64만~102만 원</b>) · 조식은 국내 별도(성인 59,000원)",
               "요금은 날짜·객실·프로모션·환율에 따라 달라지므로 예약 화면에서 다시 확인하세요.",
           ]),
           Spacer(1, 2.4 * mm),
           callout("다른 가격대도 있습니다", "여기어때 4인 · 2027년 1월 — 평일(1/12 화·13 수·14 목) 리프트 패키지 408,480원 · 워터월드 패키지 367,540원. "
                   "토요일(1/16)은 리프트 패키지 <b>563,960원</b> · 워터월드 패키지 523,020원(주말 +155,480원). "
                   "니세코는 1/4~3/13 기간 요금 폭이며, 연말 성수기(12/18~1/3)는 별도 상한(4인 45,404~48,732엔/인)."),
           Spacer(1, 3 * mm),
           P("근거: 라쿠텐 트래블 힐튼 니세코 빌리지 플랜 페이지(20607, 2026-12-26 확인) · 여기어때 51753(2027-01-12·13·16 검색, 2026-12-26) · 하이원리조트 스키 이용요금(2026-27 시즌) · exchangerate-api(2026-12-26).", "note")]

    # ── 3쪽 · 예약 체크리스트
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">03 · 예약 전 체크리스트 10 · 준비물 2종 · 자주 하는 실수</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("예약 전 체크리스트 10", "h2"),
           Spacer(1, 1.6 * mm),
           checklist([
               "인원 — 슈페리어 더블온돌 <b>기준 4인·최대 4인</b>. 전 객실 <b>인원 추가 불가</b>, 침대 추가 36,300원/박(현장 결제)",
               "날짜 — 1/13(수)~14(목) 리프트 패키지 408,480원, 1/16(토) 563,960원(주말 +155,480원). 워터월드 패키지 367,540 / 523,020원",
               "객실 — 12.73평 · 더블침대 1 + 침구세트 1 · 금연(흡연 시 200,000원) · 호수 전망 +20,000원/박",
               "무료 취소 — <b>체크인 8일 전 23:59까지 100%</b>(1/13 입실 → 1/5 23:59). 이후 6일 전 10% · 4일 전 30% · 2일 전 50% · 1일 전 70% · 당일 100% 차감, 노쇼 환불 불가",
               "입실 15:00 · 퇴실 11:00 — 유연 체크인(A 12:00/08:00, C 18:00/14:00) · 하이원리조트 앱 스마트 체크인",
               "인피니티풀(블루스카이 7층) — 컨벤션타워 투숙객 전용 무료 · 10:00~12:40 / 13:00~17:40 / 18:00~20:00(성인 전용) · 메인풀 신장 140cm 이상 · 수영복 무료 대여(수량 한정)",
               "워터월드 — 동계성수기 실내 물놀이 12:00~20:00 · 종일 대인 54,000원·소인 46,000원 · 오후권(14시) 42,000원 · 차량 2분",
               "조식 — 그랜드테이블(메인타워 4층) 06:00~10:00(마지막 입장 09:30) · <b>성인 59,000원·어린이 29,000원 별도</b> · 일품 21,000~23,000원",
               "리프트 — 7시간권 88,000원(대인·소인 동일) · 종일 111,000원 · 온라인 성수기 7시간권 61,600원(30% 할인) · 패키지 포함 2인 외 추가는 별도 구매",
               "주차·부대 — 무료 주차 · 운탄고도 케이블카 08:30~23:00(동계 무료) · 워터월드·풀 일정은 당일 운영 공지 확인",
           ]),
           Spacer(1, 2.4 * mm),
           callout("준비물 2종 (제휴)", "오클랜즈 <b>프리미엄 스키 고글 S7</b> 27,500원(하드케이스 + 클리너 파우치 · 로켓배송 · 쿠팡 파트너스), "
                   "캄스 <b>S클래식 폴리카보네이트 캐리어 24인치</b> 235,000원(정가 365,000원 → 35% 할인 · 평점 4.82 · 리뷰 7,831 · 네이버 쇼핑 커넥트). "
                   "프로필 허브 [038]과 블로그에서 볼 수 있으며, 해당 영역은 쿠팡 파트너스 및 네이버 쇼핑 커넥트 활동의 일환으로 "
                   "구매 시 일정액의 수수료를 제공받습니다."),
           Spacer(1, 2.6 * mm),
           P("자주 하는 실수 3가지", "h2"),
           Spacer(1, 1.4 * mm),
           grid_table(["실수", "결과", "예방"], [
               ("4인 예약인데 리프트 2인 포함 패키지", "리프트 2장 추가 176,000원이 별도", "4인 총액 584,480원으로 계산하기"),
               ("토요일도 평일과 같은 줄", "1/16(토)은 563,960원 (+155,480원)", "평일 1/13(수) 408,480원으로 잡기"),
               ("조식 포함으로 알고 예약", "조식 뷔페는 별도(성인 59,000원)", "체크인 때 조식 인원·인원수 확인 후 결제"),
           ], [46 * mm, (CW - 46 * mm) / 2, (CW - 46 * mm) / 2]),
           Spacer(1, 2.6 * mm),
           P("이 자료는 2026년 12월 26일 기준 여기어때 예약 화면, 하이원리조트 공식 홈페이지, "
             "라쿠텐 트래블(일본 비교)으로 정리했습니다. 요금·혜택·운영시간은 시점에 따라 달라지므로 예약 화면을 꼭 확인하세요. "
             "더 자세한 비교표는 wgsong.pro 프로필 링크(허브) 번호 [038]에서 받을 수 있습니다.", "lead"),
           Spacer(1, 2 * mm),
           P("근거: 여기어때 숙소 페이지(51753, 2026-12-26) · 하이원리조트 공식 홈페이지(high1.com) · "
             "라쿠텐 트래블 힐튼 니세코 빌리지 플랜(2026-12-26) · exchangerate-api(2026-12-26).", "note")]

    doc.build([NextPageTemplate("body")] + st)
    print("built", out)


if __name__ == "__main__":
    build()
