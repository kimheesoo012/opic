"""KanjiVG 획순 데이터 → 벡터 도식. 획의 모양·순서·번호는 모두 KanjiVG 원본에서 읽는다."""
import re, json, os
import xml.etree.ElementTree as ET
K='{http://kanjivg.tagaini.net}'; S='{http://www.w3.org/2000/svg}'
DIR=os.path.join(os.path.dirname(__file__),'..','vendor','kanjivg')
HANE=set('㇚㇆㇟㇂㇃㇁㇈㇅㇙㇉㇖㇇㇌')
def load(ch):
    s=open(f'{DIR}/{ord(ch):05x}.svg',encoding='utf8').read()
    s=re.sub(r'<!DOCTYPE.*?\]>','',s,flags=re.S)
    s=re.sub(r'\sxmlns:kvg="[^"]*"','',s); s=s.replace('<svg ','<svg xmlns:kvg="http://kanjivg.tagaini.net" ',1)
    r=ET.fromstring(s); gs=r.findall(S+'g'); strokes=[]; 
    top=gs[0].find(S+'g')
    parts=[]
    def walk(g,part):
        for c in g:
            if c.tag==S+'g': walk(c,part)
            elif c.tag==S+'path': strokes.append(dict(d=c.get('d'),t=c.get(K+'type') or '',part=part))
    # 최상위 부품(좌우·상하·둘러싸기)
    pos=[]
    def topwalk(g,depth=0):
        kids=list(g); sub=[c for c in kids if c.tag==S+'g']
        P=[c.get(K+'position') for c in sub]
        if len(kids)==1 and sub: return topwalk(sub[0],depth+1)
        i=0
        for c in kids:
            if c.tag==S+'g':
                pos.append((c.get(K+'element') or '',c.get(K+'position') or '')); walk(c,len(pos)-1)
            else: strokes.append(dict(d=c.get('d'),t=c.get(K+'type') or '',part=-1))
    topwalk(top)
    nums=[]
    for t in gs[1].iter(S+'text'):
        m=[float(x) for x in re.findall(r'-?[\d.]+',t.get('transform'))]; nums.append((m[4],m[5]))
    for s_,n in zip(strokes,nums): s_['n']=n
    for s_ in strokes: s_['p0'],s_['p1'],s_['dir']=ends(s_['d'])
    return dict(ch=ch,strokes=strokes,parts=pos)
def ends(d):
    tk=re.findall(r'[A-Za-z]|-?\d*\.?\d+(?:e-?\d+)?',d); i=0;x=y=0;cmd='';pts=[]
    def n():
        nonlocal i; v=float(tk[i]); i+=1; return v
    c2=(0,0)
    while i<len(tk):
        if tk[i].isalpha(): cmd=tk[i]; i+=1
        r=cmd.islower(); C=cmd.upper()
        if C=='M':
            a,b=n(),n(); x,y=(x+a,y+b) if r else (a,b); pts.append((x,y)); cmd='l' if r else 'L'
        elif C in 'CS':
            v=[n() for _ in range(6 if C=='C' else 4)]
            v=[(q+(x if k%2==0 else y)) if r else q for k,q in enumerate(v)]
            c2=(v[-4],v[-3]); px,py=x,y; x,y=v[-2],v[-1]; pts+= [c2,(x,y)]; prev=(px,py)
        elif C in 'LT':
            a,b=n(),n(); c2=(x,y); x,y=(x+a,y+b) if r else (a,b); pts.append((x,y))
        elif C=='Q':
            v=[n() for _ in range(4)]; v=[(q+(x if k%2==0 else y)) if r else q for k,q in enumerate(v)]
            c2=(v[0],v[1]); x,y=v[2],v[3]; pts.append((x,y))
        elif C=='Z': pass
        else: raise ValueError(cmd)
    dx,dy=x-c2[0],y-c2[1]
    if abs(dx)+abs(dy)<.5: dx,dy=x-pts[0][0],y-pts[0][1]
    return pts[0],(x,y),(dx,dy)
def fin(t):
    t=(t or '').split('/')[0]
    c=t[:1]
    if c in ('㇏',): return '右はらい'
    if c in ('㇒',): return '左はらい'
    if c in HANE: return 'はね'
    return 'とめ'
def structure(k):
    P=[p for _,p in k['parts']]
    if any(p in('kamae','nyo','nyoc','tare','tarec','kamaec') or p.startswith(('kamae','nyo','tare')) for p in P):
        t=[p for p in P if p.startswith(('kamae','nyo','tare'))][0]
        return {'k':'둘러싸는 구조 · かまえ','n':'왼쪽·아래를 받치는 구조 · にょう','t':'위·왼쪽을 덮는 구조 · たれ'}[t[0]]
    if 'left' in P and 'right' in P: return '좌우 구조'
    if 'top' in P and 'bottom' in P: return '상하 구조'
    return '단독 구조'
def _arrow(s,sz=7,col='#1F6FA8'):
    import math
    x,y=s['p1'];dx,dy=s['dir'];l=math.hypot(dx,dy) or 1;dx/=l;dy/=l
    a=(x+dx*sz*.55,y+dy*sz*.55);b=(x-dx*sz*.45-dy*sz*.5,y-dy*sz*.45+dx*sz*.5);c=(x-dx*sz*.45+dy*sz*.5,y-dy*sz*.45-dx*sz*.5)
    return '<path d="M%.1f %.1fL%.1f %.1fL%.1f %.1fZ" fill="%s"/>'%(*a,*b,*c,col)
G='<path d="M54.5 2V107M2 54.5H107" stroke="#D5E0E8" stroke-width=".7" stroke-dasharray="2.5 2.5"/><rect x=".8" y=".8" width="107.4" height="107.4" fill="none" stroke="#B9CAD6" stroke-width="1"/>'
def step(k,i,cls='stp'):
    st=k['strokes'];o=[f'<svg class="{cls}" viewBox="0 0 109 109">',G,'<g fill="none" stroke-linecap="round" stroke-linejoin="round">']
    if i: o.append('<path d="%s" stroke="#8FA0AC" stroke-width="4"/>'%''.join(s['d'] for s in st[:i]))
    s=st[i];o.append(f'<path d="{s["d"]}" stroke="#1F6FA8" stroke-width="5"/></g>')
    o.append(_arrow(s,11));o.append('<circle cx="%.1f" cy="%.1f" r="4.4" fill="#fff" stroke="#D2553B" stroke-width="2.4"/>'%s['p0'])
    o.append(f'<text x="5" y="16" font-size="14" fill="#1F6FA8" font-weight="700" font-family="Pretendard">{i+1}</text></svg>');return ''.join(o)
PC=['#1C2B36','#1F6FA8','#6B7F8C','#3E8FB0','#1C2B36']
def big(k,cls='big'):
    o=[f'<svg class="{cls}" viewBox="0 0 109 109">',G,'<g fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-width="4">']
    for s in k['strokes']: o.append(f'<path d="{s["d"]}" stroke="{PC[max(0,s["part"])%4]}"/>')
    o.append('</g><g font-family="Pretendard" font-size="8.5" fill="#D2553B" font-weight="700">')
    for i,s in enumerate(k['strokes']): o.append('<text x="%.1f" y="%.1f">%d</text>'%(*s['n'],i+1))
    return ''.join(o)+'</g></svg>'
def flow(k,cls='big'):
    """筆脈: 획의 끝 → 다음 획의 시작 사이의 '떠서 이동하는 길'을 점선으로 표시(데이터의 끝점·시작점을 직선으로 연결)."""
    st=k['strokes'];o=[f'<svg class="{cls}" viewBox="0 0 109 109">',G,'<g fill="none" stroke-linecap="round">','<path d="%s" stroke="#33434F" stroke-width="3.4"/>'%''.join(s['d'] for s in st)]
    for a,b in zip(st,st[1:]): o.append('<path d="M%.1f %.1fL%.1f %.1f" stroke="#D2553B" stroke-width="1.1" stroke-dasharray="2.4 2"/>'%(*a['p1'],*b['p0']))
    return ''.join(o)+'</g></svg>'
def hi(k,i,cls='big'):
    """획순 퀴즈: i번째 획만 강조"""
    st=k['strokes'];return f'<svg class="{cls}" viewBox="0 0 109 109">{G}<g fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-width="4.5"><path d="{"".join(s["d"] for j,s in enumerate(st) if j!=i)}" stroke="#A9B7C1"/><path d="{st[i]["d"]}" stroke="#1F6FA8" stroke-width="5.5"/></g></svg>'
def plain(k,cls='big'):
    return f'<svg class="{cls}" viewBox="0 0 109 109">{G}<path d="{"".join(s["d"] for s in k["strokes"])}" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke="#1C2B36" stroke-width="4"/></svg>'
