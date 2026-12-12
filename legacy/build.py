#!/usr/bin/env python3
"""wgsong.pro 프로필 허브 — 링크 데이터를 index.html에 주입하는 빌드 스크립트.

사용법:
    python3 build.py            # links.json → index.html 동기화
    python3 build.py --check    # 데이터만 검사(파일 쓰지 않음)

새 영상/링크가 올라오면:
    1) links.json 의 "links" 배열 맨 위(첫 항목)에 한 덩어리 추가  ← 최신순
    2) python3 build.py
    3) index.html 다시 배포

디자인(HTML/CSS)은 index.html 을 직접 수정해도 되지만,
@links / @channels 같은 주석 사이는 이 스크립트가 덮어쓴다.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

DIR = Path(__file__).resolve().parent
DATA = DIR / "links.json"
ICONS = DIR / "icons.json"
PAGE = DIR / "index.html"


def esc(text: str) -> str:
    return (
        str(text)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def render_links(links: list[dict]) -> str:
    out: list[str] = []
    for i, item in enumerate(links):
        featured = " is-featured" if item.get("featured") else ""
        rel = "noopener noreferrer"
        if item.get("sponsored"):
            rel += " nofollow sponsored"
        ad = '\n              <span class="ad">제휴</span>' if item.get("sponsored") else ""
        desc = (
            f'\n            <span class="desc">{esc(item["desc"])}</span>'
            if item.get("desc")
            else ""
        )
        out.append(
            f"""      <li>
        <a class="card{featured}" href="{esc(item['url'])}" target="_blank" rel="{rel}" style="--i:{i}">
          <span class="tile" aria-hidden="true">{item.get('emoji', '🔗')}<span class="num">{i + 1}</span></span>
          <span class="body">
            <span class="rowtop">
              <span class="tag">{esc(item.get('tag', '링크'))}</span>{ad}
            </span>
            <span class="title">{esc(item['title'])}</span>{desc}
          </span>
          <svg class="arrow" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M9 6l6 6-6 6" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>
        </a>
      </li>"""
        )
    return "\n".join(out)


def render_channels(channels: list[dict], icons: dict[str, str]) -> str:
    out: list[str] = []
    for ch in channels:
        icon = icons.get(ch["icon"], icons["tistory"])
        out.append(
            f"""      <li><a class="ch" href="{esc(ch['url'])}" target="_blank" rel="noopener noreferrer" aria-label="{esc(ch['name'])} {esc(ch['handle'])}">
        <span class="ico"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{icon}"/></svg></span>
        <b>{esc(ch['name'])}</b>
        <small>{esc(ch['handle'])}</small>
      </a></li>"""
        )
    return "\n".join(out)


def inject(html: str, block: str, body: str) -> str:
    pattern = re.compile(
        rf"(<!-- @{block}:start -->).*?(<!-- @{block}:end -->)", re.DOTALL
    )
    if not pattern.search(html):
        raise SystemExit(f"index.html 에 @{block} 마커가 없습니다.")
    return pattern.sub(lambda m: f"{m.group(1)}\n{body}\n{m.group(2)}", html)


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    icons = json.loads(ICONS.read_text(encoding="utf-8"))
    brand, links, channels = data["brand"], data["links"], data["channels"]

    # ── 데이터 검사 ──────────────────────────────────
    problems: list[str] = []
    ids = [x.get("id") for x in links]
    if len(ids) != len(set(ids)):
        problems.append("links.json: id 값이 중복되었습니다.")
    for x in links:
        if not x.get("url", "").startswith("http"):
            problems.append(f"links.json: URL 형식 오류 → {x.get('id')}: {x.get('url')!r}")
        if not x.get("title"):
            problems.append(f"links.json: 제목 없음 → {x.get('id')}")
    for c in channels:
        if not c.get("url", "").startswith("http"):
            problems.append(f"links.json: 채널 URL 오류 → {c.get('name')}")
        if c.get("icon") not in icons:
            problems.append(f"links.json: 알 수 없는 아이콘 → {c.get('icon')}")
    if problems:
        print("✗ 데이터 문제:")
        for p in problems:
            print("  -", p)
        sys.exit(1)

    if "--check" in sys.argv:
        print(f"✓ 검사 통과 · 링크 {len(links)}개 · 채널 {len(channels)}개")
        return

    html = PAGE.read_text(encoding="utf-8")
    html = inject(html, "links", render_links(links))
    html = inject(html, "channels", render_channels(channels, icons))
    html = inject(html, "intro", esc(brand["intro"]))
    html = inject(html, "disclosure", esc(brand["disclosure"]))
    html = inject(html, "fineprint", esc(brand["disclosure"]))
    html = inject(html, "updated", esc(brand["updated"]).replace("-", "."))
    PAGE.write_text(html, encoding="utf-8")

    print(f"✓ index.html 갱신 완료 · 링크 {len(links)}개 · 채널 {len(channels)}개 · {brand['updated']}")


if __name__ == "__main__":
    main()
