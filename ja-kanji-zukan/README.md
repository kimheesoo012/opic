# 日本語の漢字図鑑 — 구조로 익히고 손으로 쓰는 일본어 한자

한국어 사용자를 위한 한자 교재와 그 조판 소스입니다. 「日本語の手習い」(`../ja-penmanship`)와 함께 쓰도록 만들었습니다.

| 파일 | 내용 |
|---|---|
| `pdf/日本語の漢字図鑑.pdf` | 본책. 34단원, 252자, 누적 복습 7회, 닮은 글자, 214 부수 색인, 양식 |
| `pdf/常用漢字2136字総覧.pdf` | 별책. 상용한자 2,136자의 획순·음훈·낱말·확인 칸, 진행표 |
| `pdf/漢字図鑑_빈양식.pdf` | 되풀이해 쓰는 양식 7쪽 |
| `audio/u01.mp3` ~ `u34.mp3` | 단원별 받아쓰기 음성(합성 음성). 보통 → 느리게 → 쓰는 시간 → 보통 |
| `data/units/*.txt`, `data/chain.txt`, `data/family.txt`, `data/pairs.txt`, `data/bushu.txt` | 원고(사람이 고치는 파일) |
| `data/export/` | CSV·JSON, 암기 카드용 TSV(앞면 뜻과 읽기, 뒷면 한자) |
| `build/` | 조판·검사 코드 |

## 다시 만들기

Python 3.11+, Node.js, Playwright(Chromium), IPAGothic 글꼴이 필요합니다. 나머지 글꼴은 `../ja-penmanship/fonts/fetch.sh`로 받습니다.

```
pip install -r requirements.txt
./run.sh                                   # PDF 셋
cd build && python export.py               # CSV·JSON
python audio.py check                      # 음성 합성의 읽기와 후리가나 대조
python audio.py ../audio                   # MP3 (pyopenjtalk-plus, ffmpeg)
```

`data/kvg.json`, `data/kanji.json`, `data/words2136.json`은 원자료에서 뽑아 둔 것이라 평소에는 다시 만들 필요가 없습니다(`getdata.py`, `commonwords.py`).

## 알아 둘 점

- 한자마다 ① 문헌의 자원 ② 현대 자형의 분석 ③ 암기용 이야기(창작)를 나누어 적었습니다. ③은 역사적 유래가 아닙니다.
- ①은 漢字ペディア의 「なりたち」로 갈래와 사실을 확인하고 문장은 새로 썼습니다.
- 설명·이야기·예문은 AI의 도움으로 새로 쓴 것이며 일본어 모어 화자의 감수를 받지 않았습니다.
- 견본 글씨는 글꼴과 KanjiVG의 획이며 사람이 쓴 글씨가 아닙니다. 음성도 합성입니다.

## 이용 조건

교재는 CC BY-SA 4.0입니다. 다음 자료를 담고 있습니다.

- 획순·부품: [KanjiVG](https://kanjivg.tagaini.net/) © Ulrich Apel, CC BY-SA 3.0 (`vendor/KanjiVG-COPYING`)
- 음훈·낱말: [KANJIDIC2](https://www.edrdg.org/wiki/index.php/KANJIDIC_Project)·[JMdict](https://www.edrdg.org/jmdict/j_jmdict.html) © EDRDG, CC BY-SA 4.0
- 부수 그림: [Kanji alive](https://kanjialive.com/) © Harumi Hibino Lory, Arno Bosse, CC BY 4.0 (`vendor/kanjialive`)
- 기억 그림: [OpenMoji](https://openmoji.org/), CC BY-SA 4.0 (`vendor/openmoji`, 색을 바꾸어 씀)
- 한국 한자음 대조: libhangul 한자 사전 (BSD)
- 음성: Open JTalk, HTS Voice "Mei" © Nagoya Institute of Technology, CC BY 3.0 (`audio/LICENSE-voice-mei.txt`)
- 글꼴: Klee One, Zen Kurenaido(변형), Zen Old Mincho, Zen Kaku Gothic New, Pretendard — SIL OFL 1.1. 드문 부품 글자는 IPAGothic — IPA Font License
