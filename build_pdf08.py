#!/usr/bin/env python3
"""08 · 2027 일본 입국·세금 변경 체크리스트 PDF (reportlab)."""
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
ACC = colors.HexColor("#A63A2E")
LINE = colors.HexColor("#E6D9D2")
BG = colors.HexColor("#F7EFEA")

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
    note=ParagraphStyle("note", fontName="PT-M", fontSize=7, leading=10.2, textColor=colors.HexColor("#7B7266")),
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
    inner = [P(f'<font color="#A63A2E"><b>{label}</b></font>  ' + text, "body")]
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
        ("LINEBELOW", (0, 0), (-1, -2), 0.4, colors.HexColor("#EFE2DB")),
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
    canvas.drawRightString(W - M, H - 12 * mm, "2027 일본 입국·세금 변경 체크리스트 · 2026.12")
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
    canvas.setFillColor(colors.HexColor("#171210"))
    canvas.rect(0, H - 96 * mm, W, 96 * mm, stroke=0, fill=1)
    canvas.setFillColor(colors.HexColor("#F0A48A"))
    canvas.setFont("PT-EB", 8.4)
    canvas.drawString(M, H - 22 * mm, "W G S O N G . P R O   ·   F R E E   P D F   0 8")
    canvas.setFillColor(colors.white)
    canvas.setFont("PT-M", 10)
    canvas.drawString(M, H - 33 * mm, "2027 일본 여행 · 입국·세금 변경")
    for i, (big, small) in enumerate([("2027.1", "입국카드 새 질문"),
                                      ("3,000엔", "출국세 (2026.7~)"),
                                      ("2026.11", "면세 리펀드 방식")]):
        x = M + i * (CW / 3)
        canvas.setFillColor(colors.HexColor("#FFB79E"))
        canvas.setFont("PT-EB", 13)
        canvas.drawString(x, H - 74 * mm, big)
        canvas.setFillColor(colors.HexColor("#D2C5BE"))
        canvas.setFont("PT-M", 7.8)
        canvas.drawString(x, H - 80 * mm, small)
    canvas.setStrokeColor(colors.HexColor("#3B302B"))
    canvas.setLineWidth(0.6)
    canvas.line(M, 14 * mm, W - M, 14 * mm)
    canvas.setFont("PT-M", 6.8)
    canvas.setFillColor(colors.HexColor("#8C8375"))
    canvas.drawString(M, 10 * mm, "무료 배포용 · wgsong.pro | 국내·해외 여행 · 숙소 · 실전 꿀팁 비교 · @wgsong.pro")
    canvas.drawRightString(W - M, 10 * mm, "1 / 3")
    canvas.restoreState()


def build(out="assets/pdfs/08-japan-2027.pdf"):
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=M, rightMargin=M,
                          topMargin=20 * mm, bottomMargin=18 * mm,
                          title="2027 일본 입국·세금 변경 체크리스트 | wgsong.pro",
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
           P("공항에서 막히기 전에", "cat"),
           Spacer(1, 2 * mm),
           P("2027년 일본 여행<br/>달라지는 입국·세금 3가지", "h1"),
           Spacer(1, 3 * mm),
           P("2027년 1월 입국카드 새 질문, 2026년 11월부터 바뀐 면세 리펀드 방식, "
             "2026년 7월부터 3,000엔인 출국세. 여기에 2027년 2월 오키나와·4월 도쿄 숙박세까지 "
             "공식 자료(2026년 12월 확인) 기준으로 정리했습니다.", "lead"),
           Spacer(1, 4 * mm)]
    st += section_head("01 · ENTRY", "입국카드에 '일본 법령 준수 의사' 질문이 생깁니다",
                       "출입국재류관리청이 2026년 10월 29일 개정안을 공표했습니다. "
                       "2026년 12월 하순 시행규칙(성령) 개정·공포 후 2027년 1월 시행 예정입니다. "
                       "2016년 현행 양식이 된 뒤 새 질문이 추가되는 것은 처음입니다.")
    st += [grid_table(["항목", "내용"], [
        ("질문 (뒷면 4번)", "\"일본의 법령을 준수할 의사가 있습니까?\" (일본어 원문은 출입국재류관리청 개정안 양식 참고)"),
        ("답", "'예(Yes)' 또는 '아니오(No)' 2택"),
        ("'아니오'를 고르면", "입국심사관이 의도·기입 착오 여부를 확인하고, 준수 의사가 없다고 판단하면 입국을 허가하지 않음 (요미우리신문 2026-12-04 보도)"),
        ("Visit Japan Web 등 온라인", "'아니오'를 고르면 다음 단계로 진행할 수 없도록 개편 예정 (같은 보도)"),
        ("대상", "관광객 포함 일본에 상륙을 신청하는 모든 외국인 + 재입국하는 재류자격자(재입국 기록도 개정), 크루즈 승객 신청서 포함"),
        ("종이 카드 순서", "개정안 양식에서 이 질문만 '아니오'가 왼쪽, '예'가 오른쪽 (1~3번은 '예'가 왼쪽)"),
    ], [32 * mm, CW - 32 * mm])]
    st += [Spacer(1, 4 * mm),
           callout("정리", "질문을 끝까지 읽고, 준수 의사가 있으면 <b>'예'</b>에 표시합니다. "
                   "1~3번 질문에서처럼 왼쪽 칸을 그대로 이어서 고르면 '아니오'가 될 수 있습니다. "
                   "최종 양식과 정확한 시행일은 2026년 12월 공포된 시행규칙과 출입국재류관리청 안내를 확인하세요."),
           Spacer(1, 3 * mm),
           P("근거: e-Gov 의견공모(안건 315000150, 2026-10-29 공표·11-27 마감) 「출입국관리 및 난민인정법 시행규칙 개정안」 개요, "
             "출입국재류관리청 개정안 양식, 요미우리신문 2026-12-04. ※ 2026-12-10 기준 공포 전이었습니다.", "note")]

    # ── 2쪽
    st += [PageBreak(),
           P('<b><font color="#A63A2E" size="8">02 · TAX-FREE</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("면세는 '세금 포함 결제 → 출국 시 환급'", "h2"),
           Spacer(1, 1.6 * mm),
           P("2026년 11월 1일 구매분부터 리펀드 방식이 시행 중입니다. 매장에서 세금 포함 가격으로 "
             "결제하고, 출국할 때 세관 확인을 받은 뒤에 소비세 상당액을 돌려받습니다.", "lead"),
           Spacer(1, 3 * mm)]
    st += [numbered([
        ("1", "<b>매장에서 세금 포함으로 결제</b> — 같은 매장·같은 날 세전 5,000엔 이상. "
              "금·백금 지금 등은 제외."),
        ("2", "<b>수하물을 부치기 전에 세관 확인</b> — 출국 90일 이내, 출발 로비의 전용 단말기(키오스크)에 "
              "여권을 찍습니다. 초록 판정이면 종료, 빨강 판정이면 세관 창구에서 실물 확인. "
              "짐을 먼저 부치면 확인할 수 없어 환급받지 못합니다."),
        ("3", "<b>확인 후 환급</b> — 환급 방법(계좌이체·카드·앱·공항 현금)은 매장마다 다르고, "
              "수수료를 떼는 매장도 있습니다."),
    ])]
    st += [Spacer(1, 2 * mm),
           grid_table(["환급이 안 되는 경우", "이유"], [
        ("영수증에 물건이 하나라도 빠짐", "확인은 구매(영수증) 단위 — 하나라도 없으면 그 영수증 전체 불가"),
        ("먹거나 쓴 식품·화장품", "소모품은 일본에서 소비하면 환급 불가 (특수 포장은 폐지)"),
        ("구매 후 90일 넘어 출국", "구매일 다음 날부터 90일 이내 출국·확인"),
        ("세관 확인 없이 출국", "면세 성립 안 됨 — 소비세 추징·처벌 대상"),
    ], [52 * mm, CW - 52 * mm]),
           Spacer(1, 3 * mm)]
    st += section_head("03 · DEPARTURE TAX", "출국세는 2026년 7월부터 3,000엔",
                       "국제관광여객세(출국세)는 2026년 7월 1일 이후 출국부터 1,000엔 → 3,000엔입니다. "
                       "항공사·선사가 항공권·운임에 더해 받기 때문에 공항에서 따로 내지는 않습니다.")
    st += [grid_table(["구분", "내용"], [
        ("세율", "출국 1회당 3,000엔 (2026-07-01 이후 출국)"),
        ("경과조치", "2026-06-30까지 발권된 일정 항공권 등은 1,000엔"),
        ("비과세", "2세 미만, 입국 후 24시간 이내 환승객, 승무원 등"),
    ], [30 * mm, CW - 30 * mm]),
           Spacer(1, 3 * mm),
           P("근거: 국세청 「국제관광여객세 Q&A」(2026-04 개정), 관광청 리플릿, 관세청·관광청 리펀드 방식 안내(NTA·세관), "
             "시행규칙·도쿄도·오키나와현 공식 안내.", "note")]

    # ── 3쪽
    st += [PageBreak(),
           P('<b><font color="#A63A2E" size="8">04 · LODGING TAX</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("숙박세 — 오키나와 2월, 도쿄 4월부터", "h2"),
           Spacer(1, 1.6 * mm),
           P("예약 시점과 관계없이 숙박일 기준으로 붙습니다. 예약 사이트 금액과 별도로 현장에서 받을 수 있습니다.", "lead"),
           Spacer(1, 3 * mm)]
    st += [grid_table(["지역", "시행", "세율·면제"], [
        ("오키나와현", "2027-02-01 이후 숙박", "1인 1박 숙박료(식사·세금 제외, 1,000엔 미만 절사)의 2% — 상한 2,000엔. 최저 한도 없음. "
         "1/31~2/1 숙박은 제외, 2/1 이전 예약도 숙박일이 2/1 이후면 과세"),
        ("도쿄도", "2027-04-01 이후 숙박", "1인 1박 숙박료의 3% — 1만 3천엔 미만은 면제. 민박·간이숙소도 대상"),
    ], [22 * mm, 30 * mm, CW - 52 * mm]),
           Spacer(1, 4 * mm),
           callout("계산 예", "오키나와 숙박료 1인 1박 8,500엔(세금 제외)이면 8,000엔 × 2% = <b>160엔</b>. "
                   "도쿄 1인 1박 15,000엔이면 15,000엔 × 3% = <b>450엔</b> (기존 200엔)."),
           Spacer(1, 5 * mm),
           P("출국 전 체크리스트", "h2"),
           Spacer(1, 2.2 * mm),
           checklist([
               "비짓재팬웹·종이 입국카드에 새 질문(4번)이 있는지 확인 — 있으면 <b>'예'</b>에 표시",
               "종이 카드는 이 질문만 선택지 순서가 반대 — 질문을 끝까지 읽기",
               "면세품 구매 시 <b>세전 5,000엔 이상</b>·같은 매장·같은 날 조건 확인",
               "면세품은 <b>수하물 위탁 전에</b> 세관 단말기에 여권 찍고 확인",
               "영수증·구매 물건을 모두 소지 — 하나라도 빠지면 그 영수증 전체 불가",
               "식품·화장품은 쓰거나 먹지 말고 포장 그대로",
               "출국 90일 안에 출국·세관 확인",
               "항공권에 출국세 3,000엔이 포함됐는지 확인 (2026-06-30 이전 발권은 1,000엔)",
               "오키나와 2월·도쿄 4월 이후 숙박이면 숙박세 별도 예산",
               "출발 전 출입국재류관리청·국세청·지자체 최신 공지 재확인",
           ]),
           Spacer(1, 4 * mm),
           P("더 자세한 자료는 wgsong.pro 프로필 링크(허브)에서 무료로 받을 수 있습니다. "
             "이 자료는 2026년 12월 확인 기준이며, 시행일·세율·양식은 바뀔 수 있습니다.", "lead"),
           Spacer(1, 2.5 * mm),
           P("근거: 출입국재류관리청 시행규칙 개정안(2026-10-29)·요미우리신문(2026-12-04), 국세청 소비세 면세 리펀드 안내·관세청 "
             "「Tax Refund Program」, 국세청 국제관광여객세 Q&A·관광청 리플릿, 오키나와현 공식 홈페이지(2026-11-09), "
             "도쿄도 주세국(2026-06-30 보도자료·2026-07-01 개정 조례).", "note")]

    doc.build([NextPageTemplate("body")] + st)
    print("built", out)


if __name__ == "__main__":
    build()
