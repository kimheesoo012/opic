"""長文 8편: 읽기(후리가나) → 해석·표현 → 無ルビ·문제 → 요약·의견·필사"""
from core import *; from lesson import SRCURL
def load():
    L=[]
    for l in open(f'{ROOT}/data/long.txt',encoding='utf8'):
        l=l.rstrip('\n')
        if not l or l[0]=='#': continue
        if l[0]=='@': a=l[1:].split('|'); L.append(dict(n=int(a[0]),genre=a[1],title=a[2],tko=a[3],kind=a[4],src=a[5],file=a[6],dir=a[7],T=[],R=[],E=[],Q=[])); continue
        k,v=l[0],l[2:]
        if k in 'TREQ': L[-1][k].append(v if k in 'TR' else v.split('|'))
        else: L[-1][k]=v
    for x in L: assert len(x['T'])==len(x['R']) and len(x['E'])==3 and len(x['Q'])==4,(x['n'],len(x['T']),len(x['R']))
    return L
TAB=[('読む','' ),('해석·표현','b'),('無ルビ·문제','c'),('요약·의견·필사','d')]
def build1(x):
    n=x['n']; rt=f'長文 {n}　{x["title"]}'; tb=lambda on:'<div class="tabs">'+''.join(f'<a class="{"on" if k==on else ""}" href="#long{n}{k}">{a}</a>' for a,k in TAB)+'</div>'
    m=re.match(r'(\d+)/(\d+)',x['file']); src=f'원문: {E(x["src"])} · <a href="{SRCURL%(m[1],m[2])}">青空文庫 図書カード ↗</a> · 후리가나는 원문의 루비에 학습용 읽기를 더한 것' if m else E(x['src'])
    L=sum(len(P(t)) for t in x['T']); fs=(15,2.06) if L<430 else (13.6,2.0) if L<560 else (12.6,1.95)
    form=x['n']==6
    al=lambda t:'text-align:center' if t.strip() in('記','（中略）') else ''
    ind=lambda t:'' if form or t[0] in '（「　' or P(t).startswith('拝啓') else '　'
    body=''.join(f'<p style="{al(t)}">{ind(P(t))}{R(t)}</p>' for t in x['T'])
    if x['dir']=='t': bd=f'<div style="writing-mode:vertical-rl;height:203mm;width:182mm;font:{fs[0]+(0 if L<560 else .1)}pt/{fs[1]+.02} KL;word-break:normal;margin-top:3mm" class="lt">{body}</div>'
    else: bd=f'<div style="font:{fs[0]}pt/{fs[1]} KL;word-break:normal;margin-top:3mm" class="lt">{body}</div>'
    page(f'long{n}',f'<div class="sub">長文 {n} · {E(x["genre"])} · 본문 {L}자</div><h1 class="jt">{E(x["title"])}<small>{E(x["tko"])}</small></h1><div class="src">{src}</div>{bd}',rt,(1 if n==1 else 1,f'長文 {n} {x["title"]}'),tb(''))
    ws=''.join(f'<div><span class="ja" style="font-size:11.5pt">{R(a)}</span>　{E(b)}</div>' for a,b in (w.split('=') for w in x['W'].split(';')))
    es=''.join(f'<div class="row"><b style="width:46mm;font-size:9.4pt" class="ja">{R(e[0])}</b><div>{rich(e[1])}<br><span class="ja" style="font-size:11pt">{R(e[2])}</span>　<span class="sub">{E(e[3])}</span></div></div>' for e in x['E'])
    page(f'long{n}b',f'<h1>해석과 표현<small>{E(x["title"])}</small></h1><h2>해석</h2><div style="font-size:9.6pt;line-height:1.75">'+''.join(f'<p style="{al(t)};margin-bottom:.8mm">{E(t)}</p>' for t in x['R'])+f'</div><h2>읽기 노트</h2><p>{rich(x["N"])}</p><h2>어휘</h2><div class="two" style="line-height:1.9">{ws}</div><h2>중요 표현</h2>{es}',rt,None,tb('b'))
    qs=''.join(f'<div class="ja" style="font-size:12pt;line-height:1.9;margin-top:.8mm">{i+1}. {R(q[0])}</div>{lines(2,"s")}' for i,q in enumerate(x['Q']))
    nr=''.join(f'<p style="{al(t)}">{ind(P(t))}{E(P(t))}</p>' for t in x['T'])
    page(f'long{n}c',f'<h1>후리가나 없이 읽고 답하기<small>인쇄체(明朝体) · <a class="lk" href="#lans{(n-1)//4+1}">정답</a></small></h1><div class="no-r" style="font-size:{11.4 if L<560 else 10.2}pt;line-height:1.78;margin-top:2mm">{nr}</div><h2>読解の問い</h2>{qs}',rt,None,tb('c'))
    C=P(x['C'])
    if x['dir']=='y': cp=''.join(f'<div class="pair"><div class="tr">{E(t)}</div><div class="bl"></div></div>' for t in wrap(C,20.4))
    else:
        w=wrap(C,8.4,'v'); cols=[]
        for t in w: cols+=[f'<div class="col jj" style="height:92mm">{E(t)}</div>','<div class="col" style="height:92mm"></div>']
        cols=(cols+['<div class="col" style="height:92mm"></div>']*14)[:14]; cp=f'<div class="tate" style="height:92mm">{"".join(cols)}</div>'
    k=6 if x['dir']=='t' else 11-2*len(wrap(C,20.4))
    page(f'long{n}d',f'<h1>요약·의견·필사<small><a class="lk" href="#lans{(n-1)//4+1}">요약과 의견의 예</a></small></h1><h2>1. 要約<small>본문을 덮고 두세 문장으로. 80자 안팎</small></h2>{lines(3)}<h2>2. 意見</h2><div class="ja" style="font-size:11.5pt;line-height:1.9">{R(x["O"].split("|")[0])}</div>{lines(k)}<h2>3. 視写<small>본문의 한 문장을 실용체로</small></h2>{cp}<div class="sub" style="margin-top:2mm">읽은 날 ________　모르던 낱말 ____개　다시 읽을 날 ________</div>',rt,None,tb('d'))
def answers(L):
    for p in (0,1):
        b=''
        for x in L[p*4:p*4+4]:
            q=''.join(f'<div>{i+1}. <span class="ja" style="font-size:10.4pt">{E(P(a[1]))}</span></div>' for i,a in enumerate(x['Q']))
            b+=f'<div style="margin-bottom:2.4mm"><h2 style="margin-top:2mm"><a href="#long{x["n"]}">長文 {x["n"]}　{E(x["title"])} ↩</a></h2>{q}<div style="margin-top:1mm"><span class="tag">要約</span><span class="ja" style="font-size:10.4pt">{E(P(x["S"]))}</span></div><div><span class="tag">意見の例</span><span class="ja" style="font-size:10.4pt">{E(P(x["O"].split("|")[1]))}</span></div></div>'
        page(f'lans{p+1}',f'<h1>긴 글 해답<small>{p*4+1}–{p*4+4} · 요약과 의견은 하나의 예입니다</small></h1><div style="line-height:1.62">{b}</div>','해답',(2,f'긴 글 해답 {p*4+1}–{p*4+4}'))
