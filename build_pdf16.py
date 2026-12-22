#!/usr/bin/env python3
"""16 · 환전·해외 ATM 수수료 체크리스트 PDF (reportlab)."""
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
    canvas.drawRightString(W - M, H - 12 * mm, "환전·해외 ATM 수수료 체크리스트 · 2026.12")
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
    canvas.drawString(M, H - 22 * mm, "W G S O N G . P R O   ·   F R E E   P D F   1 6")
    canvas.setFillColor(colors.white)
    canvas.setFont("PT-M", 10)
    canvas.drawString(M, H - 33 * mm, "환전·해외 ATM 수수료 — 공항 4.20% vs 앱 90% 우대")
    for i, (big, small) in enumerate([("4.20%", "인천공항점 달러 수수료"),
                                      ("1.75%", "일반 영업점 달러 수수료"),
                                      ("5.3만", "1,000달러 차이 (원)")]):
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


def build(out="assets/pdfs/16-exchange-atm-fees.pdf"):
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=M, rightMargin=M,
                          topMargin=20 * mm, bottomMargin=18 * mm,
                          title="환전·해외 ATM 수수료 체크리스트 | wgsong.pro",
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
    # ── 1쪽 · 환전 수수료 비교
    st += [Spacer(1, 2 * mm),
           P("2026년 12월 기준 · 은행연합회 환전수수료 공시 · 카드사 해외이용 안내 확인", "cat"),
           Spacer(1, 2 * mm),
           P("환전·해외 ATM 수수료<br/>공항에서 바꾸면 왜 더 비쌀까", "h1"),
           Spacer(1, 3 * mm),
           P("인천공항에서 1,000달러를 바꾸면 은행 앱보다 5만 3천 원을 더 냅니다. 공항 4.20% vs 일반 영업점 1.75%, "
             "앱 90% 우대면 0.175% — 환전과 해외 ATM에서 새는 돈을 정리했습니다.", "lead"),
           Spacer(1, 1.5 * mm)]
    st += section_head("01 · 어디서 바꾸면 얼마? — 1,000달러 기준", "환전 수수료율과 실제 내는 돈",
                       "수수료는 영수증에 따로 찍히지 않고 환율 안에 들어 있습니다. 매매기준율과 현찰 환율의 차이(스프레드)가 수수료입니다.")
    st += [grid_table(["환전 방법", "달러 수수료율", "1,000달러 수수료", "적용 환율(원)"], [
        ("인천공항점 현장", "<b>4.20%</b>", "<b>56,045원</b>", "1,390.44"),
        ("일반 영업점 현장", "1.75%", "23,352원", "1,357.75"),
        ("은행 앱·인터넷 50% 우대", "0.875%", "11,676원", "1,346.08"),
        ("은행 앱·인터넷 <b>90% 우대</b>", "<b>0.175%</b>", "<b>2,335원</b>", "1,336.74"),
    ], [42 * mm, 27 * mm, 30 * mm, (CW - 99 * mm)]),
           Spacer(1, 2.4 * mm),
           P("※ 매매기준율 1,334.40원(2026-12-22 우리은행 고시) 기준 예시 계산. 은행·통화·우대 조건에 따라 달라집니다.", "note"),
           Spacer(1, 2.2 * mm),
           P("통화별 공항 수수료율 (인천공항점 · 살 때)", "h2"),
           Spacer(1, 1.4 * mm),
           grid_table(["통화", "일반 영업점", "인천공항점", "메모"], [
               ("미국 달러 (USD)", "1.75%", "<b>4.20~4.25%</b>", "우리·하나·KB 공항점 공시"),
               ("일본 엔 (JPY)", "1.75%", "<b>4.50%</b>", "엔화는 100단위 표시 확인"),
               ("유로 (EUR)", "1.50~2.00%", "4.50%", "유럽은 230V·C/F형"),
               ("태국 바트 (THB)", "1.99~6.50%", "10.15~11.00%", "동남아는 우대율도 낮음"),
           ], [28 * mm, 26 * mm, 30 * mm, (CW - 84 * mm)]),
           Spacer(1, 2.2 * mm),
           callout("핵심", "<b>90% 우대는 환율을 90% 깎아 주는 게 아닙니다.</b> 매매기준율과 현찰 살 때 환율의 차이, "
                   "즉 <b>숨어 있는 수수료의 90%</b>를 깎아 주는 것입니다. 우대를 받아도 매매기준율보다 싸게 살 수는 없습니다."),
           Spacer(1, 1.2 * mm),
           P("근거: 은행연합회 외환길잡이 「인천공항점 환전안내」(우리·하나·KB국민 4.20%, 기준일 2026.12.01~07), "
             "은행연합회 환전수수료 비교공시(일반 영업점·인터넷 최대 90% 우대), 우리은행 일별환율(2026-12-22).", "note")]

    # ── 2쪽 · 해외 ATM 수수료 3겹
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">02 · 해외 ATM 수수료 3겹 — 카드사·브랜드·현지 ATM</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("현금을 뽑을 때마다 세 번 빠져나갑니다", "h2"),
           Spacer(1, 1.6 * mm),
           P("해외 ATM에서 현금을 뽑으면 카드사가 받는 수수료, 국제브랜드(VISA·Mastercard) 수수료, "
             "현지 ATM 운영사의 이용료가 각각 붙습니다. 트래블 카드가 면제해 주는 건 앞의 두 가지이고, "
             "현지 ATM 이용료는 대개 별도입니다.", "lead"),
           Spacer(1, 3 * mm),
           grid_table(["층", "누가 받나", "금액 (국내 카드사 안내 기준)", "비고"], [
               ("① 국제브랜드 수수료", "VISA·Mastercard 등", "이용금액의 <b>1%</b> 내외", "해외 결제·인출 공통"),
               ("② 해외서비스(인출) 수수료", "국내 카드사", "해외 ATM 인출 <b>건당 $3</b> (약 4,000원)", "잔액조회 $0.5(약 670원)"),
               ("③ 현지 ATM 이용료", "현지 은행·ATM 운영사", "일본 <b>110~220엔</b> · 태국 <b>250~350밧</b>", "기기 화면에 안내 · 트래블 카드도 별도"),
           ], [34 * mm, 27 * mm, (CW - 34 * mm - 27 * mm) * 0.52, (CW - 61 * mm) * 0.48]),
           Spacer(1, 3 * mm),
           callout("건당 과금", "수수료는 <b>뽑는 금액이 아니라 건마다</b> 붙습니다. 5만 원을 두 번 뽑으면 3달러도 두 번, "
                   "한 번에 크게 뽑을수록 유리합니다. 태국처럼 건당 고정 이용료(250~350밧)가 붙는 곳에서는 "
                   "특히 횟수를 줄이는 게 중요합니다."),
           Spacer(1, 3 * mm),
           P("ATM 화면의 '원화 결제' — 누르면 3~5% 더", "h2"),
           Spacer(1, 1.4 * mm),
           grid_table(["화면에 이 문구가 뜨면", "선택할 것", "선택하면 생기는 일"], [
               ("<b>\"원화로 결제하시겠습니까?\"</b><br/>(Charge in KRW?)", "현지 통화 · <b>Without Conversion</b>", "원화를 고르면 현지 ATM 업체 환율과 추가 수수료로 <b>3~5% 더</b>"),
               ("수수료 동의 화면", "금액 확인 후 진행", "현지 ATM 이용료가 화면에 표시됩니다"),
           ], [46 * mm, 36 * mm, (CW - 82 * mm)]),
           Spacer(1, 3 * mm),
           P("트래블 카드, 뭐가 면제되고 뭐가 아닌가", "h2"),
           Spacer(1, 1.4 * mm),
           grid_table(["구분", "트래블 카드 (예: 신한 SOL트래블 체크)", "일반 카드"], [
               ("카드사 수수료", "국제브랜드 1% + 인출 건당 $3 <b>면제</b>", "부과"),
               ("현지 ATM 이용료", "<b>별도</b> — 카드사가 대신 내주지 않음", "부과"),
               ("한도", "카드마다 다름 — 일·월 인출 한도, 무료 횟수 확인", "카드 한도 내"),
               ("환전", "앱에서 미리 외화 충전(환율 우대) 후 사용", "결제일에 환율 적용"),
           ], [24 * mm, (CW - 24 * mm) * 0.58, (CW - 24 * mm) * 0.42]),
           Spacer(1, 3 * mm),
           callout("현실적인 순서", "① 첫날 택시·교통비만 <b>소액 환전</b> → ② 나머지는 <b>현지 ATM에서 현지 통화로</b> → "
                   "③ 트래블 카드가 있다면 카드사 수수료는 면제, 현지 ATM 이용료는 화면에서 확인."),
           Spacer(1, 2 * mm),
           P("근거: NH농협카드 「해외 이용안내」(해외 ATM: 국제브랜드 1% + 건당 $3, 잔액조회 $0.5), IBK기업은행 「해외이용안내」"
             "(건당 USD 3 + 국제카드수수료 최대 1.0~1.1%), 신한카드 「SOL트래블 체크 이용가이드」, 유초은행 ATM 수수료 안내"
             "(일부 해외 발행 카드 1회 220엔), 태국 KBank·Krungsri 수수료표(2026). 2026-12 확인.", "note")]

    # ── 3쪽 · 체크리스트
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">03 · 출발 전 체크리스트</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("환전·ATM에서 새는 돈 막는 체크리스트 10", "h2"),
           Spacer(1, 1.6 * mm),
           P("환율은 매일 바뀌고 은행·카드마다 조건이 다릅니다. 출발 전에 아래 10가지만 확인하면 "
             "공항에서 급하게 바꾸는 일은 막을 수 있습니다.", "lead"),
           Spacer(1, 3 * mm),
           checklist([
               "가는 나라 <b>현지 통화</b>로 환전 — 달러를 거쳐 바꾸면 환전이 두 번",
               "출국 전 <b>은행 앱·인터넷 환전</b>(최대 90% 우대)으로 신청 → 공항·영업점 수령(은행별 확인)",
               "공항 창구 <b>즉시 환전</b>은 4.20%(달러)·4.50%(엔·유로) — 시간이 없을 때만",
               "우대율은 <b>수수료(매매기준율과의 차이)</b>에만 적용 — '90% 우대 = 90% 할인' 아님",
               "<b>첫날 택시·교통비</b> 정도만 소액 환전, 나머지는 현지 ATM에서 현지 통화로",
               "해외 ATM 수수료 <b>3겹</b> 확인 — 국제브랜드 1% + 건당 $3 + 현지 ATM 이용료",
               "수수료는 <b>건당</b> — 소액 여러 번 대신 <b>한 번에 크게</b> (태국 ATM 250~350밧)",
               "ATM 화면 <b>'원화로 결제?'</b> → 현지 통화·Without Conversion (원화 선택 시 3~5% 추가)",
               "<b>트래블 카드</b>는 현지 ATM 이용료·월 한도·무료 횟수 별도 확인",
               "카드 <b>해외원화결제(DCC) 차단</b> 등록 + 여권·카드·현금 <b>분산 보관</b>",
           ]),
           Spacer(1, 3 * mm),
           callout("준비물", "여행용 <b>RFID 차단 여권지갑 파우치 17,000원</b>(팝픽스 · 쿠팡 로켓배송)과 "
                   "<b>포그누 RFID 여권지갑 16,900원</b>(네이버 브랜드 커넥트)은 여권·카드·현금을 한곳에 "
                   "넣고 RFID를 차단합니다. 허브(프로필 링크) '여행 필수품 추천'에서 볼 수 있으며, 해당 영역은 "
                   "쿠팡 파트너스 및 네이버 브랜드 커넥트 활동의 일환으로 구매 시 일정액의 수수료를 제공받습니다."),
           Spacer(1, 3.5 * mm),
           P("자주 하는 실수 3가지", "h2"),
           Spacer(1, 1.6 * mm),
           grid_table(["실수", "결과", "예방"], [
               ("공항에서 전액 환전", "1,000달러에 5만 3천 원 손실", "출국 전 앱·인터넷 환전 → 공항 수령"),
               ("ATM에서 '원화 결제' 선택", "현지 ATM 환율·수수료로 3~5% 추가", "현지 통화·Without Conversion 선택"),
               ("5만 원씩 여러 번 인출", "건당 $3 + 현지 ATM 이용료 반복", "한 번에 크게, 다음날 쓸 현금은 호텔 금고에"),
           ], [36 * mm, (CW - 36 * mm) / 2, (CW - 36 * mm) / 2]),
           Spacer(1, 3.5 * mm),
           P("이 자료는 2026년 12월 기준 은행연합회 공시와 카드사·ATM 운영사 안내로 정리했습니다. 환율·수수료·한도는 "
             "수시로 바뀌므로 출국 전에 사용할 은행·카드의 최신 안내를 다시 확인하세요. 더 자세한 자료는 wgsong.pro "
             "프로필 링크(허브) 번호 [031]에서 받을 수 있습니다.", "lead"),
           Spacer(1, 2.5 * mm),
           P("근거: 은행연합회 외환길잡이·환전수수료 비교공시(2026-12), NH농협카드·IBK기업은행 해외 ATM 안내, "
             "신한카드 SOL트래블 체크 이용가이드, 유초은행 ATM 수수료 안내, 태국 KBank·Krungsri 수수료표(2026), "
             "금융감독원 DCC 안내 · 2026-12-22 우리은행 고시 환율.", "note")]

    doc.build([NextPageTemplate("body")] + st)
    print("built", out)


if __name__ == "__main__":
    build()
