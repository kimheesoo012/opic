"""KanjiVG(CC BY-SA 3.0) 데이터로 그리는 획순·부품 도식. 획의 모양·순서·번호·부품 경계는 모두 data/kvg.json 에서 읽는다."""
import re,math
from units import KVG,INFO,D
import json
FORM=json.load(open(f'{D}/forms.json',encoding='utf8')) if __import__('os').path.exists(f'{D}/forms.json') else {}
RED='#1F6FA8'; SND='#C2701C'; INK='#1C2B36'; SKY='#6BAFD6'; DIF='#D2402B'
G='<path d="M54.5 2V107M2 54.5H107" stroke="#D5E0E8" stroke-width=".7" stroke-dasharray="2.5 2.5"/><rect x=".8" y=".8" width="107.4" height="107.4" fill="none" stroke="#B9CAD6" stroke-width="1"/>'
def ends(d):
    tk=re.findall(r'[A-Za-z]|-?\d*\.?\d+(?:e-?\d+)?',d); i=0;x=y=0;cmd='';pts=[]
    def n():
        nonlocal i; v=float(tk[i]); i+=1; return v
    c2=(0,0)
    while i<len(tk):
        if tk[i].isalpha(): cmd=tk[i]; i+=1
        r=cmd.islower(); C=cmd.upper()
        if C=='M': a,b=n(),n(); x,y=(x+a,y+b) if r else (a,b); pts.append((x,y)); cmd='l' if r else 'L'
        elif C in 'CS':
            v=[n() for _ in range(6 if C=='C' else 4)]; v=[(q+(x if k%2==0 else y)) if r else q for k,q in enumerate(v)]
            c2=(v[-4],v[-3]); x,y=v[-2],v[-1]; pts+=[c2,(x,y)]
        elif C in 'LT': a,b=n(),n(); c2=(x,y); x,y=(x+a,y+b) if r else (a,b); pts.append((x,y))
        elif C=='Q': v=[n() for _ in range(4)]; v=[(q+(x if k%2==0 else y)) if r else q for k,q in enumerate(v)]; c2=(v[0],v[1]); x,y=v[2],v[3]; pts.append((x,y))
        elif C=='Z': pass
        else: raise ValueError(cmd)
    dx,dy=x-c2[0],y-c2[1]
    if abs(dx)+abs(dy)<.5: dx,dy=x-pts[0][0],y-pts[0][1]
    return pts[0],(x,y),(dx,dy)
EQ=[set(x) for x in ('阝⻖⻏','犭⺨','辶⻌⻍','⺮竹','灬火','氵水','扌手','忄心⺗','礻示','衤衣','亻人','刂刀','月肉','艹艸','青靑','飠食','糸糹','金釒','貝','疒','冓','襄','莫','寺','反','包','方','皮','生')]
def same(a,b): return a==b or any(a in s and b in s for s in EQ)
def rng(c,el):
    """한자 c 안에서 부품 el(또는 같은 부품의 다른 꼴)이 차지하는 획 번호 집합"""
    s=set()
    for g in KVG[c]['g']:
        if g['d']==0: continue
        if any(same(x,el) for x in (g.get('e'),g.get('o')) if x): s|=set(range(g['a'],g['b']))
    return s
def radset(c):
    """KanjiVG가 부수로 표시한 획들"""
    if KVG[c]['g'][0].get('r') in('general','tradit'): return set(range(len(KVG[c]['s'])))
    g=[x for x in KVG[c]['g'] if x.get('r') in('general','tradit')and x['d']>0]
    s=set()
    if g:
        e=g[0].get('e')
        for x in g:
            if x.get('e')==e: s|=set(range(x['a'],x['b']))
    return s
def colors(c,snd=False,blue=None):
    n=len(KVG[c]['s']); R=blue if blue is not None else radset(c); return [RED if i in R else (SND if snd else INK) for i in range(n)]
def svg(c,cls,body,grid=True): return f'<svg class="{cls}" viewBox="0 0 109 109">{G if grid else ""}{body}</svg>'
def paint(c,col,cls='big',num=False,w=4.2,grid=True,only=None):
    st=KVG[c]['s']; by={}
    for i,(s,k) in enumerate(zip(st,col)):
        if only is None or i in only: by[k]=by.get(k,'')+s[0]
    o='<g fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-width="%s">'%w+''.join(f'<path d="{d}" stroke="{k}"/>' for k,d in by.items())+'</g>'
    if num: o+='<g font-family="Pretendard" font-size="8.5" fill="#8A3324" font-weight="700">'+''.join('<text x="%s" y="%s">%d</text>'%(s[2][0],s[2][1],i+1) for i,s in enumerate(st))+'</g>'
    return svg(c,cls,o,grid)
def plain(c,cls='big',w=4,col=INK,grid=True): return paint(c,[col]*len(KVG[c]['s']),cls,w=w,grid=grid)
def step(c,i,cls='stp',lo=0):
    st=[s[0] for s in KVG[c]['s']]; d=st[i]; p0,p1,(dx,dy)=ends(d); l=math.hypot(dx,dy) or 1; dx/=l; dy/=l; z=11; x,y=p1
    a=(x+dx*z*.55,y+dy*z*.55);b=(x-dx*z*.45-dy*z*.5,y-dy*z*.45+dx*z*.5);q=(x-dx*z*.45+dy*z*.5,y-dy*z*.45-dx*z*.5)
    return svg(c,cls,'<g fill="none" stroke-linecap="round" stroke-linejoin="round">'+(f'<path d="{"".join(st[lo:i])}" stroke="#8FA0AC" stroke-width="4"/>' if i>lo else '')+f'<path d="{d}" stroke="{RED}" stroke-width="5"/></g><path d="M%.1f %.1fL%.1f %.1fL%.1f %.1fZ" fill="{RED}"/>'%(*a,*b,*q)+'<circle cx="%.1f" cy="%.1f" r="4.4" fill="#fff" stroke="#D2553B" stroke-width="2.4"/>'%p0+f'<text x="5" y="16" font-size="14" fill="{RED}" font-weight="700" font-family="Pretendard">{i+1-lo}</text>')
def nst(c): return len(KVG[c]['s'])

# 글꼴에 없는 부품: KanjiVG에서 그 부품의 획만 오려 글자 크기로 그린다
import re as _re
def _bbox(d):
    t=_re.findall(r'[MmCcSsLl]|-?\d*\.?\d+',d); i=0; x=y=0; cmd=''; X=[];Y=[]
    while i<len(t):
        if t[i].isalpha(): cmd=t[i]; i+=1; continue
        n=dict(M=2,L=2,C=6,S=4)[cmd.upper()]; v=list(map(float,t[i:i+n])); i+=n
        if cmd.islower(): v=[a+(x if j%2==0 else y) for j,a in enumerate(v)]
        X+=v[-2:-1]; Y+=v[-1:]; 
        if n>2: X.append((v[-4]+v[-2])/2); Y.append((v[-3]+v[-1])/2)
        x,y=v[-2:]
        if cmd=='M': cmd='L'
        if cmd=='m': cmd='l'
    return min(X),min(Y),max(X),max(Y)
_G={}; PART={'𠛪':('契',range(6)),'𠳋':('遣',range(10)),'釒':('銀',range(8))}
def glyph(ch):
    if ch in _G: return _G[ch]
    best=None
    for c,k in KVG.items():
        for g in k['g']:
            if g.get('e')==ch and not g.get('n') and not (g.get('v') and best):
                n=g['b']-g['a']; bb=[_bbox(k['s'][i][0]) for i in range(g['a'],g['b'])]; b=(min(q[0] for q in bb),min(q[1] for q in bb),max(q[2] for q in bb),max(q[3] for q in bb)); w,h_=b[2]-b[0],b[3]-b[1]; sc=(abs((w or 1)/(h_ or 1)-1))
                if best is None or sc<best[0]: best=(sc,c,g,b)
    if best is None:   # 획이 나뉘어 적힌 부품은 합쳐서, 이름이 없는 부품은 아는 글자에서 오린다
        P=PART.get(ch) or next(((c,sorted({i for g in k['g'] if g.get('e')==ch for i in range(g['a'],g['b'])})) for c,k in KVG.items() if any(g.get('e')==ch for g in k['g'])),None)
        if not P: _G[ch]=None; return None
        c,ii=P; bb=[_bbox(KVG[c]['s'][i][0]) for i in ii]; b=(min(q[0] for q in bb),min(q[1] for q in bb),max(q[2] for q in bb),max(q[3] for q in bb))
    else: _,c,g,b=best; ii=range(g['a'],g['b'])
     
    m=max(b[2]-b[0],b[3]-b[1])*1.16; cx,cy=(b[0]+b[2])/2,(b[1]+b[3])/2
    _G[ch]=f'<svg class="gx" style="stroke-width:{m*.055:.1f}" viewBox="{cx-m/2:.1f} {cy-m/2:.1f} {m:.1f} {m:.1f}">'+''.join(f'<path d="{KVG[c]["s"][i][0]}"/>' for i in ii)+'</svg>'
    return _G[ch]
