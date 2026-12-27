#!/usr/bin/env bash
# 전체 만들기: 본책, 총람, 빈 양식 PDF. 준비: pip install -r requirements.txt, node + playwright(Chromium), IPAGothic 글꼴
set -e; cd "$(dirname "$0")/build"; T=${TMPDIR:-/tmp}/zukan; mkdir -p "$T" ../pdf
FORMS=1 python build.py; mv out.html out3.html; mv toc.json toc3.json
python build.py; python soran.py
node pdf.cjs "$PWD/out3.html" "$T/3.pdf" 40; node pdf.cjs "$PWD/out.html" "$T/1.pdf" 40 & node pdf.cjs "$PWD/out2.html" "$T/2.pdf" 40 & wait
python post.py "$T/1.pdf" "../pdf/日本語の漢字図鑑.pdf" "日本語の漢字図鑑" toc.json
python post.py "$T/2.pdf" "../pdf/常用漢字2136字総覧.pdf" "常用漢字 2136字 総覧" toc2.json
python post.py "$T/3.pdf" "../pdf/漢字図鑑_빈양식.pdf" "漢字図鑑 빈 양식" toc3.json
