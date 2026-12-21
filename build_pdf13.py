#!/usr/bin/env python3
"""13 · 공항 자동심사(스마트패스·SES) 체크리스트 PDF (reportlab)."""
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
    canvas.drawRightString(W - M, H - 12 * mm, "공항 자동심사(스마트패스·SES) 체크리스트 · 2026.12")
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
    canvas.drawString(M, H - 22 * mm, "W G S O N G . P R O   ·   F R E E   P D F   1 3")
    canvas.setFillColor(colors.white)
    canvas.setFont("PT-M", 10)
    canvas.drawString(M, H - 33 * mm, "공항 자동심사 · 스마트패스와 SES")
    for i, (big, small) in enumerate([("39초", "스마트패스 전용 출국장"),
                                      ("5곳", "T1 2B·5A / T2 1D·2C·2D"),
                                      ("만 17세", "SES 등록 없이 이용")]):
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


def build(out="assets/pdfs/13-airport-smartpass.pdf"):
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=M, rightMargin=M,
                          topMargin=20 * mm, bottomMargin=18 * mm,
                          title="공항 자동심사(스마트패스·SES) 체크리스트 | wgsong.pro",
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
    # ── 1쪽 · 스마트패스
    st += [Spacer(1, 2 * mm),
           P("2026년 12월 기준 · 인천국제공항공사·국토교통부·법무부 안내 확인", "cat"),
           Spacer(1, 2 * mm),
           P("공항 자동심사<br/>스마트패스·SES 체크리스트", "h1"),
           Spacer(1, 3 * mm),
           P("인천공항 출국장 입구, 같은 시간대에 스마트패스는 39초, 일반 출국장은 10분 36초였습니다. "
             "스마트패스(출국장 입구·탑승구 얼굴인증)와 자동출입국심사 SES(법무부 출입국심사)는 서로 다른 "
             "서비스입니다. 어디서 무엇을 등록해야 하는지 정리했습니다.", "lead"),
           Spacer(1, 2.5 * mm)]
    st += section_head("01 · SMARTPASS — 출국장 입구 얼굴인증", "스마트패스 — 10분 36초가 39초로",
                       "여권·안면정보·탑승권을 미리 등록하면 전용 출국장과 일부 탑승구를 얼굴인증으로 통과합니다. "
                       "2026년 5월 28일부터 전용 출국장이 5곳으로 늘고, 전용 출국장을 통과한 이용객은 별도 보안검색대를 씁니다.")
    st += [grid_table(["항목", "확인 내용"], [
        ("측정 시간", "2026년 6월 4~7일 제1터미널 첨두시간대 — 전용 출국장 <b>39초</b> vs 일반 <b>10분 36초</b>(인천공항공사 집계)"),
        ("등록 3단계", "<b>ICN SMARTPASS</b> 앱 — 여권 스캔 → 얼굴 등록 → 탑승권 등록"),
        ("다른 등록 경로", "은행·간편결제 앱(토스·KB·신한·하나·우리·네이버페이·NH), 공항 셀프체크인 키오스크"),
        ("유효기간", "안면정보(ID) <b>5년</b> · 여권 재발급 시 재등록 · 탑승권은 <b>출국마다</b> 등록"),
        ("자동 연동 항공사", "대한항공·제주항공·트리니티항공·에어프레미아·이스타항공·에어부산·진에어·파라타항공(체크인 시 자동 등록)"),
        ("이용 대상", "<b>만 7세 이상</b>(14세 미만 법정대리인 동의) · 이용 항공사 무관 · 미등록자는 전용 출국장 이용 불가"),
        ("전용 출국장 5곳", "T1 2번 출국장 서편(2B) · 5번 출국장 동편(5A) / T2 1D · 2C · 2D — 전체 16곳 중 5곳(31%)"),
        ("현장 안내", "터미널 전광판과 바닥 노란 안내선 · 참여 항공사 일부 탑승구에서도 얼굴인증"),
    ], [30 * mm, CW - 30 * mm]),
           Spacer(1, 3.5 * mm),
           callout("핵심", "스마트패스가 바꾸는 것은 <b>출국장 입구 신분확인과 일부 탑승구</b>입니다. 보안검색과 "
                   "출국심사(법무부)는 그대로이고, 스마트패스를 이용해도 <b>여권·탑승권은 위탁 수하물에 넣지 말고</b> "
                   "직접 소지해야 합니다."),
           Spacer(1, 2 * mm),
           P("근거: 인천국제공항공사 스마트패스 안내(airport.kr), 국토교통부 보도자료(2026-05-27), "
             "인천공항공사 측정(2026-06-04~07 · 경인일보 2026-10-07), 공사 전용 출국장 확대 운영(2026-05-28~).", "note")]

    # ── 2쪽 · SES
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">02 · SES — 법무부 자동출입국심사</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("출입국심사는 별개입니다 — 누가 등록 없이 되나", "h2"),
           Spacer(1, 1.6 * mm),
           P("SES(Smart Entry Service)는 법무부의 자동출입국심사입니다. 출국심사와 입국심사 모두에서 여권 판독 → "
             "지문 → 얼굴 인식으로 통과하며, 스마트패스와는 별개 서비스입니다.", "lead"),
           Spacer(1, 3 * mm),
           grid_table(["대상", "이용 방법"], [
               ("주민등록증 소지 국민", "<b>사전등록 없이 바로 이용</b> · 단, 주민등록증 발급 후 <b>30년 경과 시 사전등록 권장</b>"),
               ("주민등록증 미소지<br/>만 14세 이상", "사전등록 후 이용(본인 직접 방문)"),
               ("만 7세 ~ 14세 미만", "<b>법정대리인 동반 사전등록</b> · 3개월 이내 상세기본증명서·가족관계증명서, 법정대리인 신분증"),
               ("등록외국인(거소신고)<br/>만 17세 이상", "사전등록 없이 바로 이용(만 14세 이상은 사전등록 후 이용)"),
               ("단기체류 외국인<br/>만 17세 이상", "사전등록 없이 출국심사장 이용 가능"),
               ("상호 이용", "미국·홍콩·마카오·대만·독일 등 협정국 가입자"),
           ], [34 * mm, CW - 34 * mm]),
           Spacer(1, 3 * mm),
           callout("주의", "지문 품질이 낮거나 출입국 규제 대상이면 자동심사대를 쓸 수 없습니다. 이름·생년월일 등 "
                   "인적사항이 바뀌어 여권 정보와 경찰청 정보가 다르거나 경찰청 지문이 없는 경우도 <b>사전등록 대상</b>입니다."),
           Spacer(1, 3 * mm),
           P("이용 가능한 곳", "h2"),
           Spacer(1, 1.6 * mm),
           grid_table(["구분", "공항·항만"], [
               ("공항", "인천 · 김포 · 김해 · 제주 · 대구 · 청주 · 양양 (무안은 잠정 중단)"),
               ("항만", "부산항 · 인천항 · 평택항 · 군산항 등 국제여객터미널"),
           ], [22 * mm, CW - 22 * mm]),
           Spacer(1, 3.5 * mm),
           P("출국 당일 동선 — 얼굴로 지나가는 곳", "h2"),
           Spacer(1, 1.6 * mm),
           grid_table(["단계", "내용"], [
               ("1. 체크인·수하물", "셀프백드랍은 제주항공·트리니티항공·진에어·에어서울에서 얼굴인증 가능"),
               ("2. 출국장 입구", "<b>스마트패스 전용 출국장</b> — 등록자 전원, 항공사 무관(미등록자는 이용 불가)"),
               ("3. 보안검색", "전용 출국장을 통과한 이용객은 별도 보안검색대 이용(2026-05-28~)"),
               ("4. 출국심사", "법무부 <b>자동출입국심사(SES)</b> 또는 대면 심사 — 여권·지문·얼굴"),
               ("5. 탑승구", "참여 항공사의 일부 게이트에서 얼굴인증"),
           ], [26 * mm, CW - 26 * mm]),
           Spacer(1, 2 * mm),
           P("근거: 법무부 자동출입국심사서비스 안내(moj.go.kr), 인천국제공항 자동출입국심사 안내(airport.kr), "
             "하이코리아 SES 이용대상·등록센터 안내(2026-12 확인).", "note")]

    # ── 3쪽 · 등록 센터 + 체크리스트
    st += [PageBreak(),
           P('<b><font color="#1D4E7A" size="8">03 · WHERE — 등록 센터와 체크리스트</font></b>', "body"),
           Spacer(1, 1.4 * mm),
           P("SES 사전등록 장소·시간과 출발 전 체크리스트", "h2"),
           Spacer(1, 1.6 * mm),
           P("사전등록 대상자는 본인이 직접 방문해야 합니다(14세 미만은 법정대리인 동반). 인천공항 두 곳은 매일 "
             "07:00~18:00 운영합니다.", "lead"),
           Spacer(1, 3 * mm),
           grid_table(["등록센터", "위치", "운영 시간"], [
               ("인천공항 T1", "3층 H 체크인카운터 맞은편(4번 출국장 부근)", "07:00~18:00 · 연중무휴"),
               ("인천공항 T2", "2층 정부종합행정센터 법무부 출입국서비스센터", "07:00~18:00 · 연중무휴"),
               ("김포·김해·대구<br/>제주·청주공항", "여객터미널 내 SES 등록센터", "평일 09:00~18:00<br/>(12:00~13:00 제외)"),
               ("서울역출장소", "공항철도 서울역 지하 2층", "평일 09:00~18:00"),
               ("출입국·외국인청<br/>및 사무소", "서울·부산·인천·수원청, 서울남부·대전·광주·청주사무소 등", "평일 09:00~18:00<br/>(12:00~13:00 제외)"),
               ("부산항·인천항", "국제여객터미널 출국장 안", "당일 출국자만(출국심사 때)"),
           ], [30 * mm, CW - 62 * mm, 32 * mm]),
           Spacer(1, 4 * mm),
           P("공항 자동심사 체크리스트", "h2"),
           Spacer(1, 2.2 * mm),
           checklist([
               "스마트패스 ID 등록 — ICN SMARTPASS 앱에서 <b>여권 스캔 → 얼굴 등록</b>",
               "이번 출국 <b>탑승권 등록</b> 확인(대한항공·제주항공·진에어 등 8개사는 체크인 시 자동 등록)",
               "여권을 <b>재발급</b>했다면 스마트패스 ID 재등록",
               "전용 출국장 위치 확인 — <b>T1 2B·5A / T2 1D·2C·2D</b>, 바닥 노란 안내선",
               "만 7세 이상 이용 가능 · <b>14세 미만 법정대리인 동의</b> · 만 7세 미만은 이용 불가",
               "여권·탑승권은 위탁 수하물에 넣지 말고 <b>직접 소지</b>",
               "SES 대상 확인 — 주민등록증 있는 <b>만 17세 이상</b> 국민은 등록 없이",
               "주민등록증이 없거나 발급 30년이 지났으면 SES 등록센터 방문 계획",
               "만 7~13세는 법정대리인 동반 + <b>3개월 이내</b> 기본증명서·가족관계증명서",
               "보안검색·출국심사는 그대로 — 성수기엔 출국 3시간 전 도착 권장",
           ]),
           Spacer(1, 3 * mm),
           callout("참고", "2026년 5월 기준 공사는 스마트패스 전용 출국장을 전체의 <b>50%(8곳)</b>까지 단계적으로 "
                   "확대할 계획이라고 밝혔습니다. 위치와 운영 방식은 바뀔 수 있으니 공항 전광판과 바닥 노란 "
                   "안내선을 확인하세요."),
           Spacer(1, 3.5 * mm),
           P("문의: 인천공항 고객센터 1577-2600 · 법무부 고객지원센터 02-2110-3000. 더 자세한 자료는 wgsong.pro "
             "프로필 링크(허브)에서 무료로 받을 수 있습니다. 이 자료는 2026년 12월 확인 기준이며, 운영 시간과 "
             "위치는 바뀔 수 있으니 방문 전 공식 안내를 다시 확인하세요.", "lead"),
           Spacer(1, 2.5 * mm),
           P("근거: 인천국제공항공사 스마트패스 안내·국토교통부 보도자료(2026-05-27), 인천국제공항 자동출입국심사 "
             "등록센터 안내(공사 07:00~18:00), 법무부 자동출입국심사서비스 안내·하이코리아 SES 등록센터 안내(2026-12 확인).", "note")]

    doc.build([NextPageTemplate("body")] + st)
    print("built", out)


if __name__ == "__main__":
    build()
