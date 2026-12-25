from core import *
SRCURL='https://www.aozora.gr.jp/cards/%s/card%s.html'
TAB=[('読む','r'),('漢字1','k1'),('漢字2','k2'),('漢字3','k3'),('語彙1','v1'),('語彙2','v2'),('文法','g'),('横書き','y'),('縦書き','t'),('確認','c')]
def tabs(n,on): return '<div class="tabs">'+''.join(f'<a class="{"on" if k==on else ""}" href="#d{n:02d}-{k}">{a}</a>' for a,k in TAB)+'</div>'
def words(k): return [w.split('=') for w in k[3].split(';')]
FREQ={}
def grade(g):
    g=(g or '').rstrip('0123456789S') if g and g[0] not in '123456789' else g
    return g
from fontTools.ttLib import TTFont
KLEE=TTFont(f'{ROOT}/fonts/KleeOne-Regular.ttf').getBestCmap()
def kblock(k,n):
    c=k[0]; K=kvg.load(c); D=dicts.kanji(c); S=K['strokes']; N=len(S)
    size=20.5 if N<=8 else (14.2 if N<=12 else 13.4 if N<=26 else 11)
    steps=''.join(kvg.step(K,i).replace('class="stp"',f'class="stp" style="width:{size}mm;height:{size}mm"') for i in range(N))
    hane=[str(i+1) for i,s in enumerate(S) if s['t'][:1] in '㇚㇆㇟㇂㇃㇁㇈㇉' and s['t']]; harai=[str(i+1) for i,s in enumerate(S) if s['t'][:1]=='㇏']
    end=' · '.join(x for x in [f'はね {"·".join(hane)}획' if hane else '',f'右はらい {"·".join(harai)}획' if harai else ''] if x)
    on='・'.join(D['on']) or '（없음）'; kun='・'.join(D['kun']) or '（상용 훈독 없음）'
    rare=[x for x in D['on2']+[dicts.h(y) for y in D['kun2']] if '-' not in x]; rare=[x.replace('.','-') for x in rare][:3]
    parts=[e for e,_ in K['parts'] if e]; pt=[]
    for e in parts:
        if e not in pt: pt.append(e)
    st=kvg.structure(K)+(f'（{" + ".join(pt)}）' if len(pt)>1 and all(ord(x) in KLEE for y in pt for x in y) else '')  # 글꼴에 없는 부품은 그림의 색 구분으로만 보인다
    ws=''.join(f'<span class="o"><span class="ja">{R(w[0])}</span>　{E(w[1])}</span>' for w in words(k))
    fq=f'신문 빈도 {D["freq"]}위' if D['freq'] else ''
    dn=' dense' if len(on+kun)>19 or len(k[2])>18 else ''
    info=f'''<div class="kinf{dn}"><b class="h">{E(k[1])}</b>{E(k[2])}<br><span class="tag">音</span><span class="y">{on}</span>　<span class="tag">訓</span><span class="y">{kun}</span>
<div class="rare">{"드문 읽기 "+"・".join(rare) if rare else "&nbsp;"}</div>
<div class="m">부수 <span class="ja" style="font-size:10pt">{dicts.radform(D["rad"])}</span>　총 {N}획　{fq}</div><div class="m">{st}{"　"+end if end else ""}</div></div>'''
    cmp=f'<div class="cmp"><div><i class="ja">{c}</i>楷書</div><div><i class="jj">{c}</i>実用体</div><div><i class="mc">{c}</i>活字(인쇄)</div></div>'
    g='<div class="gr">'+cells([(c,'ja',1),(c,'ja',0),(c,'ja',0),(c,'ja',0)])+cells([(c,'jj',1),(c,'jj',0),(c,'jj',0)])+'</div>'
    return f'''<div class="kj"><div class="ka">{kvg.big(K)}{info}{kvg.flow(K)}{cmp}</div><div class="st"{f' style="padding-right:{178-((N+1)//2)*(size+.5)-.6:.1f}mm"' if N>13 else ''}>{steps}</div>
<div class="kw"><div class="w">{ws}</div><div class="e"><span class="tag">例</span><span class="ja">{R(k[4])}</span>　<span class="sub">{E(k[5])}</span></div>
<div><span class="tag">쓰는 법</span>{rich(k[6])} <span class="tag" style="margin-left:1mm">주의</span>{rich(k[7])}</div><div><span class="tag">구별</span>{rich(k[8]) if len(k)>8 else ""}</div></div>{g}</div>'''
def vhead(v): 
    rd=ruby.reading(v[0]); return P(v[0]),rd
STAR={'nf':1}
def freqtag(w,rd):
    r=dicts.word(w,rd); nf=[int(x[2:]) for x in r['pri'] if x.startswith('nf')]
    return f'신문 어휘 상위 {min(nf)*500:,}위 안' if nf else ''
def pk(t): return re.sub(r'([ぁ-んァ-ヶ一-鿿々]*[一-鿿々][ぁ-んァ-ヶ一-鿿々]*)（([ぁ-ん]+)）',r'{\1:\2}',t)
def vblock(v,rel):
    w,rd=vhead(v); base=re.sub('（.*','',w); acc=pitch(rd,dicts.accent(base,rd)); fq=freqtag(base,rd)
    syn=''.join((lambda a:f'<div><span class="ja">{R(pk(a[0]))}</span>　{rich(a[1])}</div>' if len(a)>1 else f'<div>{rich(a[0])}</div>')(x.split('=',1)) for x in v[7].split(';'))
    co='　／　'.join(R(x) for x in v[6].split(';')); ex=v[9].replace('[','').replace(']','')
    sp=lambda t:(lambda m:f'<span class="ja">{R(m[1])}</span>'+(f' <small class="sub">{rich(m[2])}</small>' if m[2] else ''))(re.match(r'([^（]*)(（.*）)?$',t)) if t!='-' else ''
    ox=f'<div class="ox"><div><b style="color:var(--red)">×</b> {sp(v[11])}</div><div><b style="color:var(--b)">○</b> {sp(v[12])}</div><p>{rich(v[13])}</p></div>'
    return f'''<div class="vb"><div class="vh"><span class="w">{R(v[0])}</span><span class="k">{E(v[2])}</span><span class="p">{E(v[1])} · {E(v[5])}<br>{acc} {fq}</span></div>
<div class="row"><b>意味</b><div class="ja">{R(v[3])}</div></div><div class="row"><b>뉘앙스</b><div>{rich(v[4])}</div></div>
<div class="row"><b>함께 쓰는 말</b><div class="ja">{co}</div></div><div class="row"><b>비슷한 말</b><div>{syn}</div></div>
{f'<div class="row"><b>반대되는 말</b><div class="ja">{R(pk(v[8]))}</div></div>' if v[8]!="-" else ""}
<div class="row"><b>파생·관련</b><div>{"　".join(f'<span class="o"><span class="ja">{R(a)}</span> <span class="sub">{E(m)}</span></span>' for a,_,_,m,_ in rel)}</div></div>
<div class="row"><b>例文</b><div><span class="ja">{R(ex)}</span><br><span class="sub">{E(v[10])}</span></div></div>{ox}
<div class="row" style="margin-top:0"><b style="padding-top:3mm">내 문장</b><div>{lines(2)}</div></div></div>'''
def gblock(g):
    ex=''.join(f'<div class="ja">{R(g[i])}</div><div class="sub">{E(g[i+1])}</div>' for i in(5,7))
    return f'''<div class="gm"><div class="f">{E(g[0])}　<span style="font:700 10.5pt KR,JG;color:var(--b)">{E(g[1])}</span></div>
<div class="row"><b>접속</b><div>{rich(g[2])}</div></div><div class="row"><b>쓰임</b><div>{rich(g[3])}</div></div><div class="row"><b>비교</b><div>{rich(g[4])}</div></div>
<div class="row"><b>例文</b><div>{ex}</div></div><div class="row box"><b>주의</b><div>{rich(g[9])}</div></div>
<div class="row" style="margin-top:2mm"><b>바꿔 쓰기</b><div>{rich(g[10])}{lines(1)}</div></div><div class="row"><b style="padding-top:3mm">직접 만들기</b><div>{lines(2)}</div></div></div>'''
def blank(t,ks):
    return ''.join('<span class="hako" style="width:9mm;height:9mm;margin:0 .3mm"></span>' if c in ks else E(c) for c in P(t))
def day(d):
    n=d['n']; tight='t1' if len(P(d['T']))>92 else ''; id=lambda k:f'd{n:02d}-{k}'; rt=f'DAY {n:02d}　{d["title"]}'; T=P(d['T']); pg=lambda k,b,toc=None: page(id(k),b,rt,toc,tabs(n,k),tight if k in 'rc' else '')
    head=f'<h1 class="jt">{E(d["title"])}<small>{E(d["tko"])}</small></h1>'
    if d['kind']=='L':
        cid=d['card']; src=f'원문: {E(d["src"])} · <a href="{SRCURL%cid}">青空文庫 図書カード ↗</a> · 현대 표기의 底本을 그대로 옮김' 
    else: src='이 교재를 위해 새로 쓴 문장'
    gl=''.join(f'<a href="#{id("v%d"%(i//2+1))}"><span class="ja" style="font-size:12pt">{R(v[0])}</span>　{E(v[2])}</a>' for i,v in enumerate(d['V']))+''.join(f'<a href="#{id("g")}"><span class="ja" style="font-size:12pt">{E(g[0])}</span>　{E(g[1])}</a>' for g in d['G'])
    q=d['Q'].split('|'); keys=''.join(f'<a class="lk" href="#{id("k%d"%(i//2+1))}" style="font:15pt KL;margin-right:4mm">{k[0]}</a>' for i,k in enumerate(d['K']))
    pg('r',f'''<div class="sub">DAY {n:02d} · {E(d["topic"])}</div>{head}<div class="big-t">{R(d["T"])}</div><div class="src">{src}</div>
<h2>해석</h2><div style="font-size:10pt;line-height:1.75">{E(d["R"])}</div><h2>독해 포인트</h2><div>{rich(d["N"])}</div><h2>읽는 법 주의</h2><div>{rich(d["Y"])}</div>
<h2>후리가나 없이 다시 읽기<small>책에서 만나는 인쇄체(明朝体)입니다. 손글씨 견본으로 삼지 마세요.</small></h2><div class="no-r">{E(T)}</div>
<h2>오늘 배울 말과 표현</h2><div class="two" style="font-size:9.5pt;line-height:1.9">{gl}</div>
<h2>読解の問い</h2><div class="ja" style="font-size:12pt;line-height:1.9">{R(q[0])}</div>{lines(2)}
<div style="margin-top:3.5mm"><span class="tag">오늘의 한자</span>{keys}<span class="tag" style="margin-left:4mm">글씨 목표</span>{rich(d["P"])}</div>''',toc=(2,f'DAY {n:02d} {d["title"]}'))
    for i in range(3): pg(f'k{i+1}',''.join(kblock(k,n) for k in d['K'][i*2:i*2+2]))
    for i in range(2): pg(f'v{i+1}','<div class="vp">'+''.join(vblock(*x) for x in list(zip(d['V'],d['REL']))[i*2:i*2+2])+'</div>')
    pg('g',''.join(gblock(g) for g in d['G']))
    # 横書き
    if n<=6:
        rows=[]; cur=[]
        for ch in T:
            if len(cur)==14:
                if ch in '、。': cur[-1]+=ch; continue
                rows.append(cur);cur=[]
            cur.append(ch)
        rows.append(cur); g=''.join(f'<span class="{"pu" if c in "、。" else "kp" if len(c)>1 else ""}">{c[0]}{"<i>"+c[1]+"</i>" if len(c)>1 else ""}</span>' for r in rows for c in r)
        g+='<span></span>'*(14-len(rows[-1]))
        nb=max(2,min(len(rows),int((228-13*len(rows)-22)//13)))
        b=f'<h2>① なぞり書き <small>楷書 · 13 mm 칸. 연한 글자의 중심선을 따라 쓰기</small></h2><div class="g12">{g}</div><h2>② 視写 <small>위를 보면서 빈칸에 쓰기</small></h2><div class="g12">{"<span></span>"*(14*nb)}</div>'
        rest=228-13*(len(rows)+nb)-30
    else:
        L=wrap(T,20.4); b='<h2>① なぞり書き → ② 視写 <small>実用体 · 윗줄은 따라 쓰고, 아랫줄은 보면서 쓰기</small></h2>'+''.join(f'<div class="pair"><div class="tr">{E(x)}</div><div class="bl"></div></div>' for x in L)
        rest=228-25.4*len(L)-14
    k=int((rest-8)//9.5)
    if k>=2: b+=f'<h2>③ 暗写 <small>위를 가리고, 기억해서 평소 노트 크기로{"(떠오르는 데까지)" if len(T)>k*25 else ""}. ______ 초 → 본문과 맞추어 빠진 곳을 색 펜으로 고치기</small></h2>'+lines(k)
    pg('y',f'<h1>横書き<small>가로쓰기 필사 — {"획과 칸" if n<=6 else "줄의 흐름"}</small></h1>'+b)
    # 縦書き
    f='ja' if n<=12 else 'jj'; L=wrap(T,21.6 if f=='ja' else 21.6,'v' if f=='jj' else 'k'); m=14
    cols=[]
    for x in L: cols+=[f'<div class="col {f}">{E(x)}</div>','<div class="col"></div>']
    cols=(cols+['<div class="col"></div>']*m)[:m]
    pg('t',f'<h1>縦書き<small>세로쓰기 필사 — 오른쪽 줄부터. {"楷書" if f=="ja" else "実用体"} 견본 줄을 따라 쓰고, 바로 왼쪽 빈 줄에 옮겨 쓰기</small></h1><div class="tate" style="margin-top:3mm">{"".join(cols)}</div>')
    # 確認
    W=[(k,words(k)) for k in d['K']]; q1=''.join(f'<div class="q"><span class="ja">{E(P(w[i%2+1][0] if len(w)>2 else w[0][0]))}</span><u></u></div>' for i,(k,w) in enumerate(W))
    q2=''.join(f'<div class="q"><span class="ja" style="font-size:12pt">{ruby.reading(w[0][0])}</span><span class="sub">{E(w[0][1])}</span><span style="margin-left:auto;white-space:nowrap">{"<span class=hako></span>"*len(P(w[0][0]))}</span></div>' for k,w in W[:6]).replace('class="q"','class="q" style="height:14mm;align-items:center"')
    q3=''.join(f'<div class="ja" style="font-size:11.5pt;line-height:1.95">{i+1}. {R(re.sub(r"\[.*?\]","（　　　　　　　）",v[9]))}<span class="sub" style="font-family:KR">　{E(v[10])}</span></div>' for i,v in enumerate(d['V']))
    c=d['C'].split('|')
    pg('c',f'''<h1>確認と作文<small>본문을 덮고 풀기 · <a class="lk" href="#ans{(n-1)//6+1}">정답 보기</a></small></h1><h2>1. 読み<small>읽는 법을 히라가나로</small></h2><div class="quiz">{q1}</div>
<h2>2. 書き取り<small>읽기와 뜻을 보고 한자로. 送りがな도 칸 안에</small></h2><div class="quiz">{q2}</div><h2>3. 語彙<small>배운 말을 알맞은 형태로</small></h2>{q3}
<h2>4. 原文の復元<small>빈칸에 오늘의 한자를 기억해서 넣기</small></h2><div class="ja" style="font-size:13pt;line-height:2.1">{blank(d["T"],[k[0] for k in d["K"]])}</div>
<h2>5. 作文</h2><div class="ja" style="font-size:11.5pt">{R(c[0])}</div>{lines(3 if len(T)>80 else 4)}<div class="sub" style="margin-top:2mm">자기 점검　□ 가로획의 각도　□ 가나를 작게　□ 글자 사이가 고름　□ 줄 끝까지 곧음　　오늘 고친 점 ____________________</div>''')
