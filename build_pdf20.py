#!/usr/bin/env python3
"""20 · 해외여행자보험 vs 카드 무료보험 체크리스트 PDF (reportlab)."""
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
    canvas.drawRightString(W - M, H - 12 * mm, "해외여행자보험 vs 카드 무료보험 · 휴대품·지연·병원비 · 2026.12")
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
    canvas.drawString(M, H - 22 * mm, "W G S O N G . P R O   ·   F R E E   P D F   2 0")
    canvas.setFillColor(colors.white)
    canvas.setFont("PT-M", 10)
    canvas.drawString(M, H - 33 * mm, "해외여행자보험 — 7일 3,900원 vs 카드 무료보험, 카드 조건과 빈칸")
    for i, (big, small) in enumerate([("3,900원", "보험다모아 7일 표준보장 중간값"),
                                      ("0원", "카드 보험 — 조건 충족 시"),
                                      ("20만 원", "휴대품 1개당 한도 · 분실 제외")]):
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


def build(out="assets/pdfs/20-travel-insurance.pdf"):
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=M, rightMargin=M,
                          topMargin=20 * mm, bottomMargin=18 * mm,
                          title="해외여행자보험 vs 카드 무료보험 체크리스트 (휴대품·항공기 지연·병원비·보상 제외) | wgsong.pro",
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
    # ── 1쪽 · 카드 무료 여행자보험 조건과 보장
    st += [Spacer(1, 2 * mm),
           P("2026년 12월 25일 기준 · 보험다모아 · 금융감독원(2025-04-29) · 카드사·보험사 공식 안내 확인", "cat"),
           Spacer(1, 2 * mm),
           P("해외여행자보험 vs 카드 무료보험<br/>카드 조건과 빈칸 비교", "h1"),
           Spacer(1, 3 * mm),
           P("카드 무료 여행자보험은 국제선 왕복 항공권을 그 카드로 전액 결제해야(패키지 50% 이상) 붙습니다. "
             "보험다모아 표준보장 7일 기준 41세 남 2,370~9,240원(중간값 3,900원) — 휴대품 1개당 20만 원·분실 제외, 항공기 지연 2시간부터 정액.", "lead"),
           Spacer(1, 1.5 * mm)]
    st += section_head("01 · 카드 무료 여행자보험 — 조건과 보장",
                       "큰 숫자는 사망·후유장해, 휴대품·지연은 빈칸인 카드가 많습니다",
                       "카드마다 보장 항목이 다릅니다. 아래 표의 '빈칸'을 먼저 확인하고, 없는 항목은 여행자보험으로 채우세요.")
    st += [grid_table(["카드 (2026 기준)", "핵심 보장", "빈칸 · 주의"], [
        ("현대카드<br/>M2·M3 플래티넘",
         "상해 사망·장해 1억<br/>상해·질병 의료비 각 <b>500만</b><br/>배상책임 100만 · 여행불편 50만",
         "휴대품 없음 · 연회비 3만~10만 원대 대상 카드"),
        ("KB국민 기업카드<br/>(2026.10~2027.10)",
         "상해 후유장애 1억<br/>상해·질병 의료실비 각 <b>1,000만</b><br/>배상책임 500만",
         "휴대품·지연 없음 · 기업카드 회원 한정"),
        ("신한카드 법인<br/>(2026.12~2027.12)",
         "상해사망·후유장애 5억 · 질병사망 1억<br/>상해·질병 의료비 각 1,000만<br/>여행불편 200만 · 휴대품 100만",
         "휴대품 <b>분실 제외</b> · 여권 재발급 20만 · 법인 회원 한정"),
        ("하나카드<br/>(구 외환 플래티늄)",
         "상해 사망·고도후유장애 2억<br/>상해 의료비 200만 · 배상책임 1,000만",
         "여행불편 100만(4시간 이상 지연) · 휴대품 서비스 종료"),
    ], [34 * mm, 74 * mm, (CW - 108 * mm)]),
           Spacer(1, 2.4 * mm),
           callout("공통 조건", "① <b>국제선 왕복 항공권 전액</b>을 그 카드로 결제(패키지 <b>50% 이상</b>) → 자동 가입 → ② 출국일부터 <b>최장 90일</b> → "
                   "③ 사고 후 <b>30일 내 카드사 통보</b>(현대카드). 마일리지·분할 결제·다른 카드 결제는 제외 — 가족·법인·체크카드는 카드별로 다릅니다."),
           Spacer(1, 2.6 * mm),
           callout("7일 보험료 — 보험다모아 표준보장", "표준보장(상해사망·후유장해 1억 · 질병사망 1,000만 · 해외 상해·질병 의료비 각 1,000만 · 휴대품 20만 · 배상책임 500만) 기준 "
                   "41세 남 <b>2,370~9,240원(중간값 3,900원)</b> · 61세 남 <b>4,880~15,500원</b>. 이 비교에는 <b>항공기 지연이 빠져</b> 있으니 특약을 더해 다시 비교하세요."),
           Spacer(1, 3 * mm),
           P("근거: 보험다모아(e-insmarket.or.kr) 해외여행자보험 비교 · 현대카드·KB국민카드·신한카드·하나카드 무료 여행자보험 안내(2026). 보장 한도·연회비·조건은 카드 상품설명서 확인.", "note")]

    # ── 2쪽 · 휴대품·지연·병원비 + 보상 안 되는 것
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">02 · 휴대품 · 항공기 지연 · 병원비 — 보상 한도와 제외 항목</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("가장 많이 청구되는 항목은 휴대품, 가장 많이 나가는 돈은 병원비", "h2"),
           Spacer(1, 1.6 * mm),
           grid_table(["담보", "보장 내용 · 한도", "꼭 확인할 것"], [
               ("휴대품<br/>손해",
                "파손·도난·강탈 · 1개(1조·1쌍)당 <b>20만 원</b> · 자기부담금 1사고당 <b>1만 원</b>",
                "<b>분실·방치 제외</b> · 도난은 경찰서 신고서 · 현금·여권·카드·항공권·안경·액체류 제외 · 감가 적용"),
               ("항공기 지연<br/>(지수형 · 정액)",
                "카카오페이 <b>2시간 5만 · 3시간 7만 5천 · 4시간 10만 · 6시간 15만 · 결항 최대 20만 원</b><br/>"
                "삼성화재 국내 출국 <b>2시간 이상</b> 지연·결항 시 정액",
                "지수형은 영수증 없이 서류 간소화 · 삼성화재 국내 출국 특약은 <b>최초 1회 보상 후 효력 소멸</b>, 귀국·경유편은 별도 특약 · "
                "2시간 지나기 전 출발하면 제외 · 결항 24시간 전 확정 제외"),
               ("수하물 지연",
                "위탁수하물 <b>6시간 이상</b> 도착 지연·손실 추가비용 <b>실비</b>(삼성화재·DB손해보험)",
                "항공사 재산손실보고서·탑승권·영수증 필수 · 120시간 안에 쓴 의복·생필품만"),
               ("해외 의료비",
                "표준보장 해외 상해·질병 의료비 각 <b>1,000만 원</b>",
                "국내 실손보험은 해외 병원비 미보장 · 귀국 후 국내 치료는 기존 실손과 <b>비례보상</b> · 구급차 업체 비용 제외"),
               ("여행 중단<br/>추가 비용",
                "천재지변·전쟁으로 조기 귀국 시 <b>원래 항공권과 새 항공권 차액</b> 보상(특약)",
                "대체 일정을 소화했거나 추가 비용이 없으면 제외"),
           ], [22 * mm, 66 * mm, (CW - 88 * mm)]),
           Spacer(1, 2.6 * mm),
           P("보상되지 않는 것 — 금감원 분쟁사례 6가지 (2025-04-29)", "h2"),
           Spacer(1, 1.4 * mm),
           checklist([
               "국내 의료비는 이미 가입한 다른 실손의료보험과 <b>중복 보상하지 않음</b>(비례보상)",
               "의료기관에서 발생한 치료비·약제비만 보상 — <b>구급차 업체 비용</b> 등은 제외",
               "항공기 지연으로 기다리며 쓴 <b>식음료비·라운지 이용료·숙박비</b>는 보상(한도 내 실비)",
               "항공기 지연으로 일정을 변경·취소해 생긴 <b>간접손해(호텔 환불 불가 등)는 미보상</b>",
               "휴대품은 <b>파손·도난·강탈만</b> — 부주의로 인한 <b>분실은 미보상</b>, 도난은 객관적 입증 필요",
               "천재지변으로 여행을 중단하고 귀국한 <b>추가 비용</b>은 특약 가입 시 보상",
           ]),
           Spacer(1, 2.4 * mm),
           callout("할인 · 환급 · 가입 시점", "삼성화재 <b>동반 가입 2인 이상 10%</b>(재가입 1회 5%·2회 이상 10%) · "
                   "카카오페이 <b>3명 이상 10%</b>, 재가입 5%, <b>안전귀국 환급 보험료 10%(최대 3만 원</b> · 보험금 청구 시 제외) · "
                   "카카오페이는 <b>현지 도착 후 밤 12시까지</b> 가입 가능(삼성화재는 해외 체류 중 가입 불가)."),
           Spacer(1, 3 * mm),
           P("근거: 금융감독원 보도자료 「주요 분쟁사례로 알아보는 소비자 유의사항 — 여행자보험 보상 관련」(2025-04-29), "
             "삼성화재 다이렉트 해외여행보험 안내·블로그(2026-10·12), 카카오페이손해보험 해외여행보험 안내(2026), "
             "한국보험신문(2026-04-01) 카카오페이 지수형 지연 보상 확대 보도, 신한카드·하나카드 약관 안내.", "note")]

    # ── 3쪽 · 체크리스트
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">03 · 출발 전 체크리스트 · 준비물 · 자주 하는 실수</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("출국 전 체크리스트 10", "h2"),
           Spacer(1, 1.6 * mm),
           checklist([
               "카드 보험 조건 — <b>국제선 왕복 항공권을 그 카드로 전액</b> 결제(패키지 50% 이상)",
               "카드 상품설명서에서 <b>상해·질병 의료비 / 휴대품 / 지연</b> 칸에 금액이 있는지 확인 — 빈칸 카드 주의",
               "휴대품 한도 <b>1개당 20만 원 · 자기부담금 1만 원 · 분실 제외</b> 확인",
               "항공기 지연은 <b>지수형(정액) vs 실손형</b> 구분, <b>2시간·4시간</b> 기준 확인",
               "위탁수하물 <b>6시간 이상</b> 지연 특약이 있는지 확인",
               "해외 의료비 한도(표준 <b>1,000만 원</b>)와 국내 실손 중복 여부 확인",
               "동반 할인(삼성화재 2인 10%, 카카오페이 3명 10%) · 안전귀국 환급 확인",
               "사고 후 <b>카드사 통보 기한(30일)</b>과 청구 창구(제휴 보험사) 미리 확인",
               "도난은 <b>현지 경찰서 신고서</b>, 지연은 <b>지연 확인서·탑승권 사본·영수증</b> 보관",
               "여권·현금·카드·항공권은 보험 제외 — <b>RFID 여권지갑</b>으로 분리 보관",
           ]),
           Spacer(1, 2.4 * mm),
           callout("준비물", "여권·현금·카드는 보험에서도 빠지는 품목입니다. 포그누 <b>RFID 차단 해외여행 여권지갑 16,900원</b>"
                   "(정가 18,900원 10% 할인 · 배송비 3,000원 · 평점 4.9 · 네이버 브랜드 커넥트), "
                   "모먼트리 <b>10년 A/S 독일 100% PC 무게측정 탑재 캐리어 189,000원</b>(로켓배송 · 쿠팡 파트너스). "
                   "프로필 링크(허브) '여행 필수품'과 오늘의 특가에서 볼 수 있으며, 해당 영역은 쿠팡 파트너스 및 네이버 브랜드 커넥트 "
                   "활동의 일환으로 구매 시 일정액의 수수료를 제공받습니다."),
           Spacer(1, 2.6 * mm),
           P("자주 하는 실수 3가지", "h2"),
           Spacer(1, 1.4 * mm),
           grid_table(["실수", "결과", "예방"], [
               ("항공권을 다른 카드로 결제", "카드 무료 여행보험 <b>0원</b>", "그 카드로 국제선 왕복 전액 결제(패키지 50% 이상)"),
               ("휴대품 분실도 보상될 줄", "분실은 미보상", "도난은 경찰서 신고서 · 파손은 수리 영수증"),
               ("지연되면 호텔 취소 수수료도 보상될 줄", "간접손해 미보상", "지연 중 식비·숙박비 영수증만 청구"),
           ], [46 * mm, (CW - 46 * mm) / 2, (CW - 46 * mm) / 2]),
           Spacer(1, 2.6 * mm),
           P("이 자료는 2026년 12월 25일 기준 금융감독원 보도자료, 보험다모아, 카드사·보험사 공식 안내로 정리했습니다. "
             "보험료·보장 한도·할인·가입 조건은 상품과 시점에 따라 달라지므로 가입 화면과 약관을 꼭 확인하세요. "
             "더 자세한 자료는 wgsong.pro 프로필 링크(허브) 번호 [035]에서 받을 수 있습니다.", "lead"),
           Spacer(1, 2 * mm),
           P("근거: 금융감독원 「주요 분쟁사례로 알아보는 소비자 유의사항 — 여행자보험 보상 관련」(2025-04-29) · 보험다모아 해외여행자보험 비교 · "
             "현대카드·KB국민카드·신한카드·하나카드 무료 여행자보험 안내(2026) · 삼성화재 다이렉트 해외여행보험 · 카카오페이손해보험 해외여행보험(2026-12 확인).", "note")]

    doc.build([NextPageTemplate("body")] + st)
    print("built", out)


if __name__ == "__main__":
    build()
