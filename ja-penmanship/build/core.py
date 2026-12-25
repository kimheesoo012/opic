import re, html, os, glob, sys, json
import kvg, ruby, dicts
R=ruby.ruby; P=ruby.plain; E=html.escape
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
PAGES=[]   # dict(id,html,sec,rt,toc)
def rich(t):
    """한국어 설명문: `일본어` 표시는 견본 서체로"""
    t=E(t); return re.sub(r'`([^`]+)`',r'<span class="ja">\1</span>',t)
NAV=[('目次','toc'),('基礎','f-guide'),('30日','plan'),('復習','rev1'),('長文','long1'),('様式','form1'),('索引','ix-k')]
def page(id,body,rt='',toc=None,tabs='',cls=''):
    PAGES.append(dict(id=id,body=body,rt=rt,toc=toc,tabs=tabs,cls=cls)); return id
def render():
    n={p['id']:i+1 for i,p in enumerate(PAGES)}; assert len(n)==len(PAGES),[p['id'] for p in PAGES if [q['id'] for q in PAGES].count(p['id'])>1]
    o=[]
    for i,p in enumerate(PAGES):
        hd='' if p['cls']=='cover' else '<div class="hd">'+''.join(f'<a href="#{b}">{a}</a>' for a,b in NAV if b in n)+f'<span class="rt">{p["rt"]}</span></div>'
        pv=PAGES[i-1]['id'] if i else None; nx=PAGES[i+1]['id'] if i+1<len(PAGES) else None
        ft='' if p['cls']=='cover' else '<div class="ft">'+(f'<a href="#{pv}">← 이전</a>' if pv else '<span></span>')+f'<span>日本語の手習い　{i+1}</span>'+(f'<a href="#{nx}">다음 →</a>' if nx else '<span></span>')+'</div>'
        o.append(f'<section class="page {p["cls"]}" id="{p["id"]}">{hd}{p["tabs"]}{p["body"]}{ft}</section>')
    s='\n'.join(o)
    s=re.sub(r'@@([\w-]+)@@',lambda m:str(n[m[1]]),s)
    bad=set(re.findall(r'href="#([\w-]+)"',s))-set(n); print('MISSING',bad) if os.environ.get('DRAFT') else None; assert os.environ.get('DRAFT') or not bad,bad
    return '<!doctype html><html lang="ko"><meta charset="utf-8"><title>日本語の手習い — 손글씨로 익히는 일본어 30일</title><style>'+open('style.css',encoding='utf8').read()+'</style><body>'+s
def cells(chs,cols=8,cls='',n=None):
    """chs: (글자, 서체클래스, 진한지) 목록; n칸까지 빈칸"""
    o=[]
    for x in chs: o.append(f'<div class="c {cls} {"m" if x[2] else ""}">{x[0] if x[0][:1]=="<" else f"<span class={x[1]}>{x[0]}</span>"}</div>')
    o+= [f'<div class="c {cls}"></div>']*((n or cols)-len(chs)); return ''.join(o)
def lines(n,c=''): return f'<div class="ln {c}"></div>'*n
def wrap(t,w,font='jj'):
    """실용체 폭(가나 .89) 기준으로 줄 나누기 + 행두 금칙"""
    out=[];cur='';cw=0
    for ch in t:
        k=1.0
        if 'ぁ'<=ch<='ヾ' and ch!='・': k=.89 if font=='jj' else (.92 if font=='v' else 1)
        if cw+k>w and ch not in '、。」』）ーっゃゅょ': out.append(cur);cur='';cw=0
        cur+=ch;cw+=k
    if cur: out.append(cur)
    return out
def pitch(rd,a):
    """Kanjium 악센트 번호 → 높낮이 선"""
    if not re.fullmatch(r'\d+(,\d+)*',a or ''): return ''
    n=int(a.split(',')[0]); mora=re.findall(r'.[ゃゅょぁぃぅぇぉャュョ]?',rd); o=''
    for i,m in enumerate(mora,1):
        hi=(i==1 and n==1) or (i>1 and (n==0 or i<=n)); o+=f'<i{" class=d" if i==n else ""}>{m}</i>' if hi else m
    return f'<span class="acc">{o}<small> [{a}]</small></span>'
def align(w,rd):
    """표기와 전체 읽기를 {한자:읽기} 표시로 바꾼다"""
    ps=re.findall('[一-鿿々]+|[^一-鿿々]+',w); m=re.fullmatch(''.join('(.+?)' if re.match('[一-鿿々]',p) else re.escape(p) for p in ps),rd); assert m,(w,rd)
    g=iter(m.groups()); return ''.join('{%s:%s}'%(p,next(g)) if re.match('[一-鿿々]',p) else p for p in ps)
def related():
    """data/related.txt → [[(표시용 표기, 단어, 읽기, 뜻, 사전에 있어야 하는가)]]"""
    o=[]
    for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../data/related.txt'),encoding='utf8'):
        if l[0]=='#' or not l.strip(): continue
        n,b=l.strip().split('|'); assert int(n)==len(o)+1,l; r=[]
        for x in b.split(';'):
            a,m=x.split('=',1); chk=a[0]!='*'; w,_,rd=a.lstrip('*').partition('/'); r.append((align(w,rd) if rd else w,w,rd or w,m,chk))
        o.append(r)
    return o
def parse(files):
    days=[]
    for f in files:
        for ln,l in enumerate(open(f,encoding='utf8'),1):
            l=l.rstrip('\n')
            if not l.strip() or l[0]=='#': continue
            if l[0]=='@':
                a=l[1:].split('|'); days.append(dict(n=int(a[0]),topic=a[1],title=a[2],tko=a[3],kind=a[4],src=a[5],file=a[6] if len(a)>6 else '',K=[],V=[],G=[])); continue
            k,v=l[0],l[2:]; d=days[-1]
            if k in 'KVG':
                a=v.split('|'); want={'K':9,'V':14,'G':12}[k]; assert len(a)==want,(f,ln,len(a),want,l[:60]); d[k].append(a)
            else: d[k]=v
    rel=iter(related())
    for d in days: d['REL']=[next(rel) for _ in d['V']]
    return days
