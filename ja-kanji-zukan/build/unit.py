from base import *
import math
KD={'R':'부수','S':'소리','L':'닮은 글자'}
def pid(u,x): return f'u{u["n"]:02d}-{x}'
def tabs(u,on):
    n=-(-len(u['k'])//2); T=[('도감','z'),('관계도','m')]+[(f'{u["k"][2*i]["c"]}{u["k"][2*i+1]["c"] if 2*i+1<len(u["k"]) else ""}',f'k{i+1}') for i in range(n)]+[('안 보고 쓰기','w'),('문장·받아쓰기','s')]
    return '<div class="tabs">'+''.join(f'<a class="{"on" if b==on else ""}" href="#{pid(u,b)}">{a}</a>' for a,b in T)+'</div>'
def rtt(u): return f'{u["n"]}단원 · {KD[u["kind"]]} {u["title"]}'
def eq(k,cls=''):
    p=k['pic'].split('='); L=p[0].split('+'); f=lambda x,c='':(lambda e,l:f'<div class="{c}">{pics.icon(e)}{E(l)}</div>')(*pics.split(x))
    return f'<div class="eq n{len(L)} {cls}">'+'<b>＋</b>'.join(f(x) for x in L)+'<b>→</b>'+f(p[1],'res')+'</div>'
def res(k): return pics.split(k['pic'].split('=')[1])
def ssize(n):
    # 21.5mm 높이, 182mm 폭 안에 들어가는 가장 큰 칸
    return 9.6 if n>17 else round(min(19.4,(182-.5*(n-1))/n),2)
def kblock(k):
    c=k['c']; I=INFO[c]; n=kvg.nst(c); z=ssize(n); b=BUSHU[I['rad']-1]
    meta=f'부수 {b[0]}（{b[1].split("・")[0]}·{b[2]}） · {n}획 · {GRADE.get(str(I["grade"]),"중학교 이후")}'+(f' · 신문 빈도 {I["freq"]}위' if I['freq'] else '')+(f' · 옛 글자 {I["old"]}' if I['old'] and I['old']!=c and not 0xF900<=ord(I['old'][0])<=0xFAFF and I['old'][0] in KLEE else '')
    ws=''
    for w in k['words'][:4]:
        t,_=winfo(w['w'],w['r'],c); ws+=f'<div><span class="ja">{ruby.ruby("{%s:%s}"%(w["w"],w["r"])) }</span>{"<em>"+t+"</em> " if t else ""}{E(w["m"])}</div>'
    df='　'.join(f'<span class="ja">{E(a)}</span> {E(d)}' for a,d in k['diff'])
    return f'''<div class="kb" id="k-{c}"><div class="k1">{kbig(k)}<div class="ki"><span class="h">{E(k["hun"])}</span><span class="core">{E(k["core"])}</span><div class="y">{readings(k)}</div><div class="m">{meta}</div><div class="m"><b>모양</b> {E(k["comp"])}　<b>구실</b> {E(k["role"])}</div><div class="m">{links(c)}</div></div>
<div class="ft3"><div><i class="ja">{c}</i>楷書</div><div><i class="jj">{c}</i>実用体</div><div><i class="mc">{c}</i>活字</div></div></div>
<div class="k2">{eq(k)}<div class="st2{" d" if len(k["org"])+len(k["story"])+len(k["write"])>158 else ""}"><p><span class="lab a">① 자원</span>{rich(k["org"])}</p><p><span class="lab s">③ 이야기</span>{rich(k["story"])}</p><p><span class="lab b">쓰기</span>{rich(k["write"])}</p></div></div>
<div class="sts">{"".join(kvg.step(c,i).replace('class="stp"',f'class="stp" style="width:{z}mm;height:{z}mm"') for i in range(n))}</div>
<div class="k4"><div class="w">{ws}</div><div class="e"><span class="tag">예문</span><span class="ja">{ex(k)}</span>　{E(k["exko"])}</div></div>
<div class="kx"><span class="tag">비교</span>{df}</div>
<div class="gr">{cells([(c,"ja",1),(c,"ja",0),(c,"ja",0),(c,"jj",1)],8)}</div></div>'''
from fontTools.ttLib import TTFont
KLEE=set(map(chr,TTFont('F/KleeOne-Regular.ttf').getBestCmap()))
FORMCH={1:'氵',2:'扌',3:'忄心',4:'言',5:'木',6:'糸',7:'金',8:'辶',9:'艹',10:'礻衤',11:'亻',12:'火灬',13:'犭',14:'月',15:'口',16:'疒',17:'阝',18:'刂刀',19:'貝',20:'宀'}
SHARE={21:[('青','清')],22:[('寺','時')],23:[('令','冷')],24:[('包','抱')],25:[('方','放')],26:[('莫','模')],27:[('反','坂')],28:[('冓','講'),('戠','識')],29:[('襄','譲'),('既','概')],30:[('㑒','検'),('工','功')],31:[('交','校'),('官','館')],32:[('皮','波'),('生','性')]}
def strokes(c,el,mm):
    r=sorted(kvg.rng(c,el)); assert r==list(range(r[0],r[-1]+1)),(c,el,r); return ''.join(kvg.step(c,i,lo=r[0]).replace('class="stp"',f'class="stp" style="width:{mm}mm;height:{mm}mm"') for i in r)
PAIRS=[]
for l in open(f'{D}/pairs.txt',encoding='utf8'):
    if l[0]!='#':
        cs,s,d,w=l.strip().split('|'); PAIRS.append(dict(cs=cs,s=s,d=d,w={x[0]:x[2:].split('/') for x in w.split(';')}))
def pairhtml(p):
    o=''
    for c in p['cs']:
        n=kvg.nst(c)
        if ':' in p['s']: x={y.split(':')[0]:{int(z)-1 for z in y.split(':')[1].split(',')} for y in p['s'].split(';')}[c]
        else: x=set(range(n))-kvg.rng(c,p['s']); assert len(x)<n,(c,p['s'])
        w=p['w'][c]; lk=f'<a href="#k-{c}">{kvg.paint(c,[kvg.DIF if i in x else "#9AA9B4" for i in range(n)])}</a>' if c in KIDS else kvg.paint(c,[kvg.DIF if i in x else "#9AA9B4" for i in range(n)])
        o+=f'<div class="p">{lk}<br>{E(HUN[c])}<br><span class="ja">{ruby.ruby("{%s:%s}"%(w[0],w[1]))}</span> {E(w[2])}</div>'
    return f'<div class="ps {"n6" if len(p["cs"])>5 else ""}" id="p-{p["cs"]}"><div class="r">{o}</div><div class="d"><span class="tag">구별</span>{E(p["d"])}</div></div>'
KIDS=set()
CHAIN={int(l.split('|')[0]):l.rstrip().split('|')[1] for l in open(f'{D}/chain.txt',encoding='utf8')}
def head(u): return f'<h1>{u["n"]}단원　<span class="ja">{u["title"]}</span><small>{E(u["ja"])} · {E(u["ko"])}</small></h1>'
def chlist(cs): return '<p class="fam ja">'+' '.join(f'<a class="on" href="#k-{c}">{c}</a>' if c in KIDS else c for c in cs)+'</p>'
RADNO={1:(85,),2:(64,),3:(61,),4:(149,),5:(75,),6:(120,),7:(167,),8:(162,),9:(140,),10:(113,145),11:(9,),12:(86,),13:(94,),14:(130,),15:(30,),16:(104,),17:(170,163),18:(18,),19:(154,),20:(40,)}
def family(u):
    if u['kind']=='R':
        o=''
        for r in RADNO[u['n']]:
            L=sorted((c for c in INFO if INFO[c]['rad']==r),key=lambda c:INFO[c]['sc']); o+=f'<h2>상용한자의 {BUSHU[r-1][0]} 부수 {len(L)}자<small>{"획수 차례" if len(L)<=110 else "자주 쓰는 96자"} · 파란 글자는 이 책에서 자세히 배우는 한자</small></h2>{chlist(L) if len(L)<=110 else chlist(sorted(L,key=lambda c:int(INFO[c]["freq"] or 9999))[:96]).replace("</p>"," …</p>")}'
        return o
    if u['kind']=='S':
        o=''
        for el,c in SHARE[u['n']]:
            L=sorted([x for x in INFO if any(kvg.same(g.get('e','') or '',el) for g in KVG[x]['g']) or x==el or kvg.rng(x,el)],key=lambda x:INFO[x]['sc']); o+=f'<h2>{el}이(가) 들어 있는 상용한자 {len(L)}자<small>KanjiVG의 부품 정보 기준</small></h2>'+chlist(L)
        return o
    return ''
def zukan(B,u):
    k=u['kind']; n=u['n']; b=head(u)
    if k=='R':
        names=u['ka'].split(','); row=''
        for x in names: row+=f'<div class="evo"><div>{pics.rad(x,0,"ra x")}<span>가리키는 것</span></div><u>→</u><div>{pics.rad(x,1)}<span>옛 모양을 본뜬 그림</span></div><u>→</u><div>{pics.rad(x,2)}<span>지금의 글자</span></div></div>'
        b+=f'<div class="two" style="grid-template-columns:{ "1fr 1fr" if len(names)>1 else "1fr" }">'+row.replace('</div></div><div class="evo">','</div></div><div class="evo">')+'</div>'
        st=''
        for ch in FORMCH[n]: m=kvg.nst(ch); st+=f'<div style="display:flex;gap:.6mm;margin:1mm 0;align-items:center">'+''.join(kvg.step(ch,i).replace('class="stp"','class="stp" style="width:16mm;height:16mm"') for i in range(m))+'</div>' if m<=10 else ''
        rows=[('뜻',u['mean']),('자리',u['pos']),('사전의 부수',u['form']),('모양의 변화',u['var']),('뜻의 갈래',u['how']),('비슷한 부수',u['alike']),('쓰는 요령',u['wr']),('빨리 쓸 때',u['fast']),('예외·주의',u['exc'])]
        mod=[(x,'ja',1) for x in FORMCH[n]]+[(FORMCH[n][0],'ja',0)]
    elif k=='S':
        L=[kbig(x,num=False).replace('class="big"','class="big" style="width:27mm;height:27mm"')+f'<div class="sub" style="text-align:center">{E(x["core"].split(",")[0])}</div>' for x in u['k'][:6]]
        b+='<div style="display:flex;gap:2.6mm;margin:2mm 0">'+''.join(f'<div>{x}</div>' for x in L)+'</div><div class="lg"><span><i style="background:#1F6FA8"></i>부수(뜻을 정하는 쪽)</span><span><i style="background:#C2701C"></i>소리를 알려 주는 쪽</span><span><i style="background:#1C2B36"></i>소리 부분이 아닌 나머지</span></div>'
        st=''.join(f'<div style="display:flex;gap:.6mm;margin:1mm 0">{strokes(c,el,14.5)}</div>' for el,c in SHARE[n])
        rows=[('부품의 뜻',u['mean']),('자리',u['pos']),('모양의 변화',u['var']),('가족의 갈래',u['how']),('비슷한 부품',u['alike']),('쓰는 요령',u['wr']),('빨리 쓸 때',u['fast']),('읽기와 예외',u['exc'])]
        mod=[(x['c'],'ja',1) for x in u['k'][:2]]
    else:
        want=['未末','土士','緑縁録','微徴懲'] if n==33 else ['遺遣','網綱鋼','衝衡衛','撤徹']
        b+='<p class="sub">붉은 획이 구별점입니다. 붉은 부분의 이름을 소리 내어 말한 뒤 쓰세요.</p>'+''.join(pairhtml(p).replace('id="p-','data-id="').replace('class="ps','style="height:47mm" class="ps').replace('"big"','"big" style="width:25mm;height:25mm"') for w in want for p in PAIRS if p['cs']==w)
        rows=[('방법',u['how']),('비슷함의 까닭',u['alike']),('쓰는 요령',u['wr']),('빨리 쓸 때',u['fast']),('넓히기',u['exc'])]; st=''; mod=None
    if st: b+=f'<h2>기본 획순</h2>{st}'
    b+='<table class="rt2" style="margin-top:2mm">'+''.join(f'<tr><td>{a}</td><td>{rich(x)}</td></tr>' for a,x in rows if x)+'</table>'
    if mod: b+=f'<div class="gr" style="margin-top:3mm">{cells(mod,8)}</div>'
    b+=family(u)
    if k!='L': b+='<div class="two" style="margin-top:1mm"><div><h2>부품만 빠르게<small>노트 크기로 열 번</small></h2>'+lines(3,'s')+'</div><div><h2>나의 기억 그림</h2><div style="border:.25mm dashed #A9C9DE;border-radius:1.5mm;height:25mm"></div></div></div>'
    B.page(pid(u,'z'),b,rtt(u),(2,f'{n}단원 {u["title"]} {u["ja"]}'),tabs(u,'z'))
def rmap(B,u):
    ks=u['k']; N=len(ks); cx,cy=91,69; rx,ry=70,53; o='';ln=''
    pts=[]
    for i,k in enumerate(ks):
        if N==8: x,y=[(cx,17),(162,17),(162,69),(162,121),(cx,121),(20,121),(20,69),(20,17)][i]
        elif N==6: x,y=[(56,17),(126,17),(162,69),(126,121),(56,121),(20,69)][i]
        else: x,y=[(66,17),(114,17),(162,17),(162,69),(162,121),(114,121),(66,121),(20,121),(20,69),(20,17)][i]
        pts.append((x,y)); r0=snd(k); on=INFO[k['c']]['on']; e,l=res(k)
        ln+=f'<path d="M{cx} {cy}L{x} {y}" stroke="#A9C9DE" stroke-width=".6"/>'
        sm='・'.join(on[:2]) if u['kind']!='R' else k['core'].split(',')[0]
        o+=f'<a class="nd" href="#k-{k["c"]}" style="left:{x-19}mm;top:{y-16}mm">{kbig(k,"kc",False,5)} {pics.icon(e)}<b>{E(k["hun"])}</b><span>{E(sm)}</span><br><span class="ja">{ruby.ruby("{%s:%s}"%(k["words"][0]["w"],k["words"][0]["r"]))}</span></a>'
    if u['kind']=='R': ce=''.join(kvg.plain(x,'big',col=kvg.RED).replace('class="big"',f'class="big" style="width:{22 if len(FORMCH[u["n"]])==1 else 16}mm;height:{22 if len(FORMCH[u["n"]])==1 else 16}mm"') for x in FORMCH[u['n']])
    elif u['kind']=='S': ce=''.join(kvg.paint(c,[kvg.SND]*kvg.nst(c),'big',only=kvg.rng(c,el)).replace('class="big"',f'class="big" style="width:{22 if len(SHARE[u["n"]])==1 else 16}mm;height:{22 if len(SHARE[u["n"]])==1 else 16}mm"') for el,c in SHARE[u['n']])
    else: ce='<div style="font:700 15pt/20mm KR;color:var(--b)">어디가 다른가</div>'
    b=f'<h1>관계도<small>{"가운데 부품에서 뻗어 나간 글자들" if u["kind"]!="L" else "짝끼리 견주어 다른 곳을 찾으세요"} · 글자를 누르면 그 한자로 갑니다</small></h1><div class="map"><svg viewBox="0 0 182 138">{ln}</svg>{o}<div class="ct" style="left:{cx-20}mm;top:{cy-20}mm">{ce}<br>{E(u["mean"].split("/")[0].split(",")[0]) if u["kind"]!="L" else ""}</div></div>'
    b+=f'<div class="chain"><span class="lab s">③ 이야기</span>{E(CHAIN[u["n"]])}</div>'
    b+='<h2>낱말의 쓰임과 뉘앙스</h2><div class="nt">'+''.join(f'<p><b>{E(a)}</b>　{rich(t)}</p>' for a,t in u['notes'])+'</div>'
    q={'R':['이 부수가 들어간 글자들은 무엇과 관계가 있나요? 한 문장으로 쓰세요.','뜻이 잘 보이지 않는 예외를 하나 들고 까닭을 쓰세요.','비슷한 부수와 다른 점을 획으로 설명하세요.'],'S':['이 소리 부품이 들어간 글자를 부수만 말하며 모두 떠올려 쓰세요.','읽기가 다른 글자를 고르고 낱말과 함께 쓰세요.','비슷한 부품과 다른 점을 획으로 설명하세요.'],'L':['짝마다 다른 곳을 한 마디로 쓰세요.','내가 가장 자주 섞는 짝과 그 까닭을 쓰세요.','구별점을 넣은 낱말을 짝마다 하나씩 쓰세요.']}[u['kind']]
    b+='<h2>확인 질문<small>앞 쪽을 덮고 답하세요. 답은 도감 쪽에 있습니다.</small></h2>'+''.join(f'<p style="font-size:9pt">{i+1}. {x}</p><div class="ln s"></div>' for i,x in enumerate(q))
    B.page(pid(u,'m'),b,rtt(u),None,tabs(u,'m'))
def recall(B,u):
    o=''
    for k in u['k']:
        e,l=res(k); w=k['words'][0]
        for q in k['words']:
            if q['w'] not in JUKU and len(q['w'])>1: w=q; break
        m=re.sub(re.escape(k['c']),'<b class="q1">＿</b>',E(w['w']))
        o+=f'<div class="rc">{pics.icon(e)}<div class="q"><b>{E(k["hun"])}</b><br>{E(k["core"])}<br><span class="ja">{m}</span> <span class="jg">{w["r"]}</span> {E(w["m"])}</div><div class="gr">{"".join("<div class=c></div>" for _ in range(4))}</div></div>'
    c='t10' if len(u['k'])>8 else ''
    b=f'<h1>안 보고 쓰기<small>기억에서 꺼내기</small></h1><p class="sub">한자 쪽을 덮고 그림·뜻·낱말만 보고 쓰세요. 막히면 10초 기다린 뒤 확인하고 △ 표시를 합니다. 칸은 오늘 → 내일 → 3일 뒤 → 7일 뒤의 차례로 하나씩 씁니다.</p><div style="display:flex;justify-content:flex-end;font-size:7.6pt;color:var(--g)"><span style="width:{88 if c else 100}mm;display:grid;grid-template-columns:repeat(4,1fr);text-align:center"><span>오늘</span><span>내일</span><span>3일 뒤</span><span>7일 뒤</span></span></div><div class="{c}">{o}</div>'
    B.page(pid(u,'w'),b,rtt(u),None,tabs(u,'w'))
def sent(B,u):
    ks=u['k']; N=len(ks); b=f'<h1>문장·받아쓰기·빠르게 쓰기</h1><h2>1　읽기를 보고 한자로<small>정답은 각 한자의 예문 · 번호를 누르면 열립니다</small></h2>'
    for i,k in enumerate(ks): b+=f'<div class="sq{" t" if N>8 else ""}"><a class="no" href="#k-{k["c"]}">{i+1}</a><span>{ex(k,"ask")}</span></div>'
    n=N if N<=8 else 7
    b+=f'<h2>2　받아쓰기<small>음성 u{u["n"]:02d}.mp3 · 합성 음성 · 위 문장을 덮고 듣습니다</small></h2>'+lines(6 if N>6 else 7,'s')
    b+=f'<h2>3　빠르게 쓰기<small>틀리지 않을 때만. 위 문장에서 셋을 골라 노트 크기로 · 걸린 시간 ＿＿초 · 읽히는가 ○ △ ×</small></h2>'+lines(2 if N>8 else (3 if N>6 else 5),'s')
    B.page(pid(u,'s'),b,rtt(u),None,tabs(u,'s'))
def build(B,u):
    zukan(B,u); rmap(B,u)
    for i in range(0,len(u['k']),2): B.page(pid(u,f'k{i//2+1}'),''.join(kblock(k) for k in u['k'][i:i+2]),rtt(u),(3,' · '.join(f'{k["c"]} {k["hun"]}' for k in u['k'][i:i+2])),tabs(u,f'k{i//2+1}'))
    recall(B,u); sent(B,u)
