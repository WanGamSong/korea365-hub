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


def cover(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(colors.HexColor("#101B27"))
    canvas.rect(0, H - 96 * mm, W, 96 * mm, stroke=0, fill=1)
    canvas.setFillColor(colors.HexColor("#8FC1EC"))
    canvas.setFont("PT-EB", 8.4)
    canvas.drawString(M, H - 22 * mm, "W G S O N G . P R O   ·   F R E E   P D F   1 8")
    canvas.setFillColor(colors.white)
    canvas.setFont("PT-M", 10)
    canvas.drawString(M, H - 33 * mm, "인천공항 → 서울역 — 택시 7만 원 vs 일반열차 4,750원, 짐 보관은 별도")
    for i, (big, small) in enumerate([("4,750원", "공항철도 일반열차 · 59분"),
                                      ("13,000원", "직통열차 · 43분 · 지정좌석"),
                                      ("5,000원~", "짐 보관 24시간 · T1·T2")]):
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


def build(out="assets/pdfs/18-airport-to-seoul-transfer.pdf"):
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=M, rightMargin=M,
                          topMargin=20 * mm, bottomMargin=18 * mm,
                          title="인천공항 → 서울역 이동 비교 체크리스트 (공항철도·리무진·택시·짐 보관) | wgsong.pro",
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
    # ── 1쪽 · 네 가지 이동 수단 비교
    st += [Spacer(1, 2 * mm),
           P("2026년 12월 24일 기준 · 공항철도 공식 운임·소개 · 서울시 택시요금 · 공항리무진 공지 확인", "cat"),
           Spacer(1, 2 * mm),
           P("인천공항 → 서울역 이동<br/>택시 7만 원 vs 공항철도 4,750원", "h1"),
           Spacer(1, 3 * mm),
           P("공항철도 일반열차 4,750원, 직통열차 13,000원, 리무진버스 17,000~18,000원, 택시 65,000~75,000원. "
             "수하물 보관과 서울역 도심공항터미널까지 한 장에 정리했습니다.", "lead"),
           Spacer(1, 1.5 * mm)]
    st += section_head("01 · 네 가지 이동 수단 한눈에", "요금과 시간이 이렇게 갈립니다",
                       "모두 인천공항 1터미널 출발 · 주간 기준입니다. 공항철도는 서울역이 종점, 리무진·택시는 교통 상황에 따라 늘어납니다.")
    st += [grid_table(["수단", "요금", "시간", "특징"], [
        ("일반열차<br/>(공항철도)", "<b>4,750원</b>(T1)<br/>5,350원(T2)", "<b>59분</b>(T1)<br/>66분(T2)",
         "교통카드 · 환승역 8개(공덕·홍대입구·김포공항 등) · 1회용 카드 +100원"),
        ("직통열차<br/>(공항철도)", "<b>13,000원</b><br/>정상 18,500·19,100원", "<b>43분</b>(T1)<br/>51분(T2)",
         "무정차 · 지정좌석 · 서울역 도심공항터미널 무료 이용"),
        ("리무진버스", "17,000~18,000원", "60~90분", "선착순 · 교통 정체 영향 · 서울역 3번 출구 정류소 폐쇄(2026.11)"),
        ("택시", "65,000~75,000원<br/>+ 통행료 3,200원", "60~70분", "심야 40% 할증(23~02시) · 4인 나누면 1인 약 1.8만 원 · 인터내셔널택시 정액 85,000원"),
    ], [22 * mm, 30 * mm, 22 * mm, (CW - 74 * mm)]),
           Spacer(1, 2.2 * mm),
           callout("16분 vs 8,250원", "<b>직통열차와 일반열차의 차이는 1터미널 기준 16분, 8,250원입니다.</b> "
                   "43분 vs 59분, 13,000원 vs 4,750원. 지정좌석과 서울역 도심공항터미널 무료 체크인(직통 승차권 필요)까지 쓰면 "
                   "짐이 많거나 출국 전 짐을 부칠 때는 직통이, 짐이 가볍고 급하지 않다면 일반열차가 유리합니다."),
           Spacer(1, 1.8 * mm),
           P("※ 2터미널 기준: 직통 51분 13,000원, 일반 66분 5,350원(차이 15분·7,650원). 일반열차는 일부 열차 2~6분 추가. "
             "택시는 주간 미터 기준 + 통행료(영종대교 3,200원) 별도이며, 공항→서울은 시계외 할증이 없습니다. "
             "근거: 공항철도 공식(직통열차 소개·일반열차 운임안내·소개), 서울시 물가정보 택시요금, 공항리무진 공지·요금 안내.", "note")]

    # ── 2쪽 · 공항철도 자세히 + 리무진·택시 + 도심공항터미널
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">02 · 공항철도 일반열차 vs 직통열차 · 리무진 · 택시 · 도심공항터미널</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("같은 선로, 다른 열차 — 일반열차와 직통열차", "h2"),
           Spacer(1, 1.6 * mm),
           grid_table(["구분", "일반열차", "직통열차"], [
               ("어른 요금", "T1 <b>4,750원</b> · T2 5,350원 (교통카드)", "<b>13,000원</b> (정상 18,500·19,100원 · 어린이 9,500원)"),
               ("소요시간", "T1 59분 · T2 66분 (일부 2~6분 추가)", "T1 <b>43분</b> · T2 51분 · 무정차"),
               ("정차역", "공덕 · 홍대입구 · DMC · 마곡나루 · 김포공항 · 계양 · 검암 · 청라 · 서울역(8개 환승역)", "서울역 → 인천공항 1터미널 → 2터미널"),
               ("좌석 · 승차", "자유석 · 교통카드 태그 (1회용은 +100원, 보증금 500원 환급)", "지정좌석 · 별도 승차권(홈·역 발매기·창구)"),
               ("도심공항터미널", "이용 불가", "서울역 도심공항터미널 무료 이용"),
           ], [24 * mm, (CW - 24 * mm) * 0.52, (CW - 24 * mm) * 0.48]),
           Spacer(1, 2.6 * mm),
           P("역별 일반열차 운임 (어른 · 교통카드, → 인천공항)", "h2"),
           Spacer(1, 1.4 * mm),
           grid_table(["출발역", "1터미널", "2터미널", "출발역", "1터미널", "2터미널"], [
               ("서울역", "<b>4,750원</b>", "5,350원", "김포공항", "4,350원", "4,950원"),
               ("공덕", "4,650원", "5,250원", "계양", "3,850원", "4,450원"),
               ("홍대입구", "4,650원", "5,250원", "검암", "3,200원", "3,800원"),
               ("디지털미디어시티", "4,550원", "5,150원", "청라국제도시", "2,600원", "3,200원"),
           ], [30 * mm, 22 * mm, 22 * mm, 30 * mm, 22 * mm, (CW - 126 * mm)]),
           Spacer(1, 2.4 * mm),
           callout("직통열차 10월 23일부터 하루 56회", "11~18시 상·하행 각 2회씩 하루 4회 늘어 <b>평균 배차 35분</b>(기존 39분)으로 짧아졌습니다. "
                   "어른 13,000원은 정상운임 18,500원(T1)·19,100원(T2)이 적용된 할인 운임입니다. (공항철도 보도자료 2026-10-21)"),
           Spacer(1, 3 * mm),
           P("리무진버스 · 택시 — 금액과 주의점", "h2"),
           Spacer(1, 1.4 * mm),
           grid_table(["구분", "요금 · 시간", "알아둘 점"], [
               ("리무진버스 주간", "공항리무진 6001·6015 <b>17,000원</b> · K공항리무진 6701 18,000원 · 60~90분",
                "사전 예약 없이 선착순 · 서울역 3번 출구 정류소는 2026년 11월 폐쇄 안내"),
               ("리무진버스 심야", "N6000·N6002 17,000원 · N6701·N6703 18,000원", "강남·청량리·동대문·광나루 방면 (서울역행 심야는 N6701)"),
               ("택시 (주간)", "65,000~75,000원 + 통행료 3,200원 · 60~70분", "심야 할증 22~23시·02~04시 20%, 23~02시 40% · 4인 나누면 1인 약 1.8만 원"),
               ("인터내셔널택시", "정액 85,000원 (중구·종로·용산) · 통행료 포함", "마포(홍대) 75,000원 · 강남·서초 90,000원 · 잠실 95,000원"),
           ], [26 * mm, 62 * mm, (CW - 88 * mm)]),
           Spacer(1, 3 * mm),
           P("서울역 도심공항터미널 — 짐 부치고 출국심사까지", "h2"),
           Spacer(1, 1.4 * mm),
           grid_table(["항목", "내용"], [
               ("위치 · 이용 자격", "공항철도 서울역 지하 2층 · <b>당일 인천공항 출발 국제선 + 직통열차 승차권</b> (수속 자체는 무료)"),
               ("시간", "탑승수속 05:20~19:00(접수 18:50) · 출국심사 05:30~19:00"),
               ("수속 마감", "<b>1터미널 출발 3시간 전 · 2터미널 출발 3시간 20분 전</b> (예: 17시 출발 → T1 14:00, T2 13:40)"),
               ("가능 항공사", "2터미널: 대한항공·아시아나·에어서울 / 1터미널: 제주항공·트리니티항공·이스타항공 (공동운항은 실제 운항사 기준)"),
               ("제외", "괌·사이판 등 미주 노선 · 휠체어 등 직원 도움 필요 승객 · 155cm 이상 대형 수하물 · 항공권 구매·변경"),
           ], [26 * mm, (CW - 26 * mm)]),
           Spacer(1, 2.4 * mm),
           P("근거: 공항철도 공식 누리집(직통열차 소개·일반열차 운임안내·일반열차 소개·도심공항터미널 이용안내), 공항철도 보도자료(2026-10-21), "
             "인천국제공항 도심공항터미널 안내, 공항리무진 공지(2026-11-09)·요금 안내, 서울시 물가정보 택시요금(2023-02-01 적용).", "note")]

    # ── 3쪽 · 짐 보관 + 체크리스트
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">03 · 공항 짐 보관 — T1·T2 요금과 체크리스트</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("짐 보관은 터미널·크기별로 요금이 다릅니다", "h2"),
           Spacer(1, 1.6 * mm),
           grid_table(["터미널 · 업체", "위치 · 운영", "24시간 요금 (캐리어)"], [
               ("1터미널<br/>짐캐리", "3층 서편 N 카운터 부근(<b>24시간</b>) · 3층 동편 B 카운터 부근(07~21시) · 지하 1층 공항철도 개찰구 옆(07~22시, 4시간 기준)",
                "최장변 55cm 이하 <b>5,000원</b> · 56~70cm 8,000원 · 71cm 이상 10,000원 · 외투 1벌 3,000원(4벌 10,000원)"),
               ("2터미널<br/>한진택배", "3층 서편 1번 게이트 부근(<b>24시간</b>) · 1층 서편 끝 1번 게이트(07~21시)",
                "<b>24시간 5,000원~20,000원</b> (S 1kg·90cm 5,000 / M 10kg·120cm 6,000 / L 20kg·140cm 7,000 / XL 30kg·160cm 10,000) · <b>4시간 이내 5,000원</b>"),
           ], [22 * mm, 66 * mm, (CW - 88 * mm)]),
           Spacer(1, 2.4 * mm),
           callout("T1에 맡긴 짐은 T2에서 못 찾습니다", "제1터미널은 짐캐리, 제2터미널은 한진택배로 업체가 다릅니다. 캐리어 크기 기준도 달라서 "
                   "(T1 최장변, T2 무게+세 변의 합) 같은 캐리어도 요금 구간이 바뀔 수 있습니다. 밤늦게 찾을 때는 24시간 매장(서편)을 이용하세요."),
           Spacer(1, 3 * mm),
           P("출발 전 체크리스트 10", "h2"),
           Spacer(1, 1.6 * mm),
           checklist([
               "짐이 많으면 <b>일반열차 4,750원</b>보다 <b>직통열차 13,000원</b> — 지정좌석·도심공항터미널 무료 체크인",
               "홍대·공덕·김포공항이 목적지면 <b>일반열차</b>가 바로 섭니다(전철 환승 적음)",
               "2터미널 도착이면 일반열차 5,350원, 직통 13,000원 — T1보다 600~1,000원 차이",
               "1회용 교통카드는 <b>+100원</b>, 보증금 500원은 도착역에서 환급",
               "서울역 도심공항터미널은 <b>직통열차 승차권</b>이 있어야 무료 — <b>T1 3시간 전·T2 3시간 20분 전</b> 마감",
               "리무진버스는 <b>예약 없이 선착순</b> — 정류소 위치와 서울역 3번 출구 폐쇄(2026.11) 확인",
               "택시는 <b>23~02시 40% 할증</b> — 늦게 도착하면 인터내셔널택시 정액(85,000원)과 비교",
               "짐 보관은 <b>T1 짐캐리(최장변 기준)</b>·<b>T2 한진택배(무게·세 변 합)</b> — 24시간 매장은 서편",
               "4시간 안에 찾는다면 <b>T2 한진택배 4시간 이내 5,000원</b> · T1은 24시간 요금",
               "캐리어 살 땐 <b>최장변 55cm 이하(기내용)</b>이면 짐 보관료가 가장 낮습니다",
           ]),
           Spacer(1, 2.6 * mm),
           callout("준비물", "스위스밀리터리 <b>20인치 기내용 캐리어 138,000원</b>(로켓배송 · 쿠팡 파트너스), 캄스 S클래식 PC "
                   "<b>24인치 캐리어 235,000원</b>(정가 365,000원 35% 할인 · 네이버 브랜드 커넥트). 허브(프로필 링크) '여행 필수품'과 "
                   "오늘의 특가에서 볼 수 있으며, 해당 영역은 쿠팡 파트너스 및 네이버 브랜드 커넥트 활동의 일환으로 구매 시 일정액의 수수료를 제공받습니다."),
           Spacer(1, 3 * mm),
           P("자주 하는 실수 3가지", "h2"),
           Spacer(1, 1.6 * mm),
           grid_table(["실수", "결과", "예방"], [
               ("직통열차 승차권 없이 도심공항터미널 방문", "체크인·출국심사 이용 불가", "먼저 직통열차 승차권 구매 (수속 자체는 무료)"),
               ("T1에 맡기고 T2에서 찾기", "다른 업체라 찾을 수 없음", "맡긴 터미널에서 찾기 · 24시간 매장은 서편"),
               ("택시 심야 할증 계산 누락", "7만 원대가 9만 원대로", "23~02시 40% · 정액 85,000원과 비교"),
           ], [42 * mm, (CW - 42 * mm) / 2, (CW - 42 * mm) / 2]),
           Spacer(1, 3 * mm),
           P("이 자료는 2026년 12월 24일 기준 공항철도·인천국제공항·공항리무진·서울시 공식 안내와 짐캐리·한진택배 요금표로 정리했습니다. "
             "요금·운행 시각·보관 기준은 바뀔 수 있으므로 출발 전에 공식 안내를 다시 확인하세요. 더 자세한 자료는 wgsong.pro "
             "프로필 링크(허브) 번호 [033]에서 받을 수 있습니다.", "lead"),
           Spacer(1, 2 * mm),
           P("근거: 공항철도 누리집(airportrailroad.com), 공항철도 보도자료(2026-10-21), 인천국제공항 도심공항터미널 안내, "
             "공항리무진 공지(2026-11-09)·요금 안내, 서울시 물가정보, 짐캐리·한진택배 보관 요금표. · 2026-12-24 확인.", "note")]

    doc.build([NextPageTemplate("body")] + st)
    print("built", out)


if __name__ == "__main__":
    build()
