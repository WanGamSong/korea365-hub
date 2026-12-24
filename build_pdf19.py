#!/usr/bin/env python3
"""18 · 인천공항 → 서울역 이동 비교(공항철도·리무진·택시·짐 보관) 체크리스트 PDF (reportlab)."""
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
    canvas.drawRightString(W - M, H - 12 * mm, "인천공항 → 서울역 이동 · 짐 보관 — 공항철도·리무진·택시 · 2026.12")
    canvas.setStrokeColor(LINE)
    canvas.setLineWidth(0.5)
    canvas.line(M, H - 14 * mm, W - M, H - 14 * mm)
    canvas.line(M, 14 * mm, W - M, 14 * mm)
    canvas.setFont("PT-M", 6.8)
    canvas.drawString(M, 10 * mm, "무료 배포용 · wgsong.pro | 국내·해외 여행 · 숙소 · 실전 꿀팁 비교 · @wgsong.pro")
    canvas.drawRightString(W - M, 10 * mm, f"{doc.page} / 3")
    canvas.restoreState()


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("PT-B", 8)
    canvas.setFillColor(INK2)
    canvas.drawString(M, H - 12 * mm, "wgsong.pro")
    canvas.setFont("PT-M", 7.4)
    canvas.setFillColor(colors.HexColor("#7B8794"))
    canvas.drawRightString(W - M, H - 12 * mm, "인천공항 라운지 무료 이용 · 공짜 휴게존 · 샤워실 · 2026.12")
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
    canvas.drawString(M, H - 22 * mm, "W G S O N G . P R O   ·   F R E E   P D F   1 9")
    canvas.setFillColor(colors.white)
    canvas.setFont("PT-M", 10)
    canvas.drawString(M, H - 33 * mm, "인천공항 라운지 — 45달러 vs 카드 제휴 0원, 공짜 휴게존은 24시간")
    for i, (big, small) in enumerate([("USD 45", "현장 성인 · 아동 USD 19"),
                                      ("0원", "제휴 카드 · 더라운지 QR"),
                                      ("24시간", "스카이허브 · 냅존")]):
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


def build(out="assets/pdfs/19-incheon-lounge-free.pdf"):
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=M, rightMargin=M,
                          topMargin=20 * mm, bottomMargin=18 * mm,
                          title="인천공항 라운지 무료 이용 체크리스트 (더라운지·PP카드·라운지 위치·무료 휴게존·샤워실) | wgsong.pro",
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
    # ── 1쪽 · 무료 입장 3가지 경로
    st += [Spacer(1, 2 * mm),
           P("2026년 12월 24일 기준 · 인천국제공항 편의시설 안내(airport.kr) · 더라운지·카드사 상품 안내 확인", "cat"),
           Spacer(1, 2 * mm),
           P("인천공항 라운지 무료로 쓰는 법<br/>현장 45달러 vs 카드 제휴 0원", "h1"),
           Spacer(1, 3 * mm),
           P("마티나·스카이허브 현장 요금은 성인 USD 45, 아동 USD 19입니다. 카드 실적과 횟수를 채우면 더라운지 앱 QR, "
             "PP카드, 라운지키로 0원에 들어갑니다. 샤워실은 유료(05:00~23:00), 공짜 휴게존은 24시간까지 한 장에 정리했습니다.", "lead"),
           Spacer(1, 1.5 * mm)]
    st += section_head("01 · 무료 입장 3가지 경로", "카드는 입장권이 아닙니다 — 앱·카드·등록이 필요합니다",
                       "무료로 들어가는 길은 이 세 가지뿐입니다. 내 카드가 어느 경로인지 상품 안내에서 먼저 확인하세요.")
    st += [grid_table(["경로", "이용 방법", "주의 사항"], [
        ("더라운지<br/>(THE LOUNGE)",
         "국내 10개 카드사 · 330여 종 제휴 카드<br/>앱에서 <b>여권 영문명</b>으로 가입 → 카드 등록 → <b>당일 QR 이용권</b> 발급",
         "QR은 발급 후 <b>24시간</b> 유효 · 미사용 자동 취소(약 15분 뒤 횟수 복구) · 본인만 사용 · 양도 불가"),
        ("PP<br/>(프라이어리티 패스)",
         "실물 PP카드 또는 디지털 멤버십<br/>+ <b>당일 탑승권</b>·여권 제시",
         "2026년 국내 카드 혜택은 <b>연회비 50~80만 원대</b> 카드에 주로 남음 · 동반인 USD 35(카드사 제휴 27달러 내외)"),
        ("라운지키 ·<br/>브랜드 등급",
         "카드 뒷면 로고(또는 카드사 앱 QR)<br/>+ 당일 탑승권·여권 제시",
         "카드사·브랜드별 조건과 연간 횟수가 다름 · 국내전용 카드는 해외 라운지 이용 불가"),
    ], [26 * mm, 72 * mm, (CW - 98 * mm)]),
           Spacer(1, 2.4 * mm),
           callout("45달러 vs 0원", "<b>현장 성인 USD 45 · 아동 USD 19 · 36개월 미만 무료 · 최대 3시간.</b> "
                   "카드 실적을 채우면 0원, 못 채우면 더라운지 앱 이용권이 회원 특가 <b>35,000원</b>(정가 60,000원 표시)으로 "
                   "현장 결제보다 저렴합니다. 환율에 따라 원화 청구액이 달라지니 카드사 앱에서 원화 환산액을 확인하세요."),
           Spacer(1, 2.6 * mm),
           callout("더라운지 사용 순서", "① 앱 가입(<b>여권 영문명</b>) → ② 카드 등록·전월 실적 확인 → ③ 공항 도착 후 <b>QR 발급</b> → "
                   "④ 입장 때 <b>QR·탑승권·여권</b> 제시 → ⑤ 남은 횟수 확인. 영문명이 다르거나 실적이 모자라면 '기준 실적 미달'로 거절됩니다."),
           Spacer(1, 3 * mm),
           P("근거: 인천국제공항 편의·공공시설 안내(airport.kr), 더라운지(THE LOUNGE) 앱·운영 안내, 프라이어리티 패스(PP) 공식 안내, "
             "각 카드사 상품 안내(2026-12 확인). 요금·횟수·운영시간은 변경될 수 있으므로 출발 전에 다시 확인하세요.", "note")]

    # ── 2쪽 · 라운지 위치·운영시간 + 카드 조건
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">02 · 라운지 위치·운영시간 · 카드별 실적·횟수</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("인천공항 라운지 지도 — 출국심사 후 면세지역 4층", "h2"),
           Spacer(1, 1.6 * mm),
           grid_table(["터미널", "라운지", "위치 (4층 면세지역)", "운영시간"], [
               ("1터미널", "마티나 (동편)", "11번 게이트 부근", "06:00~22:00"),
               ("1터미널", "마티나 (서편)", "43번 게이트 부근", "06:00~22:00"),
               ("1터미널", "스카이허브 (동편)", "11번 게이트 인근 · 동편 환승구역", "<b>24시간</b> · 21:30~22:00 브레이크"),
               ("1터미널", "스카이허브 (서편)", "42번 게이트 부근 · 서편 환승구역", "<b>24시간</b> · 21:30~22:00 브레이크"),
               ("탑승동", "스카이허브", "4층 중앙 (101~132번 게이트)", "06:00~22:00 · 입장 마감 21:30"),
               ("2터미널", "마티나", "252번 게이트 맞은편", "06:00~22:00"),
               ("2터미널", "마티나 골드", "249번 게이트 맞은편", "06:00~22:00 · <b>PP·더라운지 불가</b>"),
               ("2터미널", "스카이허브 (서편)", "231번 게이트 인근 · 서편 환승구역", "<b>24시간</b> · 21:30~22:00 브레이크"),
               ("2터미널", "스카이허브 (동편)", "268번 게이트 인근 · 동편 환승구역", "<b>24시간</b> · 21:30~22:00 브레이크"),
           ], [18 * mm, 36 * mm, 58 * mm, (CW - 112 * mm)]),
           Spacer(1, 2.2 * mm),
           callout("1터미널 ↔ 2터미널 이동 불가 · 탑승동은 이른 마감", "출발 터미널의 라운지만 이용할 수 있습니다. "
                   "탑승구가 101~132번(탑승동)이면 셔틀트레인을 타기 전에 1터미널 스카이허브를 쓰는 편이 낫습니다 — "
                   "탑승동 스카이허브는 21:30에 입장이 마감됩니다. 마티나 골드는 전용 이용권(회원 특가 45,000원)이 필요합니다."),
           Spacer(1, 3 * mm),
           P("카드별 조건 — 전월 실적과 무료 횟수 (2026년 12월 확인)", "h2"),
           Spacer(1, 1.4 * mm),
           grid_table(["카드", "전월 실적", "무료 횟수", "이용 방법"], [
               ("신한 SOL트래블 체크", "국내 30만 원 이상", "반기 1회 · <b>연 2회</b>", "더라운지 · 본인"),
               ("KB국민 WE:SH Travel", "국내 30만 원 이상", "<b>연 2회</b>", "더라운지 · 본인"),
               ("NH트래블리 체크", "30만 원 이상", "연 1회", "더라운지 · 본인"),
               ("NH 클래시 트래블", "50만 원 이상", "월 2회 · 연 4회", "더라운지 · 본인"),
               ("현대 the Red Edition5", "첫해 누적 50만 원 · 이후 전년 1,000만 원", "월 2회 · 연 10회", "카드사 안내 확인"),
           ], [42 * mm, 52 * mm, 32 * mm, (CW - 126 * mm)]),
           Spacer(1, 2.2 * mm),
           callout("신규 발급은 실적 유예가 있습니다", "발급월(등록월)부터 <b>다음 달 말일까지</b> 전월 실적 없이 이용할 수 있는 상품이 많습니다"
                   "(신한 SOL트래블 체크, KB WE:SH Travel, 현대 아멕스 골드 에디션2 등). 월초에 발급할수록 유예 기간이 길어집니다. "
                   "세금·공과금·상품권·해외 결제는 실적에서 빠지는 카드가 있으니 상품 안내를 확인하세요."),
           Spacer(1, 3 * mm),
           P("근거: 인천국제공항 편의·공공시설 안내(라운지/호텔/휴식, airport.kr 2026-12 확인), 워커힐 마티나 라운지·마티나 골드 안내, "
             "더라운지 스카이허브 이용 안내, 각 카드사 상품 안내(2026-12-11 확인). 라운지 운영시간은 연휴·정비에 따라 바뀔 수 있습니다.", "note")]

    # ── 3쪽 · 무료 휴게존·샤워실 + 체크리스트
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">03 · 공짜 휴게존 vs 유료 샤워실 — 체크리스트</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("돈 안 내고 쉬는 곳은 따로 있습니다", "h2"),
           Spacer(1, 1.6 * mm),
           grid_table(["시설", "위치 (출국심사 후 · 면세지역 4층)", "운영시간"], [
               ("T1 동편 휴게공간", "동편 환승라운지 — <b>냅존(수면실) · 코지존 · 리프레시존</b>", "<b>24시간</b>"),
               ("T1 서편 휴게공간", "서편 환승라운지 — <b>릴렉스존</b> (의자·휴대폰 충전)", "<b>24시간</b>"),
               ("T2 냅존 (서편)", "231번 게이트 부근", "<b>24시간</b>"),
               ("T2 냅존 (동편)", "268번 게이트 부근", "<b>24시간</b>"),
               ("유료 샤워실 T1", "25번 게이트 부근(동편) · 29번 게이트 부근(서편)", "05:00~23:00 · 30분 · 수건 제공"),
               ("유료 샤워실 T2", "231번 게이트 부근(서편) · 268번 게이트 부근(동편)", "05:00~23:00 · 30분 · 수건 제공"),
           ], [30 * mm, 82 * mm, (CW - 112 * mm)]),
           Spacer(1, 2.4 * mm),
           callout("샤워실은 무료가 아닙니다", "인천공항 면세지역 샤워실은 모두 <b>유료</b>이고 <b>05:00~23:00</b>에만 엽니다. "
                   "23시부터 05시까지는 닫힘 → 심야 환승이면 '23시 전에 씻고 눕는' 순서로 짜세요. 마티나(1터미널 동편)·마티나 골드의 "
                   "샤워실은 <b>20:00 마감</b>·선착순입니다. 심사 전이라면 T1 지하 1층 스파앳홈(24시간, 준비 23:30~00:00)이나 "
                   "T2 교통센터 캡슐호텔 다락휴를 이용하세요."),
           Spacer(1, 3 * mm),
           P("출국 전 체크리스트 10", "h2"),
           Spacer(1, 1.6 * mm),
           checklist([
               "내 카드가 <b>더라운지 제휴</b>인지, <b>PP</b>인지, <b>라운지키</b>인지 상품 안내에서 먼저 확인",
               "전월 실적 조건(<b>30만 원 또는 50만 원</b>)과 연간 횟수를 출국 전달에 채워 두기",
               "더라운지 앱에는 <b>여권 영문명 그대로</b> 가입 — 이름이 다르면 입장 거절",
               "QR 이용권은 <b>공항 도착 후 발급</b> — 유효 24시간, 미사용 시 자동 취소",
               "입장 때 <b>QR·탑승권·여권</b> 세 가지를 함께 제시",
               "출국 터미널의 라운지만 이용 — <b>1터미널 ↔ 2터미널 이동 불가</b>",
               "탑승구 101~132번이면 셔틀트레인을 타기 전에 1터미널에서 쉬기 (탑승동은 21:30 마감)",
               "스카이허브 <b>21:30~22:00</b>은 브레이크타임 — 입장 불가 시간 피하기",
               "2터미널 마티나 골드는 <b>PP·더라운지 불가</b> — 전용 이용권(45,000원) 필요",
               "공짜로 자려면 4층 환승라운지 <b>냅존·릴렉스존(24시간)</b>, 씻으려면 <b>23시 전에</b> 유료 샤워실",
           ]),
           Spacer(1, 2.6 * mm),
           callout("준비물", "장거리 비행·냅존 대기를 위해 마이워니 <b>접이식 메모리폼 기내용 목베개 19,400원</b>"
                   "(정가 28,400원 31% 할인 · 배송비 3,000원 · 네이버 브랜드 커넥트), 쿠팡 우디우디 <b>기내용 목베개 31,000원</b>"
                   "(로켓배송 · 쿠팡 파트너스). 허브(프로필 링크) '여행 필수품'과 오늘의 특가에서 볼 수 있으며, 해당 영역은 "
                   "쿠팡 파트너스 및 네이버 브랜드 커넥트 활동의 일환으로 구매 시 일정액의 수수료를 제공받습니다."),
           Spacer(1, 3 * mm),
           P("자주 하는 실수 3가지", "h2"),
           Spacer(1, 1.6 * mm),
           grid_table(["실수", "결과", "예방"], [
               ("카드만 들고 라운지로", "입장 불가 (더라운지·PP는 앱·실물카드 필수)", "더라운지 앱 QR 또는 PP 실물카드 챙기기"),
               ("샤워실이 무료인 줄 알고 23시 이후 방문", "닫혀 있어 못 씻음", "05:00~23:00 운영 · 23시 전에 씻고 눕기"),
               ("마티나 골드에 PP카드로 입장 시도", "입장 불가", "마티나(252번)·스카이허브(231·268번) 이용 또는 전용권 구매"),
           ], [46 * mm, (CW - 46 * mm) / 2, (CW - 46 * mm) / 2]),
           Spacer(1, 3 * mm),
           P("이 자료는 2026년 12월 24일 기준 인천국제공항 편의·공공시설 안내(airport.kr), 더라운지·프라이어리티 패스·운영사 공식 안내와 "
             "카드사 상품 안내로 정리했습니다. 운영시간·요금·카드 조건은 바뀔 수 있으므로 출발 전에 공항 안내(1577-2600)와 카드사 앱에서 "
             "다시 확인하세요. 더 자세한 자료는 wgsong.pro 프로필 링크(허브) 번호 [034]에서 받을 수 있습니다.", "lead"),
           Spacer(1, 2 * mm),
           P("근거: 인천국제공항 편의·공공시설 안내(라운지/호텔/휴식, airport.kr), 워커힐 마티나 라운지·마티나 골드 안내, "
             "더라운지(THE LOUNGE) 스카이허브 이용 안내, 프라이어리티 패스(PP) 공식 안내, 각 카드사 상품 안내(2026-12 확인).", "note")]

    doc.build([NextPageTemplate("body")] + st)
    print("built", out)


if __name__ == "__main__":
    build()
