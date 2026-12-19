#!/usr/bin/env python3
"""09 · 2026 연말정산 12월 31일 마감 체크리스트 PDF (reportlab)."""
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
    canvas.drawRightString(W - M, H - 12 * mm, "2026 연말정산 12/31 마감 체크리스트 · 2026.12")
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
    canvas.drawString(M, H - 22 * mm, "W G S O N G . P R O   ·   F R E E   P D F   0 9")
    canvas.setFillColor(colors.white)
    canvas.setFont("PT-M", 10)
    canvas.drawString(M, H - 33 * mm, "2026 연말정산 · 12월 31일 마감")
    for i, (big, small) in enumerate([("100 → 44%", "고향사랑기부 공제율"),
                                      ("총급여 25%", "신용카드 최저사용금액"),
                                      ("15~17%", "월세 세액공제율")]):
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


def build(out="assets/pdfs/09-year-end-tax.pdf"):
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=M, rightMargin=M,
                          topMargin=20 * mm, bottomMargin=18 * mm,
                          title="2026 연말정산 12/31 마감 체크리스트 | wgsong.pro",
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
    # ── 1쪽
    st += [Spacer(1, 2 * mm),
           P("12월 31일이 지나면 못 받습니다", "cat"),
           Spacer(1, 2 * mm),
           P("2026 연말정산<br/>12/31 마감 3가지", "h1"),
           Spacer(1, 3 * mm),
           P("2026년 귀속 연말정산(2027년 1~2월)에 반영되는 공제는 2026년 12월 31일까지의 "
             "기부·결제·지급분만 들어갑니다. 2026년 개정 세법과 국세청 연말정산 안내"
             "(2026년 12월 확인)를 기준으로 실제 수치와 한도를 정리했습니다.", "lead"),
           Spacer(1, 2.5 * mm)]
    st += section_head("01 · HOMETOWN DONATION", "고향사랑기부 — 10만 원은 100%, 20만 원까지는 44%",
                       "2026년 기부금부터 10만 원 초과~20만 원 이하 44% 공제 구간이 새로 생겼습니다. "
                       "12월 31일까지 기부해야 2026년 귀속 세액공제를 받습니다.")
    st += [grid_table(["기부금 구간 (연간)", "세액공제율"], [
        ("10만 원까지", "100% — 국세 9만 909원 + 지방세 9,091원 (10만 원 전액 공제)"),
        ("10만 원 초과 ~ 20만 원 이하", "44% — 2026년 기부금부터 신설된 구간 (10만 원당 4만 4,000원)"),
        ("20만 원 초과 ~ 2,000만 원", "16.5% — 특별재난지역(선포 3개월 내)은 33%"),
    ], [42 * mm, CW - 42 * mm])]
    st += [Spacer(1, 3 * mm),
           grid_table(["기부금", "세액공제", "답례품(30%)", "기대 혜택 합계"], [
        ("10만 원", "10만 원", "3만 원", "13만 원"),
        ("20만 원", "14만 4,000원", "6만 원", "20만 4,000원"),
        ("30만 원", "16만 500원", "9만 원", "25만 500원"),
        ("100만 원", "27만 6,000원", "30만 원", "57만 6,000원"),
    ], [22 * mm, 42 * mm, 32 * mm, CW - 96 * mm]),
           Spacer(1, 4 * mm),
           callout("정리", "기부자는 <b>개인만</b>(법인 불가). <b>주민등록 주소지의 광역·기초 지자체</b>에는 "
                   "기부할 수 없습니다. 1인 연 <b>2,000만 원</b> 한도, 답례품은 기부금의 <b>30% 한도</b>. "
                   "세액공제는 기부자 본인·결정세액 한도 내에서 적용됩니다. 12월 31일이 지나면 2027년 기부금이 됩니다."),
           Spacer(1, 2 * mm),
           P("근거: 「고향사랑 기부금에 관한 법률」 및 시행령, 행정안전부·고향사랑e음 기부 안내(2026), "
             "한국지방행정연구원 기부혜택 안내, 2026년 귀속 세법 개정.", "note")]

    # ── 2쪽
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">02 · CREDIT CARD DEDUCTION</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("신용카드 황금비율 — 총급여 25%까지는 신용카드", "h2"),
           Spacer(1, 1.6 * mm),
           P("연간 카드 사용액이 총급여의 25%(최저사용금액)를 넘어야 소득공제가 시작됩니다. "
             "문턱까지는 신용카드(15%)로 채우고, 문턱을 넘는 금액부터는 체크카드·현금영수증(30%), "
             "대중교통·전통시장(40%)으로 써야 공제가 커집니다. 국외 사용액은 제외됩니다.", "lead"),
           Spacer(1, 3 * mm)]
    st += [grid_table(["결제 수단 · 사용처", "공제율"], [
        ("신용카드", "15%"),
        ("체크카드 · 직불·선불카드 · 현금영수증", "30%"),
        ("전통시장", "40%"),
        ("대중교통", "40%"),
        ("도서·신문·공연·박물관·미술관·영화관·체육시설", "30% — 총급여 7천만 원 이하만"),
    ], [72 * mm, CW - 72 * mm]),
           Spacer(1, 3 * mm),
           grid_table(["공제 한도 (2026년 사용분)", "총급여 7천만 원 이하", "총급여 7천만 원 초과"], [
        ("자녀 없음", "300만 원", "250만 원"),
        ("자녀 1명", "350만 원", "275만 원"),
        ("자녀 2명 이상", "400만 원", "300만 원"),
        ("추가 한도 (전통시장·대중교통·문화체육)", "300만 원", "200만 원(문화체육 제외)"),
    ], [70 * mm, 44 * mm, CW - 114 * mm]),
           Spacer(1, 4 * mm),
           callout("계산 예", "총급여 5,000만 원 → 문턱 1,250만 원. 신용카드 1,800만·체크 500만·"
                   "전통시장 100만·대중교통 50만 원을 썼다면 270 + 150 + 40 + 20 − 187.5 = "
                   "<b>292만 5,000원</b> 소득공제. 같은 1,800만 원을 신용카드 대신 체크카드로 썼다면 "
                   "공제액은 더 커집니다."),
           Spacer(1, 4 * mm),
           numbered([
               ("1", "<b>연말 전에 총급여 25% 문턱</b>을 넘겼는지 확인 — 넘지 못하면 공제 0원"),
               ("2", "문턱을 넘거나 가깝다면 <b>신용카드 대신 체크카드·현금영수증</b>으로 결제"),
               ("3", "대중교통·전통시장·문화체육 지출은 공제율이 30~40%로 더 높음 — "
                     "추가 한도 300만 원(총급여 7천 이하)"),
           ]),
           Spacer(1, 2 * mm),
           P("근거: 조세특례제한법 제126조의2(2026년 귀속, 2028-12-31 사용분까지), "
             "국세청 연말정산 안내·신용카드 등 소득공제 신청서, 2025-12-23 개정(자녀 수별 한도 신설) 부칙 제47조.", "note")]

    # ── 3쪽
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">03 · RENT &amp; MEDICAL</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("월세·의료비 — 12월 31일 기준·결제분", "h2"),
           Spacer(1, 1.6 * mm),
           P("월세는 12월 31일 현재 무주택 세대주 요건과 전입신고가 핵심이고, 의료비는 진료일이 아니라 "
             "돈을 낸 날(결제일)이 기준입니다. 1월에 결제하면 2027년 귀속으로 넘어갑니다.", "lead"),
           Spacer(1, 3 * mm)]
    st += [grid_table(["항목", "내용"], [
        ("월세 대상", "총급여 8,000만 원 이하(종합소득금액 7,000만 원 이하) · 12/31 현재 무주택 세대주 "
         "(일정 요건 세대원·배우자 가능)"),
        ("월세 공제율·한도", "총급여 5,500만 원 이하 17% / 5,500~8,000만 원 15% · 연 1,000만 원 한도 "
         "→ 최대 170만 원(150만 원)"),
        ("월세 주택 요건", "국민주택규모(85㎡) 이하 또는 기준시가 4억 원 이하(주거용 오피스텔·고시원 포함). "
         "임대차계약서 주소 = 주민등록 주소(전입신고 필수)"),
        ("월세 2026년 개정", "배우자 별도 공제(다른 시·군·구 거주 등) / 자녀·손자녀 3명 이상이면 100㎡ 이하까지"),
        ("의료비 문턱·공제율", "2026-12-31까지 결제분 · 총급여 3% 초과 금액의 15% "
         "(미숙아·선천성이상아 20%, 난임시술 30%)"),
        ("의료비 한도", "일반 부양가족 연 700만 원 / 본인·6세 이하·65세 이상·장애인은 한도 없음. "
         "시력보정용 안경·콘택트렌즈 1명당 연 50만 원, 산후조리원 출산 1회당 200만 원"),
    ], [33 * mm, CW - 33 * mm]),
           Spacer(1, 4 * mm),
           P("12월 31일 전 체크리스트", "h2"),
           Spacer(1, 2.2 * mm),
           checklist([
               "고향사랑기부 — 주소지 외 지자체에 <b>12/31까지 기부</b> (10만 원 100%·20만 원까지 44%)",
               "고향사랑기부 1인 연 <b>2,000만 원</b> 한도·답례품 30% 확인",
               "신용카드 사용액이 <b>총급여 25%(최저사용금액)</b>를 넘었는지 확인",
               "문턱을 넘긴 뒤에는 <b>체크카드·현금영수증(30%)·대중교통·전통시장(40%)</b>으로 결제",
               "자녀가 있으면 2026년 사용분부터 기본 한도 <b>350~400만 원</b>(총급여 7천 이하)",
               "월세 — <b>12/31 현재 무주택 세대주</b>·전입신고 주소 일치 확인",
               "월세 — 총급여 8,000만 원 이하, 연 1,000만 원 한도(<b>최대 170만 원</b>)",
               "의료비 — <b>12/31까지 카드 결제·현금영수증</b> 마무리 (1월 결제는 2027년 귀속)",
               "안경·콘택트렌즈 1명당 <b>50만 원</b> — 시력보정용 영수증 챙기기",
               "실손보험금 받은 금액은 차감 — 2027년 1월 <b>간소화 서비스</b>에서 누락 항목 확인",
           ]),
           Spacer(1, 4 * mm),
           P("더 자세한 자료는 wgsong.pro 프로필 링크(허브)에서 무료로 받을 수 있습니다. "
             "이 자료는 2026년 12월 확인 기준이며, 공제율·한도는 법령 개정으로 바뀔 수 있습니다.", "lead"),
           Spacer(1, 2.5 * mm),
           P("근거: 조세특례제한법 제95조의2(월세액 세액공제)·제126조의2(신용카드 등), "
             "소득세법 제59조의4·시행령 제118조의5(의료비), 국세청 연말정산 종합 안내(2026), "
             "국세상담센터 월세·의료비 Q&A.", "note")]

    doc.build([NextPageTemplate("body")] + st)
    print("built", out)


if __name__ == "__main__":
    build()
