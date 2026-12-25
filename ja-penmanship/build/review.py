"""복습 5회 + 최종 확인 + 해답. 문항은 본편 데이터에서 자동으로 뽑되 시드는 고정."""
from core import *; import random; from lesson import words
from front import PRE,grid
def fig(c,i): return kvg.hi(kvg.load(c),i)
def items(D,r):
    K=[(d,k) for d in D for k in d['K']]; W=[(d,k,w) for d,k in K for w in words(k)]
    r.shuffle(K); return K,W
AN=[]
def clean(v): return '（' not in v[11] and '（' not in v[12] and v[11]!='-' and v[12]!='-'
def rev(i,days):
    r=random.Random(100+i); D=days[i*6-6:i*6]; prev=days[:i*6-6]; rt=f'復習 {i}'; a={}
    K,W=items(D,r); seen=set(); rd=[]
    lab=['読み·書取','획순·자형','어휘·문법','누적·글씨']; tb=lambda on:'<div class="tabs">'+''.join(f'<a class="{"on" if j==on else ""}" href="#rev{i}{"" if j==0 else "bcd"[j-1]}">{x}</a>' for j,x in enumerate(lab))+'</div>'
    third=[(d,k,words(k)[2] if len(words(k))>2 else words(k)[-1]) for d in D for k in d['K']]; sec=[(d,k,words(k)[1]) for d in D for k in d['K']]
    rd=third[:]; r.shuffle(rd); rd=rd[:20]; used={P(w[0]) for _,_,w in rd}
    wr=[x for x in sec if P(x[2][0]) not in used and len(P(x[2][0]))<=3]; r.shuffle(wr); wr=wr[:16]
    q1=''.join(f'<div class="q"><span class="ja">{E(P(w[0]))}</span><u></u></div>' for _,_,w in rd)
    q2=''.join(f'<div class="q" style="height:13.7mm;align-items:center"><span class="ja" style="font-size:12pt">{ruby.reading(w[0])}</span><span class="sub">{E(w[1])}</span><span style="margin-left:auto;white-space:nowrap">{"<span class=hako></span>"*len(P(w[0]))}</span></div>' for _,_,w in wr)
    a['rd']=[(P(w[0]),ruby.reading(w[0]),d['n']) for d,_,w in rd]; a['wr']=[(ruby.reading(w[0]),P(w[0]),d['n']) for d,_,w in wr]
    page(f'rev{i}',f'<h1>復習 {i}<small>DAY {i*6-5:02d}–{i*6:02d} · 책을 덮고 풀기 · <a class="lk" href="#rans{i}">정답</a></small></h1><h2>1. 読み<small>히라가나로 · 20문항</small></h2><div class="quiz">{q1}</div><h2>2. 書き取り<small>16문항 · 한 칸에 한 글자</small></h2><div class="quiz" style="row-gap:.4mm">{q2}</div>',rt,(1,f'復習 {i} (DAY {i*6-5:02d}–{i*6:02d})'),tb(0))
    # 획순
    ks=[k[0] for d in D for k in d['K']]; r.shuffle(ks); ks=[c for c in ks if 5<=len(kvg.load(c)['strokes'])<=15][:15]; so=[]
    b=''
    for c in ks:
        n=len(kvg.load(c)['strokes']); j=r.randrange(1,n-1); so.append((c,j+1,n)); b+=f'<div style="text-align:center"><div class="c" style="border:.3mm solid #8FA6B5;margin:auto;width:27mm;height:27mm">{fig(c,j)}</div><div style="margin-top:1mm">____획째 / 총 ____획</div></div>'
    a['so']=so; big=sorted(ks,key=lambda c:-len(kvg.load(c)['strokes']))[:3]
    page(f'rev{i}b',f'<h1>획순과 자형<small>파란 획은 몇 번째에 쓰나요? · <a class="lk" href="#rans{i}">정답</a></small></h1><div style="display:grid;grid-template-columns:repeat(5,1fr);gap:3.4mm 2mm;margin-top:3mm">{b}</div><h2>획순을 떠올리며 쓰기<small>첫 칸만 보고, 나머지는 기억으로</small></h2>'+''.join(grid(cells([(c,'jj',1)],n=8)) for c in big)+'<div class="sub" style="margin-top:1.6mm">틀린 글자는 정답 쪽의 날짜를 눌러 단계 그림을 다시 확인하세요.</div>',rt,None,tb(1))
    V=[(d,v) for d in D for v in d['V'] if clean(v)]; r.shuffle(V); V=V[:7]; ox=[]; b=''
    for j,(d,v) in enumerate(V):
        o=[v[11],v[12]]; sw=r.random()<.5; o=o[::-1] if sw else o; ox.append(('ABか'[o.index(v[12])],v[12],v[13],d['n'],d['V'].index(v)//2+1))
        b+=f'<div style="display:grid;grid-template-columns:6mm 1fr;margin-bottom:1.2mm;font-size:11.4pt;line-height:1.95" class="ja"><span>{j+1}.</span><div><span class="tag">A</span>{R(o[0])}<br><span class="tag">B</span>{R(o[1])}</div></div>'
    a['ox']=ox; G=[(d,g) for d in D for g in d['G']]; r.shuffle(G); G=[x for x in G if len(P(x[1][7]))<34][:5]
    g=''.join(f'<div style="margin-top:1mm"><b>{j+1}.</b> {E(x[8])}　<span class="sub">〔{E(x[0])}〕</span></div>{lines(2)}' for j,(d,x) in enumerate(G)); a['g']=[(P(x[7]),d['n']) for d,x in G]
    page(f'rev{i}c',f'<h1>어휘와 문법<small><a class="lk" href="#rans{i}">정답과 이유</a></small></h1><h2>3. 語の選び方<small>더 자연스러운 문장에 ○. 왜 그런지도 말해 보기</small></h2><div class="two" style="column-gap:5mm">{b}</div><h2>4. 日本語で書く<small>〔 〕의 문형을 사용해 일본어로</small></h2>{g}',rt,None,tb(2))
    # 누적
    if prev:
        pk=[(d,k,w) for d in prev for k in d['K'] for w in words(k)[:1]]; r.shuffle(pk); pk=pk[:12]
        cu=f'<h2>5. 누적 복습<small>이전 주까지의 한자 · 읽기를 쓰고 뜻을 말하기</small></h2><div class="quiz" style="grid-template-columns:repeat(3,1fr)">'+''.join(f'<div class="q"><span class="ja">{E(P(w[0]))}</span><u></u></div>' for _,_,w in pk)+'</div>'; a['cu']=[(P(w[0]),ruby.reading(w[0]),d['n']) for d,_,w in pk]
        dd=r.choice([d for d in prev if len(P(d['T']))<95]); 
    else: cu=''; a['cu']=[]; dd=D[r.randrange(6)]
    T=P(dd['T']); kk=[k[0] for k in dd['K']]
    from lesson import blank
    cu+=f'<h2>{"6" if prev else "5"}. 文章の復元<small>DAY {dd["n"]:02d}의 본문 · <a class="lk" href="#d{dd["n"]:02d}-r">본문 확인</a></small></h2><div class="ja" style="font-size:13pt;line-height:2.1">{blank(dd["T"],kk)}</div>'
    page(f'rev{i}d',f'<h1>누적 복습과 글씨 기록<small><a class="lk" href="#rans{i}">정답</a></small></h1>{cu}<h2>이번 주의 글씨<small>첫날과 같은 문장 · <a class="lk" href="#f-pre">첫날의 글씨 보기</a></small></h2><div class="ja box" style="font-size:12pt;line-height:1.9">{R(PRE)}</div><div class="sub" style="margin-top:1.4mm">날짜 ________　걸린 시간 ____분 ____초</div>{lines(6)}'
        f'<table style="margin-top:3mm;font-size:8.8pt"><tr><th style="width:52mm">항목</th><th>◎ ○ △</th><th style="width:46mm">항목</th><th>◎ ○ △</th></tr><tr><td>가로획의 각도가 서로 같다</td><td></td><td>안쪽의 흰 공간이 고르다</td><td></td></tr><tr><td>가나가 한자보다 작다</td><td></td><td>줄의 중심이 곧다</td><td></td></tr><tr><td>とめ·はね·はらい가 구별된다</td><td></td><td>끝까지 같은 속도로 썼다</td><td></td></tr></table><div style="margin-top:2mm"><b>다음 주에 고칠 것 하나</b> ______________________________________</div>',rt,None,tb(3))
    AN.append((i,a))
def answers():
    lk=lambda n,k='k1':f'<a class="lk" href="#d{n:02d}-{k}" style="font-size:7.5pt">{n:02d}</a>'
    for i,a in AN:
        f=lambda L:'　'.join(f'<span style="white-space:nowrap">{j+1}. <span class="ja" style="font-size:10pt">{E(x)}＝{E(y)}</span> {lk(n)}</span>' for j,(x,y,n) in enumerate(L))
        ox=''.join(f'<div>{j+1}. <b>{ab}</b> <span class="ja" style="font-size:10.2pt">{E(P(s))}</span> — {rich(t)} {lk(n,f"v{p}")}</div>' for j,(ab,s,t,n,p) in enumerate(a['ox']))
        page(f'rans{i}',f'<h1>복습 {i} 해답<small><a class="lk" href="#rev{i}">문제로 돌아가기</a> · 뒤의 숫자는 배운 날</small></h1><h2>1. 読み</h2><div style="line-height:1.85">{f(a["rd"])}</div><h2>2. 書き取り</h2><div style="line-height:1.85">{f(a["wr"])}</div><h2>획순</h2><div style="line-height:1.85">'+'　'.join(f'<span class="ja" style="font-size:11.5pt">{c}</span> {j}획째 / {n}획' for c,j,n in a['so'])+f'</div><h2>3. 語の選び方</h2><div style="line-height:1.65">{ox}</div><h2>4. 日本語で書く<small>예문이며, 뜻이 같으면 다른 표현도 가능합니다</small></h2>'+''.join(f'<div>{j+1}. <span class="ja" style="font-size:10.6pt">{E(s)}</span> {lk(n,"g")}</div>' for j,(s,n) in enumerate(a['g']))+(f'<h2>5. 누적 복습</h2><div style="line-height:1.85">{f(a["cu"])}</div>' if a['cu'] else ''),'해답',(2,f'복습 {i} 해답'))
def dayans(days):
    pid=lambda i,j:f'ans{i}'+('' if j==0 else 'bc'[j-1])
    for i in range(5):
        for j in range(3):
            b=''
            for d in days[i*6+j*2:i*6+j*2+2]:
                n=d['n']; W=[(k,words(k)) for k in d['K']]
                q1='　'.join(f'<span class="ja" style="font-size:10pt;white-space:nowrap">{E(P(w[m%2+1][0] if len(w)>2 else w[0][0]))}＝{E(ruby.reading(w[m%2+1][0] if len(w)>2 else w[0][0]))}</span>' for m,(k,w) in enumerate(W))
                q2='　'.join(f'<span class="ja" style="font-size:10pt;white-space:nowrap">{E(ruby.reading(w[0][0]))}＝{E(P(w[0][0]))}</span>' for k,w in W)
                q3='　'.join(f'{m+1}. <span class="ja" style="font-size:10pt">{E(P(re.search(r"\[(.*?)\]",v[9])[1]))}</span>' for m,v in enumerate(d['V']))
                g=''.join(f'<div><span class="tag">{E(x[0])}</span><span class="ja" style="font-size:10.4pt">{E(P(x[11]))}</span></div>' for x in d['G'])
                b+=f'<div style="height:123mm"><h2 style="font-size:12pt;margin-top:2mm"><a href="#d{n:02d}-c">DAY {n:02d}　{E(d["title"])} ↩</a></h2><div style="line-height:1.75"><div><span class="tag">読解の問い</span><span class="ja" style="font-size:10.6pt">{E(P(d["Q"].split("|")[1]))}</span></div><div><span class="tag">読み</span>{q1}</div><div><span class="tag">書き取り</span>{q2}</div><div><span class="tag">語彙</span>{q3}</div><h3>문법 — 바꿔 쓰기</h3>{g}<h3>작문의 예<small class="sub" style="font-weight:400">　정답이 아니라 하나의 예입니다</small></h3><div class="ja" style="font-size:11.5pt;line-height:1.95">{R(d["C"].split("|")[1])}</div></div></div>'
            page(pid(i+1,j),f'<h1>해답 DAY {i*6+j*2+1:02d}–{i*6+j*2+2:02d}<small>제목을 누르면 문제로 돌아갑니다</small></h1>{b}','해답',(1,'해답과 해설') if i==j==0 else None)
def final(days):
    r=random.Random(777); K=[(d,k) for d in days for k in d['K']]; r.shuffle(K); K=K[:30]
    q=''.join(f'<div class="q"><span class="ja" style="font-size:13pt">{E(P(words(k)[0][0]))}</span><u></u></div>' for _,k in K); global FN; FN=[(P(words(k)[0][0]),ruby.reading(words(k)[0][0]),d['n']) for d,k in K]
    page('final',f'<h1>総まとめ<small>30일의 최종 확인 · 네 쪽 · <a class="lk" href="#fans">정답</a></small></h1><h2>1. 読み — 30문항<small>25개 이상이면 다음 단계로. 틀린 글자는 색인에서 다시 찾기</small></h2><div class="quiz" style="grid-template-columns:repeat(3,1fr)">{q}</div><h2>2. 聞き書き 대신 — 읽고 덮고 쓰기</h2><p>아래 문장을 두 번 소리 내어 읽고, 가린 다음 기억으로 쓰세요. 틀린 곳은 파란색으로 고칩니다.</p><div class="box ja" style="font-size:14pt;line-height:2.1;margin-top:1.5mm">{R("書き出しに迷っても、手を動かしているうちに、言いたいことの輪郭が少しずつ見えてくる。")}</div>{lines(4)}<div class="sub" style="margin-top:1mm">첫 문장이 막막해도 손을 움직이는 사이에 하고 싶은 말의 윤곽이 조금씩 보인다.</div>','総まとめ',(1,'総まとめ 최종 확인'))
    page('final2',f'<h1>글씨의 전후 비교<small>첫날과 같은 조건으로 · <a class="lk" href="#f-pre">첫날의 글씨</a></small></h1><div class="ja box" style="font-size:13pt;line-height:2;margin-top:2mm">{R(PRE)}</div><h2>① 가로쓰기</h2><div class="sub">날짜 ________　걸린 시간 ____분 ____초</div>{lines(5)}<h2>② 22 mm 칸</h2>{grid("<div class=c></div>"*16)}<h2>③ 세로쓰기</h2><div class="tate" style="height:62mm">{"<div class=col style=height:62mm></div>"*14}</div><h2>달라진 점</h2>{lines(2)}','総まとめ')
    page('final3',f'<h1>自由作文<small>配운 말을 다섯 개 이상 사용해 400자 안팎으로</small></h1>'.replace('配운','배운')+f'<div class="ja" style="font-size:12.5pt;line-height:2">{R("この三十日で気づいたことと、これから日本語で書いてみたいもの。")}</div><div class="sub">이 30일에 깨달은 것과, 앞으로 일본어로 써 보고 싶은 것.　사용할 말: ______ / ______ / ______ / ______ / ______</div><div style="display:grid;grid-template-columns:repeat(20,9mm);width:180.3mm;margin:3mm auto 0;border-left:.25mm solid #8FA6B5;border-top:.25mm solid #8FA6B5">{"<span style=\'height:9mm;border-right:.2mm solid var(--r);border-bottom:.25mm solid #8FA6B5\'></span>"*460}</div><div class="sub" style="margin-top:1.5mm">20자 × 23줄 · 원고지 규칙: 단락의 첫 칸을 비우고, 줄 앞에 「、。」가 오지 않게</div>','総まとめ')
def fans():
    page('fans','<h1>총정리 해답<small><a class="lk" href="#final">문제로 돌아가기</a></small></h1><h2>1. 読み</h2><div style="columns:3;line-height:2.1">'+''.join(f'<div>{j+1}. <span class="ja" style="font-size:11pt">{E(a)}＝{E(b)}</span> <a class="lk" href="#d{n:02d}-k1" style="font-size:7.5pt">{n:02d}</a></div>' for j,(a,b,n) in enumerate(FN))+'''</div><h2>자유 작문의 확인표</h2><table><tr><th>관점</th><th>확인할 것</th></tr><tr><td><b>내용</b></td><td>깨달은 일이 구체적인 장면으로 쓰였는가. 앞으로의 희망이 이유와 함께 있는가.</td></tr><tr><td><b>구성</b></td><td>단락마다 하나의 이야기만 있는가. 접속어가 관계를 보여 주는가.</td></tr><tr><td><b>표현</b></td><td>배운 어휘·문형을 다섯 개 이상 썼는가. です·ます체와 だ·である체가 섞이지 않았는가.</td></tr><tr><td><b>글씨</b></td><td>처음과 끝의 글자 크기가 같은가. 가나가 한자보다 작은가. 줄이 곧은가.</td></tr></table><h2>다음 한 달</h2><ul style="line-height:2"><li>각 날의 「確認」만 다시 풀고, 틀린 한자를 <a class="lk" href="#form3">획순 기록 양식</a>에 모읍니다.</li><li>좋아하는 책에서 하루 한 문장을 골라 <a class="lk" href="#form9">좋은 문장 모음</a>에 옮깁니다.</li><li>주 한 번 <a class="lk" href="#form10">일기</a>를 쓰고, 한 달에 한 번 <a class="lk" href="#form13">글씨 전후 기록</a>을 채웁니다.</li></ul>''','해답',(2,'총정리 해답'))
