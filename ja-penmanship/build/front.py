"""앞부분: 표지·목차·사용법·30일표·기초편"""
from core import *
KANA=[l.rstrip('\n').split('|') for l in open(f'{ROOT}/data/kana.txt',encoding='utf8') if l.strip() and l[0]!='#']
def seq(chs,model,trace,blank,cols=None,cls=''):
    """견본 model + 연한 글자 trace + 빈칸 blank"""
    f=chs[1]; c=chs[0]; return cells([(c,f,1)]*model+[(c,f,0)]*trace,cls=cls,n=model+trace+blank)
def H(t,s=''): return f'<h1>{t}<small>{s}</small></h1>'
def grid(body,n=8,w=22): return f'<div class="gr" style="grid-template-columns:repeat({n},{w}mm);width:{n*w+.3}mm">{body}</div>'
def tr(rows): return ''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)
def cover():
    page('cover','''<div style="position:absolute;left:24mm;top:52mm;font:58pt/1.3 KL">日本語の<br>手習い</div>
<div style="position:absolute;left:25mm;top:113mm;width:120mm;font:500 15pt/1.7 KR">손글씨로 익히는 일본어 30일<br><span style="font-weight:400;font-size:10.5pt;color:var(--g)">읽을 만한 문장을 읽고, 이해하고, 손으로 쓰고, 다시 자기 문장으로 씁니다.<br>한자 180자 · 어휘 120개 · 문법 60항목 · 짧은 글 30편 · 긴 글 8편</span></div>
<div style="position:absolute;right:26mm;top:50mm;height:150mm;writing-mode:vertical-rl;font:19pt/2.5 JJ;color:var(--b)">急がずに、一画ずつ。<br>書いた線の数だけ、<br>言葉は自分のものになる。</div>
<div style="position:absolute;left:25mm;bottom:24mm;font-size:9pt;color:var(--g);line-height:1.8">A4 · Goodnotes 등 필기 앱과 인쇄 겸용 · 연습칸 22 mm / 25 mm<br>JLPT N1 학습자용 · 해설은 한국어, 획순은 일본 자형 기준</div>
<div style="position:absolute;left:25mm;right:26mm;top:216mm;border-top:.4mm solid var(--b)"></div>
<a class="lk" style="position:absolute;left:25mm;top:221mm;font-size:11pt;line-height:2.1" href="#toc">目次 차례로 →</a><a class="lk" style="position:absolute;left:78mm;top:221mm;font-size:11pt;line-height:2.1" href="#d01-r">DAY 01 바로 시작 →</a>''',cls='cover',toc=(1,'표지'))
def toc(days,longs):
    a=lambda i,t,s='':f'<a href="#{i}" style="display:flex;gap:2mm;align-items:baseline;line-height:1.86"><span class="ja" style="font-size:11pt;white-space:nowrap;font-family:KL,KR">{t}</span><span class="sub" style="white-space:nowrap;overflow:hidden;font-size:7.6pt">{s}</span><span style="margin-left:auto;flex:none;color:var(--b)">@@{i}@@</span></a>'
    base=[('f-guide','이 책의 사용법',''),('plan','30일 학습표·기록',''),('f-pre','첫날의 글씨','시작 전 기록'),('f-goal','목표 글씨 분석','실용체의 특징'),('f-pen','자세·펜·iPad 설정',''),('f-str1','기본 획','とめ·はね·はらい'),('f-space','간격과 중심','좋은 예와 아쉬운 예'),('f-hi1','ひらがな 46자',''),('f-ka1','カタカナ 46자',''),('f-daku','濁音·半濁音·拗音',''),('f-conf','헷갈리는 가나',''),('f-lr','좌우 구조',''),('f-tb','상하 구조',''),('f-en','둘러싸는 구조',''),('f-rad1','부수의 모양 변화',''),('f-size','크기·字間·行間',''),('f-yoko','横書き',''),('f-tate','縦書き',''),('f-three','楷書·실용체·行書',''),('f-note','빠른 필기체',''),('f-num','숫자·로마자·문장부호',''),('f-letter','편지와 봉투','')]
    d=lambda x:a(f'd{x["n"]:02d}-r',f'DAY {x["n"]:02d}　{E(x["title"])}',E(x['tko']))
    page('toc',H('目次','제목이나 번호를 누르면 이동합니다')+f'<div class="two"><div><h2>기초편</h2>{"".join(a(*b) for b in base)}</div><div><h2>30일 본편 (1)</h2>'+''.join(d(x) for x in days[:12])+f'<h2>복습과 긴 글 (1)</h2>'+''.join(a(f'rev{i}',f'復習 {i}',f'DAY {6*i-5:02d}–{6*i:02d}') for i in (1,2))+''.join(a(f'long{l["n"]}',f'長文 {l["n"]}　{E(l["title"])}',E(l['genre'])) for l in longs[:4])+'</div></div>',toc=(1,'目次 차례'))
    page('toc2',H('目次','계속')+f'<div class="two"><div><h2>30일 본편 (2)</h2>{"".join(d(x) for x in days[12:])}</div><div><h2>복습과 긴 글 (2)</h2>'+''.join(a(f'rev{i}',f'復習 {i}',f'DAY {6*i-5:02d}–{6*i:02d}') for i in (3,4,5))+''.join(a(f'long{l["n"]}',f'長文 {l["n"]}　{E(l["title"])}',E(l['genre'])) for l in longs[4:])+a('final','総まとめ','최종 확인')+'<h2>해답·색인·양식</h2>'+a('ans1','해답과 해설','DAY 01–30')+a('rans1','복습 해답','')+a('lans1','긴 글 해답','')+a('ix-k','漢字 색인','')+a('ix-v','어휘 색인','')+a('ix-g','문법 색인','')+a('ix-w','단어 색인','')+a('form1','쓰기 양식 13종','복제해서 사용')+a('src1','출처·검증·라이선스','')+'</div></div>')
def guide():
    st=['読む — 후리가나를 보며 소리 내어 읽기','후리가나 없는 글로 다시 읽고 문장 구조 파악','해석과 독해 포인트로 뜻 확인','오늘의 한자 여섯 자: 음훈·구조·구별 확인','획순 그림을 보며 22 mm 칸에 쓰기','어휘 네 개: 뉘앙스와 비슷한 말의 차이','문법 두 개: 바꿔 쓰기와 직접 만들기','横書き — 따라 쓰고, 보면서 쓰고, 가리고 쓰기(暗写)','縦書き — 견본 줄 왼쪽의 빈 줄에 옮겨 쓰기','본문을 덮고 읽기·받아쓰기·복원','같은 표현으로 자기 글 쓰기, 자기 점검']
    page('f-guide',H('이 책의 사용법','하루 10쪽, 6일마다 복습과 긴 글')+f'''<h2>하루의 흐름</h2><ol style="columns:2;column-gap:8mm;padding-left:5mm;font-size:9.6pt;line-height:1.95">{"".join(f"<li>{x}</li>" for x in st)}</ol>
<p style="margin-top:2mm">모든 칸을 하루에 채울 필요는 없습니다. 시간이 적은 날은 <b>読む → 漢字 1쪽 → 横書き → 確認</b>의 네 쪽만 하고, 나머지는 복습일에 이어서 하세요.</p>
<h2>글씨 견본의 종류<small>같은 문장을 세 가지로 비교</small></h2>
<table><tr><th style="width:18mm">이름</th><th style="width:48mm">모양</th><th>이 책에서의 역할</th></tr>
<tr><td><b>楷書</b></td><td class="ja" style="font-size:20pt;line-height:1.4;white-space:nowrap">手紙を書く</td><td>획의 모양과 방향을 확인하는 기준. 새 한자를 익힐 때 씁니다. (Klee One — 경필풍 교과서체)</td></tr>
<tr><td><b>実用体</b></td><td class="jj" style="font-size:20pt;line-height:1.4;white-space:nowrap">手紙を書く</td><td>실제 편지와 노트에서 쓰는 목표 글씨. 가로획을 조금 올리고 가나를 작게 했습니다. (Zen Kurenaido를 이 책에 맞게 조정)</td></tr>
<tr><td><b>活字</b></td><td class="mc" style="font-size:20pt;line-height:1.4;white-space:nowrap">手紙を書く</td><td>책과 신문에서 만나는 인쇄체. 읽기 연습에만 쓰며 <b>따라 쓰지 않습니다</b>. (Zen Old Mincho)</td></tr></table>
<h2>획순 그림 읽기</h2><div style="display:flex;gap:5mm;align-items:center"><div style="display:flex;gap:1.5mm">{"".join(kvg.step(kvg.load("永"),i).replace('class="stp"','class="stp" style="width:19mm;height:19mm"') for i in range(5))}</div><div style="font-size:9pt"><span style="color:var(--b);font-weight:700">파란 선</span> 지금 쓰는 획　<span style="color:#8FA0AC;font-weight:700">회색 선</span> 이미 쓴 획<br><span style="color:var(--red);font-weight:700">붉은 동그라미</span> 시작점　<span style="color:var(--b);font-weight:700">화살표</span> 끝나는 방향</div></div>
<div style="display:flex;gap:5mm;align-items:center;margin-top:2mm">{kvg.flow(kvg.load("永")).replace('class="big"','style="width:24mm;height:24mm;flex:none"')}<div><b>붓길(筆脈) 그림</b> — 붉은 점선은 펜을 뗀 채 다음 획으로 이동하는 길입니다. 실제로 선을 긋는 부분이 아닙니다. 이 이동이 짧고 리듬 있게 이어지면 글씨가 자연스럽게 흐릅니다.<br><span class="sub">획순 데이터: KanjiVG. 붓길은 앞 획의 끝점과 다음 획의 시작점을 직선으로 이은 것입니다.</span></div></div>
<h2>이동하기</h2><p>맨 위 메뉴는 모든 쪽에 있습니다. 본편에서는 그 아래 탭으로 그날의 열 쪽을 오갑니다. 「読む」의 어휘·문법·한자를 누르면 해설로, 「確認」에서는 정답으로 이동하고, 정답에서 다시 그날로 돌아옵니다. <b>Goodnotes에서는 필기 도구가 켜져 있으면 링크가 눌리지 않으므로</b> 읽기 전용(보기) 모드로 바꾼 뒤 누르세요.</p>
<h2>표기에 대하여</h2><p>한국어 해설 안의 일본어 문장은 「 」로 묶었습니다. 어휘 해설의 <b>높낮이 선</b>은 도쿄식 악센트로, 숫자는 소리가 떨어지는 위치입니다(0은 떨어지지 않음). 「신문 빈도」는 신문 말뭉치를 바탕으로 한 사전 데이터의 순위이므로 일상 회화의 빈도와 다를 수 있습니다.</p>''',rt='기초편',toc=(1,'기초편 — 사용법'))
def plan(days):
    r=lambda x:f'<tr><td><a class="lk" href="#d{x["n"]:02d}-r"><b>DAY {x["n"]:02d}</b></a></td><td><a class="ja" style="font-size:11pt" href="#d{x["n"]:02d}-r">{E(x["title"])}</a></td><td class="sub">{E(x["topic"])}</td><td class="ja" style="font-size:11pt;letter-spacing:.1em">{"".join(k[0] for k in x["K"])}</td><td>____ / ____</td><td>□　□　□　□　□</td></tr>'
    sep=lambda i:f'<tr style="background:var(--l)"><td colspan="6"><a class="lk" href="#rev{i}"><b>復習 {i}</b></a>　날짜 ____ / ____　　읽기 ___/20　받아쓰기 ___/16　획순 ___/15　낱말 ___/7　　다시 볼 한자 ____________</td></tr>'
    o=''
    for x in days:
        o+=r(x)
        if x['n']%6==0: o+=sep(x['n']//6)
    page('plan',H('30일 학습표','날짜를 적고, 끝낸 활동에 표시하세요')+f'<table class="plan"><tr><th style="width:17mm"></th><th>제목</th><th>주제</th><th>한자</th><th>날짜</th><th>읽기 한자 어휘 필사 작문</th></tr>{o}</table>',rt='학습표',toc=(1,'30일 학습표·기록'))
    page('plan2',H('주간 점검','한 주에 △ 하나만 골라 다음 주의 목표로')+f"""<h2>글씨 점검<small>◎ 안정됨　○ 대체로　△ 아직</small></h2><table>{'<tr><th></th>'+''.join(f'<th>{t}</th>' for t in ('가로획의 각도','가나의 크기','글자 사이','줄의 중심','획 끝의 구별','빨리 써도 읽힘'))+'</tr>'}{''.join(f'<tr style="height:12mm"><td><b>{i}주</b></td>'+'<td style="border-left:.2mm solid var(--r)"></td>'*6+'</tr>' for i in range(1,6))}</table>
<h2>주간 기록</h2>{''.join(f'<div class="tag" style="margin-top:3mm">{i}주　잘된 글자 · 고칠 것 · 기억에 남은 문장</div>'+lines(2) for i in range(1,6))}
<h2>자주 틀린 한자</h2>{grid('<div class="c"></div>'*8)}""",rt='학습표')
PRE='秋の夕方、駅から家まで少し遠回りをして歩いた。金木犀の香りがして、去年の今ごろを思い出す。'
def pre():
    page('f-pre',H('첫날의 글씨','아무것도 배우지 않은 지금의 글씨를 남겨 두세요')+f'''<p>아래 문장을 <b>평소처럼</b> 쓰세요. 잘 쓰려고 애쓰지 않아야 나중의 비교가 정확합니다. 이 문장은 매주 복습에서 다시 씁니다.</p>
<div class="box ja" style="font-size:15pt;line-height:2.1;margin:2mm 0">{R(PRE)}</div><div class="sub">가을 저녁, 역에서 집까지 조금 멀리 돌아 걸었다. 금목서 향기가 나서 작년 이맘때를 떠올린다.</div>
<h2>① 가로쓰기 — 평소 크기</h2><div class="sub">날짜 ________　걸린 시간 ____분 ____초　사용한 펜 ______________</div>{lines(6)}<h2>② 칸에 쓰기 — 22 mm</h2>{grid('<div class="c"></div>'*16)}<div class="sub" style="margin-top:1mm">秋 夕 駅 家 遠 回 歩 金 ／ の か り を し て 思 出</div>
<h2>③ 세로쓰기</h2><div class="tate" style="height:52mm">{'<div class="col" style="height:52mm"></div>'*14}</div>
<h2>스스로 본 특징</h2><div>□ 가로획이 내려간다　□ 가나가 한자만큼 크다　□ 글자 사이가 들쭉날쭉하다　□ 오른쪽으로 갈수록 줄이 흔들린다　□ 획 끝이 모두 같다</div>{lines(1)}''',rt='기초편',toc=(2,'첫날의 글씨'))
def goal():
    s='秋の夕方、駅から家まで少し遠回りをして歩いた。'
    ft=[('가로획의 각도','오른쪽 위로 약 4–8°','평행하게 올라가는 선이 줄에 리듬을 만듭니다. 각 획의 각도가 서로 <b>같은 것</b>이 큰 각도보다 중요합니다.'),
        ('가나의 크기','한자 높이의 약 3/4','한자가 뼈대, 가나가 숨 쉬는 자리입니다. 특히 `の` `し` `と` `く`를 작게.'),
        ('글자의 가로 폭','가나는 한자보다 약 15% 좁게','칸을 똑같이 채우지 않고, 글자의 모양에 맞게 다음 글자를 당겨 씁니다.'),
        ('획의 강약','시작은 분명, 가운데는 빠르게, 끝은 구별','とめ·はね·はらい가 구별되면 획이 가늘어도 또렷해 보입니다.'),
        ('모서리','힘을 살짝 주고 방향을 바꾸기','각지게 멈추지도, 둥글게 뭉개지도 않습니다.'),
        ('획의 연결','붓길만 이어지게','선을 실제로 붙이지 않아도 앞 획의 끝이 다음 획의 시작을 향하면 흐름이 생깁니다.'),
        ('줄의 중심','글자의 크기는 달라도 가운데는 일직선','가로쓰기에서는 가로 중심선, 세로쓰기에서는 세로 중심선.')]
    page('f-goal',H('목표 글씨 분석','읽기 쉬운 해서의 뼈대에 자연스러운 흐름을 더한 글씨')+f'''<p>참고한 손글씨 사진들의 공통점은 화려함이 아니라 <b>고른 기울기, 작은 가나, 분명한 획 끝</b>이었습니다. 사진 속 글자를 대략 재어 본 값과, 그 값에 맞춰 고른 연습 기준은 다음과 같습니다.</p>
<table style="margin-top:2mm"><tr><th style="width:27mm">요소</th><th style="width:46mm">연습 기준</th><th>쓰는 요령</th></tr>{tr([[f"<b>{a}</b>",b,rich(c).replace("&lt;b&gt;","<b>").replace("&lt;/b&gt;","</b>")] for a,b,c in ft])}</table>
<div class="sub" style="margin-top:1.2mm">측정값은 사진 세 장의 일부 글자를 잰 대략적인 값(가로획 약 4–9°, 가나 높이는 한자의 약 75%)입니다. 서예의 규범이나 통계가 아니라 이 책의 연습 목표입니다.</div>
<h2>같은 문장, 다른 인상</h2>
<div style="display:grid;grid-template-columns:20mm 1fr;gap:1.6mm 3mm;align-items:center"><b>楷書</b><div class="ja" style="font-size:18pt;line-height:1.5">{s}</div><b>実用体</b><div class="jj" style="font-size:19pt;line-height:1.5">{s}</div><b>実用体<br><span class="sub">빠른 필기 크기</span></b><div class="jj" style="font-size:13pt;line-height:1.5">{s}</div></div>
<h2>실용체로 따라 쓰기</h2>'''+''.join(f'<div class="pair"><div class="tr">{x}</div><div class="bl"></div></div>' for x in ['秋の夕方、駅から家まで','少し遠回りをして歩いた。'])+f'''<h2>편지체와 필기체</h2><div class="two"><div class="box"><b>편지·이력서·서명</b><br>楷書에 가깝게. 획을 모두 쓰고, 글자 사이를 넉넉히, 속도는 느리고 일정하게. 획 끝을 끝까지 마무리합니다.</div><div class="box"><b>강의 노트·메모</b><br>실용체로. 획의 이동을 줄이고 はね는 가볍게. 글자를 작게 하되 <b>획 수는 줄이지 않는 것</b>부터 시작합니다. <a class="lk" href="#f-note">빠른 필기체 →</a></div></div>
<h2>읽기 쉬움에 관하여</h2><p>손글씨의 읽기 쉬움을 다룬 일본의 연구들은 글자 전체의 일그러짐이 적을 것, 획이 한가운데에 몰리지 않을 것, 기울기가 고를 것, 글자의 중심이 나란할 것 등을 중요한 요소로 듭니다 <a class="lk" href="#src1">[2][3]</a>. 이 책은 '아름다움'보다 이 조건들을 먼저 연습합니다.</p>''',rt='기초편',toc=(2,'목표 글씨 분석'))
def pen():
    page('f-pen',H('자세·펜·iPad 설정','선이 떨리는 원인의 대부분은 손보다 자세에 있습니다')+f'''<div class="two"><div><h2>자세</h2><ul><li>등을 세우고, 눈과 화면(종이)은 약 30 cm.</li><li>팔꿈치 아래 전체를 책상에 얹습니다. 손날이 떠 있으면 긴 획이 흔들립니다.</li><li>쓰는 줄이 몸의 중심에서 조금 오른쪽에 오도록 종이를 움직입니다(오른손 기준).</li><li>펜은 펜촉에서 2.5–3 cm 위를 세 손가락으로 가볍게. 집게손가락이 하얗게 눌리면 힘이 너무 들어간 것입니다.</li></ul></div>
<div><h2>손과 획</h2><ul><li>짧은 획: 손가락. 긴 가로획: 손목. 줄 이동: 팔.</li><li>가로획은 손목을 축으로 자연히 오른쪽이 올라갑니다. 억지로 수평을 만들지 않습니다.</li><li>세로획은 펜을 몸 쪽으로 당깁니다. 끝을 보면서 그으면 휘지 않습니다.</li><li>한 글자를 쓰고 손을 옮깁니다. 여러 글자를 손목만으로 쓰면 줄이 휩니다.</li></ul></div></div>
<h2>iPad와 Apple Pencil</h2><table><tr><th style="width:32mm">항목</th><th>권장</th></tr>{tr([['펜 종류','굵기가 크게 변하지 않는 볼펜형 또는 만년필형. 붓펜형은 획 끝 연습에는 좋지만 작은 글씨에는 어렵습니다.'],['굵기','22 mm 칸 0.7–0.9 mm · 노트 줄 0.4–0.5 mm. 확대해서 쓰면 선도 굵게 보이므로 실제 크기로 돌아가 확인합니다.'],['필압','감도를 낮추면 선이 안정됩니다. とめ·はらい를 연습할 때만 조금 높입니다.'],['필름','종이 질감 필름은 미끄러짐을 줄여 획의 끝을 조절하기 쉽습니다. 필수는 아닙니다.'],['방향','가로쓰기는 세로 화면에서 폭에 맞추고, 세로쓰기는 한 쪽 전체가 보이게 합니다.']])}</table>
<h2>칸의 실제 크기</h2><p>연습칸은 A4로 인쇄했을 때 <b>22 mm</b>(큰 칸 25 mm)입니다. iPad에서는 화면 폭에 맞추면 그만큼 줄어듭니다. 예를 들어 화면 폭이 약 16 cm라면 약 17 mm, 약 20 cm라면 약 21 mm가 됩니다. 실제 22 mm로 쓰려면 아래 눈금이 자와 맞을 때까지 확대하세요.</p>
<div style="margin:3mm 0 1mm;width:100mm;height:7mm;border:.3mm solid var(--ink);border-top:0;background:repeating-linear-gradient(90deg,var(--ink) 0 .25mm,transparent .25mm 10mm);background-size:10mm 100%"></div><div class="sub">전체 길이 100 mm · 한 눈금 10 mm</div>
<h2>준비 운동 — 선 고르기</h2><div class="sub">힘을 빼고 같은 간격, 같은 각도로. 첫 칸의 선을 따라 쓰고 옆으로 이어 갑니다.</div>'''+''.join(f'<div style="height:14.5mm;border-bottom:.2mm solid #9FB2BF"><svg viewBox="0 0 182 14.5" style="width:182mm;height:14.5mm"><path d="{p}" fill="none" stroke="#B4BFC7" stroke-width=".7" stroke-linecap="round"/></svg></div>' for p in [''.join(f'M{4+i*14} 9.6l9 -1' for i in range(5)),''.join(f'M{6+i*7} 3v9' for i in range(9)),''.join(f'M{11+i*10} 3c-1 4 -3 7 -7 9' for i in range(6)),'M4 8'+'c2 -7 6 -7 6 0c0 5 -5 5 -3 -1c1.5 -4 5 -5 8 1'.replace('8 1','8 1')*4,''.join(f'M{4+i*14} 4v6c0 2 1.5 2.4 4 2.4h2.6c1.6 0 2 -.8 2 -3' for i in range(5))])+'',rt='기초편',toc=(2,'자세·펜·iPad 설정'))
STR=[('横画','三',2,'とめ','시작에서 살짝 눌러 멈춘 뒤 오른쪽 위로 가볍게 긋고, 끝에서 다시 멈춥니다. 여러 가로획은 <b>모두 같은 각도</b>로.'),
('縦画','土',1,'とめ','손목을 고정하고 몸 쪽으로 당깁니다. 끝을 먼저 보고 그으면 곧게 내려갑니다. 끝은 분명히 멈춥니다.'),
('はね','小',0,'はね','곧게 내려와 일단 멈추고, 다음 획이 시작되는 쪽으로 짧게 튕깁니다. 길게 끌면 갈고리처럼 보입니다.'),
('左はらい','人',0,'はらい','처음은 세로에 가깝게, 점점 왼쪽으로 휘며 힘을 뺍니다. 끝까지 속도를 줄이지 않습니다.'),
('右はらい','人',1,'はらい','가늘게 들어가 아래로 갈수록 힘을 주고, 한 번 멈춘 뒤 옆으로 빼냅니다. 실용체에서는 짧게 멈춰도 됩니다.'),
('折れ','口',1,'とめ','모서리에서 살짝 멈춰 방향만 바꿉니다. 아래로 갈수록 조금 안쪽으로 모읍니다.'),
('折れ+はね','月',1,'はね','꺾은 뒤에는 곧게, 끝에서만 짧게 튕깁니다. 왼쪽의 はらい와 폭을 맞춥니다.'),
('曲がり','元',3,'はね','내려온 뒤 멈추지 말고 둥글게 돌아 오른쪽으로 충분히 갑니다. 마지막은 바로 위로 짧게.'),
('そり','代',3,'はね','오른쪽 아래로 완만하게 휘며 길게. 중간에서 꺾이지 않게 한 번에 긋습니다.'),
('心の曲がり','心',1,'はね','배 바닥처럼 낮고 넓게. 끝은 글자의 중심을 향해 튕깁니다.'),
('点','心',3,'とめ','비스듬히 들어가 짧게 누르고 멈춥니다. 길이보다 <b>방향</b>이 인상을 정합니다.'),
('右上はらい','江',2,'はらい','왼쪽 아래에서 멈춘 뒤 다음 획의 시작을 향해 빠르게 올립니다. 氵·扌·土へん에서 씁니다.')]
def strokes():
    for p in (0,1):
        b=''
        for nm,c,i,e,t in STR[p*6:p*6+6]:
            K=kvg.load(c)
            b+=f'<div style="display:flex;gap:3mm;margin-bottom:2.4mm;align-items:center"><div style="width:58mm"><b style="font:700 12.5pt KL,KR">{nm}</b> <span class="tag">{e}</span><div style="font-size:9pt;margin-top:.6mm">{t}</div></div>{grid(cells([(kvg.hi(K,i),"",0),(c,"ja",1),(c,"ja",0),(c,"jj",0)],n=5),5)}</div>'
        page(f'f-str{p+1}',H('기본 획','과장하지 않고, 획의 끝을 구별하기' if not p else '굽히는 획과 점')+'<p style="margin-bottom:3mm">첫 칸의 <b style="color:var(--b)">파란 획</b>이 연습할 획입니다. 그 획만 의식하면서 글자 전체를 쓰세요. 세 번째 칸은 楷書, 네 번째 칸은 실용체입니다.</p>'+b+('<div class="box">とめ·はね·はらい를 조금 다르게 써도 다른 글자가 되지는 않습니다. 문화청 지침(2016)은 글자의 뼈대가 같다면 획 끝의 차이만으로 틀린 글자라고 보지 않는다고 설명합니다 <a class="lk" href="#src1">[1]</a>. 붙이거나 떼는 것, 가로획의 길고 짧음도 대부분 마찬가지입니다. 다만 未와 末처럼 길이가 글자를 가르는 경우가 있습니다. 이 책에서는 읽기 쉬움과 리듬을 위해 구별해 연습합니다. 常用漢字表는 획순을 정하지 않으므로, 획순은 널리 쓰이는 순서를 따른 KanjiVG를 기준으로 했습니다.</div><h2>기억으로 쓰기<small>三 土 小 人 口를 견본 없이, 획의 끝을 하나씩 확인하며</small></h2>'+grid('<div class="c"></div>'*16) if not p else '<h2>모든 획이 들어 있는 글자</h2>'+grid(cells([(kvg.big(kvg.load('永')),'',0),('永','ja',1),('永','ja',0),('永','ja',0),('永','jj',0)],n=8))+grid('<div class="c"></div>'*16)),rt='기초편',toc=(2,'기본 획') if not p else None)
def bad(ch,tf):
    """KanjiVG 획을 이동·회전하여 만든 '아쉬운 예' (교육용으로 일부러 변형)"""
    K=kvg.load(ch); return f'<svg viewBox="0 0 109 109" style="width:100%;height:100%;position:absolute;inset:0">{kvg.G}<g fill="none" stroke="#1C2B36" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">'+''.join(f'<path d="{s["d"]}" transform="{tf.get(i,tf.get("*",""))}"/>' for i,s in enumerate(K['strokes']))+'</g></svg>'
def space():
    rot=lambda a:f'rotate({a} 54 54)'
    X=[('간격을 고르게','言',{1:'translate(0,-3)',2:'translate(0,5)',3:'translate(0,-2)'},'가로획 사이의 빈틈을 같은 높이로 봅니다. 획이 아니라 <b>획 사이의 흰 공간</b>을 보세요.'),
       ('중심선을 세우기','中',{3:'translate(9,0)'},'세로획이 글자의 중심입니다. 口를 쓰고 나서 가운데를 다시 확인한 뒤 내리세요.'),
       ('가로획은 평행하게','三',{0:rot(9),2:rot(-5)},'세 획이 서로 다른 방향을 보면 흔들려 보입니다. 첫 획의 각도를 끝까지 유지합니다.'),
       ('받치는 획을 길게','土',{2:'translate(27,0) scale(.5,1)'},'맨 아래 획이 짧으면 글자가 기울어 보입니다. 가장 긴 획 하나를 정하세요.'),
       ('안쪽을 비우기','回',{3:'translate(0,-8) translate(54,54) scale(1.35) translate(-54,-54)',4:'translate(0,-8) translate(54,54) scale(1.35) translate(-54,-54)',2:'translate(0,-8) translate(54,54) scale(1.35) translate(-54,-54)'},'안의 口를 작게 두어 네 면에 같은 여백을 남깁니다. 작은 글씨일수록 중요합니다.'),
       ('좌우 폭의 양보','村',{'*':'','0':''},'왼쪽 木은 폭을 줄여 오른쪽에 자리를 내줍니다. 둘을 같은 폭으로 쓰면 두 글자처럼 벌어집니다.')]
    n=len(kvg.load('村')['strokes']); X[5][2].update({i:('translate(-10,0)' if i<4 else 'translate(12,0)') for i in range(n)})
    b=''
    for nm,c,tf,t in X:
        b+=f'<div style="display:flex;gap:3mm;margin-bottom:3mm;align-items:center"><div style="width:52mm"><b style="font-size:11pt">{nm}</b><div style="margin-top:.6mm">{t}</div></div><div>{grid(cells([(kvg.plain(kvg.load(c)),"",0),(bad(c,tf),"",0),(c,"ja",0)],n=5),5)}<div class="sub" style="display:grid;grid-template-columns:repeat(5,22mm);text-align:center"><span style="color:var(--b)">○ 기준</span><span style="color:var(--red)">△ 아쉬운 예</span><span>따라 쓰기</span><span></span><span></span></div></div></div>'
    page('f-space',H('간격과 중심','획을 잘 긋는 것보다 먼저, 획 사이의 공간')+'<p style="margin-bottom:3mm">△ 표시는 기준 글자의 획을 일부러 옮겨 만든 설명용 그림입니다. 어디가 어색한지 먼저 찾은 뒤 설명을 읽으세요.</p>'+b+'<h2>내 글씨 점검<small>자주 쓰는 글자를 쓰고, 여섯 가지를 확인하기</small></h2>'+grid('<div class="c"></div>'*8),rt='기초편',toc=(2,'간격과 중심'))
def kana():
    for g,(nm,pf,tt) in enumerate((('ひらがな','f-hi','둥근 획을 크게 돌리지 말고 가볍게'),('カタカナ','f-ka','곧은 획과 분명한 꺾임'))):
        L=KANA[g*46:g*46+46]; pg=[L[i:i+10] for i in range(0,46,10)]
        for j,x in enumerate(pg):
            b=''.join(f'<div style="display:flex;gap:2.5mm;align-items:center">{grid(cells([(kvg.big(kvg.load(c)),"",0),(c,"ja",1),(c,"ja",0),(c,"jj",0),(c,"jj",0)],n=7),7)}<div style="width:26mm;font-size:7.9pt;line-height:1.4">{t}</div></div>' for c,t in x)
            ex=''
            if len(x)<10:
                w={0:['あき','ゆき','そら','てがみ','ひかり','ふるさと'],1:['アイス','ノート','ホテル','カメラ','ラジオ','テスト']}[g]
                ex='<h2>낱말로 이어 쓰기<small>글자마다 크기가 달라도 중심은 일직선으로</small></h2>'+''.join(f'<div class="pair"><div class="tr">{"　".join(w[k:k+3])}</div><div class="bl"></div></div>' for k in (0,3))
            page(f'{pf}{j+1}',H(nm,f'{j+1}/5 · {tt}')+b+ex,rt='기초편',toc=(2,nm) if j==0 else None)
def daku():
    s=lambda t,n=8:grid(cells([(c,'ja',0) for c in t],n=n))
    page('f-daku',H('濁音・半濁音・拗音','점과 작은 글자의 자리')+f'''<h2>濁点 ゛·半濁点 ゜</h2><p>오른쪽 위, 글자에 닿지 않게. ゛는 짧고 비스듬한 두 점을 <b>같은 방향</b>으로, ゜는 아주 작게 한 번 돌립니다. 점이 크면 글자보다 눈에 띕니다.</p>
<div style="margin-top:2mm">{s("がぎぐげござじず")}{s("ぜぞだぢづでどば")}{s("びぶべぼぱぴぷぺ")}{grid('<div class="c"></div>'*8)}</div><div class="sub" style="margin-top:1mm">ぢ·づ는 「縮む(ちぢむ)」「続く(つづく)」처럼 같은 음이 이어지거나 「気づく」처럼 두 말이 합쳐질 때 주로 씁니다.</div>
<h2>작은 가나 — 가로쓰기와 세로쓰기의 자리</h2><div class="two"><div style="display:flex;gap:4mm;align-items:center">{''.join(f'<svg viewBox="0 0 100 100" style="width:22mm;height:22mm;border:.3mm solid #8FA6B5"><path d="M50 0V100M0 50H100" stroke="#CBD8E1" stroke-dasharray="4 4"/><text x="{x}" y="{y}" font-family="KL" font-size="56" fill="#1C2B36">ゃ</text></svg>' for x,y in ((2,88),(38,54)))}<div class="sub">왼쪽: 가로쓰기 — 칸의 <b>왼쪽 아래</b><br>오른쪽: 세로쓰기 — 칸의 <b>오른쪽 위</b></div></div><div>크기는 보통 글자의 2/3 정도. 「きゃ」는 두 칸을 쓰지만 소리는 한 박입니다. 촉음 「っ」와 장음 「ー」는 각각 한 박을 차지합니다. 세로쓰기에서 장음은 세로선이 됩니다.</div></div>
<div style="margin-top:2.5mm">{grid(cells([(c,"ja",0) for c in "きゃしゅちょ"],n=8))}{grid(cells([(c,"ja",0) for c in "ニュージャケット"],n=8))}{grid('<div class="c"></div>'*8)}</div>
<h2>낱말로 연습</h2>'''+''.join(f'<div class="pair"><div class="tr">{x}</div><div class="bl"></div></div>' for x in ['ちょっと　シャツ　パーティー']),rt='기초편',toc=(2,'濁音·半濁音·拗音'))
def conf():
    X=[('シ','ツ','シ는 점이 <b>세로로</b> 늘어서고 마지막 획을 위로 올립니다. ツ는 점이 <b>가로로</b> 늘어서고 아래로 내립니다.'),('ン','ソ','ン은 아래에서 위로, ソ는 위에서 아래로. 점의 기울기도 ン은 눕고 ソ는 섭니다.'),('ス','ヌ','ス의 둘째 획은 아래에서 멈추고, ヌ의 둘째 획은 긴 획을 가로지릅니다.'),('ク','タ','タ는 안쪽에 짧은 획이 하나 더 있습니다. 크게 튀어나오지 않게.'),('ク','ケ','ク는 꺾여 내려가고, ケ는 가로획 가운데에서 새 획이 내려갑니다.'),('コ','ユ','ユ의 아래 획은 양쪽으로 길게 나옵니다.'),('ワ','ク','ワ의 왼쪽은 곧은 세로획, ク의 왼쪽은 비스듬한 획.'),('さ','き','가로획이 하나인지 둘인지. 둘 다 손글씨에서는 아래를 뗍니다.'),('さ','ち','아래 곡선의 방향이 반대입니다. ち는 한 번에 이어 씁니다.'),('は','ほ','ほ는 가로획이 둘, 세로획이 위로 나오지 않습니다.'),('ぬ','め','오른쪽 아래의 고리가 있으면 ぬ.'),('る','ろ','끝에 고리가 있으면 る.'),('ね','れ','끝에 고리가 있으면 ね, 바깥으로 흐르면 れ. 안쪽으로 크게 돌면 わ.')]
    b=''.join(f'<div style="display:flex;gap:3mm;align-items:center;height:18.4mm"><div class="gr" style="grid-template-columns:repeat(6,18mm);width:108.3mm;margin:0">'+cells([(kvg.big(kvg.load(a)),'',0),(a,'jj',0)],n=3,cls='c18')+cells([(kvg.big(kvg.load(c)),'',0),(c,'jj',0)],n=3,cls='c18')+f'</div><div style="flex:1;font-size:8.8pt;line-height:1.5">{t}</div></div>' for a,c,t in X)
    page('f-conf',H('헷갈리는 가나','획의 방향이 글자를 구별합니다 · 이 쪽만 18 mm 칸')+b,rt='기초편',toc=(2,'헷갈리는 가나'))
def struct():
    S=[('f-lr','좌우 구조','왼쪽(偏)은 좁고 단정하게, 오른쪽(旁)에 자리를 내줍니다',[('休','왼쪽 亻은 전체의 1/3. 木의 はらい는 亻 쪽을 짧게, 오른쪽을 길게.'),('時','日은 위쪽에 붙여 작게. 寺의 가로획이 글자의 폭을 정합니다.'),('語','言의 첫 가로획만 조금 길게. 오른쪽 五와 口의 중심을 맞춥니다.'),('動','오른쪽 力이 조금 아래에서 시작합니다. 重의 가로획은 오른쪽을 짧게.'),('都','왼쪽 者가 넓고 阝이 좁은 예. 阝의 세로획은 아래로 길게.'),('謝','세 부분으로 나뉘면 가운데를 가장 좁게. 세로 간격이 붙지 않게.')],'왼쪽 부품의 마지막 가로획은 대개 오른쪽 위로 올립니다(土→地, 王→理, 工→江). 오른쪽 부품으로 넘어가는 길이기 때문입니다.'),
       ('f-tb','상하 구조','위아래의 중심을 하나의 세로선에 맞춥니다',[('安','宀은 넓게 덮고, 女의 가로획을 가장 길게 뻗습니다.'),('草','艹는 납작하게. 아래 早의 마지막 가로획이 길고 세로획이 중심입니다.'),('意','立·日·心을 납작하게 눌러 쌓습니다. 心은 넓게 받칩니다.'),('最','日을 작게. 아래는 耳의 긴 가로획과 又의 はらい가 균형을 만듭니다.'),('舎','지붕의 はらい를 좌우로 충분히. 그 안에 土와 口가 들어갑니다.'),('筆','竹의 두 부분을 작게 나란히. 세로획은 아래로 길게 뽑습니다.')],'덮는 부품(宀·艹·竹·人)은 넓게, 받치는 부품(心·灬·皿)은 옆으로 넓고 낮게. 가운데 부품은 욕심내지 않습니다.'),
       ('f-en','둘러싸는 구조','안쪽의 여백을 먼저 정합니다',[('国','바깥 囗은 세로가 조금 긴 직사각형. 안의 玉은 네 면에서 같은 거리. 囗의 마지막 획으로 닫습니다.'),('間','門의 두 기둥을 곧게. 日은 위쪽으로 조금 올려 작게.'),('風','양쪽 획을 아래로 갈수록 살짝 벌립니다. 오른쪽 はね는 크게.'),('道','首를 먼저 쓰고 辶을 나중에. 辶의 마지막 획은 길게 받칩니다.'),('起','走의 마지막 はらい가 己를 태웁니다. 己는 위로 너무 올리지 않습니다.'),('広','广의 왼쪽 はらい를 길게 내리고 ム를 오른쪽 아래에 놓습니다.')],'辶·廴은 안쪽을 먼저, 走·麦처럼 스스로 글자가 되는 것은 바깥을 먼저 씁니다. 囗은 안을 채운 뒤 마지막에 닫습니다.')]
    for id,t,sub,X,n in S:
        b=''
        for c,s in X:
            K=kvg.load(c); b+=f'<div style="display:flex;gap:2.5mm;margin-bottom:2mm;align-items:center"><div>{grid(cells([(kvg.big(K),"",0),(c,"ja",1),(c,"ja",0),(c,"jj",0)],n=6),6)}</div><div style="flex:1;font-size:9pt"><b>{kvg.structure(K).split(" · ")[0].replace(" 구조","")}</b> <span class="sub">{" + ".join(dict.fromkeys(e for e,_ in K["parts"] if e))}</span><br>{s}</div></div>'
        page(id,H(t,sub)+f'<p style="margin-bottom:2.5mm">첫 칸은 부품을 색으로 나눈 획순 그림입니다. 각 부품이 칸의 어디까지 차지하는지 먼저 보세요.</p>'+b+f'<div class="box">{n}</div>'+(f'<h2>같은 요령의 글자</h2>'+grid(cells([(c,"ja",0) for c in {"f-lr":"村休明体","f-tb":"空花思覚","f-en":"園開遠迎"}[id]],n=8))+grid('<div class="c"></div>'*8)),rt='기초편',toc=(2,t))
RAD=[('人','亻','休','세로획을 곧게. はらい를 짧게 접습니다.'),('水','氵','海','세 점의 방향이 다릅니다. 셋째는 올립니다.'),('手','扌','持','세로획 はね, 셋째 획은 오른쪽 위로.'),('心','忄','情','세 획. 왼쪽 점을 낮게, 오른쪽 점을 높게.'),('木','木','林','왼쪽에서는 마지막 はらい가 짧은 점이 됩니다.'),('火','灬','然','네 점의 바깥쪽을 조금 크게 벌립니다.'),
('示','礻','祝','점 하나. 옷과 관련된 衤와 구별합니다.'),('衣','衤','補','점이 하나 더 있습니다(오른쪽 두 점).'),('言','言','話','가로획을 짧게 모아 폭을 좁힙니다.'),('食','飠','飲','아래의 はらい를 짧게 멈춥니다.'),('金','金','鉄','지붕을 좁히고 마지막 가로획을 올립니다.'),('糸','糸','紙','아래 세 점을 모으고 폭을 좁힙니다.'),
('犬','犭','独','굽은 획의 배를 너무 부풀리지 않습니다.'),('刀','刂','別','짧은 세로획과 はね가 있는 긴 세로획.'),('肉','月','脳','몸과 관련된 글자의 月은 肉에서 온 것입니다.'),('阜','阝','院','왼쪽의 阝은 언덕(こざとへん). 작게.'),('邑','阝','都','오른쪽의 阝은 마을(おおざと). 크고 길게.'),('土','土','地','아래 가로획을 오른쪽 위로 올립니다.'),
('女','女','始','가로획이 오른쪽으로 나오지 않게 좁힙니다.'),('足','𧾷','路','아래의 はらい가 사라지고 올리는 획이 됩니다.'),('竹','⺮','答','좌우 모두 점으로 짧게 끝냅니다.'),('网','罒','罪','납작하게 눌러 넓게 덮습니다.')]
def rads():
    for p in (0,1):
        X=RAD[p*11:p*11+11]
        b=''.join(f'<div style="display:flex;gap:3mm;align-items:center;height:22mm"><div style="width:30mm;text-align:center"><span class="ja" style="font-size:27pt">{a}</span> <span style="color:var(--g)">→</span> <span class="ja" style="font-size:27pt;color:var(--b)">{r}</span></div><div style="width:38mm;font-size:8.8pt;line-height:1.5">{t}</div>{grid(cells([(kvg.big(kvg.load(c)),"",0),(c,"ja",0),(c,"jj",0)],n=5),5)}</div>' for a,r,c,t in X)
        page(f'f-rad{p+1}',H('부수의 모양 변화',f'{p+1}/2 · 부품이 되면 좁아지고, 다음 부품 쪽으로 끝이 바뀝니다')+b,rt='기초편',toc=(2,'부수의 모양 변화') if not p else None)
def size():
    ex='春の雨は静かに降る'
    bx=lambda big:''.join(f'<div style="width:20mm;height:22mm;border-right:.2mm dashed #CBD8E1;display:flex;align-items:center;justify-content:center"><span class="{"jj" if big else "ja"}" style="font-size:{(44 if HK(c) else 44) if big else (44 if HK(c) else 51)}pt;line-height:1">{c}</span></div>' for c in ex)
    page('f-size',H('크기·字間·行間','글자 하나가 아니라 한 줄이 보기 좋아지는 요령')+f'''<h2>한자는 크게, 가나는 작게</h2><div style="display:flex;border:.3mm solid #8FA6B5;width:180.6mm;position:relative">{bx(1)}<div style="position:absolute;left:0;right:0;top:50%;border-top:.25mm dashed var(--red)"></div></div><div class="sub">○ 가나의 높이를 한자의 약 3/4로. 붉은 점선(중심)에 모든 글자의 가운데를 맞춥니다.</div>
<div style="display:flex;border:.3mm solid #8FA6B5;width:180.6mm;position:relative;margin-top:2.5mm">{bx(0)}</div><div class="sub">△ 가나가 한자만큼 크면 어디가 뜻의 중심인지 보이지 않고 어린이의 글씨처럼 보입니다.</div>
<h2>글자마다 다른 크기</h2><table><tr><th>크게</th><th>보통</th><th>작게</th></tr><tr><td class="ja" style="font-size:16pt">書 遠 驚 舞</td><td class="ja" style="font-size:15pt">人 本 あ ゆ お</td><td class="ja" style="font-size:12.5pt">口 日 工 と し く の</td></tr></table><p style="margin-top:1mm">획이 많은 글자는 조금 크게, 닫힌 모양(口·日·田)은 작게 써야 눈에는 같은 크기로 보입니다.</p>
<h2>字間 — 글자 사이</h2><p>글자의 <b>중심 사이의 거리</b>가 아니라 <b>눈에 보이는 빈틈</b>을 고르게 합니다. `し` `く` `り`처럼 좁은 글자 뒤는 다음 글자를 당기고, 획이 많은 한자끼리는 조금 띄웁니다. 낱말이 바뀐다고 띄어 쓰지 않습니다.</p>
<h2>行間 — 줄 사이</h2><p>글자 높이의 절반 이상을 비웁니다. 7 mm 줄 노트라면 한자를 약 4.5–5 mm, 가나를 약 3.5 mm로. 아래 줄에 닿는 획이 있으면 글자가 너무 큰 것입니다.</p>'''.replace('`し` `く` `り`','<span class="ja">し・く・り</span>')+'<h2>연습 — 크기의 차이를 의식하며</h2>'+''.join(f'<div class="pair"><div class="tr">{x}</div><div class="bl"></div></div>' for x in ['春の雨は静かに降る。','遠くの山から風が来る。'])+'<h2>일반 노트 크기로</h2>'+lines(3,'s'),rt='기초편',toc=(2,'크기·字間·行間'))
HK=lambda c:'一'<=c<='鿿'
def yoko():
    L=['朝の電車は、いつもより','すいていた。窓の外では、','雲がゆっくり動いている。']
    page('f-yoko',H('横書き','가로로 흐르는 중심선')+f'''<div class="two"><div><h2>줄을 곧게 하는 법</h2><ul><li>글자의 <b>가운데</b>를 가로 중심선에 맞춥니다. 밑줄에 글자의 바닥을 앉히면 口·日 같은 작은 글자가 처집니다.</li><li>한 글자를 쓰기 전에 두 글자 앞을 보고 손을 옮깁니다.</li><li>줄의 오른쪽 끝이 내려가면 종이를 왼쪽으로 조금 돌립니다.</li><li>가로획은 올라가도 <b>줄은 수평</b>입니다.</li></ul></div><div><h2>표기의 약속</h2><ul><li>문단의 첫 줄은 한 칸 비웁니다.</li><li>「、」「。」는 앞 글자의 <b>오른쪽 아래</b>. 칸 전체를 차지한 것처럼 뒤를 조금 비웁니다.</li><li>줄의 맨 앞에 「、。」や 닫는 괄호, 작은 가나가 오지 않게 앞줄 끝에 붙입니다.</li><li>숫자는 보통 아라비아 숫자를 씁니다. 다만 「一人」「一つ」처럼 말의 일부인 수는 한자로.</li></ul></div></div>
<h2>① 큰 줄 — 12 mm</h2>'''.replace('や 닫는','와 닫는')+''.join(f'<div class="pair"><div class="tr">{x}</div><div class="bl"></div></div>' for x in L)+'<h2>② 중간 줄 — 9.5 mm</h2>'+lines(4)+'<h2>③ 노트 줄 — 7 mm</h2>'+'<div class="ln" style="height:7mm"></div>'*7+'<div class="sub" style="margin-top:1.5mm">크기를 줄일 때 획의 수와 획 끝의 구별은 그대로 두고, 획의 길이만 줄입니다.</div>',rt='기초편',toc=(2,'横書き'))
def tate():
    T1=['拝啓　桜の花も散り、','若葉の美しい季節と','なりました。']
    col=lambda x,c='':f'<div class="col jj {c}" style="height:150mm">{x}</div>'
    page('f-tate',H('縦書き','세로 중심선이 글씨의 등뼈입니다')+f'''<div class="two"><div><ul><li>글자의 폭이 달라도 <b>중심을 하나의 세로선</b>에 맞춥니다. `の`는 가운데, `し`는 살짝 왼쪽에서 시작해 중심을 지나가게.</li><li>한 글자를 끝낸 획이 아래 글자를 향하게 하면 자연히 흐릅니다.</li></ul></div><div><ul><li>「、」「。」와 작은 가나는 칸의 <b>오른쪽 위</b>. 장음 「ー」는 세로로 긋습니다.</li><li>숫자는 보통 한자(二〇二七年 / 三十日). 줄은 오른쪽에서 왼쪽으로 옮깁니다.</li></ul></div></div>
<div class="tate" style="height:150mm;margin-top:3mm">{"".join(col(x)+col("") for x in T1)}{col("")*8}</div>
<h2>중심이 어긋나기 쉬운 글자</h2><div style="display:flex;gap:4mm">{grid(cells([(c,"ja",0) for c in "しりうとら"],n=8))}</div><div style="margin-top:2mm">し는 중심선을 따라 곧게 내려간 뒤에만 굽힙니다. り는 오른쪽 획이 중심을 넘어 왼쪽 아래로 갑니다. と·ら는 첫 획을 중심선 위에 놓습니다.</div>{grid('<div class="c"></div>'*8)}'''.replace('`の`','の').replace('`し`','し'),rt='기초편',toc=(2,'縦書き'))
def three():
    X=[('書','가로획이 많은 글자는 각도를 유지하며 간격을 고르게.'),('通','辶의 굽이를 줄여 두 번의 움직임으로 쓰면 흐름이 생깁니다.'),('然','灬의 네 점은 왼쪽에서 오른쪽으로 이어지는 하나의 움직임입니다.'),('思','心의 점들이 서로를 향하게 합니다.'),('終','糸의 아래 세 점을 이어지는 리듬으로 찍습니다.')]
    b=''.join(f'<div style="display:flex;gap:2.5mm;align-items:center;margin-bottom:1.6mm"><div>{grid(cells([(c,"ja",1),(c,"jj",1),(kvg.flow(kvg.load(c)),"",0),(c,"jj",0)],n=6),6)}</div><div style="flex:1;font-size:9pt">{t}</div></div>' for c,t in X)
    page('f-three',H('楷書·실용체·行書','어디까지 흘려 써도 되는가')+f'''<div style="display:grid;grid-template-columns:repeat(6,22mm);text-align:center;margin-left:.1mm" class="sub"><span>楷書</span><span>실용체</span><span>붓길</span><span>따라 쓰기</span><span></span><span></span></div>{b}
<h2>行書란</h2><p>일본 중학교 국어에서는 行書와 그에 어울리는 가나를 이해하고 <b>읽기 쉽고 빠르게</b> 쓰는 것을 목표로 합니다 <a class="lk" href="#src1">[4]</a>. 行書는 楷書를 대충 쓴 것이 아니라 다음과 같은 규칙적인 변화입니다.</p>
<table style="margin-top:1mm"><tr><th style="width:32mm">변화</th><th>내용</th><th style="width:56mm">이 책의 실용체에서</th></tr>{tr([['点画の連続','획과 획을 실제 선으로 잇기','선은 잇지 않고 방향만 향하게'],['点画の変化','とめ·はね·はらい의 방향과 모양이 바뀜','はね를 다음 획 쪽으로 가볍게'],['点画の省略','일부 획을 생략하거나 합침','<b>쓰지 않음</b> — 획 수를 유지'],['筆順の変化','글자에 따라 순서가 바뀜','<b>쓰지 않음</b> — 楷書의 순서 유지'],['丸み','모서리가 둥글어짐','아주 조금만']])}</table>
<div class="box" style="margin-top:2.5mm"><b>이 책의 범위</b> — 行書의 자형은 글자마다 정해진 형태가 있어 임의로 그릴 수 없습니다. 획 데이터를 확인할 수 있는 일본식 行書 견본(자유 라이선스)을 찾지 못해 行書 글자 견본은 싣지 않았고, 楷書와 行書 사이의 <b>실용체</b>까지를 연습합니다. 사람이 볼펜으로 쓴 行書풍 견본은 大阪의 서도 교실 <a class="lk" href="https://www.sei-sho.jp/tehon.html/">青霄書法会의 무료 견본 ↗</a>(漢字のくずし方, 一筆箋, 手紙)이 이 책의 다음 단계로 알맞습니다.</div>''',rt='기초편',toc=(2,'楷書·실용체·行書'))
def note():
    page('f-note',H('빠른 필기체','속도는 획을 생략해서가 아니라 이동을 줄여서 얻습니다')+f'''<h2>빨리 써도 읽히는 순서</h2><table><tr><th style="width:10mm">단계</th><th style="width:52mm">바꾸는 것</th><th>확인</th></tr>{tr([['1','획 사이의 이동을 짧게','펜을 1–2 mm만 들고 다음 획으로. 붓길 그림의 붉은 점선을 짧게 만든다고 생각합니다.'],['2','はらい와 はね를 짧게','길게 뻗는 획은 글자마다 하나만 남깁니다.'],['3','글자를 납작하고 작게','한자 4.5 mm, 가나 3.5 mm. 획 사이의 흰 공간이 사라지면 너무 작은 것입니다.'],['4','가나의 연결','`です` `ます` `という`처럼 자주 쓰는 말은 한 덩어리의 리듬으로.']]).replace('`です` `ます` `という`','「です」「ます」「という」')}</table>
<div class="box" style="margin-top:2mm"><b>줄이지 않는 것</b>　① 비슷한 글자를 구별하는 획(未/末, 土/士, シ/ツ)　② 닫힌 모양 口·日　③ 숫자 1과 7, 0과 6　④ 탁점</div>
<h2>강의 노트 예시<small>제목은 楷書에 가깝게, 본문은 실용체로</small></h2><div style="border:.25mm solid var(--r);padding:3mm 5mm;background:repeating-linear-gradient(#fff 0 8.9mm,#D9E4EB 8.9mm 9mm);line-height:9mm"><div class="jj" style="font-size:16pt">十月十二日　地域社会論　第三回</div><div class="jj" style="font-size:13pt">・商店街の衰退 → 原因は一つではない<br>　　① 人口の減少　② 大型店の出店　③ 後継者の不足<br>・再生の例：空き店舗を若い世代に安く貸す<br>※ 次回までに自分の町の例を調べる</div></div>
<div class="sub" style="margin-top:1mm">→ 결과·흐름　※ 주의　・ 항목. 기호를 정해 두면 글자 수가 줄어 글씨가 무너지지 않습니다.</div>
<h2>속도 연습</h2><p>아래 문장을 세 번 씁니다. 1회는 천천히, 2회는 보통, 3회는 빠르게. 3회째에도 남이 읽을 수 있으면 성공입니다.</p><div class="ja" style="font-size:13.5pt;line-height:2">{R("会議は三時からに変更になりました。資料は前日までに送ります。")}</div>'''+''.join(f'<div class="sub" style="margin-top:2mm">{i}회　____초</div>'+lines(2) for i in (1,2,3)),rt='기초편',toc=(2,'빠른 필기체'))
def num():
    r=lambda t,f='jj':f'<div class="pair"><div class="tr" style="font-family:{"JJ" if f=="jj" else "KL"};letter-spacing:.12em">{t}</div><div class="bl"></div></div>'
    page('f-num',H('숫자·로마자·문장부호','서류에서 가장 먼저 읽히는 글자')+f'''<h2>숫자</h2><p>모두 같은 높이, 같은 기울기로. 일본의 손글씨에서 <b>1</b>은 세로선 하나, <b>7</b>은 왼쪽에 짧은 세로획을 넣어 1과 구별하는 경우가 많습니다. <b>4</b>는 위를 벌리거나 닫되 9와 헷갈리지 않게, <b>0</b>은 완전히 닫습니다.</p>{r("1 2 3 4 5 6 7 8 9 0")}{r("2027年4月1日　03-1234-5678")}
<h2>漢数字</h2>{grid(cells([(c,"ja",0) for c in "一二三四五六七八"],n=8))}{grid(cells([(c,"ja",0) for c in "九十百千万円〇"],n=8))}
<div style="margin-top:1.5mm">축의금 봉투나 영수증에서는 고쳐 쓰기를 막기 위해 큰 숫자(大字) <span class="ja" style="font-size:13pt">壱・弐・参・万</span> 등을 쓰기도 합니다.</div>
<h2>로마자</h2>{r("ABCDEFGHIJKLMNOPQRSTUVWXYZ")}{r("abcdefghijklmnopqrstuvwxyz")}
<div>소문자는 a·c·e의 높이를 맞추고, 일본어 문장 안에서는 가나와 비슷한 크기로 씁니다.</div>
<h2>문장부호</h2><table><tr><th>부호</th><th>이름</th><th>쓰는 곳</th><th>부호</th><th>이름</th><th>쓰는 곳</th></tr>{tr([['<span class="ja" style="font-size:14pt">、</span>','読点(とうてん)','뜻이 끊기는 곳','<span class="ja" style="font-size:14pt">「」</span>','かぎ括弧','대화·인용'],['<span class="ja" style="font-size:14pt">。</span>','句点(くてん)','문장의 끝','<span class="ja" style="font-size:14pt">『』</span>','二重かぎ','책 제목·인용 속의 인용'],['<span class="ja" style="font-size:14pt">・</span>','中黒(なかぐろ)','나열','<span class="ja" style="font-size:14pt">……</span>','三点リーダー','여운·생략(보통 두 칸)'],['<span class="ja" style="font-size:14pt">〜</span>','波線(なみせん)','범위(3時〜5時)','<span class="ja" style="font-size:14pt">々</span>','踊り字','같은 한자의 반복(人々)']])}</table>''',rt='기초편',toc=(2,'숫자·로마자·문장부호'))
def letter():
    L=['拝啓　若葉の美しい季節となりました。','お変わりなくお過ごしでしょうか。','　先日は、お忙しい中お時間をいただき、','ありがとうございました。','　教えていただいたことを、これからの','学びに生かしてまいります。','　末筆ながら、ご健康をお祈りいたします。','','　　五月十日','','']
    cols=''.join(f'<div class="col jj" style="height:128mm;color:var(--ink);width:10mm;font-size:16.5pt;line-height:10mm;padding-top:3mm;letter-spacing:.03em">{x}</div>' for x in L[:6])
    end=lambda x,a:f'<div class="col jj" style="height:128mm;color:var(--ink);width:10mm;font-size:16.5pt;line-height:10mm;padding:3mm 0 8mm;text-align:{a}">{x}</div>'
    page('f-letter',H('편지 쓰기','형식을 지키면 글씨에 집중할 수 있습니다')+f'''<div style="display:flex;gap:6mm"><div class="tate" style="height:128mm;width:112mm;flex:none">{cols}{end("　末筆ながら、ご健康をお祈りいたします。","start")}{end("敬具","end")}{end("　　五月十日　　　　　　　　　　山川　花","start")}{end("田中先生","start")}</div>
<div style="flex:1"><h2 style="margin-top:0">편지의 네 부분</h2><ul><li><b>前文</b> 拝啓 + 계절 인사 + 안부</li><li><b>主文</b> 「先日は」「さて」로 용건</li><li><b>末文</b> 건강·안부를 비는 말 + 敬具</li><li><b>後付</b> 날짜 → 보내는 사람 → 받는 사람</li></ul><h2>글씨의 요령</h2><ul><li>「拝啓」는 한 칸 비우지 않고 줄의 맨 위에서 시작합니다. 본문의 단락은 한 칸 비웁니다.</li><li>받는 사람의 이름을 가장 크게, 날짜는 작고 낮게.</li><li>이름과 「先生」「様」은 두 줄로 나누지 않습니다.</li><li>자기 이름은 줄의 아래쪽에.</li><li>「拝啓」로 시작하면 「敬具」로 맺습니다. 「前略」는 「草々」, 윗사람에게는 쓰지 않습니다.</li></ul></div></div>
<h2>계절 인사<small>상대와 달에 맞게 고르기</small></h2><table><tr><th style="width:18mm">시기</th><th>편지의 첫머리</th><th>뜻</th></tr>{tr([[a,f'<span class="ja" style="font-size:11.5pt">{R(b)}</span>',c] for a,b,c in [('3–4월','日ごとに春らしくなってまいりました。','날마다 봄다워지고 있습니다.'),('5–6월','若葉の美しい季節となりました。','새잎이 아름다운 계절이 되었습니다.'),('7–8월','厳しい暑さが続いておりますが、いかがお過ごしでしょうか。','심한 더위가 이어지는데 어떻게 지내십니까.'),('9–11월','朝夕はずいぶん涼しくなりました。','아침저녁으로 꽤 선선해졌습니다.'),('12–2월','寒さが身にしみるころとなりました。','추위가 몸에 스미는 무렵이 되었습니다.')]])}</table>
<h2>계절 인사 하나를 골라 쓰기</h2>{lines(3)}''',rt='기초편',toc=(2,'편지와 봉투'))
    env=lambda w,h,b:f'<div style="width:{w}mm;height:{h}mm;border:.3mm solid #8FA6B5;position:relative;background:#fff">{b}</div>'
    zip_=lambda s:''.join(f'<span style="display:inline-block;width:5.7mm;height:8mm;border:.3mm solid #C98A7A;margin-right:.8mm;text-align:center;font:13pt/7.6mm JJ">{c}</span>' for c in s)
    v=lambda x,l,t,sz,lab='':f'<div style="position:absolute;right:{l}mm;top:{t}mm;writing-mode:vertical-rl;font:{sz}pt/1.2 JJ;white-space:nowrap;letter-spacing:.06em">{x}</div>'
    page('f-env',H('봉투와 엽서','주소보다 이름을 크게, 이름의 중심을 봉투의 중심에')+f'''<div style="display:flex;gap:7mm;justify-content:center;margin-top:2mm">{env(82,136,'<div style="position:absolute;right:6mm;top:6mm">'+zip_("1000000")+'</div>'+v("東京都〇〇区△△一丁目二番三号",10,24,16)+v("□□株式会社　人事部",23,30,14)+v("採用ご担当者様",35,40,26))}{env(82,136,v("〒一〇〇-〇〇〇〇",30,60,11)+v("東京都〇〇区△△四丁目五番六号",37,48,12.5)+v("山川　花",47,84,17)+v("五月十日",68,26,12)+'<div style="position:absolute;left:34mm;top:7mm;font:13pt JJ;color:var(--g)">〆</div>')}</div><div class="sub" style="display:flex;justify-content:space-around;margin:1.5mm 0">　<span>앞면(받는 사람)</span><span>뒷면(보내는 사람)　주소·이름은 모두 가공</span></div>
<table><tr><th style="width:30mm">받는 쪽</th><th style="width:44mm">붙이는 말</th><th>주의</th></tr>{tr([['개인',R('様'),'이름 바로 아래. 이름과 같은 크기로.'],['회사·부서',R('御中'),'담당자 이름을 쓰면 「様」만 쓰고 御中와 겹쳐 쓰지 않습니다.'],['교사·의사',R('先生'),'「先生様」라고 쓰지 않습니다.'],['반신용 봉투',R('行')+' → 御中·様','상대가 인쇄해 둔 「行」을 두 줄로 지우고 고쳐 씁니다.']])}</table>
<h2>이름과 경칭 — 큰 글씨 연습</h2>{grid(cells([(c,"jj",0) for c in "山川花様御中先生"],n=8))}{grid('<div class="c"></div>'*8)}{grid('<div class="c"></div>'*8)}''',rt='기초편')
def g25():
    page('f-25',H('25 mm 연습칸','복잡한 한자나 획 끝을 천천히 연습할 때')+f'<div class="sub" style="margin-bottom:2mm">획순 번호와 붓길을 보고 한 글자를 일곱 번. 마지막 두 번은 견본을 가리고 쓰세요.</div>'+''.join(f'<div class="gr g25">{cells([(kvg.big(kvg.load(c)),"",0),(c,"ja",1),(c,"ja",0),(c,"jj",0)],cls="c25",n=7)}</div>' for c in '永書道語続')+f'<div class="gr g25">{"".join("<div class=\'c c25\'></div>" for _ in range(28))}</div>',rt='기초편',toc=(2,'25 mm 연습칸'))
def build(days,longs):
    cover(); toc(days,longs); guide(); plan(days); pre(); goal(); pen(); strokes(); space(); kana(); daku(); conf(); struct(); rads(); size(); yoko(); tate(); three(); note(); num(); letter(); g25()
