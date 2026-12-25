#!/bin/bash
# ./run.sh            → pdf/ja-tenarai-30days.pdf, pdf/ja-tenarai-templates.pdf
set -e; cd "$(dirname "$0")"; W=${WORK:-$(mktemp -d)}; mkdir -p $W ../pdf; ../fonts/fetch.sh
cat ../data/*.txt *.py | python3 -c "import sys;t=sys.stdin.read();import string;s=set(t)|set(map(chr,range(0x3041,0x30ff)))|set(string.printable);print(''.join(sorted(c for c in s if ord(c)>31)),end='')" > $W/chars.txt
python3 mkfont.py F/ZenKurenaido-Regular.ttf F/TenaraiJitsuyo.ttf $W/chars.txt
one(){ python3 build.py; node pdf.cjs $PWD/out.html $W/raw.pdf 60 | grep -v -- '-y I' || true; python3 -W ignore post.py $W/raw.pdf ../pdf/$1 "$2"; }
FORMS=1 one ja-tenarai-templates.pdf "쓰기 양식 13종"
one ja-tenarai-30days.pdf "日本語の手習い — 손글씨로 익히는 일본어 30일"
python3 export.py
