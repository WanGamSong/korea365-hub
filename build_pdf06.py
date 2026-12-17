#!/usr/bin/env python3
"""06 · 입국 세관 신고 체크리스트 PDF (reportlab)."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                                Spacer, Table, TableStyle, PageBreak)

FD = "/workspace/instagram/assets/fonts"
pdfmetrics.registerFont(TTFont("PT-B", os.path.join(FD, "Pretendard-Bold.ttf")))
pdfmetrics.registerFont(TTFont("PT-M", os.path.join(FD, "Pretendard-Medium.ttf")))
pdfmetrics.registerFont(TTFont("PT-EB", os.path.join(FD, "Pretendard-ExtraBold.ttf")))
pdfmetrics.registerFont(TTFont("PT-L", os.path.join(FD, "Pretendard-Regular.ttf")))

INK = colors.HexColor("#15130F")
INK2 = colors.HexColor("#4A443B")
ACC = colors.HexColor("#A9752A")
LINE = colors.HexColor("#E3D9C8")
BG = colors.HexColor("#F7F2E9")

W, H = A4
M = 18 * mm
CW = W - 2 * M

S = dict(
    h1=ParagraphStyle("h1", fontName="PT-EB", fontSize=25, leading=33, textColor=INK),
    cat=ParagraphStyle("cat", fontName="PT-B", fontSize=9.5, leading=14, textColor=ACC),
    lead=ParagraphStyle("lead", fontName="PT-M", fontSize=9.6, leading=14.6, textColor=INK2),
    h2=ParagraphStyle("h2", fontName="PT-EB", fontSize=14.5, leading=20, textColor=INK),
    eb=ParagraphStyle("eb", fontName="PT-B", fontSize=8, leading=11, textColor=ACC),
    body=ParagraphStyle("body", fontName="PT-M", fontSize=9, leading=13.6, textColor=INK2),
    small=ParagraphStyle("small", fontName="PT-M", fontSize=7.6, leading=11.2, textColor=INK2),
    note=ParagraphStyle("note", fontName="PT-M", fontSize=7, leading=10.4, textColor=colors.HexColor("#7B7266")),
    key=ParagraphStyle("key", fontName="PT-EB", fontSize=13, leading=17, textColor=INK),
    keylb=ParagraphStyle("keylb", fontName="PT-M", fontSize=7.6, leading=10, textColor=INK2),
    tbl=ParagraphStyle("tbl", fontName="PT-M", fontSize=8.2, leading=12, textColor=INK2),
    tblb=ParagraphStyle("tblb", fontName="PT-B", fontSize=8.2, leading=12, textColor=INK),
    li=ParagraphStyle("li", fontName="PT-M", fontSize=8.6, leading=13.4, textColor=INK2,
                      leftIndent=9, bulletIndent=0),
    num=ParagraphStyle("num", fontName="PT-EB", fontSize=12, leading=15, textColor=ACC),
)


def P(t, st="body"):
    return Paragraph(t, S[st])


def section_head(eb, title, lead=None):
    out = [Spacer(1, 6 * mm), P(eb, "eb"), P(title, "h2")]
    if lead:
        out += [Spacer(1, 1.6 * mm), P(lead, "lead")]
    out += [Spacer(1, 2.4 * mm)]
    return out


def rule_table(rows, widths):
    data = [[P(a, "tblb"), P(b, "tbl")] for a, b in rows]
    t = Table(data, colWidths=widths, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LINEBELOW", (0, 0), (-1, -2), 0.5, LINE),
        ("TOPPADDING", (0, 0), (-1, -1), 3.4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.4),
    ]))
    return t


def callout(label, text):
    inner = [P(f'<font color="#A9752A"><b>{label}</b></font>  ' + text, "body")]
    t = Table([[inner]], colWidths=[CW], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), BG),
        ("BOX", (0, 0), (-1, -1), 0.4, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    return t


def numbered(items):
    rows = [[P(n, "num"), P(t, "body")] for n, t in items]
    t = Table(rows, colWidths=[10 * mm, CW - 10 * mm], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
    ]))
    return t


def checklist(items):
    rows = [[P("□", "tblb"), P(t, "tbl")] for t in items]
    t = Table(rows, colWidths=[7 * mm, CW - 7 * mm], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2),
        ("TOPPADDING", (0, 0), (-1, -1), 3.2),
        ("LINEBELOW", (0, 0), (-1, -2), 0.4, colors.HexColor("#EFE7D8")),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
    ]))
    return t


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("PT-B", 8)
    canvas.setFillColor(INK2)
    canvas.drawString(M, H - 12 * mm, "wgsong.pro")
    canvas.setFont("PT-M", 7.4)
    canvas.setFillColor(colors.HexColor("#8C8375"))
    canvas.drawRightString(W - M, H - 12 * mm, "입국 세관 체크리스트 · 2026.12")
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
    canvas.setFillColor(colors.HexColor("#12110E"))
    canvas.rect(0, H - 96 * mm, W, 96 * mm, stroke=0, fill=1)
    canvas.setFillColor(colors.HexColor("#A9752A"))
    canvas.setFont("PT-EB", 8.4)
    canvas.drawString(M, H - 22 * mm, "W G S O N G . P R O   ·   F R E E   P D F   0 6")
    canvas.setFillColor(colors.white)
    canvas.setFont("PT-M", 10)
    canvas.drawString(M, H - 33 * mm, "해외여행 · 입국 세관")
    for i, (big, small) in enumerate([("1인 800달러", "면세점 구매도 합산"),
                                      ("물건 하나", "가족도 못 쪼갬"),
                                      ("자진신고 30%", "미신고는 40~60%")]):
        x = M + i * (CW / 3)
        canvas.setFillColor(colors.HexColor("#F2C56B"))
        canvas.setFont("PT-EB", 13)
        canvas.drawString(x, H - 74 * mm, big)
        canvas.setFillColor(colors.HexColor("#C9C1B4"))
        canvas.setFont("PT-M", 7.8)
        canvas.drawString(x, H - 80 * mm, small)
    canvas.setStrokeColor(colors.HexColor("#3A342C"))
    canvas.setLineWidth(0.6)
    canvas.line(M, 14 * mm, W - M, 14 * mm)
    canvas.setFont("PT-M", 6.8)
    canvas.setFillColor(colors.HexColor("#8C8375"))
    canvas.drawString(M, 10 * mm, "무료 배포용 · wgsong.pro | 국내·해외 여행 · 숙소 · 실전 꿀팁 비교 · @wgsong.pro")
    canvas.drawRightString(W - M, 10 * mm, "1 / 3")
    canvas.restoreState()


def build(out="assets/pdfs/06-customs-declaration.pdf"):
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=M, rightMargin=M,
                          topMargin=20 * mm, bottomMargin=18 * mm,
                          title="입국 세관 신고 체크리스트 | wgsong.pro",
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
    st += [Spacer(1, 4 * mm),
           P("면세 범위부터 확인하세요", "cat"),
           Spacer(1, 2 * mm),
           P("돌아올 때 800달러를 넘으면<br/>세관에 신고해야 합니다", "h1"),
           Spacer(1, 3 * mm),
           P("면세점에서 산 것도 합계에 들어가고, 가족이 나눠 산 물건 하나는 쪼갤 수 없습니다. "
             "2026년 12월 기준 관세청 고시로 정리했습니다.", "lead"),
           Spacer(1, 4 * mm),
           ]
    st += section_head("01 · ALLOWANCE", "면세는 1인 800달러, 합계로 봅니다",
                       "여행자 휴대품의 과세가격 합계가 미화 800달러를 넘으면 신고 대상입니다. "
                       "공항 면세점·시내 면세점·입국장 면세점에서 산 것도 모두 합산됩니다.")
    st += [rule_table([
        ("일반 물품", "과세가격 합계 <b>미화 800달러 이하</b> (면세점 구매 포함)"),
        ("술", "합계 <b>2리터 이하</b>이면서 총 가격 <b>400달러 이하</b>"),
        ("담배", "<b>200개비</b> (전자담배 니코틴 용액 20ml)"),
        ("향수", "<b>100ml</b>"),
        ("농축수산물", "총량 40kg 이내, 전체 해외취득가격 <b>10만 원 이내</b>"),
    ], [30 * mm, CW - 30 * mm])]
    st += [Spacer(1, 4 * mm),
           callout("가족 동반 시",
                   "동반가족이 <b>800달러를 넘는 물건 1개(1세트)</b>를 함께 사 왔다면 "
                   "<b>한 사람이 반입한 것으로 봅니다.</b> 1,200달러짜리 가방 하나를 셋이 나눠 샀어도 "
                   "800달러를 넘는 400달러가 과세 대상입니다. 만 19세 미만은 술·담배 면세가 없습니다."),
           Spacer(1, 4 * mm),
           P("근거: 관세청 「여행자 및 승무원 휴대품 통관에 관한 고시」(2026.4.1 시행) 제18조·제19조·제22조, "
             "관세청 여행자 휴대품 안내.", "note")]

    # ── 2쪽
    st += [PageBreak(),
           P('<b><font color="#A9752A" size="8">02 · HOW IT IS TAXED</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("세금은 800달러를 뺀 나머지에만", "h2"),
           Spacer(1, 1.6 * mm),
           P("물건 전체에 세금이 붙는 구조가 아닙니다. 초과분에만 세율이 적용됩니다.", "lead"),
           Spacer(1, 3 * mm)]
    st += [numbered([
        ("1", "<b>과세가격 산정</b> — 신고한 취득가격을 미화로 환산해 <b>800달러를 공제</b>합니다. "
              "입국장에서 인도받는 내국물품이 있으면 먼저 공제됩니다."),
        ("2", "<b>남은 금액에 세율 적용</b> — 1,000달러어치면 <b>200달러에만</b> 관세·부가세가 붙습니다."),
        ("3", "<b>술·담배·향수는 예외</b> — 한도를 넘은 병은 <b>그 병의 전체 취득가격</b>에 세금이 붙습니다. "
              "면세 범위 안의 병은 따로 면세됩니다."),
    ])]
    st += section_head("03 · DECLARE", "신고하면 30%, 안 하면 40~60%",
                       "같은 물건이라도 신고했는지에 따라 최종 부담이 달라집니다. 세관에 먼저 말하는 쪽이 언제나 남습니다.")
    st += [rule_table([
        ("자진신고", "관세의 <b>30% 경감</b>, 감면 한도 <b>20만 원</b>(관세법 제96조②). "
                     "모바일 신고서로 미리 작성하면 고지·납부까지 한 번에 됩니다."),
        ("미신고", "납부할 세액의 <b>40% 가산세</b>, <b>2년 내 2회 이상이면 60%</b>. "
                   "물품 몰수·통고처분까지 갈 수 있습니다."),
    ], [24 * mm, CW - 24 * mm])]
    st += [Spacer(1, 5 * mm),
           callout("계산 예시",
                   "가방 한 개 1,400달러를 사 왔다면 → 800달러를 빼고 <b>600달러</b>에만 세율이 붙습니다. "
                   "자진신고하면 그 관세의 <b>30%(최대 20만 원)</b>를 깎아 줍니다. "
                   "정확한 금액은 관세청 <b>여행자 휴대품 예상세액 조회</b>에서 환율·품목 세율로 미리 확인할 수 있습니다."),
           Spacer(1, 4 * mm),
           P("술·담배·향수는 한도 초과분이 아니라 <b>넘은 병의 전체 가격</b>에 세금이 붙는 점만 다릅니다. "
             "면세 범위 안의 병은 그대로 면세됩니다.", "lead")]

    # ── 3쪽
    st += [PageBreak(), P("입국 전 체크리스트", "h2")]
    st += [Spacer(1, 2.4 * mm), checklist([
        "해외 구매 <b>영수증 합계</b>를 미화로 환산해 세어 보기",
        "<b>면세점·입국장 면세점</b> 구매분도 합계에 넣기",
        "가족이 함께 산 <b>물건 1개·1세트</b>는 한 사람 몫으로 계산",
        "술 <b>2L·400달러</b>, 담배 <b>200개비</b>, 향수 <b>100ml</b> 넘는지 확인",
        "예상 세액은 <b>관세청 여행자 휴대품 예상세액 조회</b>로 미리 계산",
        "800달러 초과면 <b>모바일 신고서</b> 미리 작성",
        "영수증·결제 내역 <b>캡처</b>해 두기",
        "신고 후 받은 <b>납부 영수증</b> 보관",
    ])]
    st += [Spacer(1, 5 * mm),
           callout("신고 요령", "입국장에서 <b>'신고할 물건 있음'</b> 통로로 가서 신고서를 제출합니다. "
                    "신고할 물건이 없으면 신고서 없이 <b>'신고 없음'</b> 통로로 나오면 됩니다. "
                    "허위 신고는 관세법에 따라 처벌받을 수 있습니다."),
           Spacer(1, 4 * mm),
           P("더 자세한 자료는 wgsong.pro 프로필 링크(허브)에서 무료로 받을 수 있습니다. "
             "출국 택스프리 환급은 PDF 05에서 이어집니다.", "lead"),
           Spacer(1, 3 * mm),
           P("근거: 관세청 「여행자 및 승무원 휴대품 통관에 관한 고시」(2026.4.1 시행, 관세청고시 제2026-16호) "
             "제6조·제18조~제22조·제25조, 관세청 여행자 휴대품 안내·예상세액 조회 서비스, "
             "관세청 보도자료(자진신고 감면 한도 15만 원→20만 원, 2023). 금액·절차는 개정될 수 있으니 "
             "출국 전 관세청 안내(125)를 확인하세요. ※ 사진은 Pexels 무료 라이선스입니다.", "note")]

    # 표지 → 본문 전환
    from reportlab.platypus import NextPageTemplate
    story = st
    doc.build([NextPageTemplate("body")] + story)
    print("built", out)


if __name__ == "__main__":
    build()
