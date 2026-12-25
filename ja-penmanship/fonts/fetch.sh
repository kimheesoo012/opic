#!/bin/bash
# 조판에 쓰는 글꼴 원본(모두 SIL OFL 1.1)을 이 폴더에 내려받는다. TenaraiJitsuyo.ttf는 build/mkfont.py가 만든다.
set -e; cd "$(dirname "$0")"
G=https://raw.githubusercontent.com/google/fonts/main/ofl; P=https://raw.githubusercontent.com/orioncactus/pretendard/main/packages/pretendard/dist/public/static/alternative
get(){ [ -s "$2" ] || curl -fsSL -o "$2" "$1/$2"; }
for f in KleeOne-Regular KleeOne-SemiBold; do get $G/kleeone $f.ttf; done
for f in Regular Medium Bold; do get $G/zenkakugothicnew ZenKakuGothicNew-$f.ttf; get $P Pretendard-$f.ttf; done
get $G/zenkurenaido ZenKurenaido-Regular.ttf; get $G/zenoldmincho ZenOldMincho-Regular.ttf
[ -s ZenOldMincho-OFL.txt ] || { get $G/zenoldmincho OFL.txt; mv OFL.txt ZenOldMincho-OFL.txt; }
