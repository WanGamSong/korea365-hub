#!/usr/bin/env python3
"""25 · 충북 제천 숲속 스파 빌라(포레스트 리솜 S30) — 정상가 비교표·스파 요금·체크리스트 PDF (reportlab)."""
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
    canvas.drawRightString(W - M, H - 12 * mm, "숲속 빌라 정상가 71만 → 1월 4일 32만 · 스파·체크리스트 · 2026.12")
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
    canvas.drawString(M, H - 22 * mm, "W G S O N G . P R O   ·   F R E E   P D F   2 5")
    canvas.setFillColor(colors.white)
    canvas.setFont("PT-M", 10)
    canvas.drawString(M, H - 33 * mm, "충북 제천 숲속 스파 빌라 — 포레스트 리솜 S30 · 정상가 vs 1월 4일 특가 · 스파 30% 할인")
    for i, (big, small) in enumerate([("325,142원", "1월 4일(월) 1박 · 기준 5인 · 정가 710,000원"),
                                      ("54%", "정상가 대비 384,858원 절약 · 2% 쿠폰가"),
                                      ("49,000원", "스파 대인 · 정상가 70,000원 → 투숙객 30%")]):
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


def build(out="assets/pdfs/25-hidden-forest-villa-jecheon.pdf"):
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=M, rightMargin=M,
                          topMargin=20 * mm, bottomMargin=18 * mm,
                          title="숲속 빌라 정가 71만 원 → 1월 4일 32만 원 — 충북 제천 숲속 스파 빌라(포레스트 리솜 S30) 정리 | wgsong.pro",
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
    # ── 1쪽 · 정상가 vs 1월 4일 · 객실
    st += [Spacer(1, 0.5 * mm),
           P("2026년 12월 27일 확인 · 포레스트 리솜 공식 홈페이지(객실 안내·스파 이용안내) · 여기어때 숙소 페이지(요금·잔여실)", "cat"),
           Spacer(1, 2 * mm),
           P("숲속 빌라 정가 71만 원,<br/>1월 4일엔 32만 원", "h1"),
           Spacer(1, 3 * mm),
           P("충북 제천 해발 500m 숲속, <b>포레스트 리솜 S30 빌라(54.4㎡·기준 5인)</b>의 공식 정상가는 <b>710,000원</b>입니다. "
             "여기어때 <b>'심플 스테이 특가' 331,000원</b>에 2% 쿠폰을 더하면 <b>1월 4일(월)~5일(화) 1박 325,142원</b> — "
             "<b>384,858원(54%)</b>이 빠집니다. <b>무료 취소는 12월 28일(월) 17:00까지</b>, 24실 남았습니다.", "lead"),
           Spacer(1, 1.5 * mm)]
    st += section_head("01 · 정상가 vs 1월 4일(월) 특가 — 710,000원 → 325,142원",
                       "같은 빌라 · 같은 5인 기준 — 무엇을 함께 넣느냐에 따라 금액이 달라집니다",
                       "정상가는 공식 홈페이지 객실 안내, 특가·패키지는 여기어때 2027-01-04~05 4인 조회 화면 기준(2026-12-27 확인)입니다.")
    st += [grid_table(["구분", "정상가", "1월 4일(월)~5일(화) 특가"], [
        ("객실 (S30 · 54.4㎡ · 5인)", "710,000원", "<b>325,142원</b> — 여기어때 331,000원 + 2% 쿠폰 (1인 65,028원)"),
        ("객실 + 스파 2인", "850,000원 (710,000 + 70,000×2)", "<b>402,154원</b> — 스파 2인 패키지"),
        ("객실 + 조식 2인", "820,000원 (710,000 + 55,000×2)", "<b>427,301원</b> — 조식 2인 패키지"),
        ("스파 대인 1인", "70,000원", "<b>49,000원</b> — 투숙객 30% 할인 (객실 정원까지)"),
        ("통합권 (사우나+스파+찜질방) 1인", "80,000원", "<b>59,000원</b> — 투숙객 30% 할인"),
        ("주말(1/9·10) · 설 연휴(2/6)", "—", "매진"),
    ], [34 * mm, 56 * mm, (CW - 90 * mm)]),
           Spacer(1, 2.4 * mm),
           callout("날짜별 요금 (여기어때 2026-12-27)", "1월 12일(화) S30 [굿초이스] 314,940→<b>309,335원</b>(1실) · 1월 18일(월) 320,330→<b>314,693원</b>(3실) · "
                   "1월 18일 심플 스테이 325,175원 · 1월 11일(월) S30 매진(레스트리 G40 366,361원부터) · 1/9(토)·1/10(일)·2/6(토) 매진."),
           Spacer(1, 2.2 * mm),
           callout("객실 — S30 빌라", "전용 <b>54.40㎡</b> · 객실 수 90실 · 기준 <b>5명</b>(최대 7명, 추가 1인 15,000원·7세 이하 무료) · "
                   "거실 1 + 침실 1 + 온돌 1 + 욕실 1 · TV·전자레인지·전기포트·식기·헤어드라이어 · <b>취사 불가</b> · "
                   "체크인 15:00 / 체크아웃 11:00(1~28동 11:30) · 추가 침구 20,000원 · 마운틴뷰(29~32동) +30,000원.")]

    # ── 2쪽 · 스파·조식·추가 요금
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">02 · 스파 요금·시간·시설 · 조식 · 추가 요금</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("스파 대인 70,000 → 49,000원 · 통합 80,000 → 59,000원", "h2"),
           Spacer(1, 1.6 * mm),
           P("A. 해브나인 스파 이용요금 (공식 홈페이지 2026-12-27 확인)", "h3"),
           Spacer(1, 1.2 * mm),
           grid_table(["이용권", "정상가 대인", "일반할인 30% (투숙객)", "소인(8~13세)"], [
               ("해브나인 스파 [사우나+스파]", "70,000원", "<b>49,000원</b>", "50,000원 → 35,000원"),
               ("통합 [사우나+스파+찜질방]", "80,000원", "<b>59,000원</b>", "57,000원 → 42,000원"),
               ("나이트 스파 (토·일 18:30~21:30)", "35,000원", "할인 없음", "20,000원"),
               ("온미당 [사우나+찜질방]", "25,000원", "20,500원", "17,000원 → 14,000원"),
               ("사우나 단독", "15,000원", "10,500원", "10,000원 → 7,000원"),
           ], [52 * mm, 28 * mm, (CW - 52 * mm - 28 * mm - 34 * mm), 34 * mm]),
           Spacer(1, 1.6 * mm),
           checklist([
               "36개월 미만 무료 · 유아(36개월~7세) 50% 할인 · 30% 일반 할인은 <b>투숙 객실당 정원까지</b> (증빙서류 지참)",
               "마감 1시간 전 입장 마감 · 입장권 당일 1회 사용 · 스톤스파 등 인기 시설은 현장 대기·이용 시간 제한이 있을 수 있음",
           ]),
           Spacer(1, 3 * mm),
           P("B. 스파 시설과 운영시간", "h3"),
           Spacer(1, 1.2 * mm),
           grid_table(["시설", "내용"], [
               ("인피니티 스파존", "숲을 바라보는 야외 인피니티풀 + 테마스파 3곳 (천연 아로마 입욕제) — <b>사계절 연중무휴</b>, 겨울엔 눈 덮인 산"),
               ("밸리스파존", "프라이빗 스톤스파 6개 + 이벤트 스파 5개 (편백나무 히노끼 스파 포함)"),
               ("실내", "바데풀·짐풀·아쿠아플레이존(키즈슬라이드) 등 · 사상체질 스파 10:00~17:00 (1인 10,000원)"),
               ("운영시간", "스파 실내 09:00~18:00 · 야외 10:00~18:00 · 주말 나이트 18:30~21:30 · 사우나 07:00~20:00(주말 22:00) · 찜질방 10:00~20:00(주말 22:00)"),
               ("준비물", "<b>수영복 · 수영모(캡모자 가능) · 아쿠아슈즈 필수 착용</b>"),
           ], [30 * mm, CW - 30 * mm]),
           Spacer(1, 3 * mm),
           P("C. 조식 · 추가 요금", "h3"),
           Spacer(1, 1.2 * mm),
           grid_table(["항목", "내용"], [
               ("조식 몬도 키친", "레스트리 리솜 B1 · 07:30~11:00 · 성인(14세 이상) <b>55,000원</b> · 소인(8~13세) 28,000원 · 7세 이하 무료"),
               ("인원 추가", "기준 인원 초과 1인 <b>15,000원</b> (출생연도 기준 7세 이하 무료 · 추가 비품 미제공) · 최대 2명 추가"),
               ("침구 · 전망", "추가 침구 20,000원(1채/1박) · 마운틴뷰(29~32동, S30·G40) 전망료 30,000원(1시간 늦은 퇴실 제공)"),
               ("체크인 · 체크아웃", "입실 15:00 / 퇴실 11:00 (1~28동 11:30) · 얼리 체크인 12:00부터 시간당 10,000원 · 레이트 체크아웃 30분당 회원 10,000원/비회원 20,000원"),
               ("전동카트", "5인승 3,000원 / 8인승 5,000원 · 06:30~22:00 · 웰컴센터 043-649-6155"),
               ("유아 대여", "유아 웨건 10,000원 · 범퍼 침대 10,000원 · 가습기 5,000원 · 유아 욕조·식탁 의자 무료"),
               ("위치 · 주차", "충청북도 제천시 백운면 금봉로 365 · 봉양역 차 11분 · 삼봉산 차 12분 · 덕동계곡 차 20분 · 주차 무료"),
           ], [30 * mm, CW - 30 * mm]),
           Spacer(1, 2 * mm),
           P("근거: 포레스트 리솜 공식 홈페이지 객실 안내·스파 이용안내·운영시간·요금(resom.co.kr/forest) · 여기어때 숙소 페이지(2026-12-27) · "
             "평점 9.3(1,030개 평가)·블랙 등급.", "note")]

    # ── 3쪽 · 체크리스트
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">03 · 예약 전 체크리스트 10 · 준비물 2종 · 자주 하는 실수</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("예약 전 체크리스트 10", "h2"),
           Spacer(1, 1.6 * mm),
           checklist([
               "정상가 확인 — 공식 홈페이지 S30 <b>710,000원</b> · 1월 4일 여기어때 심플 스테이 특가 331,000원 + 2% 쿠폰 <b>325,142원</b>",
               "<b>무료 취소 12월 28일(월) 17:00까지</b> (1월 4일 숙박 기준) — 이후에는 취소 규정에 따라 차감",
               "객실 구성 — S30 빌라 54.4㎡ · 거실 1 + 침실 1 + 온돌 1 + 욕실 1 · <b>기준 5인 / 최대 7인</b> · 취사 불가",
               "인원 추가 — 1인 <b>15,000원</b>(7세 이하 무료) · 침구 20,000원 · 마운틴뷰 +30,000원",
               "입퇴실 — 입실 15:00 / 퇴실 11:00(1~28동 11:30) · 얼리 체크인 12:00부터 시간당 10,000원",
               "스파 요금 — 대인 70,000→<b>49,000원</b> · 통합 80,000→<b>59,000원</b> (투숙객 30%, 객실 정원까지) · 나이트 스파 대인 35,000원(토·일)",
               "스파 운영 — 실내 09:00~18:00 · 야외 10:00~18:00 · 주말 나이트 18:30~21:30 · 사우나 07:00~20:00 · <b>마감 1시간 전 입장 마감</b>",
               "스파 준비물 — <b>수영복 · 수영모(캡모자 가능) · 아쿠아슈즈</b> 필수 · 스톤스파는 현장 대기",
               "조식 — 07:30~11:00 · 성인 55,000원 · 소인 28,000원 · 7세 이하 무료 (스파 2인 패키지 402,154원 · 조식 2인 패키지 427,301원)",
               "날짜 확인 — 1/4·1/12·1/18만 특가, 1/9·10·2/6 매진 · 주차 무료 · 반려동물 동반 불가",
           ]),
           Spacer(1, 2.4 * mm),
           callout("준비물 2종 (제휴)", "NY20 <b>아쿠아슈즈 남여공용</b> 14,640원(로켓배송 · 쿠팡 파트너스), "
                   "셀러 박스비 <b>압축 파우치 7종</b> 12,900원(네이버 쇼핑 커넥트). "
                   "프로필 허브 [040]와 블로그에서 볼 수 있으며, 해당 영역은 쿠팡 파트너스 및 네이버 쇼핑 커넥트 활동의 일환으로 "
                   "구매 시 일정액의 수수료를 제공받습니다."),
           Spacer(1, 2.6 * mm),
           P("자주 하는 실수 3가지", "h2"),
           Spacer(1, 1.4 * mm),
           grid_table(["실수", "결과", "예방"], [
               ("정상가 그대로 예약", "710,000원 vs 1월 4일 325,142원 (차이 384,858원)", "날짜를 1/4·1/12·1/18로 맞춰 심플 스테이·굿초이스 비교"),
               ("아쿠아슈즈 없이 방문", "스파 입장 시 수영복·수영모·아쿠아슈즈 필수", "출발 전 아쿠아슈즈 14,640원 챙기기"),
               ("스파 별도 계산", "대인 70,000원 → 통합 80,000원", "투숙객 30% 할인(49,000/59,000원) · 스파 2인 패키지 402,154원"),
           ], [32 * mm, (CW - 32 * mm) / 2, (CW - 32 * mm) / 2]),
           Spacer(1, 2.6 * mm),
           P("이 자료는 2026년 12월 27일 기준 포레스트 리솜 공식 홈페이지와 여기어때 숙소 페이지로 정리했습니다. "
             "요금·운영시간은 시점에 따라 달라질 수 있으므로 예약 전 공식 안내를 꼭 확인하세요. "
             "더 자세한 비교표는 wgsong.pro 프로필 링크(허브) 번호 [040]에서 받을 수 있습니다.", "lead"),
           Spacer(1, 2 * mm),
           P("근거: 포레스트 리솜 공식 홈페이지(resom.co.kr/forest — 객실 안내·스파 이용안내·운영시간·요금·객실 이용안내) · "
             "여기어때 숙소 페이지(yeogi.com/domestic-accommodations/87528 — 2027-01-04·01-12·01-18 요금·잔여실·취소 규정, 2026-12-27) · "
             "포레스트 리솜 소개(해발고도 500m). ※ 사진 없음(텍스트 체크리스트).", "note")]

    doc.build([NextPageTemplate("body")] + st)
    print("built", out)


if __name__ == "__main__":
    build()
