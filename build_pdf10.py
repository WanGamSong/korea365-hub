#!/usr/bin/env python3
"""10 · 2027 해외여행 전자여행허가 체크리스트 PDF (ESTA·영국 ETA·ETIAS·EES, reportlab)."""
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
    canvas.drawRightString(W - M, H - 12 * mm, "2027 해외여행 전자여행허가 체크리스트 · 2026.12")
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
    canvas.drawString(M, H - 22 * mm, "W G S O N G . P R O   ·   F R E E   P D F   1 0")
    canvas.setFillColor(colors.white)
    canvas.setFont("PT-M", 10)
    canvas.drawString(M, H - 33 * mm, "2027 해외여행 · 전자여행허가")
    for i, (big, small) in enumerate([("$40.62", "미국 ESTA (승인 시)"),
                                      ("£20", "영국 ETA"),
                                      ("€20 · 미시행", "유럽 ETIAS")]):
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


def build(out="assets/pdfs/10-etravel-auth.pdf"):
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=M, rightMargin=M,
                          topMargin=20 * mm, bottomMargin=18 * mm,
                          title="2027 해외여행 전자여행허가 체크리스트 | wgsong.pro",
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
    # ── 1쪽 · 미국 ESTA
    st += [Spacer(1, 2 * mm),
           P("2027 해외여행 전, 지금 신청할 것과 기다릴 것", "cat"),
           Spacer(1, 2 * mm),
           P("해외여행 전자여행허가<br/>ESTA · 영국 ETA · ETIAS · EES", "h1"),
           Spacer(1, 3 * mm),
           P("2026년 12월 기준입니다. 미국(ESTA)과 영국(ETA)은 지금 출발 전에 받아야 하고, "
             "유럽(ETIAS)은 아직 시행 전이라 지금 신청을 받는 곳이 없습니다. 대신 유럽은 "
             "출입국시스템(EES)이 2026년 4월 10일부터 전면 시행 중입니다. 공식 출처로 확인한 "
             "수수료·유효기간·주의사항만 정리했습니다.", "lead"),
           Spacer(1, 2.5 * mm)]
    st += section_head("01 · UNITED STATES — ESTA", "미국 ESTA — 2026년 10월 16일부터 40.62달러",
                       "비자면제프로그램(VWP)으로 미국을 방문·경유하는 사람은 탑승 전에 ESTA 승인이 "
                       "있어야 합니다. 수수료는 2026년 10월 16일부터 FY2027 물가 조정분 40.62달러가 적용됩니다.")
    st += [grid_table(["항목", "내용"], [
        ("수수료", "승인 시 <b>$40.62</b> (운영비 10.62 + 여행진흥기금 17 + 일반기금 13) · 거절 시 <b>$10.62</b>"),
        ("유효기간", "승인일로부터 <b>2년</b> 또는 여권 만료일 중 먼저 오는 날까지 · 복수 입국(회당 최대 90일)"),
        ("언제 신청", "여행 계획이 정해지면 바로 · 늦어도 출발 전에 승인 필요 (결과는 보통 즉시, 최대 72시간)"),
        ("경유", "<b>미국을 경유만 해도</b> ESTA 또는 비자가 필요 — 신청서에 경유 여부 표시"),
        ("영유아", "표를 끊지 않은 영유아도 <b>1인 1건</b> 필요"),
        ("새 여권", "새 여권을 받으면 <b>ESTA 재신청</b> (이름·국적 변경 포함)"),
        ("여권 요건", "칩이 든 <b>전자여권</b>(e-Passport)만 사용 가능"),
    ], [30 * mm, CW - 30 * mm]),
           Spacer(1, 3.5 * mm),
           callout("주의", "ESTA는 비자가 아니며 <b>입국을 보장하지 않습니다</b>. 같은 이름·여권으로 여러 번 "
                   "결제하지 말고, 공식 사이트 <b>esta.cbp.dhs.gov</b>에서 직접 신청하세요. 대행 사이트는 "
                   "수수료를 더 받을 수 있습니다."),
           Spacer(1, 2 * mm),
           P("근거: CBP「Visa Waiver Program·ESTA FAQ」(2026-11-19), Federal Register 91 FR 62534 "
             "(2026-10-01 공고, 2026-10-16 시행), esta.cbp.dhs.gov(2026-12 확인).", "note")]

    # ── 2쪽 · 영국 ETA + 유럽 ETIAS
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">02 · UNITED KINGDOM — ETA</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("영국 ETA — 2026년 4월 8일부터 20파운드", "h2"),
           Spacer(1, 1.6 * mm),
           P("영국을 방문하거나 <b>입국심사를 거쳐 경유</b>하는 비자면제 국민은 출발 전에 전자여행허가(ETA)를 "
             "받아야 합니다. 2026년 4월 8일부터 수수료가 16파운드에서 20파운드로 올랐습니다.", "lead"),
           Spacer(1, 3 * mm),
           grid_table(["항목", "내용"], [
               ("수수료", "<b>£20</b> (2026-04-08부터) · 신청 후 <b>환불 없음</b>"),
               ("유효기간", "<b>2년</b> 또는 여권 만료일까지 · 복수 입국, 회당 최대 6개월 체류"),
               ("처리기간", "보통 하루, 길면 최대 <b>3영업일</b> · 승인 메일을 받기 전에는 출국 금지"),
               ("신청 방법", "UK ETA 앱 또는 GOV.UK(여권·얼굴 사진, 이메일, 카드)"),
               ("영유아", "아이·영유아 포함 <b>여행자 1명당 1건</b>"),
               ("경유", "영국 공항에서 <b>입국심사를 거치는 경유</b>는 ETA 필요 · 공항 안에서만 환승하면 "
                "면제(공항·동선에 따라 달라 항공사에 확인)"),
               ("새 여권", "여권 정보가 바뀌면 새 여권으로 <b>재신청</b>"),
           ], [30 * mm, CW - 30 * mm]),
           Spacer(1, 3.5 * mm),
           P("03 · SCHENGEN — ETIAS", "eb"),
           Spacer(1, 1.2 * mm),
           P("유럽 ETIAS — 아직 시행 전, 지금 신청받는 곳은 전부 비공식", "h2"),
           Spacer(1, 1.6 * mm),
           P("ETIAS는 한국처럼 무비자로 솅겐 지역을 방문하는 국민이 출발 전에 받는 온라인 여행 허가입니다. "
             "EU 집행위는 시행일을 <b>시행 몇 달 전</b>에 발표하겠다고 밝혔고, 2026년 12월 현재 "
             "<b>운영 중이 아니며 신청도 받지 않습니다.</b>", "lead"),
           Spacer(1, 3 * mm),
           grid_table(["항목", "내용"], [
               ("현재 상태", "미시행 · 신청 접수 없음 · 시행일 미발표 (EU가 몇 달 전 공지 예고)"),
               ("시행 시", "수수료 <b>€20</b> · 유효기간 <b>3년</b> 또는 여권 만료일 · 솅겐 29개국 + 키프로스, <b>30개국</b>"),
               ("대상", "비자면제 국민(한국 포함) · 180일 중 최대 90일 단기 체류 · 18세 미만·70세 초과는 수수료 면제"),
               ("주의", "지금 ETIAS 신청을 받는다는 사이트·앱은 <b>전부 공식이 아닙니다</b> · 공식 안내: travel-europe.europa.eu"),
           ], [30 * mm, CW - 30 * mm]),
           Spacer(1, 3 * mm),
           callout("정리", "지금 유럽 여행을 준비한다면 ETIAS에 돈을 낼 필요가 없습니다. 대신 아래 04의 "
                   "<b>EES 지문·얼굴 등록</b>과 공항 대기시간을 준비하세요."),
           Spacer(1, 2 * mm),
           P("근거: GOV.UK「Get an electronic travel authorisation (ETA)」·「Apply for an ETA」"
             "(2026-12 확인), GOV.UK Home Office immigration and nationality fees(8 April 2026), "
             "EU 공식 ETIAS 사이트(2026-12 확인), 주영국 대한민국 대사관 안전공지(2026-10-22).", "note")]

    # ── 3쪽 · 유럽 EES + 체크리스트
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">04 · SCHENGEN — EES &amp; AIRPORT</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("유럽 EES — 이미 시행 중, 첫 입국 때 지문·얼굴 등록", "h2"),
           Spacer(1, 1.6 * mm),
           P("출입국시스템(EES)은 2025년 10월 12일 단계적 시행을 거쳐 <b>2026년 4월 10일 전면 시행</b>됐습니다. "
             "한국 여권으로 솅겐 지역에 처음 들어갈 때 국경에서 여권 정보, 얼굴 사진, 지문을 등록합니다. "
             "사전 신청은 없고 무료입니다.", "lead"),
           Spacer(1, 3 * mm),
           grid_table(["항목", "내용"], [
               ("시행", "2025-10-12 단계적 시작 → <b>2026-04-10 전면 시행</b> (솅겐 29개국)"),
               ("국경에서", "여권 정보 · <b>얼굴 사진 · 지문</b> 등록, 입·출국 날짜와 장소 기록 (여권 도장 대체)"),
               ("사전 신청", "<b>없음 · 무료</b> — 별도 신청서나 수수료 없음"),
               ("대기시간", "유럽 공항·항공사 협회(ACI Europe·A4E, 2026-10-12): 피크 때 <b>최대 5시간</b>까지, "
                "평소에도 <b>2시간 넘게</b> · 환승·도착 시간을 넉넉히"),
               ("Travel to Europe 앱", "도착 72시간 전부터 여권·얼굴·질문을 미리 등록(선택) · 2026년 12월 기준 "
                "<b>스웨덴(여권·얼굴·질문)·포르투갈(질문)</b>에서만 사용 · 지문은 국경에서 다시 찍음"),
               ("면제", "EU·솅겐 거주자, 장기체류 비자 소지자 등은 EES 대상 아님"),
           ], [37 * mm, CW - 37 * mm]),
           Spacer(1, 4 * mm),
           P("2027 해외여행 전 체크리스트", "h2"),
           Spacer(1, 2.2 * mm),
           checklist([
               "미국 — 출발 전 <b>ESTA 승인</b> 확인 (2026-10-16부터 승인 시 40.62달러·거절 시 10.62달러)",
               "미국 — <b>경유만 해도</b> ESTA 필요 · 영유아도 1인 1건 · 새 여권이면 재신청",
               "영국 — 출발 전 <b>ETA 승인 메일</b> 확인 (2026-04-08부터 20파운드·환불 없음)",
               "영국 — 보통 하루, 최대 3영업일 · 영유아도 1인 1건",
               "영국 — 입국심사를 거치는 <b>경유</b>도 ETA 필요 · 공항 내 환승만이면 면제(항공사 확인)",
               "유럽 — <b>ETIAS는 아직 시행 전</b> · 지금 신청을 받는 사이트는 전부 공식이 아님",
               "유럽 — 솅겐 첫 입국 때 국경에서 <b>지문·얼굴 등록</b> (무료, 사전 신청 없음)",
               "유럽 — 입국심사 대기 피크 때 <b>최대 5시간</b> · 도착·환승 시간을 3~4시간 이상 여유 있게",
               "유럽 — Travel to Europe 앱은 <b>스웨덴·포르투갈만</b> 지원(2026-12) · 앱 이용 여부 출발 전 확인",
               "공식 사이트 직접 확인 — ESTA: esta.cbp.dhs.gov · 영국 ETA: gov.uk/eta · 유럽: travel-europe.europa.eu",
           ]),
           Spacer(1, 3.5 * mm),
           P("더 자세한 자료는 wgsong.pro 프로필 링크(허브)에서 무료로 받을 수 있습니다. 이 자료는 "
             "2026년 12월 확인 기준이며, 수수료·시행일은 바뀔 수 있습니다.", "lead"),
           Spacer(1, 2.5 * mm),
           P("근거: European Commission「Entry/Exit System(EES)」·EU 공식 EES/ETIAS 사이트, ACI EUROPE·"
             "Airlines for Europe 공동 보도자료(2026-10-12), Frontex「Travel to Europe app」, European Commission"
             "「Main differences between the EES and ETIAS」(2026-04-28).", "note")]

    doc.build([NextPageTemplate("body")] + st)
    print("built", out)


if __name__ == "__main__":
    build()
