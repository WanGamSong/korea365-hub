#!/usr/bin/env python3
"""14 · 저가항공 수하물 초과 체크리스트 PDF (reportlab)."""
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
    out = [Spacer(1, 5 * mm), P(eb, "eb"), P(title, "h2")]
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
    canvas.drawRightString(W - M, H - 12 * mm, "저가항공 수하물 초과 체크리스트 · 2026.12")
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
    canvas.drawString(M, H - 22 * mm, "W G S O N G . P R O   ·   F R E E   P D F   1 4")
    canvas.setFillColor(colors.white)
    canvas.setFont("PT-M", 10)
    canvas.drawString(M, H - 33 * mm, "저가항공 수하물 초과 · 공항 요금 vs 사전 구매")
    for i, (big, small) in enumerate([("10kg", "기내 수하물 한도"),
                                      ("15,000원", "공항 초과 1kg (제주 일본)"),
                                      ("65,000원", "기내 13kg 탑승구 예시")]):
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


def build(out="assets/pdfs/14-lcc-baggage-fees.pdf"):
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=M, rightMargin=M,
                          topMargin=20 * mm, bottomMargin=18 * mm,
                          title="저가항공 수하물 초과 체크리스트 | wgsong.pro",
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
    # ── 1쪽 · 기본 규정
    st += [Spacer(1, 2 * mm),
           P("2026년 12월 22일 기준 · 제주항공·진에어·트리니티항공 홈페이지 안내 확인", "cat"),
           Spacer(1, 2 * mm),
           P("저가항공 수하물<br/>기내·위탁 기준과 초과 요금", "h1"),
           Spacer(1, 3 * mm),
           P("일본 노선 기내 가방이 13kg이면 탑승구에서 65,000원이 나올 수 있습니다. "
             "저가항공 세 곳의 기내 10kg·위탁 15kg 기준과, 넘쳤을 때 공항에서 내는 돈과 "
             "미리 사는 돈을 같은 기준으로 정리했습니다.", "lead"),
           Spacer(1, 2.5 * mm)]
    st += section_head("01 · 10kg / 15kg / 32kg — 세 항공사 기본 규정", "기내·위탁 수하물 한 표",
                       "항공사마다 운임 이름과 무료 위탁 무게가 다릅니다. 예약 확인 화면의 운임 이름을 먼저 보고 아래 표와 맞춰 보세요.")
    st += [grid_table(["항목", "제주항공", "진에어", "트리니티항공 (옛 티웨이)"], [
        ("기내 휴대", "가방 1개 + 개인 소지품 1개<br/><b>합산 10kg</b> (면세품 포함)", "가방 1개 <b>10kg</b> + 노트북 가방·핸드백 1개<br/>(일부 노선 12kg)", "가방 1개 + 개인 소지품 1개<br/><b>합산 10kg</b> (면세품 포함)"),
        ("기내 크기", "40 × 20 × 55cm<br/>세 변 합 115cm<br/>개인 소지품 40×30×15cm", "40 × 20 × 55cm 미만<br/>세 변 합 115cm<br/>개인 소지품 40×30×15cm", "40 × 20 × 55cm<br/>세 변 합 115cm<br/>개인 소지품 40×30×15cm"),
        ("무료 위탁<br/>(국제선)", "스탠다드 <b>15kg</b> · 비즈 라이트 30kg<br/>베이직 <b>0kg</b> · 괌/사이판 스탠다드 23kg 1개", "국내·일본·중국·홍콩·대만·동남아 <b>15kg</b><br/>괌 23kg 2개", "스마트 <b>15kg</b> · 일반 20kg · 비즈니스 30kg<br/>이벤트 <b>0kg</b> (몽골·싱가포르·호주·유럽·미주 제외)"),
        ("위탁 크기", "세 변 합 <b>158cm</b>", "세 변 합 <b>203cm</b>", "세 변 합 <b>203cm</b>"),
        ("1개 최대 무게", "<b>32kg</b> (넘으면 나눠서 포장)", "<b>32kg</b>", "<b>32kg</b>"),
        ("탑승구 위탁<br/>수수료", "기내 수하물 위탁 · 탑승구 <b>20,000원</b>", "국제선 첫 가방 <b>30,000원</b><br/>둘째 60,000원 · 셋째 90,000원", "국제선 <b>20,000원</b><br/>국내선 10,000원 (+ 초과 중량 요금)"),
    ], [22 * mm, (CW - 22 * mm) / 3, (CW - 22 * mm) / 3, (CW - 22 * mm) / 3]),
           Spacer(1, 3.5 * mm),
           callout("핵심", "기내 수하물 10kg에는 <b>공항에서 산 면세품도 포함</b>됩니다. 기내 가방 무게·크기·개수를 "
                   "넘기면 탑승구에서 위탁 처리되고, 위탁 수수료와 초과 중량 요금이 함께 붙습니다."),
           Spacer(1, 2 * mm),
           P("근거: 제주항공 「수하물 규정 안내·수하물 운임」(jejuair.net, 2026-12-22 확인), 진에어 「수하물 안내」 및 "
             "탑승구 위탁 수하물 처리 수수료 공지(2023-06-19~), 트리니티항공 「무료/위탁 수하물·수하물 추가 구매」"
             "(twayair.com, 2026-12-22 확인).", "note")]

    # ── 2쪽 · 초과 요금
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">02 · 넘쳤을 때 — 공항 카운터 vs 온라인 사전 구매</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("공항에서 1kg씩 vs 미리 5kg씩 — 어디서 사는 게 싼가", "h2"),
           Spacer(1, 1.6 * mm),
           P("공항 카운터는 1kg 단위, 온라인 사전 구매는 5kg 단위로 팝니다. 넘친 무게가 적으면 공항이, "
             "많으면 사전 구매가 쌉니다. 아래는 한국 출발 일본 노선 기준입니다.", "lead"),
           Spacer(1, 3 * mm),
           grid_table(["항공사 (일본 노선)", "공항 카운터", "온라인 사전 구매", "갈림길"], [
               ("제주항공", "추가 <b>1kg당 15,000원</b><br/>(2kg 30,000 · 3kg 45,000)<br/>베이직 첫 15kg 공항 75,000원",
                "추가 <b>5kg 40,000원</b><br/>베이직 첫 15kg 사전 40,000원", "1~2kg 공항<br/><b>3kg부터 사전</b>"),
               ("진에어", "추가 <b>1kg당 12,000원</b><br/>(2kg 24,000 · 3kg 36,000 · 4kg 48,000)",
                "추가 <b>5kg 45,000원</b>", "1~3kg 공항<br/><b>4kg부터 사전</b>"),
               ("트리니티항공", "추가 <b>1kg당 15,000원</b><br/>기내 13kg 탑승구 예시 65,000원<br/>(45,000 + 위탁 수수료 20,000)",
                "사전 위탁 수하물 구매 가능<br/>(출발 25시간 전 마감)", "노선·운임별<br/>요금 조회"),
           ], [24 * mm, (CW - 24 * mm) / 4, (CW - 24 * mm) / 4, (CW - 24 * mm) / 4 * 1.55]),
           Spacer(1, 3 * mm),
           P("제주항공 일본 노선 — 넘친 무게별 비용 (스탠다드 15kg 기준)", "h2"),
           Spacer(1, 1.6 * mm),
           grid_table(["넘친 무게", "1kg", "2kg", "3kg", "4kg", "5kg"], [
               ("공항 카운터 (1kg 15,000원)", "15,000", "30,000", "45,000", "60,000", "75,000"),
               ("온라인 사전 5kg (40,000원)", "40,000", "40,000", "40,000", "40,000", "40,000"),
               ("더 싼 쪽", "공항", "공항", "<b>사전</b>", "<b>사전</b>", "<b>사전</b>"),
           ], [46 * mm, (CW - 46 * mm) / 5, (CW - 46 * mm) / 5, (CW - 46 * mm) / 5, (CW - 46 * mm) / 5, (CW - 46 * mm) / 5]),
           Spacer(1, 3 * mm),
           grid_table(["사전 구매 마감", "제주항공", "진에어", "트리니티항공"], [
               ("구매·취소 마감", "첫 구간 출발 <b>24시간 전</b>", "출발 <b>4시간 전</b>", "출발 <b>25시간 전</b>"),
               ("공항 요금 기준", "예약일과 무관, 출발 당일 요금", "출발 당일 현장 요금", "출발 당일 현장 요금"),
           ], [26 * mm, (CW - 26 * mm) / 3, (CW - 26 * mm) / 3, (CW - 26 * mm) / 3]),
           Spacer(1, 3.5 * mm),
           callout("예시", "기내 가방이 13kg이라 탑승구에서 걸리면 — 진에어 국제선은 초과 3kg × 12,000원 = 36,000원 + "
                   "탑승구 위탁 수수료 30,000원 = <b>66,000원</b>, 트리니티항공은 3kg × 15,000원 = 45,000원 + 20,000원 = "
                   "<b>65,000원</b>입니다. 출발 전에 10kg 안으로 줄이면 이 돈은 0원입니다."),
           Spacer(1, 3.5 * mm),
           P("제주항공 노선별 공항 초과 요금 (한국 출발 · 원화 기준)", "h2"),
           Spacer(1, 1.6 * mm),
           grid_table(["노선", "공항 추가 1kg", "온라인 사전 5kg", "베이직 첫 15kg (사전 / 공항)"], [
               ("국내선", "3,000원", "10,000원", "— (스탠다드 15kg 포함)"),
               ("일본 · 중국 산둥성", "<b>15,000원</b>", "<b>40,000원</b>", "40,000원 / 75,000원"),
               ("중국(산둥 외)·홍콩·마카오·대만·몽골", "18,000원", "50,000원", "50,000원 / 90,000원"),
               ("태국·베트남·말레이시아·필리핀·라오스·싱가포르", "21,000원", "60,000원", "60,000원 / 105,000원"),
               ("인도네시아", "24,000원", "70,000원", "70,000원 / 120,000원"),
           ], [46 * mm, (CW - 46 * mm) / 3, (CW - 46 * mm) / 3, (CW - 46 * mm) / 3]),
           Spacer(1, 2 * mm),
           P("근거: 제주항공 「수하물 운임」(국내선·일본 노선·동남아 요금표, 2026-12-22 확인 — 공항 요금은 2026-10-15 인상), "
             "진에어 「부가서비스 요금표·수하물 안내」, 트리니티항공 「수하물 추가 구매」 계산 예시·요금표(twayair.com, "
             "2026-12-22 확인). 해외 출발편은 현지 통화(또는 USD) 기준이라 금액이 다를 수 있습니다.", "note")]

    # ── 3쪽 · 체크리스트
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">03 · 출발 전 체크리스트</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("짐 싸기 전에 무게부터 — 체크리스트 10", "h2"),
           Spacer(1, 1.6 * mm),
           P("공항 카운터에서 무게가 넘쳐 초과 요금을 내는 일은 대부분 집에서 1분 재지 않아서 생깁니다. "
             "출발 전에 아래 10가지만 확인하세요.", "lead"),
           Spacer(1, 3 * mm),
           checklist([
               "예약 확인 화면에서 <b>운임 이름</b> 확인 — 제주 베이직 0kg·스탠다드 15kg / 진에어 15kg / 트리니티 이벤트 0kg·스마트 15kg·일반 20kg",
               "기내 가방 <b>10kg 이하</b> — 개인 소지품(노트북 가방·핸드백)과 <b>면세품도 포함</b>",
               "기내 가방 크기 <b>40 × 20 × 55cm · 세 변 합 115cm</b>, 개인 소지품 40 × 30 × 15cm",
               "위탁 가방 1개 <b>32kg 이하</b> — 넘으면 나눠서 포장. 세 변 합 제주 158cm / 진에어·트리니티 203cm",
               "집에서 <b>수하물 저울</b>로 먼저 무게 재기 — 공항 저울과 오차를 감안해 <b>1~2kg 여유</b> 두기",
               "제주항공 일본 노선: 1~2kg 초과는 공항, <b>3kg부터는 사전 5kg(40,000원)</b>이 싸다",
               "진에어 일본 노선: 1~3kg 초과는 공항, <b>4kg부터는 사전 5kg(45,000원)</b>이 싸다",
               "사전 구매 마감 — 제주 <b>출발 24시간 전</b> · 진에어 <b>4시간 전</b> · 트리니티 <b>25시간 전</b>",
               "탑승구에서 걸리면 위탁 수수료까지 — 진에어 국제선 30,000원~, 트리니티 20,000원, 제주 20,000원",
               "압축 파우치로 부피를 줄이고, 무거운 옷·신발은 <b>위탁</b>으로 돌려 기내 가방을 가볍게",
           ]),
           Spacer(1, 3 * mm),
           callout("준비물", "출발 전 무게를 재는 <b>자가충전 수하물 저울(25,900원)</b>과 부피를 줄이는 "
                   "<b>압축 파우치 7종(12,900원)</b>은 허브(프로필 링크)의 '여행 필수품 추천' 섹션에서 볼 수 있습니다. "
                   "이 영역의 링크는 네이버 브랜드 커넥트 활동의 일환으로, 구매 시 일정액의 수수료를 제공받습니다."),
           Spacer(1, 3.5 * mm),
           P("무게 줄이는 순서 5단계", "h2"),
           Spacer(1, 1.8 * mm),
           checklist([
               "<b>1. 먼저 잰다</b> — 캐리어(손잡이·바퀴 포함)를 들고 수하물 저울로 측정, 1~2kg 여유를 남긴다",
               "<b>2. 무거운 것을 옮긴다</b> — 두꺼운 외투·신발은 부츠까지 착용하고, 무거운 소지품은 위탁 가방으로",
               "<b>3. 부피를 줄인다</b> — 압축 파우치로 옷을 세로로 세워 담고, 세면용품은 소용량으로",
               "<b>4. 5kg 묶음을 고른다</b> — 위탁이 3kg(진에어 4kg) 넘게 초과하면 온라인 사전 구매로 5kg 단위 조정",
               "<b>5. 출발 전날 다시 잰다</b> — 면세품·기내 가방까지 합산 10kg 안인지 마지막 확인",
           ]),
           Spacer(1, 3.5 * mm),
           P("자주 하는 실수 3가지", "h2"),
           Spacer(1, 1.6 * mm),
           grid_table(["실수", "결과", "예방"], [
               ("기내 캐리어만 9kg로 맞췄는데 면세품 2kg를 더해 11kg", "탑승구 위탁 수수료 + 초과 요금", "면세품까지 합산 10kg로 계산"),
               ("위탁 가방 1개가 32kg을 넘음", "나눠서 다시 포장하거나 부칠 수 없음", "1개 32kg 이하 · 두 가방으로 분산"),
               ("세 변 합 158cm·203cm 차이를 모름", "크기 초과로 운송 거절 가능", "제주 158cm / 진에어·트리니티 203cm 확인"),
           ], [58 * mm, (CW - 58 * mm) / 2, (CW - 58 * mm) / 2]),
           Spacer(1, 3.5 * mm),
           P("문의: 제주항공 1599-1500 · 진에어 1600-6200 · 트리니티항공 1688-8686. "
             "이 자료는 2026년 12월 22일 각 항공사 홈페이지 기준이며, 운임·요금·규정은 사정에 따라 바뀔 수 있으니 "
             "출발 전에 예약한 노선의 공식 안내를 다시 확인하세요. 더 자세한 자료는 wgsong.pro 프로필 링크(허브)"
             "에서 무료로 받을 수 있습니다.", "lead"),
           Spacer(1, 2.5 * mm),
           P("근거: 제주항공 「수하물 규정 안내·수하물 운임」(jejuair.net), 진에어 「수하물 안내·탑승구 위탁 수하물 처리 "
             "수수료 안내」, 트리니티항공 「무료/위탁 수하물·수하물 추가 구매」(twayair.com) — 모두 2026-12-22 확인.", "note")]

    doc.build([NextPageTemplate("body")] + st)
    print("built", out)


if __name__ == "__main__":
    build()
