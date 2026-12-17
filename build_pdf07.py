#!/usr/bin/env python3
"""07 · 국가건강검진 마감 체크리스트 PDF (reportlab)."""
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

INK = colors.HexColor("#15130F")
INK2 = colors.HexColor("#4A443B")
ACC = colors.HexColor("#2F6E5A")
LINE = colors.HexColor("#D9E3DC")
BG = colors.HexColor("#EFF5F1")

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
    tbl=ParagraphStyle("tbl", fontName="PT-M", fontSize=8.2, leading=12, textColor=INK2),
    tblb=ParagraphStyle("tblb", fontName="PT-B", fontSize=8.2, leading=12, textColor=INK),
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


def grid_table(header, rows, widths):
    data = [[P(c, "tblb") for c in header]]
    for r in rows:
        data.append([P(c, "tblb" if i == 0 else "tbl") for i, c in enumerate(r)])
    t = Table(data, colWidths=widths, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BACKGROUND", (0, 0), (-1, 0), BG),
        ("LINEBELOW", (0, 0), (-1, -1), 0.5, LINE),
        ("TOPPADDING", (0, 0), (-1, -1), 3.4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.4),
    ]))
    return t


def callout(label, text):
    inner = [P(f'<font color="#2F6E5A"><b>{label}</b></font>  ' + text, "body")]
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
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.0),
        ("TOPPADDING", (0, 0), (-1, -1), 3.0),
        ("LINEBELOW", (0, 0), (-1, -2), 0.4, colors.HexColor("#E3ECE6")),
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
    canvas.drawRightString(W - M, H - 12 * mm, "국가건강검진 체크리스트 · 2026.12")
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
    canvas.setFillColor(colors.HexColor("#121915"))
    canvas.rect(0, H - 96 * mm, W, 96 * mm, stroke=0, fill=1)
    canvas.setFillColor(colors.HexColor("#7FC8AE"))
    canvas.setFont("PT-EB", 8.4)
    canvas.drawString(M, H - 22 * mm, "W G S O N G . P R O   ·   F R E E   P D F   0 7")
    canvas.setFillColor(colors.white)
    canvas.setFont("PT-M", 10)
    canvas.drawString(M, H - 33 * mm, "연말 마감 · 국가건강검진")
    for i, (big, small) in enumerate([("12월 31일", "검진 기간 종료"),
                                      ("5만 원", "직장인 1차 과태료"),
                                      ("내년 1월", "전년도 미수검자 이월")]):
        x = M + i * (CW / 3)
        canvas.setFillColor(colors.HexColor("#9BDFC7"))
        canvas.setFont("PT-EB", 13)
        canvas.drawString(x, H - 74 * mm, big)
        canvas.setFillColor(colors.HexColor("#C4D2CB"))
        canvas.setFont("PT-M", 7.8)
        canvas.drawString(x, H - 80 * mm, small)
    canvas.setStrokeColor(colors.HexColor("#33403A"))
    canvas.setLineWidth(0.6)
    canvas.line(M, 14 * mm, W - M, 14 * mm)
    canvas.setFont("PT-M", 6.8)
    canvas.setFillColor(colors.HexColor("#8C8375"))
    canvas.drawString(M, 10 * mm, "무료 배포용 · wgsong.pro | 국내·해외 여행 · 숙소 · 실전 꿀팁 비교 · @wgsong.pro")
    canvas.drawRightString(W - M, 10 * mm, "1 / 3")
    canvas.restoreState()


def build(out="assets/pdfs/07-health-checkup.pdf"):
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=M, rightMargin=M,
                          topMargin=20 * mm, bottomMargin=18 * mm,
                          title="국가건강검진 마감 체크리스트 | wgsong.pro",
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
           P("대상부터 확인하세요", "cat"),
           Spacer(1, 2 * mm),
           P("12월 31일이 지나면<br/>2년을 기다립니다", "h1"),
           Spacer(1, 3 * mm),
           P("2026년 국가건강검진 대상·미수검 과태료·전년도 미수검자 추가 등록까지, "
             "국민건강보험공단 안내와 산업안전보건법 기준으로 정리했습니다(2026년 12월).", "lead"),
           Spacer(1, 4 * mm)]
    st += section_head("01 · WHO", "2026년 대상은 만 20세 이상 짝수년도 출생자",
                       "일반건강검진은 2년마다 1회, 직장가입자 비사무직은 매년 받습니다. "
                       "일반검진은 본인 부담 없이 받을 수 있습니다.")
    st += [grid_table(["가입 유형", "2026년 대상", "주기"], [
        ("직장가입자 · 사무직", "짝수년도 출생자", "2년에 1회"),
        ("직장가입자 · 비사무직", "출생연도와 관계없이 전원", "1년에 1회"),
        ("지역가입자 · 세대주", "짝수년도 출생자 (연령 제한 없음)", "2년에 1회"),
        ("지역 세대원 · 직장 피부양자", "만 20세 이상 짝수년도 출생자", "2년에 1회"),
        ("의료급여수급권자", "만 20~64세 짝수년도 출생자", "2년에 1회"),
    ], [46 * mm, CW - 46 * mm - 24 * mm, 24 * mm])]
    st += [Spacer(1, 4 * mm),
           callout("대상 조회", "공단 홈페이지(nhis.or.kr) <b>건강모아 → 나의 건강 → 검진대상 조회</b>, "
                   "모바일 앱, 고객센터 <b>1577-1000</b>. 직장가입자는 대상 명부가 소속 사업장에도 통보됩니다. "
                   "검진 기간은 <b>2026년 1월 1일 ~ 12월 31일</b>이며, 별도의 기간 연장은 없습니다."),
           Spacer(1, 4 * mm),
           P("근거: 국민건강보험공단 보도자료(2026-10-08) 「올해 건강검진 대상이라면 지금 챙기세요!」, "
             "국민건강보험 일반건강검진 실시안내.", "note")]

    # ── 2쪽
    st += [PageBreak(),
           P('<b><font color="#2F6E5A" size="8">02 · PENALTY</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("미수검 과태료, 모두에게 붙지는 않습니다", "h2"),
           Spacer(1, 1.6 * mm),
           P("국민건강보험법에는 검진을 안 받은 사람에 대한 과태료 조항이 없습니다. "
             "과태료 근거는 산업안전보건법이라, 직장인과 사업주에게만 적용됩니다.", "lead"),
           Spacer(1, 3 * mm)]
    st += [grid_table(["누가", "위반 내용", "1차", "2차", "3차 이상"], [
        ("근로자", "건강진단 미수검 (법 제133조)", "5만 원", "10만 원", "15만 원"),
        ("사업주", "근로자 1명당 미실시 (법 제129조)", "10만 원", "20만 원", "30만 원"),
        ("지역가입자 · 피부양자", "해당 조항 없음", "—", "—", "—"),
    ], [34 * mm, CW - 34 * mm - 54 * mm, 18 * mm, 18 * mm, 18 * mm])]
    st += [Spacer(1, 4 * mm),
           P("금액은 산업안전보건법 시행령 [별표 35] 과태료 부과기준(최근 5년간 같은 위반 횟수 기준)입니다. "
             "법정 상한은 사업주 1,000만 원(제175조 제4항 제7호), 근로자 300만 원(제175조 제6항 제3호)입니다.", "lead"),
           Spacer(1, 5 * mm)]
    st += section_head("03 · HOW", "과태료는 자동으로 나오지 않습니다",
                       "기한을 넘겼다고 고지서가 바로 날아오는 구조가 아니라, 고용노동부 사업장 감독에서 "
                       "미실시가 적발될 때 부과됩니다. 여러 해 미수검이 한 번에 드러날 수도 있습니다.")
    st += [numbered([
        ("1", "<b>공단 검진 = 회사 일반건강진단</b> — 국민건강보험 국가검진을 받으면 산업안전보건법상 "
              "일반건강진단을 받은 것으로 인정됩니다(시행규칙 제196조)."),
        ("2", "<b>다른 기관에서 받아도 인정</b> — 회사가 지정한 기관이 아니어도 같은 수준의 검진을 받아 "
              "결과 서류를 회사에 제출하면 받은 것으로 봅니다(법 제133조 단서)."),
        ("3", "<b>받기만 하고 제출하지 않으면</b> 회사 기록에는 미수검으로 남습니다."),
    ])]
    st += [Spacer(1, 4 * mm),
           callout("구분", "지역가입자·피부양자는 과태료가 없지만, 직장인은 <b>근로자 1차 5만 원</b>·사업주 "
                   "<b>대상자 1명당 1차 10만 원</b> 기준이 적용됩니다. 공단 검진을 받으면 회사 건강진단 의무도 "
                   "함께 해결됩니다."),
           Spacer(1, 4 * mm),
           P("근거: 산업안전보건법 제129조·제133조·제175조, 같은 법 시행령 [별표 35](과태료 부과기준), "
             "같은 법 시행규칙 제196조·제197조, 국민건강보험법 제52조·제119조.", "note")]

    # ── 3쪽
    st += [PageBreak(), P("12월을 넘겼다면 — 이월 신청", "h2"),
           Spacer(1, 1.6 * mm),
           P("검진 기간이 자동으로 연장되지는 않지만, 공단에 신청하면 다음 해 검진대상으로 "
             "추가 등록할 수 있습니다. 추가 등록도 그해 12월 31일까지 받아야 합니다.", "lead"),
           Spacer(1, 3 * mm)]
    st += [grid_table(["상황", "지금 할 일", "기한"], [
        ("2026년 대상자인데 12월 예약 불가", "2027년 1월부터 공단에 '전년도 미수검자 추가 등록' 신청", "2027년 12월 31일까지 수검"),
        ("2025년 대상자였는데 작년에 못 받음", "지금 공단에 '전년도 미수검자 추가 신청'", "2026년 12월 31일까지 신청·수검"),
    ], [44 * mm, CW - 44 * mm - 34 * mm, 34 * mm])]
    st += [Spacer(1, 4 * mm),
           callout("신청 창구", "지역가입자·피부양자는 <b>본인이 직접</b> — 공단 홈페이지 건강모아 → 나의 건강 → "
                   "검진 신청 → 전년도 미수검자 추가신청, 모바일 앱, 고객센터 1577-1000, 가까운 지사. "
                   "직장가입자의 일반검진은 <b>사업장 담당자</b>가 공단 EDI·팩스로 신청합니다."),
           Spacer(1, 5 * mm),
           P("연말 검진 체크리스트", "h2"),
           Spacer(1, 2.4 * mm),
           checklist([
               "공단 홈페이지·앱에서 내가 <b>2026년 대상</b>인지 조회",
               "직장인은 회사 담당자에게 <b>대상 명부·단체 일정</b> 확인",
               "검진기관 찾기로 <b>12월 31일 이전</b> 예약 가능한 날짜 확인",
               "검진 전날 저녁 9시 이후 <b>금식</b>, 당일 아침 물·커피·담배 금지",
               "당일 <b>신분증</b> 지참 (주민등록증·운전면허증·여권)",
               "예약만 하고 가지 않으면 <b>수검으로 인정되지 않음</b>",
               "질환 의심 판정 시 <b>확진검사는 2027년 3월 31일</b>까지",
               "예약이 안 되면 <b>내년 1월 추가 등록</b> 신청 (직장인은 회사 담당자에게)",
               "국가암검진도 <b>12월 31일</b> 마감 (위·대장암 2단계 검사는 2027년 1월 31일까지)",
               "검진표를 못 받았으면 공단(1577-1000)에서 <b>재발급</b>",
           ]),
           Spacer(1, 4 * mm),
           P("더 자세한 자료는 wgsong.pro 프로필 링크(허브)에서 무료로 받을 수 있습니다. "
             "검진 결과·예약 가능일은 검진기관과 공단 안내를 확인하세요.", "lead"),
           Spacer(1, 3 * mm),
           P("근거: 국민건강보험공단 보도자료(2026-10-08), 국민건강보험 일반건강검진 실시안내(검진기간·확진검사·"
             "전년도 미수검자 추가등록), 산업안전보건법 제129조·제133조·제175조·시행령 [별표 35]·시행규칙 제196조. "
             "기준은 2026년 12월 확인 기준이며, 제도는 바뀔 수 있습니다.", "note")]

    doc.build([NextPageTemplate("body")] + st)
    print("built", out)


if __name__ == "__main__":
    build()
