#!/usr/bin/env python3
"""11 · 공항 수하물 사고(파손·지연·분실) 대처 체크리스트 PDF (reportlab)."""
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


def numbered(items):
    rows = [[P(n, "num"), P(t, "body")] for n, t in items]
    t = Table(rows, colWidths=[10 * mm, CW - 10 * mm], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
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
    canvas.drawRightString(W - M, H - 12 * mm, "공항 수하물 사고 대처 체크리스트 · 2026.12")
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
    canvas.drawString(M, H - 22 * mm, "W G S O N G . P R O   ·   F R E E   P D F   1 1")
    canvas.setFillColor(colors.white)
    canvas.setFont("PT-M", 10)
    canvas.drawString(M, H - 33 * mm, "공항 수하물 사고 · 파손 · 지연 · 분실")
    for i, (big, small) in enumerate([("7일", "파손 서면 신고"),
                                      ("21일", "지연 이의 · 분실 기준"),
                                      ("1,519 SDR", "국제선 배상 한도")]):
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


def build(out="assets/pdfs/11-baggage-claim.pdf"):
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=M, rightMargin=M,
                          topMargin=20 * mm, bottomMargin=18 * mm,
                          title="공항 수하물 사고 대처 체크리스트 | wgsong.pro",
                          author="wgsong.pro")
    frame1 = Frame(M, 18 * mm, CW, H - 18 * mm - 104 * mm, id="f1",
                   leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    frame_n = Frame(M, 18 * mm, CW, H - 38 * mm, id="fn",
                    leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([
        PageTemplate(id="cover", frames=[frame1], onPage=cover),
        PageTemplate(id="body", frames=[frame_n], onPage=header_on if False else header_footer),
    ])

    st = []
    # ── 1쪽 · 공항에서 PIR
    st += [Spacer(1, 2 * mm),
           P("2026년 12월 기준 · 인천공항·대한항공 안내 확인", "cat"),
           Spacer(1, 2 * mm),
           P("공항 수하물 사고<br/>파손·지연·분실 대처 체크리스트", "h1"),
           Spacer(1, 3 * mm),
           P("위탁수하물이 깨지거나 늦게 오거나 사라졌을 때, 배상은 공항 수하물 수취대에서 시작됩니다. "
             "짐을 받은 뒤 7일·21일 기한이 있고, 국제선 배상 한도는 1인당 1,519 SDR입니다. "
             "공항에서 받아 둘 서류와 기한 안에 해야 할 일만 순서대로 정리했습니다.", "lead"),
           Spacer(1, 2.5 * mm)]
    st += section_head("01 · AT THE AIRPORT — PIR", "공항을 나서기 전 — PIR 한 장이 모든 청구의 출발점",
                       "짐이 깨진 채 나왔거나 나오지 않는다면, 수하물 수취 구역을 벗어나기 전에 항공사 수하물 "
                       "서비스 카운터로 가세요. 인천국제공항은 파손을 확인 즉시 수취대 뒤편 분실수하물 안내카운터에 "
                       "신고하라고 안내합니다(제1·2여객터미널 1층 수하물 수취 구역).")
    st += [grid_table(["항목", "내용"], [
        ("PIR", "<b>Property Irregularity Report</b>(수하물 사고 신고서) — 접수번호(파일 참조번호)를 받아 사진으로 보관"),
        ("챙길 것", "수하물표(짐표) · 탑승권 · 가방 색·브랜드·외관 특징 · 체류지 주소와 연락처"),
        ("파손 사진", "가방 전체 + 파손 부위 + 짐표가 함께 찍히게, 직원 보는 앞에서 촬영"),
        ("지연 배송", "숙소(호텔) 주소·연락처, 일정이 바뀌면 알릴 일정까지 적기"),
        ("어느 항공사", "실제로 타고 온 <b>마지막 구간 항공사</b>(경유 시) · 공동운항은 탑승 항공사도 확인"),
        ("내용품", "가방에 든 물건 목록·수량을 그 자리에서 메모 — 나중에 가격 증빙으로 사용"),
    ], [30 * mm, CW - 30 * mm]),
           Spacer(1, 3.5 * mm),
           callout("주의", "공항에서 <b>구두로만</b> 말하고 끝내지 마세요. PIR을 받았더라도 기한 안에 항공사 "
                   "이메일·앱으로 <b>서면 이의</b>를 한 번 더 남겨 두면 안전합니다."),
           Spacer(1, 2 * mm),
           P("근거: 인천국제공항 「수하물 분실 및 파손」 안내, 대한항공 「수하물 지연·파손 신고」 안내(2026-12 확인).", "note")]

    # ── 2쪽 · 기한과 배상 한도
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">02 · DEADLINES — 7일 · 21일</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("받은 날부터 7일 · 지연은 21일 — 기한을 넘기면 청구가 막힙니다", "h2"),
           Spacer(1, 1.6 * mm),
           P("국제선(몬트리올 협약) 기준입니다. 상법 제911조도 파손 7일·지연 21일 이의를 정하고 있습니다. "
             "기한 안에 서면으로 이의를 내지 않으면 사기 등 예외 없이 운송인을 상대로 소송할 수 없습니다.", "lead"),
           Spacer(1, 3 * mm),
           grid_table(["상황", "기한", "내용"], [
               ("파손·내용물 일부 분실", "<b>받은 날부터 7일</b>", "발견 즉시, 늦어도 받은 날부터 7일 안에 서면 이의 (협약 제31조·상법 제911조)"),
               ("지연", "<b>21일</b>", "짐을 처분할 수 있게 된 날부터 21일 안에 서면 이의"),
               ("분실", "도착 예정일부터 <b>21일</b>", "21일이 지나도 안 오면 분실로 보고 권리 행사 (협약 제17조)"),
               ("소송", "2년", "도착일(또는 도착했어야 할 날)부터 2년 안에 제기"),
           ], [34 * mm, 29 * mm, CW - 63 * mm]),
           Spacer(1, 4 * mm),
           P("03 · LIMIT — 1,519 SDR", "eb"),
           Spacer(1, 1.2 * mm),
           P("국제선 배상 한도 1인당 1,519 SDR — 2024년 12월 28일부터", "h2"),
           Spacer(1, 1.6 * mm),
           P("ICAO가 2024년 12월 28일부터 국제선 배상 한도를 1,288 SDR에서 <b>1,519 SDR</b>로 올렸습니다. "
             "2026년 12월 환율로 약 270만 원 상당이지만, 한도는 상한선입니다. 실제 배상은 가방과 내용물 "
             "가액, 영수증으로 입증한 손해만 받고 감가상각이 적용될 수 있습니다.", "lead"),
           Spacer(1, 3 * mm),
           grid_table(["항목", "내용"], [
               ("배상 한도", "<b>1,519 SDR</b> (2024-12-28~, 이전 1,288 SDR) — 약 270만 원 상당 · 환율에 따라 변동"),
               ("지연 중 생필품", "영수증 필수. 대한항공 안내상 도착지에 연고가 없는 승객에게 <b>1회 USD 50 상당</b> "
                "(항공사마다 다름 · 카운터에서 확인)"),
               ("보상 제외", "경미한 긁힘·마모·부속품, 현금·귀중품, 노트북·카메라 같은 전자기기, 깨지기 쉬운 물품, "
                "액체류 파손, 무리하게 짐을 넣어서 생긴 파손"),
               ("종가 신고", "부칠 때 예정가액을 미리 신고하고 종가요금을 낸 경우 신고 가격이 한도"),
           ], [32 * mm, CW - 32 * mm]),
           Spacer(1, 3 * mm),
           callout("주의", "경미한 긁힘·마모는 항공사 약관상 보상 제외입니다. 현금·보석·노트북·카메라는 "
                   "위탁수하물에 넣지 말고 <b>기내로</b> 들고 타세요."),
           Spacer(1, 2 * mm),
           P("근거: ICAO 「2024 Revised Limits of Liability Under the Montreal Convention」(2024-12-28 시행), "
             "몬트리올 협약 제17·19·22·31조, 상법 제909~911조, 대한항공 수하물 안내.", "note")]

    # ── 3쪽 · 보험·분쟁 + 체크리스트
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">04 · CLAIM — INSURANCE &amp; DISPUTE</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("보험·분쟁 — 항공사 배상과 별도로 청구할 수 있습니다", "h2"),
           Spacer(1, 1.6 * mm),
           P("여행자보험이나 신용카드 부가 여행보험은 항공사 배상과 별개로 청구할 수 있는 경우가 많습니다. "
             "어느 쪽이든 PIR 사본이 출발점입니다.", "lead"),
           Spacer(1, 3 * mm),
           grid_table(["구분", "내용"], [
               ("여행자보험", "휴대품 손해·수하물 지연 특약 — PIR 사본·영수증으로 보험사에 청구"),
               ("카드 부가보험", "카드별 특약 확인 · 항공권·여행경비를 그 카드로 결제한 조건 등"),
               ("피해구제", "항공사 피해구제 접수 → 합의가 안 되면 <b>1372 소비자상담센터</b>·한국소비자원"),
               ("TSA 검색", "미국에서 TSA 임의 검색으로 파손됐다면 TSA(1-866-289-9673)에 따로 연락"),
           ], [30 * mm, CW - 30 * mm]),
           Spacer(1, 4 * mm),
           P("공항 수하물 사고 체크리스트", "h2"),
           Spacer(1, 2.2 * mm),
           checklist([
               "수하물 수취대에서 가방 상태를 확인하고, 파손·미도착이면 그 자리에서 항공사 카운터로",
               "PIR 작성 → 접수번호·담당자 연락처·조회 방법을 받아 사진으로 보관",
               "가방 전체 + 파손 부위 + 짐표가 함께 찍힌 사진",
               "수하물표(짐표)와 탑승권 보관 — 버리지 않기",
               "파손·내용물 분실은 받은 날부터 <b>7일</b> 안에 서면 이의 (이메일·앱)",
               "지연은 짐을 받은 날부터 <b>21일</b> 안에 서면 이의 · 21일 지나도 안 오면 분실로 청구",
               "지연 중 생필품은 영수증 보관, 1회 지원 여부를 카운터에서 확인",
               "현금·귀중품·전자기기·깨지기 쉬운 물품은 처음부터 기내로",
               "경유·공동운항이면 어느 항공사에 신고할지 확인 (마지막 운항 항공사)",
               "여행자보험·카드 보험도 함께 확인 — PIR 사본이 필요",
           ]),
           Spacer(1, 3.5 * mm),
           P("더 자세한 자료는 wgsong.pro 프로필 링크(허브)에서 무료로 받을 수 있습니다. 이 자료는 "
             "2026년 12월 확인 기준이며, 신고 방식·면책 범위·감가상각·일용품 구비는 항공사 약관마다 다릅니다.", "lead"),
           Spacer(1, 2.5 * mm),
           P("근거: ICAO 2024 개정 책임한도, 몬트리올 협약 제17·19·22·31조, 상법 제909~911조, "
             "대한항공 수하물 지연·파손 안내, TSA·인천국제공항 안내(2026-12 확인).", "note")]

    doc.build([NextPageTemplate("body")] + st)
    print("built", out)


if __name__ == "__main__":
    build()
