# wgsong.pro 허브 v2 — 무료 PDF 4종 + 제휴 수익 허브

**배포 주소:** https://wangamsong.github.io/korea365-hub/  
**저장소:** https://github.com/WanGamSong/korea365-hub (public, GitHub Pages · main / root)

인스타 `@wgsong.pro` · 틱톡 `@koreafestiver` · 유튜브 `wgsong.pro` · 쓰레드 `@wgsong.pro` · 티스토리 프로필에 넣는 **정적 페이지**입니다.
서버·프레임워크 없이 그대로 GitHub Pages(또는 Cloudflare Pages / Netlify)에 올리면 동작합니다.

- **상단** — wgsong.pro 프로필 + 무료 PDF 4종 카드 (미리보기 → 새 탭 / PDF 다운로드)
- **중단** — 사용법 3스텝 + 피클 초대 링크(선착순 5명)
- **하단** — 여행·겨울 특가 제휴 카드(카테고리 필터) + 공정위 대가성 문구 + SNS 채널

## 폴더 구조

```
index.html                 배포용 허브 페이지 (CSS·JS 인라인, 이미지 경로는 전부 상대경로)
assets/
  pdfs/                    무료 PDF 4종 (01~04)
  preview/                 PDF 쪽별 미리보기 JPG (미리보기 페이지·썸네일 원본)
  thumbs/                  허브 카드용 썸네일 (480px)
preview/                   PDF 미리보기 페이지 4개 (각 PDF의 모든 쪽을 웹에서 바로 보기)
pdf-src/                   PDF 원본 HTML + common.css + 표지 이미지
build_pdfs.py              pdf-src/*.html → assets/pdfs/*.pdf + assets/preview/*.jpg
build_previews.py          preview/*.html + assets/thumbs/*.jpg 생성
.shot_v2.py                모바일(390)·데스크톱(1280) 스크린샷
legacy/                    v1 링크 허브의 build.py·links.json (데이터 참고용, 지금은 쓰지 않음)
og-cover.png               공유 미리보기 이미지
```

## 무료 PDF 4종

| 파일 | 내용 | 쪽수 |
| --- | --- | --- |
| `01-airport-checklist.pdf` | 출국 짐싸기 — 보조배터리 100Wh/160Wh, 액체류 100ml·1L 지퍼백, 기내 선반 금지 + Wh 계산법·물품별 반입표·당일 타임라인·7일 짐 목록 | 5 |
| `02-winter-family-korea.pdf` | 겨울 아이랑 — 9곳 총정리 비교표·비용 계산, 온천 3·스키 3·눈꽃 3 상세, 준비물 | 6 |
| `03-italy-9days-guide.pdf` | 이탈리아 9일 — 일정표·이동·체력, 항공·가격·포함 내역, 결제 전 체크 12·총비용, 준비물·현지 경비 | 5 |
| `04-cancel-ticket-timing.pdf` | 취소표 골든타임 — 위약금 표·숙소 조건·12월 캘린더·30분 루틴·FAQ | 5 |

- A4 인쇄용으로 만들고, 휴대폰에서도 읽히도록 본문 10.6pt·표 9.5pt 이상으로 잡았습니다.
- 가격·규정은 각 PDF에 **기준일(2026년 12월)** 과 출처를 표기했습니다.
- 사진: 01·04는 Pexels 무료 라이선스, 03은 Pexels, 02는 AI 생성 이미지(티스토리 본문과 동일 컷).

## PDF 다시 만들기

```bash
pip install playwright pymupdf pillow      # 최초 1회
cd hub/korea365
python3 build_pdfs.py            # 4종 전체 (또는 인자로 01 만)
python3 build_previews.py        # 미리보기 페이지·썸네일 갱신
python3 .shot_v2.py              # 검수 스크린샷
```

- `build_pdfs.py` 는 Chromium 인쇄로 A4 PDF를 만들고, 같은 쪽을 JPG로 뽑아 `assets/preview/` 에 저장합니다.
- 글꼴은 시스템에 설치된 **Pretendard**(`~/.local/share/fonts`)를 씁니다.
- 이 환경에서 Chromium이 libnss 등을 못 찾으면 `LD_LIBRARY_PATH=/workspace/.cache/chlibs/usr/lib/x86_64-linux-gnu` 를 붙여 실행하세요.

### 내용 고칠 때

- 문구·수치: `pdf-src/*.html` 수정 → `build_pdfs.py` → `build_previews.py` 순서로 다시 실행.
- 공통 디자인(색·표·체크박스·표지): `pdf-src/common.css`.
- 새 PDF를 추가하면 `build_pdfs.py` 의 `DOCS` 와 `build_previews.py` 의 `DOCS` 양쪽에 id를 넣고, `index.html` 에 카드 한 개를 추가합니다.

## 특가 카드(제휴 링크) 고치기

`index.html` 의 `#dealList` 안 `<li class="deal" data-cat="...">` 를 수정·추가하면 됩니다.

- `data-cat`: `italy` · `japan` · `onsen` · `ski` (필터 버튼과 맞춰야 합니다)
- 제휴 링크에는 `rel="noopener noreferrer nofollow sponsored"` 와 `제휴` 칩을 유지하세요(공정위 표시).
- 제휴가 아닌 링크(티스토리 글 등)는 `nofollow sponsored` 를 빼고 `제휴` 칩도 넣지 않습니다.

## 배포 (GitHub Pages)

```bash
gh repo create korea365-hub --public --source . --push   # 이 폴더를 저장소 루트로
gh api -X POST repos/<계정>/korea365-hub/pages -f source[branch]=main -f source[path]=/
```

주소: `https://<계정>.github.io/korea365-hub/`

배포 후 할 일:

- **쿠팡파트너스**(`AF7287278`) → `웹사이트 목록` 에 허브 주소 추가 (빠지면 실적이 집계되지 않습니다).
- **네이버 브랜드 커넥트** 채널에도 같은 주소 등록.
- 인스타·틱톡·유튜브·쓰레드 프로필 링크를 허브 주소 하나로 통일.

## 공정위 표기

- 상단에 **스크롤해도 고정되는** 대가성 문구 바, 하단에 동일 문구 + 가격 변동 안내.
- 제휴 카드에는 `제휴` 칩과 `rel="sponsored nofollow"` 가 붙어 있습니다.
- 무료 PDF에는 제휴 링크를 넣지 않았습니다(허브로 유도). PDF에는 기준일·출처만 표기.
