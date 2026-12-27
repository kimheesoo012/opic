"""기억용 그림. OpenMoji(CC BY-SA 4.0) 선그림과 Kanji alive 부수 그림(CC BY 4.0)을 교재 색으로 바꾸어 쓴다."""
import os,re,shutil,json
V=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','vendor')
OM=os.environ.get('OPENMOJI',''); KA=os.environ.get('KANJIALIVE',''); _hex=None; USED={}; KEEP={}
def split(p):
    m=re.match(r'([^가-힣ㄱ-ㅎA-Za-z(]+)(.*)',p); return m[1].strip(),m[2].strip()
def code(e):
    global _hex
    if _hex is None:
        if OM: _hex={o['emoji'].replace('\ufe0f',''):o['hexcode'] for o in json.load(open(f'{OM}/data/openmoji.json'))}
        else: _hex=json.load(open(f'{V}/openmoji/index.json'))
    x=_hex[e.replace('\ufe0f','')]; KEEP[e.replace('\ufe0f','')]=x; return x
def mark(e):
    c=code(e); f=f'{V}/openmoji/{c}.svg'
    if not os.path.exists(f): shutil.copy(f'{OM}/black/svg/{c}.svg',f)
    USED[c]=f; return c
def icon(e,cls='ic',col=None):
    c=mark(e); return f'<svg class="{cls}" viewBox="0 0 72 72"{f" style=color:{col}" if col else ""}><use href="#om{c}"/></svg>'
def defs():
    o=[]
    for c,f in USED.items():
        s=open(f,encoding='utf8').read(); s=re.search(r'<svg[^>]*>(.*)</svg>',s,re.S)[1]
        s=re.sub(r'<!--.*?-->','',s,flags=re.S); s=re.sub(r'\sid="[^"]*"','',s); s=re.sub(r'#0{3,6}\b|black\b','currentColor',s); s=re.sub(r'\s+',' ',s).replace('> <','><')
        o.append(f'<symbol id="om{c}" viewBox="0 0 72 72">{s}</symbol>')
    json.dump(KEEP|( json.load(open(f'{V}/openmoji/index.json')) if os.path.exists(f'{V}/openmoji/index.json') else {}),open(f'{V}/openmoji/index.json','w'),ensure_ascii=False)
    return '<svg style="position:absolute;width:0;height:0">'+''.join(o)+'</svg>'
def rad(name,i,cls='ra'):
    """Kanji alive 부수 그림 0=그림 1=옛 모양을 본뜬 그림 2=지금 글자"""
    f=f'{V}/kanjialive/{name}{i}.svg'
    if not os.path.exists(f): shutil.copy(f'{KA}/{name}{i}.svg',f)
    s=open(f,encoding='utf8').read(); vb=re.search(r'viewBox="([^"]+)"',s)[1]; b=re.search(r'</metadata>(.*)</svg>',s,re.S)
    b=b[1] if b else re.search(r'<svg[^>]*>(.*)</svg>',s,re.S)[1]; b=re.sub(r'\s+',' ',b).replace('#000000','currentColor'); return f'<svg class="{cls}" viewBox="{vb}">{b}</svg>'
