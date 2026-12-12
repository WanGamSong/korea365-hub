#!/usr/bin/env python3
"""chromium 실행에 필요한 라이브러리를 시스템 변경 없이 로컬로 내려받아 추출한다."""
import os, re, subprocess, sys, urllib.request

MIRROR = "https://deb.debian.org/debian"
DEST = "/workspace/.cache/debs"
LIB = "/workspace/.cache/chlibs"
UA = {"User-Agent": "curl/8"}


def openurl(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60)


def get(pkg):
    page = openurl(
        f"https://packages.debian.org/trixie/amd64/{pkg}/download"
    ).read().decode("utf-8", "replace")
    m = re.search(r"ftp\.us\.debian\.org/debian/(pool/main/[^\"]+_amd64\.deb)", page)
    if not m:
        print(f"  ! {pkg}: deb not found on page")
        return
    path = m.group(1)
    deb = os.path.basename(path)
    dst = os.path.join(DEST, deb)
    if not os.path.exists(dst):
        with openurl(f"{MIRROR}/{path}") as r, open(dst, "wb") as f:
            f.write(r.read())
    subprocess.run(["dpkg-deb", "-x", dst, LIB], check=True)
    print(f"  ↓ {deb}")


os.makedirs(DEST, exist_ok=True)
os.makedirs(LIB, exist_ok=True)
for pkg in sys.argv[1:]:
    print(f"+ {pkg}")
    try:
        get(pkg)
    except Exception as e:
        print(f"  ! {pkg}: {e}")
