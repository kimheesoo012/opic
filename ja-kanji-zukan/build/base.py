import re,html,json,os,random
import units,kvg,pics,ruby,dicts
from units import INFO,KVG,h,D
R=ruby.ruby; P=ruby.plain; E=html.escape
HUN=json.load(open(f'{D}/hunum.json',encoding='utf8'))
GRADE={str(i):f'초등 {i}학년' for i in range(1,7)}
TITLE='日本語の漢字図鑑'
def rich(t): return re.sub(r'`([^`]+)`',r'<span class="ja">\1</span>',E(t))
from fontTools.ttLib import TTFont
HAVE=set(); LOST=set(); IPA=set(map(chr,TTFont('/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf').getBestCmap())) if os.path.exists('/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf') else set()
for f_ in ('KleeOne-Regular','ZenKakuGothicNew-Regular','Pretendard-Regular','ZenOldMincho-Regular'): HAVE|=set(map(chr,TTFont(f'F/{f_}.ttf').getBestCmap()))
class Book:
    def __init__(s,nav,foot): s.P=[]; s.nav=nav; s.foot=foot
    def page(s,id,body,rt='',toc=None,tabs='',cls=''): s.P.append(dict(id=id,body=body,rt=rt,toc=toc,tabs=tabs,cls=cls)); return id
    def render(s,title):
        n={p['id']:i+1 for i,p in enumerate(s.P)}; assert len(n)==len(s.P),[p['id'] for p in s.P if [q['id'] for q in s.P].count(p['id'])>1]
        s.no=n; o=[]
        for i,p in enumerate(s.P):
            c='cover' in p['cls']
            hd='' if c else '<div class="hd">'+''.join(f'<a href="#{b}">{a}</a>' for a,b in s.nav if b in n)+f'<span class="rt">{p["rt"]}</span></div>'
            pv=s.P[i-1]['id'] if i else None; nx=s.P[i+1]['id'] if i+1<len(s.P) else None
            ft='' if c else '<div class="ft">'+(f'<a href="#{pv}">← 이전</a>' if pv else '<span></span>')+f'<span>{s.foot}　{i+1}</span>'+(f'<a href="#{nx}">다음 →</a>' if nx else '<span></span>')+'</div>'
            o.append(f'<section class="page {p["cls"]}" id="{p["id"]}">{hd}{p["tabs"]}{p["body"]}{ft}</section>')
        t='\n'.join(o); ids=set(re.findall(r'\sid="([^"]+)"',t))
        def pg(m):
            k=m[1]
            if k in n: return str(n[k])
            for i,p in enumerate(s.P):
                if f'id="{k}"' in p['body']: return str(i+1)
            raise KeyError(k)
        t=re.sub(r'@@([^@]+)@@',pg,t)
        bad=set(re.findall(r'href="#([^"]+)"',t))-ids-set(re.findall(r'id="(om[^"]+)"',pics.defs()))
        if bad: print('MISSING',sorted(bad)[:20]); assert os.environ.get('DRAFT'),bad
        def fam(m):
            v=m[1].split(','); return 'font-family:'+','.join(v+[x for x in ('KR','JG','KL','MC') if x not in v]+['IPAGothic'])
        def sub(m):
            o=''
            for ch in m[0]:
                g=kvg.glyph(ch) if ord(ch)>0x2E7F and ch not in HAVE else None
                if ord(ch)>0x2E7F and ch not in HAVE and not g: LOST.add(ch)
                o+=g or (f'<bdi style="font-family:IPAGothic;font-weight:400">{ch}</bdi>' if ch in LOST else ch)
            return o
        t=re.sub(r'(?<=>)[^<]+',sub,t)
        if LOST: print('IPAGothic으로 싣는 글자',LOST&IPA,'없는 글자',LOST-IPA)
        t='<!doctype html><html lang="ko"><meta charset="utf-8"><title>'+title+'</title><style>'+open('style.css',encoding='utf8').read()+'</style><body>'+pics.defs()+t
        return re.sub(r'(?<!@font-face{)font-family:([A-Za-z]+(?:,[A-Za-z]+)*)',fam,t)
    def toc(s): return [[p['toc'][0],p['toc'][1],i+1] for i,p in enumerate(s.P) if p['toc']]
# ---- 읽기 분석: 낱말을 상용 음훈으로 나누고 연탁·촉음화·반탁음을 표시
V=dict(zip('かきくけこさしすせそたちつてとはひふへほ','がぎぐげござじずぜぞだぢづでどばびぶべぼ')); S=dict(zip('はひふへほ','ぱぴぷぺぽ'))
JUKU={'時計','眼鏡','迷子','裸足','紅葉狩り','博士','時計の針','素晴らしい'}
def forms(c):
    I=INFO.get(c); o=[]
    if not I: return o
    for k,L in (('on',I['on']),('kun',I['kun'])):
        for x in L:
            y=h(re.sub('[（）]','',x)); st=y.split('-')[0]; full=y.replace('-','')
            b=[st]+([full,full[:-1]] if k=='kun' and '-' in y else [])
            for z in b:
                if not z: continue
                o.append((z,'',x))
                if z[0] in V: o.append((V[z[0]]+z[1:],'연탁' ,x))
                if z[0] in S: o.append((S[z[0]]+z[1:],'반탁음',x))
                if k=='on' and len(z)>1 and z[-1] in 'つくきち': o.append((z[:-1]+'っ','촉음화',x))
    return o
def seg(w,r,prev=None):
    if not w: return [] if not r else None
    c=w[0]
    if c=='々' and prev: src=prev
    elif not re.match('[一-鿿]',c):
        if r[:1]!=h(c): return None
        t=seg(w[1:],r[1:],prev); return None if t is None else [(c,c,'','')]+t
    else: src=c
    best=None
    for z,tag,x in sorted(forms(src),key=lambda a:(a[1]!='',-len(a[0]))):
        if r.startswith(z):
            t=seg(w[1:],r[len(z):],src)
            if t is not None and (best is None or sum(bool(q[2]) for q in t)+bool(tag)<sum(bool(q[2]) for q in best)): best=[(c,z,tag,x)]+t
    return best
def winfo(w,r,c):
    """(표시 태그, 사용된 표 음훈)"""
    if w in JUKU: return '숙자훈',None
    s=seg(w,h(r))
    if s is None: return '',None
    for a,z,tag,x in s:
        if a==c: return tag,x
    return '',None
def rd(x):
    a=x.split('-'); return a[0]+(f'({a[1]})' if len(a)>1 else '')
def readings(k):
    c=k['c']; I=INFO[c]; used={winfo(w['w'],w['r'],c)[1] for w in k.get('words',[])}
    def f(L): return '・'.join((f'<b>{rd(x)}</b>' if x in used else f'<s>{rd(x)}</s>') for x in L)
    o=''
    if I['on']: o+=f'<i>음</i>{f(I["on"])}　'
    if I['kun']: o+=f'<i>훈</i>{f(I["kun"])}'
    return o or '—'
def rform(n): return dict((i+1,x) for i,x in enumerate(BUSHU))[n]
BUSHU=[]
for x in open(f'{D}/bushu.txt',encoding='utf8').read().strip().split(';'):
    m=re.match(r'\d+(.)\|(.+)\|(.+)',x); BUSHU.append((m[1],m[2],m[3]))
KP=json.load(open(f'{D}/kanjipedia.json')) if os.path.exists(f'{D}/kanjipedia.json') else {}
KAL=set(json.load(open(f'{D}/kanjialive.json'))) if os.path.exists(f'{D}/kanjialive.json') else set()
from urllib.parse import quote
def links(c):
    a=[]
    a.append((f'https://www.kanjipedia.jp{KP[c]}' if KP.get(c) else f'https://www.kanjipedia.jp/search?k={quote(c)}&kt=1&sk=leftHand','漢字ペディア(자원)'))
    if c in KAL: a.append((f'https://app.kanjialive.com/{quote(c)}','Kanji alive(영상·음성)'))
    a.append((f'https://kanjivg.tagaini.net/viewer.html?kanji={quote(c)}','KanjiVG'))
    a.append((f'https://www.kanshudo.com/kanji/{quote(c)}','Kanshudo(부품)'))
    a.append(('https://www.google.com/search?q='+quote(f'site:nihongokanji.com 「{c}」'),'nihongokanji 찾기'))
    return ' · '.join(f'<a href="{u}">{t}</a>' for u,t in a)
WIDE=[]
def ex(k,mode='show'):
    """예문. show=후리가나+목표 글자 강조 / ask=목표 낱말을 읽기로 바꾸고 빈칸"""
    s=k['ex']; p=re.sub(r'[\[\]]','',s); rng=[]; i=0; st=None
    for ch in s:
        if ch=='[': st=i
        elif ch==']': rng.append((st,i))
        else: i+=1
    o='';pos=0
    for a,b in ruby.segs(p):
        s0,s1=pos,pos+len(a); pos=s1; hit=[r for r in rng if s0>=r[0] and s1<=r[1]]; part=[r for r in rng if not(s1<=r[0] or s0>=r[1])]
        if part and not hit:
            if b is None:   # 가나가 섞인 조각: 잘라서 처리
                for j,ch in enumerate(a):
                    o+=cell(ch,None,any(r[0]<=s0+j<r[1] for r in rng),mode)
                continue
            hit=part; WIDE.append((k['c'],a,b,s))
        o+=cell(a,b,bool(hit),mode)
    return o
def cell(a,b,on,mode):
    rb=f'<ruby>{E(a)}<rt>{b}</rt></ruby>' if b else E(a)
    if not on: return rb
    if mode=='show': return f'<b>{rb}</b>'
    if b is None: return rb
    return f'<span class="t"><span>{"<span class=hako></span>"*len(a)}</span><small>{b}</small></span>'
def snd(k): return '소리' in k['role']
def kbig(k,cls='big',num=True,w=4.2): return kvg.paint(k['c'],kvg.colors(k['c'],snd(k)),cls,num,w)
def cells(L,n,cls=''): return ''.join(f'<div class="c {cls} {"m" if d else ""}"><span class="{f}">{c}</span></div>' for c,f,d in L)+f'<div class="c {cls}"></div>'*(n-len(L))
def lines(n,c=''): return f'<div class="ln {c}"></div>'*n
