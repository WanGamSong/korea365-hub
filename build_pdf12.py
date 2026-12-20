#!/usr/bin/env python3
"""12 · 여권 유효기간 나라별 기준 체크리스트 PDF (reportlab)."""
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
    canvas.drawRightString(W - M, H - 12 * mm, "여권 유효기간 나라별 기준 체크리스트 · 2026.12")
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
    canvas.drawString(M, H - 22 * mm, "W G S O N G . P R O   ·   F R E E   P D F   1 2")
    canvas.setFillColor(colors.white)
    canvas.setFont("PT-M", 10)
    canvas.drawString(M, H - 33 * mm, "여권 유효기간 · 나라마다 다릅니다")
    for i, (big, small) in enumerate([("6개월", "태국·베트남·싱가포르·대만"),
                                      ("출국 +3개월", "유럽 솅겐 29개국"),
                                      ("체류 기간", "일본·미국·영국·중국")]):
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


def build(out="assets/pdfs/12-passport-validity.pdf"):
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=M, rightMargin=M,
                          topMargin=20 * mm, bottomMargin=18 * mm,
                          title="여권 유효기간 나라별 기준 체크리스트 | wgsong.pro",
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
    # ── 1쪽 · 두 날짜 + 기준일
    st += [Spacer(1, 2 * mm),
           P("2026년 12월 기준 · 외교부·EU·CBP·각국 이민 당국 안내 확인", "cat"),
           Spacer(1, 2 * mm),
           P("여권 유효기간<br/>나라별 기준 체크리스트", "h1"),
           Spacer(1, 3 * mm),
           P("여권 만료가 6개월 남았다고 그냥 출국하면 안 됩니다. 어떤 나라는 입국일 기준 6개월을, "
             "유럽은 출국일 기준 3개월을 요구하고, 일본·미국·영국·중국은 체류 기간만 유효하면 됩니다. "
             "출발 전에 확인할 두 날짜와 나라별 기준을 정리했습니다.", "lead"),
           Spacer(1, 2.5 * mm)]
    st += section_head("01 · TWO DATES — 만료일과 발급일", "출발 전 여권에서 확인할 두 날짜",
                       "여권 사진면 아래쪽의 만료일과 발급일을 확인하세요. 2026년 6월 헝가리에서는 제3국으로 "
                       "가려던 한국인이 목적국의 6개월 요건을 못 채워 항공기 탑승과 출국을 거부당했습니다. "
                       "항공사는 IATA 여행서류 확인 시스템(Timatic) 기준으로 탑승 가능 여부를 심사합니다.")
    st += [grid_table(["항목", "확인 내용"], [
        ("만료일", "여행 마지막 날(또는 입국일)부터 <b>6개월 이상</b> 남았는지 — 나라마다 기준일이 다름"),
        ("발급일", "유럽 솅겐은 <b>입국일 기준 발급 10년 이내</b> 조건도 함께 봅니다"),
        ("기준일", "입국일 기준(태국·베트남·싱가포르·대만·필리핀) · 출국일 기준(유럽 솅겐) · 체류 기간(일본·미국·영국·중국)"),
        ("항공사 심사", "IATA Timatic 기준 · 규정이 애매하면 항공사가 보수적으로 탑승을 거부할 수 있음"),
        ("경유", "최종 목적국뿐 아니라 <b>경유국</b>의 입국·환승 규정과 항공사 기준도 함께 적용"),
        ("긴급여권", "비전자 단수여권 — 목적지별 인정 여부가 다르므로 인정 현황부터 확인"),
    ], [28 * mm, CW - 28 * mm]),
           Spacer(1, 3.5 * mm),
           callout("핵심", "‘6개월 룰’은 모든 나라에 똑같이 적용되지 않습니다. 내 여권이 몇 개월 남았나보다 "
                   "<b>내가 가는 나라가 무엇을 요구하나</b>를 먼저 확인하세요. 여행 마지막 날 기준으로 6개월을 "
                   "남겨 두면 대부분의 나라에서 안전합니다."),
           Spacer(1, 2 * mm),
           P("근거: 주헝가리 대한민국 대사관 「제3국 여행 및 출국 시 여권 잔여 유효기간 확인 당부」(2026-06-29), "
             "외교부 해외안전여행, 각국 이민 당국 안내(2026-12 확인).", "note")]

    # ── 2쪽 · 나라별 기준
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">02 · COUNTRY GUIDE — 나라별 기준</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("6개월 · 출국 후 3개월 · 체류 기간 — 목적지별로 다릅니다", "h2"),
           Spacer(1, 1.6 * mm),
           P("한국인이 자주 가는 목적지 기준입니다. 기준일이 입국일인지 출국일인지, 발급일까지 보는지도 "
             "나라마다 다르니 표의 기준일 열을 함께 확인하세요.", "lead"),
           Spacer(1, 3 * mm),
           grid_table(["목적지", "요구 기간", "기준일 · 내용"], [
               ("태국", "<b>6개월 이상</b>", "입국심사에서 6개월 이상을 요구하는 경우가 많아 6개월 이상 여권 준비 권장(입국일 기준)"),
               ("베트남", "<b>6개월 이상</b>", "무비자 입국 시 입국일 기준 6개월 이상 + <b>빈 사증면 2장</b>"),
               ("싱가포르", "<b>6개월 이상</b>", "입국일 기준 6개월 이상 유효한 여권"),
               ("대만", "<b>6개월 이상</b>", "입국일 기준 잔여 유효기간 6개월 이상 + 왕복·다음 목적지 항공권"),
               ("필리핀", "<b>6개월 이상</b>", "체류 예정 기간 종료 후 6개월 이상 + 귀국·출국 항공권"),
               ("일본", "체류 기간", "잔여 유효기간 별도 규정 없음 · 체류 기간 이상 남은 여권 권장"),
               ("미국", "체류 기간", "원칙은 체류 기간 + 6개월이지만 <b>한국은 CBP 면제국</b> 목록에 포함 · ESTA는 전자여권만"),
               ("유럽 솅겐", "출국 + 3개월", "출국 예정일 기준 3개월 이상 + 입국일 기준 발급 10년 이내 <b>둘 다</b> 충족(29개국)"),
               ("영국", "체류 기간", "체류 기간 내내 유효하면 됨"),
               ("중국", "체류 기간", "무비자 30일(2028-12-31까지)은 체류 기간 동안만 유효 · 일반여권만(긴급여권 불가)"),
           ], [24 * mm, 25 * mm, CW - 49 * mm]),
           Spacer(1, 3.5 * mm),
           callout("주의", "미국 ESTA는 <b>전자여권</b>이 필수입니다. 비전자 긴급여권으로는 ESTA를 받을 수 없고, "
                   "대만 무비자·사이판 입국도 안 됩니다. 출국 전에 여권이 전자여권인지부터 확인하세요."),
           Spacer(1, 2 * mm),
           P("근거: EU Your Europe 「Travel documents for non-EU nationals」(2026-08-19 확인)·솅겐국경법 제6조, "
             "CBP 「Six-Month Passport Validity Update」(2025-12-18), 주헝가리·주오사카 대한민국 대사관 안내, "
             "주한태국대사관·베트남 관광청·싱가포르 ICA·대만 영사국·필리핀 DFA·GOV.UK·주중국 대한민국 대사관 안내(2026-12 확인).", "note")]

    # ── 3쪽 · 긴급여권 + 체크리스트
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">03 · EMERGENCY — 긴급여권·48시간</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("급하게 만든 긴급여권·48시간 여권, 여기서 막힙니다", "h2"),
           Spacer(1, 1.6 * mm),
           P("여권 유효기간이 부족해 급하게 발급받는 긴급여권은 전자칩이 없는 비전자 단수여권입니다. "
             "전자여권을 요구하는 국가·제도에서는 쓸 수 없고, 48시간 내 발급여권도 아무 사유나 되지 않습니다.", "lead"),
           Spacer(1, 3 * mm),
           grid_table(["구분", "내용"], [
               ("긴급여권", "비전자 단수여권(유효기간 1년 이내) — <b>미국 ESTA·대만 무비자·사이판 입국 불가</b> "
                "(외교부 비전자여권 인정현황 2026-12-07)"),
               ("48시간 전자여권", "국외 가족·친인척 사건사고 등 인도적 사유 또는 사업상 긴급한 출국만 — "
                "<b>단순 부주의로 유효기간이 부족한 경우는 대상 아님</b>"),
               ("접수 시한", "국내 여권사무 대행기관 · 신청 당일 <b>14:00 이전</b> 접수(외교부 안내)"),
               ("태국", "유효기간 6개월 이상 남은 긴급여권은 태국 무비자 입국 가능(주한태국대사관 FAQ 2026-10-28)"),
               ("확인처", "목적지별 긴급여권 인정 여부는 외교부 여권안내 ‘긴급여권 국가별 인정현황’에서 확인"),
           ], [30 * mm, CW - 30 * mm]),
           Spacer(1, 4 * mm),
           P("여권 유효기간 체크리스트", "h2"),
           Spacer(1, 2.2 * mm),
           checklist([
               "출발 전 여권 <b>만료일</b> 확인 — 여행 마지막 날 기준 6개월 이상 남았나",
               "<b>발급일</b> 확인 — 유럽 솅겐은 입국일 기준 발급 10년 이내인가",
               "목적지·경유지가 요구하는 기간과 기준일(입국일·출국일·체류 기간) 확인",
               "항공사·대사관 공식 안내로 한 번 더 확인",
               "여권이 <b>전자여권</b>인지 확인 — 미국 ESTA는 전자여권 필수",
               "긴급여권을 써야 한다면 목적지 인정 여부부터 확인",
               "긴급여권·여행증명서는 무비자 입국이 안 되는 나라가 있음(중국 등)",
               "여권 재발급은 여행 일정에 여유를 두고 미리 신청",
               "베트남 등 빈 사증면을 요구하는 나라는 빈 페이지 2장 확인",
               "왕복·다음 목적지 항공권과 숙소 예약도 함께 준비(대만·싱가포르·베트남 등)",
           ]),
           Spacer(1, 3.5 * mm),
           P("더 자세한 자료는 wgsong.pro 프로필 링크(허브)에서 무료로 받을 수 있습니다. 이 자료는 2026년 12월 "
             "확인 기준이며, 입국 규정은 바뀔 수 있으니 출국 전 대사관·항공사 공식 안내를 다시 확인하세요.", "lead"),
           Spacer(1, 2.5 * mm),
           P("근거: 외교부 여권안내(48시간 내 발급여권·긴급여권 국가별 인정현황 2026-12-07), 주한태국대사관 FAQ(2026-10-28), "
             "중국 외교부 FAQ(2026-12), EU Your Europe·솅겐국경법 제6조, CBP 면허국 면제 목록(2025-12-18).", "note")]

    doc.build([NextPageTemplate("body")] + st)
    print("built", out)


if __name__ == "__main__":
    build()
