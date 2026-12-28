#!/usr/bin/env python3
"""26 · 태국 입국 신고(TDAC) 공식 무료 vs 유료 사이트 · 3일 전 · 한국인 90일 · 입국세 450밧 — 체크리스트 PDF (reportlab)."""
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
    tbl=ParagraphStyle("tbl", fontName="PT-M", fontSize=7.8, leading=11.2, textColor=INK2),
    tblb=ParagraphStyle("tblb", fontName="PT-B", fontSize=7.8, leading=11.2, textColor=INK),
    num=ParagraphStyle("num", fontName="PT-EB", fontSize=12, leading=15, textColor=ACC),
    h3=ParagraphStyle("h3", fontName="PT-EB", fontSize=11, leading=15, textColor=INK),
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
    canvas.drawRightString(W - M, H - 12 * mm, "태국 입국 신고 TDAC · 공식 무료·3일 전·입국세 450밧 · 2026.12")
    canvas.setStrokeColor(LINE)
    canvas.setLineWidth(0.5)
    canvas.line(M, H - 14 * mm, W - M, H - 14 * mm)
    canvas.line(M, 14 * mm, W - M, 14 * mm)
    canvas.setFont("PT-M", 6.8)
    canvas.drawString(M, 10 * mm, "무료 배포용 · wgsong.pro | 국내·해외 여행 · 실전 꿀팁 비교 · @wgsong.pro")
    canvas.drawRightString(W - M, 10 * mm, f"{doc.page} / 3")
    canvas.restoreState()


def cover(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(colors.HexColor("#101B27"))
    canvas.rect(0, H - 96 * mm, W, 96 * mm, stroke=0, fill=1)
    canvas.setFillColor(colors.HexColor("#8FC1EC"))
    canvas.setFont("PT-EB", 8.4)
    canvas.drawString(M, H - 22 * mm, "W G S O N G . P R O   ·   F R E E   P D F   2 6")
    canvas.setFillColor(colors.white)
    canvas.setFont("PT-M", 10)
    canvas.drawString(M, H - 33 * mm, "태국 입국 신고 TDAC — 공식 무료·3일 전·유료 사이트 주의·입국세 450밧")
    for i, (big, small) in enumerate([("0원", "공식 TDAC 수수료 — 결제 단계 없음"),
                                      ("3일", "도착일 포함 3일 전부터 접수"),
                                      ("450밧", "입국세 — 2026-12-15 승인 · 이르면 6월")]):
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
    canvas.drawString(M, 10 * mm, "무료 배포용 · wgsong.pro | 국내·해외 여행 · 실전 꿀팁 비교 · @wgsong.pro")
    canvas.drawRightString(W - M, 10 * mm, "1 / 3")
    canvas.restoreState()


def build(out="assets/pdfs/26-thailand-tdac-free.pdf"):
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=M, rightMargin=M,
                          topMargin=20 * mm, bottomMargin=18 * mm,
                          title="태국 입국 신고 TDAC, 돈 내고 하면 손해 — 공식 무료·3일 전·입국세 450밧 | wgsong.pro",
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
    # ── 1쪽 · 표지 + 공식 vs 유료
    st += [Spacer(1, 0.5 * mm),
           P("2026년 12월 28일 확인 · 태국 이민국 TDAC 공식 안내·FAQ · 주태국 한국대사관 · 태국 정부 PRD · Bangkok Post", "cat"),
           Spacer(1, 2 * mm),
           P("태국 입국 신고(TDAC),<br/>돈 내고 하면 손해", "h1"),
           Spacer(1, 3 * mm),
           P("태국에 들어가는 모든 외국인은 <b>태국 디지털 입국 카드(TDAC)</b>를 입국 전에 제출해야 합니다. "
             "공식 사이트는 <b>무료</b>이고 <b>결제 화면이 없습니다</b>. 주태국 한국대사관은 검색 상단의 사칭·유료 사이트가 "
             "많게는 <b>수천 밧</b>을 요구한다고 경고했습니다. 도착일 포함 <b>3일 전부터</b>, 공식 웹 또는 공식 앱 THIM에서 냅니다.", "lead"),
           Spacer(1, 1.5 * mm)]
    st += section_head("01 · 공식 TDAC vs 유료 사칭·대행 사이트",
                       "결제 화면이 나오면 공식이 아닙니다",
                       "태국 이민국 공식 안내·FAQ(2026-12-28) · 주태국 한국대사관(2026-08-31) · Bangkok Post(2026-03-29) 기준입니다.")
    st += [grid_table(["구분", "공식 TDAC (무료)", "유료 사칭·대행"], [
        ("주소", "tdac.immigration.go.th · 정부 도메인 .go.th", ".com·.net 등 다른 주소 — 검색 상단 광고 주의"),
        ("비용", "<b>무료 · 수수료 0원</b> · 결제 단계 없음", "<b>수수료 요구</b> — 수천 밧(한국 대사관) · US$20~90(Bangkok Post)"),
        ("결과", "이메일로 QR 확인서 → 여권과 함께 제시", "대행 문서 — 공식 확인 불가"),
        ("언제", "도착일 포함 3일 전부터(최대 72시간 전) · 도착일 전까지 수정", "미리 결제 요구"),
        ("공식 앱", "THIM 앱(2026-09-25 공식 출시) — 웹과 같은 TDAC", "출처 불명 앱 · 카드 정보 요구"),
        ("주의", "이름·여권번호·국적·생년월일은 제출 후 수정 불가", "비자와 별개 — 비자 있어도 필요"),
    ], [20 * mm, (CW - 20 * mm) / 2, (CW - 20 * mm) / 2]),
           Spacer(1, 2.4 * mm),
           callout("한국 대사관 경고 (2026-08-31)", "구글 등 검색에서 TDAC 홈페이지가 아닌 다른 사이트가 상단에 노출되며, 그런 사이트는 수수료로 "
                   "<b>많게는 수천 밧</b>을 결제하도록 합니다. 공식 홈페이지 주소가 <b>.go.th</b>로 끝나는지 확인하고, "
                   "공식 사이트에는 <b>별도 결제 시스템이 없습니다</b>."),
           Spacer(1, 2.2 * mm),
           callout("태국 이민국 (2026-03-29)", "외국인 입국자의 최소 <b>10%</b>가 유료 사이트를 이용했고 수수료는 <b>US$20~90</b>. "
                   "결제를 요구하는 웹사이트는 정부와 무관합니다.")]

    # ── 2쪽 · TDAC 기본 정보 + 작성 순서 + 90일
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">02 · TDAC 기본 정보 · 03 · 작성 순서 · 04 · 한국인 90일 체류</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("TDAC 기본 정보 — 2025년 5월부터 종이 입국신고서 대체", "h2"),
           Spacer(1, 1.2 * mm),
           grid_table(["항목", "내용"], [
               ("시행", "2025년 5월 1일부터 종이 입국신고서(TM6) 대체"),
               ("대상", "태국 국적이 아닌 모든 입국자(유아·어린이 포함) — 항공·육로·해로 모두"),
               ("예외", "입국심사 없이 환승만 하는 경우 불필요 — 공항 밖으로 나가면 필요"),
               ("제출 시기", "도착일을 포함한 <b>3일 전부터(최대 72시간 전)</b> — 예: 1월 5일 도착이면 1월 3~5일"),
               ("유효", "<b>1회 입국용</b> — 입국할 때마다 새로 제출. 제출 후 도착 전까지 수정 가능"),
               ("수정 불가", "이름·여권번호·국적·생년월일 (그 밖의 정보는 'Update Arrival Card'로 수정)"),
               ("입력 언어", "모든 항목 <b>영어 입력</b> (화면·안내 한국어 지원 — tdac.immigration.go.th/manual/kr/)"),
               ("단체 접수", "성인 1명이 그룹 접수로 한 번에 <b>최대 10명</b>"),
               ("준비물", "여권(MRZ 스캔·사진 자동 입력), 항공편 번호·도착일, 태국 숙소 영문 주소, 이메일, 건강 신고"),
               ("결과", "이메일로 QR 코드가 담긴 확인서 — <b>캡처·출력</b>해 여권과 함께 제시"),
               ("공식 창구", "웹 <b>tdac.immigration.go.th</b> · 공식 앱 <b>THIM</b>(2026-09-25 공식 출시, 8월 1일부터 다운로드) 두 곳뿐"),
               ("비용", "<b>무료 — 수수료 0원, 결제 단계 없음</b>"),
           ], [24 * mm, CW - 24 * mm])]
    st += [Spacer(1, 3 * mm),
           P("작성 순서 — 여권·항공편·숙소 영문 주소·이메일", "h2"),
           Spacer(1, 1.2 * mm),
           checklist([
               "공식 웹 <b>tdac.immigration.go.th</b>(한국어 안내 /manual/kr/) 또는 공식 앱 <b>THIM</b> 접속 — 둘 다 같은 TDAC",
               "<b>Arrival Card</b> 버튼 → 여권 정보 입력 (MRZ 스캔·여권 사진으로 자동 입력 가능)",
               "여행 정보·태국 숙소 정보 입력 — 항공편 번호·도착일, 숙소 영문 주소, 여행 목적, 이메일",
               "건강 신고 — 최근 2주 방문 국가 등 보건부 기준에 해당하면 추가 입력",
               "미리보기로 확인 → <b>이메일 주소</b> 입력 → 약관 동의 → 제출",
               "이메일로 받은 <b>QR 확인서</b>를 캡처·출력해 여권과 함께 입국심사에 제시",
               "수정이 필요하면 <b>Update Arrival Card</b>로 도착 전까지 수정 (이름·여권번호·국적·생년월일은 불가)",
               "여러 번 제출했다면 <b>가장 최근 제출본</b>만 유효 — 아이·가족은 그룹 접수로 한 번에 최대 10명",
               "환승만 하면 불필요, 공항 밖으로 나가거나 다시 들어오면 <b>새 TDAC</b> 필요",
           ])]
    st += [Spacer(1, 3 * mm),
           P("한국인 체류 — 90일 (2026-09-15 비자면제 개편과 무관)", "h2"),
           Spacer(1, 1.2 * mm),
           grid_table(["구분", "내용"], [
               ("한-태 비자면제 협정", "1981년 체결 · 취업 목적이 아니면 1회 <b>90일</b> 체류 (주태국 한국대사관)"),
               ("2026-09-15 개편", "60일 비자면제 폐지 → 60개국 30일 · 2개국 15일 · 도착비자 3개국으로 재편"),
               ("한국", "30일 명단에 없음 — <b>협정 적용으로 90일 유지</b>, 육로 국경 연간 횟수 제한도 적용되지 않음"),
           ], [34 * mm, CW - 34 * mm]),
           Spacer(1, 1.4 * mm),
           P("※ 2026년 9월 '무비자 60일→30일' 기사는 한국에 해당하지 않습니다 — 한-태 협정(90일)이 우선 적용됩니다. (주태국 한국대사관 2026-09-09)", "note")]

    # ── 3쪽 · 입국세 450밧 + 출발 전 체크리스트
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">05 · 태국 입국세 450밧 · 06 · 출발 전 체크리스트 10 · 준비물 2종 · 자주 하는 실수</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("태국 입국세 450밧 — 1월엔 아직 아님", "h2"),
           Spacer(1, 1.2 * mm),
           grid_table(["항목", "내용"], [
               ("결정", "2026-12-15 태국 내각 승인 (태국 정부 PRD) — 기존 300밧(항공)/150밧(육·해로) → <b>전 채널 450밧(약 1만 7,700원)</b>"),
               ("시행", "<b>관보 공고 180일 뒤</b> — 항공 입국부터. 육로·해로는 1년 뒤 별도 (이르면 2027년 6~7월, Bangkok Post는 2027년 하반기 전망)"),
               ("사용", "한 번 내면 <b>30일 안에 여러 번 출입</b> 가능 · 관광진흥기금(관광 인프라·외국인 보험)"),
               ("면제 8그룹", "국빈·정부 초청, 외교·관용·UN·EU 여행문서, 취업허가증, 국경 통행증, 환승객, 승무원, 만 2세 이하, 위원회가 정하는 자"),
               ("결제", "항공권 포함, 웹·앱, 키오스크 등 — 2026-12-25 국무회의에서 육·해로 징수·항공권 포함 여부 재검토"),
               ("2026-12-28 기준", "<b>아직 징수하지 않음</b> — 2027년 1월 여행객은 내지 않습니다"),
           ], [26 * mm, CW - 26 * mm]),
           Spacer(1, 3 * mm),
           P("출발 전 체크리스트 10", "h2"),
           Spacer(1, 1.2 * mm),
           checklist([
               "공식 주소 확인 — <b>tdac.immigration.go.th</b>(.go.th) · 공식 앱은 <b>THIM</b> 하나",
               "제출 시기 — <b>도착일 포함 3일 전부터</b>(최대 72시간 전) · 1회 입국용이라 입국할 때마다 새로",
               "준비물 — 여권, 항공편 번호·도착일, 태국 숙소 <b>영문 주소</b>, 이메일 · 모든 항목 <b>영어 입력</b>",
               "가족·단체 — 그룹 접수로 한 번에 <b>10명</b> · 유아·어린이도 대상",
               "제출 후 <b>이메일 QR 확인서</b> 캡처·출력 → 여권과 함께 제시 (공항 인터넷 불안 대비)",
               "수정 — 도착 전까지 <b>Update Arrival Card</b> · 이름·여권번호·국적·생년월일은 수정 불가",
               "환승 — 입국심사 없이 환승만 하면 불필요 · 공항 밖으로 나가면 필요",
               "체류 — 한국 여권은 협정으로 1회 <b>90일</b> (30일 단축 대상 아님)",
               "입국세 <b>450밧</b> — 2026-12-15 승인, 관보 180일 뒤 시행 · 1월엔 미징수 · 2세 이하·환승객 면제",
               "유료 사이트 주의 — <b>카드 정보를 묻거나 돈을 받으면 공식이 아님</b> (한국 대사관)",
           ]),
           Spacer(1, 2.2 * mm),
           callout("준비물 2종 (제휴)", "유심사 <b>태국 유심칩 7일</b>(매일 2GB 후 저속 무제한) 13,700원(로켓배송 · 쿠팡 파트너스), "
                   "아이엠듀 <b>여행용 멀티 어댑터 5포트 45W</b> 23,900원(네이버 쇼핑 커넥트). "
                   "프로필 허브 [041]와 블로그에서 볼 수 있으며, 해당 영역은 쿠팡 파트너스 및 네이버 쇼핑 커넥트 활동의 일환으로 "
                   "구매 시 일정액의 수수료를 제공받습니다."),
           Spacer(1, 2.2 * mm),
           P("자주 하는 실수 3가지", "h2"),
           Spacer(1, 1.2 * mm),
           grid_table(["실수", "결과", "예방"], [
               ("검색 상단 사이트에서 결제", "수천 밧 손해 — 공식과 무관", "주소 .go.th 확인, 결제 요구는 가짜"),
               ("도착해서 공항에서 작성", "인터넷 불안·입국심사 지연", "도착일 포함 3일 전부터 미리 제출"),
               ("한 번 내면 계속 쓴다고 생각", "재입국 시 TDAC 없음", "입국마다 새 TDAC 제출"),
           ], [46 * mm, (CW - 46 * mm) / 2, (CW - 46 * mm) / 2]),
           Spacer(1, 2.2 * mm),
           P("이 자료는 2026년 12월 28일 기준 태국 이민국 TDAC 공식 안내·FAQ, 주태국 한국대사관 공지, 태국 정부 PRD, Bangkok Post로 정리했습니다. "
             "규정·요금은 시점에 따라 달라질 수 있으므로 출발 전 공식 안내를 꼭 확인하세요. "
             "더 자세한 체크리스트는 wgsong.pro 프로필 링크(허브) 번호 [041]에서 받을 수 있습니다.", "lead"),
           Spacer(1, 1.6 * mm),
           P("근거: 태국 이민국 TDAC 공식 안내·FAQ(tdac.immigration.go.th, 2026-12-28 확인) · 주태국 한국대사관 공지(2026-08-31·2026-09-09) · "
             "태국 정부 PRD(2026-12-15) · Bangkok Post(2026-03-29·2026-12-15) · Bangkok Post/VisasNews THIM(2026-09-25).", "note")]

    doc.build([NextPageTemplate("body")] + st)
    print("built", out)

if __name__ == "__main__":
    build()
