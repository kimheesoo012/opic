# 日本語の手習い — 손글씨로 익히는 일본어 30일

한국어 사용자를 위한 일본어 손글씨·한자·어휘·문법·독해·작문 교재(A4, 436쪽)와 그 조판 소스입니다.

| 파일 | 내용 |
|---|---|
| `pdf/ja-tenarai-30days.pdf` | 전체 교재 |
| `pdf/ja-tenarai-templates.pdf` | 반복해서 쓰는 빈 양식 13종 |
| `data/days*.txt`, `data/long.txt`, `data/related.txt`, `data/kana.txt` | 원고(사람이 고치는 파일) |
| `data/export/` | 같은 내용을 CSV·JSON으로 내보낸 것 |
| `build/` | 조판·검사 코드 |

## 다시 만들기

Python 3.11+, Node.js, Playwright(Chromium)가 필요합니다.

```
pip install -r requirements.txt
./build/run.sh
```

글꼴은 처음 실행할 때 `fonts/fetch.sh`가 내려받습니다. 원고를 고친 뒤에는 `cd build && python check.py`로 획수·한국 한자음·낱말 읽기를 대조할 수 있습니다.
문학 원문까지 대조하려면 青空文庫의 텍스트 파일을 한 폴더에 두고 `AZ_SRC=폴더 python check.py`를 실행합니다.

## 알아 둘 점

- 견본 글씨는 글꼴이며 실제 사람의 글씨가 아닙니다. 行書 견본은 넣지 않았습니다.
- 작가 이름이 없는 글, 예문, 해설, 모범 답안은 AI의 도움으로 새로 쓴 것이며 일본어 모어 화자의 감수를 받지 않았습니다.

## 이용 조건

- 획순: [KanjiVG](https://kanjivg.tagaini.net/) © Ulrich Apel, CC BY-SA 3.0 (`vendor/kanjivg/COPYING`)
- 한자·낱말: [KANJIDIC2](https://www.edrdg.org/wiki/index.php/KANJIDIC_Project)·[JMdict](https://www.edrdg.org/jmdict/j_jmdict.html) © EDRDG, CC BY-SA 4.0
- 악센트: [Kanjium](https://github.com/mifunetoshiro/kanjium) © Uros O., CC BY-SA 4.0
- 한국 한자음: libhangul 한자 사전 (BSD)
- 글꼴: Klee One, Zen Kurenaido, Zen Old Mincho, Zen Kaku Gothic New, Pretendard — SIL OFL 1.1 (`fonts/*OFL.txt`, `fonts/Pretendard-LICENSE.txt`). `TenaraiJitsuyo.ttf`는 Zen Kurenaido를 변형한 것으로 같은 조건을 따릅니다.
- 문학 작품: 青空文庫의 저작권 소멸 작품. 일본 밖에서 배포할 때는 그 나라의 보호 기간을 확인하세요.

위 CC BY-SA 자료를 담고 있으므로, 교재를 다시 배포할 때는 출처를 밝히고 같은 조건을 지켜야 합니다.
