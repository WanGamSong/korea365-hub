#!/usr/bin/env python3
"""17 · 해외여행 데이터(로밍·eSIM·포켓와이파이) 체크리스트 PDF (reportlab)."""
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
    canvas.drawRightString(W - M, H - 12 * mm, "해외여행 데이터 비교 — 로밍·eSIM·포켓와이파이 · 2026.12")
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
    canvas.drawString(M, H - 22 * mm, "W G S O N G . P R O   ·   F R E E   P D F   1 7")
    canvas.setFillColor(colors.white)
    canvas.setFont("PT-M", 10)
    canvas.drawString(M, H - 33 * mm, "해외여행 데이터 — 로밍 29,000원 vs eSIM 13,200원 vs 와이파이 24,500원")
    for i, (big, small) in enumerate([("29,000원", "SKT baro 3GB · 30일"),
                                      ("13,200원", "유심사 eSIM 완전 무제한 · 5일"),
                                      ("24,500원", "와이파이도시락 무제한 · 5일")]):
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


def build(out="assets/pdfs/17-travel-data-esim.pdf"):
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=M, rightMargin=M,
                          topMargin=20 * mm, bottomMargin=18 * mm,
                          title="해외여행 데이터 비교 체크리스트 (로밍·eSIM·포켓와이파이) | wgsong.pro",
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
    # ── 1쪽 · 일본 5일 기준 세 가지 총비용
    st += [Spacer(1, 2 * mm),
           P("2026년 12월 23일 기준 · 통신사 공식 요금 안내 · 판매처 상품 페이지 · 제조사 안내 확인", "cat"),
           Spacer(1, 2 * mm),
           P("해외여행 데이터 — 로밍 · eSIM · 포켓와이파이<br/>일본 5일이면 얼마일까", "h1"),
           Spacer(1, 3 * mm),
           P("일본 5일 데이터가 통신사 로밍 29,000원, eSIM 13,200원, 포켓와이파이 24,500원으로 갈립니다. "
             "통신사별 30일 요금과 eSIM 지원 여부, 듀얼심 설정까지 한 장에 정리했습니다.", "lead"),
           Spacer(1, 1.5 * mm)]
    st += section_head("01 · 일본 5일 기준 — 세 가지 총비용", "로밍 · eSIM · 포켓와이파이의 실제 가격",
                       "요금은 쓰는 기간이 아니라 상품 구조가 다릅니다. 통신사 로밍은 30일, eSIM은 1일권×5, 와이파이는 빌리는 날짜만큼 냅니다.")
    st += [grid_table(["방식", "상품 · 요금", "5일 총액", "조건"], [
        ("통신사 로밍", "SKT baro 3GB <b>29,000원</b> / 최대 30일", "<b>29,000원</b>", "소진 후 400Kbps · 바통화·문자 무료"),
        ("통신사 로밍", "KT 함께 쓰는 로밍 5GB <b>33,000원</b> / 30일", "33,000원", "최대 5명 공유 → 1인 6,600원 · 400Kbps"),
        ("통신사 로밍", "LG U+ 로밍패스 3GB <b>29,000원</b> / 30일", "29,000원", "온라인 가입 시 4GB · 익시오 통화 무료"),
        ("eSIM", "유심사 일본 eSIM 완전 무제한 1일 <b>2,640원</b>", "<b>13,200원</b>", "1인 1회선 · QR 설치 · SoftBank·KDDI"),
        ("포켓와이파이", "와이파이도시락 일본 2GB <b>3,200원/일</b> · 무제한 <b>4,900원/일</b>", "16,000원 / <b>24,500원</b>", "최대 5대 · 배터리 5~9시간 · 반납 필수"),
        ("공유기(SKT)", "baro Box 일본 <b>3,000원/일</b> (부가세 포함)", "15,000원", "SKT 고객 · 여러 명이 데이터 공유"),
    ], [24 * mm, 56 * mm, 22 * mm, (CW - 102 * mm)]),
           Spacer(1, 2.4 * mm),
           P("※ 5일 = 1일권 2,640원×5=13,200원 · 무제한 4,900원×5=24,500원 · 2GB 3,200원×5=16,000원 · "
             "baro Box 3,000원×5=15,000원. 환율·프로모션·판매처에 따라 달라집니다.", "note"),
           Spacer(1, 2.2 * mm),
           callout("12월 31일까지", "<b>SKT baro 8GB 39,000원은 프로모션입니다.</b> 원래 6GB 요금제를 8GB로 늘려 준 것으로 "
                   "기간이 2026년 12월 31일까지입니다. 16GB 59,000원 · 32GB 79,000원 · 64GB 99,000원도 같은 프로모션. "
                   "8GB 이상은 소진 후 최대 1Mbps, 3GB는 400Kbps입니다. (SKT 뉴스룸 2026-09-08)"),
           Spacer(1, 1.8 * mm),
           P("※ 하루 단위: SKT OnePass 500 9,900원/1일(500MB) · KT 하루종일 로밍 베이직 11,000원/1일(1GB) · 플러스 13,000원 · 프리미엄 15,000원(5GB+음성 무제한). "
             "4~5일 이상이면 위 30일 상품·eSIM이 유리합니다. 근거: SKT 뉴스룸(2026-09-08), T world 로밍 상품 이용안내(2026-12-23), "
             "KT 함께 쓰는 로밍·하루종일 로밍 안내, LG U+ 로밍패스 상품 안내, 와이파이도시락 일본 요금 안내, 유심사 네이버 상품 페이지(2,640원).", "note")]

    # ── 2쪽 · eSIM 지원 확인 · 듀얼심 · 인원별 정답
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">02 · eSIM 지원 확인 · 듀얼심 설정 · 인원별 정답</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("내 폰이 eSIM 되는지 3분 만에 확인", "h2"),
           Spacer(1, 1.6 * mm),
           P("eSIM은 휴대폰 안에 내장된 디지털 SIM입니다. 통신사 잠금이 풀려 있고 기기가 지원해야 쓸 수 있습니다.", "lead"),
           Spacer(1, 3 * mm),
           grid_table(["확인 방법", "결과"], [
               ("전화 앱에서 <b>*#06#</b> 입력", "IMEI 아래 <b>EID(32자리)</b>가 보이면 eSIM 하드웨어가 있는 폰"),
               ("아이폰: 설정 &gt; 셀룰러 &gt; <b>eSIM 추가</b> 메뉴", "메뉴가 있으면 지원 — iPhone XS·XS Max·XR 이후 모델"),
               ("갤럭시: 설정 &gt; 연결 &gt; SIM 관리자 &gt; <b>eSIM 추가</b>", "메뉴가 있으면 지원 — 국내판은 Z플립4·Z폴드4·S23부터"),
           ], [64 * mm, (CW - 64 * mm)]),
           Spacer(1, 3 * mm),
           callout("국내 기종", "국내 갤럭시는 <b>Z플립4·Z폴드4·S23부터</b> 지원합니다. <b>국내 S22·S21·S20과 Z플립3·Z폴드3은 eSIM 하드웨어가 없어 업데이트로도 켜지지 않습니다.</b> "
                   "같은 이름의 해외판은 지원합니다. 아이폰은 XS·XS Max·XR 이후이며 중국 본토판은 대부분 eSIM이 없습니다."),
           Spacer(1, 3 * mm),
           P("듀얼심 설정 5단계 — 한국 유심은 그대로, 데이터만 eSIM", "h2"),
           Spacer(1, 1.4 * mm),
           grid_table(["단계", "아이폰", "갤럭시"], [
               ("① eSIM 추가(QR 스캔)", "설정 &gt; 셀룰러 &gt; eSIM 추가", "설정 &gt; 연결 &gt; SIM 관리자 &gt; eSIM 추가"),
               ("② 데이터 회선 선택", "셀룰러 데이터 &gt; 여행 eSIM", "모바일 데이터 &gt; 여행 eSIM"),
               ("③ 한국 회선 데이터 로밍 끄기", "한국 회선 &gt; 셀룰러 데이터 옵션 &gt; 데이터 로밍 끔", "한국 유심 &gt; 데이터 로밍 끔"),
               ("④ 데이터 전환 끄기", "셀룰러 데이터 전환 허용 끔", "데이터 전환 끔(메뉴가 있는 모델)"),
               ("⑤ 기본 음성·문자 회선", "한국 회선 유지", "기본 통화·문자 SIM &gt; 한국 유심 유지"),
           ], [36 * mm, (CW - 36 * mm) / 2, (CW - 36 * mm) / 2]),
           Spacer(1, 2.4 * mm),
           callout("데이터 로밍 끄기", "한국 회선을 꺼 버리면 데이터 로밍 요금은 안 나오지만 <b>은행·카드 인증 문자와 전화를 못 받습니다.</b> "
                   "한국 회선은 켜 두고 그 회선의 <b>'데이터 로밍'만 끄는 것</b>이 정답입니다."),
           Spacer(1, 3 * mm),
           P("'무제한'이라는 단어, 믿기 전에 확인할 세 가지", "h2"),
           Spacer(1, 1.4 * mm),
           grid_table(["무제한의 종류", "내용", "확인할 것"], [
               ("매일 제공형", "하루 1GB·2GB를 다 쓰면 그날은 128~400Kbps 저속", "저속에서 지도·메신저만 가능"),
               ("총량제", "여행 기간 전체 용량(예: 5GB)을 다 쓰면 남은 기간 저속", "총량 ÷ 여행 일수"),
               ("완전 무제한", "속도 제한 없이 쓰는 상품 — 과다 사용 시 현지 통신사가 제한할 수 있음", "공정사용 정책 · 테더링(핫스팟) 허용량"),
           ], [24 * mm, (CW - 24 * mm) * 0.56, (CW - 24 * mm) * 0.44]),
           Spacer(1, 3 * mm),
           P("인원별 정답 — 5일 기준", "h2"),
           Spacer(1, 1.4 * mm),
           grid_table(["인원", "eSIM (1인 13,200원)", "포켓와이파이 무제한 1대", "더 싼 쪽"], [
               ("1명", "<b>13,200원</b>", "24,500원", "eSIM"),
               ("2명", "26,400원", "<b>24,500원</b>", "와이파이 (1,900원 차이)"),
               ("3명", "39,600원", "<b>24,500원</b>", "와이파이"),
               ("5명 · KT", "KT 함께 쓰는 로밍 33,000원 → 1인 6,600원", "24,500원", "KT 로밍 (전원 KT일 때)"),
           ], [16 * mm, 50 * mm, 42 * mm, (CW - 108 * mm)]),
           Spacer(1, 2.4 * mm),
           P("근거: Apple 「eSIM으로 듀얼 SIM 사용하기」·「iPhone에서 eSIM으로 듀얼 SIM을 사용할 수 없는 경우」(2026-10-22), "
             "삼성전자 「갤럭시 스마트폰에 적용된 eSIM 기능 및 사용 방법」(2022-08-16 · Z폴드4·Z플립4부터), "
             "KT 함께 쓰는 로밍 안내(추가 고객 별도 가입 필수), 유심사 상품 페이지, 와이파이도시락 요금 안내.", "note")]

    # ── 3쪽 · 체크리스트
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">03 · 출발 전 체크리스트</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("여행 데이터에서 돈과 스트레스 막는 체크리스트 10", "h2"),
           Spacer(1, 1.6 * mm),
           P("요금과 프로모션은 수시로 바뀝니다. 출발 전에 아래 10가지만 확인하면 공항에서 급하게 로밍을 켜는 일은 막을 수 있습니다.", "lead"),
           Spacer(1, 3 * mm),
           checklist([
               "출국 전 <b>전화 앱에 *#06#</b> → EID가 보이는지 확인 (eSIM 지원 여부)",
               "국내 갤럭시 <b>S22 이하·Z플립3·Z폴드3</b>은 eSIM 불가 → 로밍·와이파이·유심으로",
               "eSIM을 산다면 <b>출국 전에 QR 설치</b> — 개통 후 24시간 단위로 기간이 흐르는지 확인",
               "SKT는 <b>12월 31일까지</b> 프로모션 — baro 8GB 39,000원, 1월 이후 조건 재확인",
               "한국 번호로 인증 문자를 받아야 한다면 <b>한국 회선 유지 + 데이터 로밍만 끄기</b>",
               "데이터 회선을 <b>여행 eSIM</b>으로 지정, <b>셀룰러 데이터 전환 허용 끄기</b>",
               "무제한 상품은 <b>소진 후 속도(400Kbps·1Mbps)</b>와 <b>테더링 조건</b> 확인",
               "2명 이상이면 <b>와이파이 1대</b>와 eSIM 인당 요금 비교 — 2명부터 와이파이가 쌉니다",
               "KT 5명 이상이면 <b>함께 쓰는 로밍 5GB 33,000원</b> — 추가 4명 각각 가입 필수",
               "와이파이는 <b>배터리 5~9시간</b> → 보조배터리 챙기고 <b>반납 날짜·장소</b> 확인",
           ]),
           Spacer(1, 3 * mm),
           callout("준비물", "일본 eSIM은 <b>유심사 일본 eSIM 완전 무제한 1일 2,640원</b>(정가 3,300원 20% 할인 · SoftBank·KDDI · "
                   "네이버 브랜드 커넥트), 와이파이용은 <b>어반어스 PD 22.5W 3포트 20,000mAh 보조배터리 19,990원</b>"
                   "(약 74Wh · 기내 반입 100Wh 이하 · 쿠팡 파트너스). 허브(프로필 링크) '여행 필수품 추천'과 "
                   "오늘의 특가에서 볼 수 있으며, 해당 영역은 쿠팡 파트너스 및 네이버 브랜드 커넥트 활동의 일환으로 "
                   "구매 시 일정액의 수수료를 제공받습니다."),
           Spacer(1, 3.5 * mm),
           P("자주 하는 실수 3가지", "h2"),
           Spacer(1, 1.6 * mm),
           grid_table(["실수", "결과", "예방"], [
               ("한국 회선 데이터 로밍을 켜 둠", "eSIM을 써도 한국 회선으로 로밍 요금이 붙음", "한국 회선은 두고 '데이터 로밍'만 끄기"),
               ("eSIM 미지원 폰에 eSIM 구매", "QR 설치 불가 · 환불 규정 확인 필요", "구매 전 *#06#으로 EID 확인"),
               ("2명인데 eSIM 2장 구매", "26,400원 vs 와이파이 24,500원 — 1,900원 손해", "인원별 정답 표로 먼저 비교"),
           ], [42 * mm, (CW - 42 * mm) / 2, (CW - 42 * mm) / 2]),
           Spacer(1, 3.5 * mm),
           P("이 자료는 2026년 12월 23일 기준 통신사·판매처·제조사 공식 안내로 정리했습니다. 요금·프로모션·지원 기종은 "
             "수시로 바뀌므로 출국 전에 사용할 통신사와 판매처의 최신 안내를 다시 확인하세요. 더 자세한 자료는 wgsong.pro "
             "프로필 링크(허브) 번호 [032]에서 받을 수 있습니다.", "lead"),
           Spacer(1, 2.5 * mm),
           P("근거: SKT 뉴스룸(2026-09-08), T world baro 요금제·OnePass 안내, KT 함께 쓰는 로밍·하루종일 로밍 안내, "
             "LG U+ 로밍패스 상품 안내(2026-12-23), 와이파이도시락 일본 요금 안내, 유심사 네이버 상품 페이지(2,640원), "
             "Apple eSIM 듀얼 SIM 안내(2026-10-22), 삼성전자 eSIM 지원 안내. · 2026-12-23 확인.", "note")]

    doc.build([NextPageTemplate("body")] + st)
    print("built", out)


if __name__ == "__main__":
    build()
