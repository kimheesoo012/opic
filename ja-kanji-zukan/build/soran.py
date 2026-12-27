"""상용한자 2,136자 총람: 부수 차례, 한 쪽에 8자. 획 번호, 음훈, 부품, 링크, 숙달 확인, 22mm 칸 둘"""
import sys; from base import *; import unit
from unit import KLEE
from collections import OrderedDict
T2='常用漢字 2136字 総覧'
B=Book([('목차','s-toc'),('쓰는 법','s-how'),('진행표','s-pr1'),('색인','s-ix1'),('출처','s-src')],T2)
ZU={k['c']:k for u in units.load() for k in u['k']}
def parts(c):
    # 어느 글꼴에도 없는 부품은 '나머지'로 적는다
    G=[g for g in KVG[c]['g'] if g['d']==1 and g.get('e')]; o=[]
    for g in G:
        e=g['e']
        if g.get('n') not in (None,'1') and e in o: continue
        o.append('나머지' if e in '䋣亏韯' else e)
    return '＋'.join(o) if len(o)>1 else (o[0]+'＋나머지' if len(o)==1 and o[0]!=c else '')
WD=json.load(open(f'{D}/words2136.json',encoding='utf8'))
VAR=set('牙葛僅餌遡遜衷賭謎餅')
def card(c):
    I=INFO[c]; ph={re.split(r'[V\s\d/]',g['ph'])[0] for g in KVG[c]['g'] if g.get('ph') and g.get('d')}-set('䋣亏韯'); p=parts(c)
    def f(L,n):
        o=[];z=0
        for x in L[:n]:
            z+=len(rd(x))+1-.5*rd(x).count('(')
            if z>15.5 and o: break
            o.append(rd(x))
        return '・'.join(o)+('…' if len(L)>len(o) else '')
    def wd(w,r,g):
        a=max(len(w)*4.15,len(r)*1.75); fs=7.6 if a+1.2+len(g)*1.32<41 else 6.6
        return f'<p><span class="ja">{ruby.ruby("{%s:%s}"%(w,r))}</span>'+(f' <span style="font-size:{fs}pt">{E(g)}</span>' if a+1.2+len(g)*1.32*fs/7.6<41 else '')+'</p>'
    b=BUSHU[I['rad']-1]; q=quote(c); rep=I['on'][0] if I['on'] else ''
    lk=f'<a href="https://www.kanjipedia.jp{KP[c]}">자원</a>' if c in KP else f'<a href="https://www.kanjipedia.jp/search?k={q}&kt=1&sk=leftHand">자원</a>'
    lk+=(f' · <a href="https://app.kanjialive.com/{q}">영상</a>' if c in KAL else '')+f' · <a href="https://kanjivg.tagaini.net/viewer.html?kanji={q}">획순</a> · <a href="https://www.kanshudo.com/kanji/{q}">부품</a>'
    return f'''<div class="sc" id="s-{c}">{kvg.paint(c,kvg.colors(c),"big",True,4.4)}<div class="si"><b>{E(HUN[c])}</b><span class="m">{I["sc"]}획{"*" if c in VAR else ""} · {GRADE.get(str(I["grade"]),"중학")}{" · 図鑑 "+str(ZU[c]["u"])+"단원" if c in ZU else ""}</span><div class="y">{("<i>음</i>"+f(I["on"],4)) if I["on"] else ""}{"<br>" if I["on"] and I["kun"] else ""}{("<i>훈</i>"+f(I["kun"],4)) if I["kun"] else ""}</div><div class="m">{("모양 "+E(p)) if p else "나누지 않음"}{" · 소리 "+E(next(iter(ph))) if ph else ""}</div><div class="m">{lk}</div><div class="k7">{"".join("<u></u>" for _ in range(7))}</div></div><div class="sw">{"".join(wd(*w) for w in WD[c])}</div><div class="c"></div><div class="c"></div></div>'''
def build():
    C=sorted(INFO,key=lambda c:(INFO[c]['rad'],INFO[c]['sc'],c)); assert len(C)==2136
    n=16; N=8; pgs=[]; cur=[]; first={}
    # 부수가 바뀌어도 이어서 싣되, 머리에 부수를 적는다
    for i in range(0,len(C),N): pgs.append(C[i:i+N])
    pg=lambda i:f's-p{i+1}'
    for i,g in enumerate(pgs):
        for c in g: first.setdefault(INFO[c]['rad'],(i,c))
    B.page('s-cover',f'<div style="position:absolute;left:14mm;right:14mm;top:26mm"><p style="font:700 11pt KR,JG;color:var(--b)">『日本語の漢字図鑑』 별책</p><h1 style="font:700 38pt/1.35 KL;margin-top:6mm">常用漢字<br>2136字 総覧</h1><p style="font-size:12.5pt;line-height:1.7;margin-top:6mm">부수 차례로 한 글자씩<br>획순과 음훈을 확인하고, 써 보고, 표시하는 책</p></div><div style="position:absolute;left:14mm;top:130mm;width:182mm;display:grid;grid-template-columns:repeat(8,1fr);gap:2mm">'+''.join(kvg.plain(c).replace('class="big"','class="big" style="width:100%;height:auto"') for c in '一二人入八刀力口土夕大女子山川工心手文日月木水火牛犬玉田')+'</div>',cls='cover',toc=(1,'표지'))
    L=[(r,*first[r]) for r in sorted(first)]
    rows=[f'<a href="#s-{c}" style="display:flex;font-size:8pt;line-height:4.05mm;height:4.05mm"><span class="ja" style="width:6mm;font-size:10pt">{BUSHU[r-1][0]}</span><span style="flex:1;white-space:nowrap;overflow:hidden">{E(BUSHU[r-1][2])}</span><span class="lk">{i+PRE_}</span></a>' for r,i,c in L]
    h_=57; cols=[rows[i:i+h_] for i in range(0,len(rows),h_)]
    B.page('s-toc','<h1>목차<small>부수로 찾기 · 누르면 첫 글자로 갑니다</small></h1><div class="cols4">'+''.join(f'<div>{"".join(c)}</div>' for c in cols)+'</div>','목차',(1,'목차(부수)'))
    B.page('s-how','<h1>쓰는 법</h1><p style="font-size:9.6pt;line-height:1.8">상용한자 전체를 훑고 빠진 글자를 찾는 책입니다. 처음부터 끝까지 순서대로 외우지 마세요. 본책 「日本語の漢字図鑑」에서 부품을 익힌 다음, 아는 글자는 표시만 하고 막히는 글자만 칸에 씁니다. 하루 16자(두 쪽)를 보면 134일이 걸립니다.</p><h2>한 칸을 읽는 법</h2>'+card('海')+'<table style="margin-top:3mm">'+''.join(f'<tr><td style="width:40mm"><b>{a}</b></td><td>{b}</td></tr>' for a,b in [('큰 글자','KanjiVG의 획을 번호와 함께 보인 것. 파랑이 부수입니다. 글자 전체가 부수이면 모두 파랑입니다'),('훈음','한국에서 부르는 대표 훈음'),('음·훈','상용한자표의 음훈. 자리가 되는 만큼 싣고 더 있으면 …을 붙였습니다. 괄호 안은 送り仮名, （ ）로 싼 것은 쓰임이 좁은 읽기입니다'),('모양','KanjiVG의 부품 정보로 나눈 현대 자형. 자원이 아닙니다'),('소리','KanjiVG가 소리 부분으로 표시한 부품. 표시가 없다고 소리 부분이 없는 것은 아닙니다'),('링크','자원은 漢字ペディア, 영상은 Kanji alive(있는 글자만), 획순은 KanjiVG, 부품은 Kanshudo의 그 글자 쪽'),('낱말','JMdict의 빈도 표시가 있는 낱말에서 셋까지. 읽기가 다른 것을 먼저 골랐고, 영어 풀이는 JMdict의 첫째 뜻입니다(길면 뺐습니다). 알맞은 낱말이 없으면 비웠습니다'),('작은 네모 일곱','왼쪽부터 모양 · 뜻 · 읽기 · 음훈 · 안 보고 쓰기 · 문장 · 빨리 쓰기'),('22mm 칸 둘','왼쪽은 오늘, 오른쪽은 며칠 뒤에 큰 글자를 가리고 씁니다'),('획수의 *','활자의 모양에 따라 획수를 다르게 세는 글자(牙葛僅餌遡遜衷賭謎餅). 큰 글자의 획 번호와 적힌 획수가 다를 수 있습니다')])+'</table><h2>어떤 글자부터</h2><p style="font-size:9.6pt;line-height:1.8">① 진행표에서 신문 빈도 1~500위 가운데 못 쓰는 글자, ② 본책에서 배운 부품이 들어 있는 글자, ③ 읽을 수는 있지만 쓴 적이 없는 글자의 차례를 권합니다. 부수는 KANJIDIC2의 전통 부수 번호를 따랐으므로 쓰는 사전과 다를 수 있습니다.</p>','쓰는 법',(1,'쓰는 법'))
    # 진행표: 빈도 차례 500자 + 나머지
    F=sorted(C,key=lambda c:int(INFO[c]['freq'] or 9999)); G=[F[i:i+500] for i in range(0,2136,500)]
    for j,g in enumerate(G,1):
        t=['1~500위','501~1000위','1001~1500위','1501~2000위','2001위 뒤와 순위가 없는 글자'][j-1]
        B.page(f's-pr{j}',f'<h1>진행표<small>신문 빈도 {t} · 안 보고 쓸 수 있으면 색칠하세요</small></h1><div class="pr">'+''.join(f'<a href="#s-{c}">{c}</a>' for c in g)+'</div><p style="font-size:9.4pt;margin-top:3mm">'+'　'.join(f'＿＿월 ＿＿일 ＿＿＿자' for _ in range(4))+'</p>','진행표',(1,'진행표') if j==1 else None)
    assert len(B.P)+1==PRE_,len(B.P)
    seen=set()
    for i,g in enumerate(pgs):
        rs=list(OrderedDict.fromkeys(INFO[c]['rad'] for c in g)); new=[r for r in rs if r not in seen]; seen|=set(rs)
        rt=' · '.join(BUSHU[r-1][0] for r in rs[:6])
        B.page(pg(i),'<div class="sg">'+''.join(card(c) for c in g)+'</div>',f'부수 {rt}',(1,' '.join(f'{BUSHU[r-1][0]} {BUSHU[r-1][2]}' for r in new[:5])) if new else None)
    K=sorted(C,key=lambda c:(HUN[c].split()[-1],INFO[c]['sc'],c)); O=OrderedDict()
    for c in K: O.setdefault(HUN[c].split()[-1],[]).append(c)
    rows=[f'<div class="sfx" style="padding:.25mm 0"><b style="font:700 9pt/5.2mm KR;width:6mm;color:var(--b)">{y}</b><div class="ja" style="font-size:12.4pt;line-height:1.33">'+' '.join(f'<a href="#s-{c}">{c}</a>' for c in v)+'</div></div>' for y,v in O.items()]
    est=[.65+5.85*(-(-len(v)//14)) for v in O.values()]; cols=[[]];hh=0
    for x,z in zip(rows,est):
        if hh+z>(238 if len(cols)<3 else 250): cols.append([]);hh=0
        cols[-1].append(x);hh+=z
    for i in range(0,len(cols),2): B.page(f's-ix{i//2+1}',('<h1>색인<small>한국 음의 가나다 차례</small></h1>' if not i else '')+f'<div class="cols2"><div>{"".join(cols[i])}</div><div>{"".join(cols[i+1]) if i+1<len(cols) else ""}</div></div>','색인',(1,'색인(가나다)') if not i else None)
    a=lambda u,t:f'<a class="lk" href="{u}">{t}</a>'
    B.page('s-src','<h1>출처와 이용 조건</h1><ul style="font-size:9.6pt;line-height:1.85"><li>획순과 부품 정보: '+a('https://kanjivg.tagaini.net/','KanjiVG')+' © Ulrich Apel, CC BY-SA 3.0</li><li>음훈·획수·부수·빈도: '+a('https://www.edrdg.org/wiki/index.php/KANJIDIC_Project','KANJIDIC2')+', Electronic Dictionary Research and Development Group, CC BY-SA 4.0. 음훈의 범위는 '+a('https://www.bunka.go.jp/kokugo_nihongo/sisaku/joho/joho/kijun/naikaku/kanji/','문화청 常用漢字表')+'에 맞춤</li><li>낱말과 영어 풀이: '+a('https://www.edrdg.org/jmdict/j_jmdict.html','JMdict')+', 같은 곳, CC BY-SA 4.0</li><li>한국 한자음 대조: '+a('https://github.com/libhangul/libhangul','libhangul')+', BSD. 대표 훈음은 이 책을 위해 정리한 것이며 책마다 다를 수 있음</li><li>글꼴: Klee One, Zen Kaku Gothic New, Pretendard(SIL OFL 1.1), 드문 부품 글자는 IPAゴシック(IPA Font License)</li></ul><p style="font-size:9.6pt;line-height:1.8">이 책은 CC BY-SA 4.0으로 나눕니다. 대표 훈음과 부품 분석은 사람의 감수를 받지 않았습니다. 글자마다의 유래는 싣지 않았으므로 ‘자원’ 링크에서 확인하세요. 신문 빈도는 옛 신문 자료에서 나온 것으로 지금의 빈도와 다를 수 있습니다.</p>','출처',(1,'출처와 이용 조건'))
PRE_=9
build(); open('out2.html','w',encoding='utf8').write(B.render(T2)); json.dump(B.toc(),open('toc2.json','w'),ensure_ascii=False); print(len(B.P),'pages')
