"""사전 데이터 조회. 처음 한 번 원본(KANJIDIC2/JMdict/常用漢字表/Kanjium/libhangul)에서 뽑아 data/cache.json 에 저장한다."""
import json, os, re, sqlite3
R=os.path.join(os.path.dirname(__file__),'..'); CP=f'{R}/data/cache.json'
C=json.load(open(CP)) if os.path.exists(CP) else dict(k={},w={},a={})
SRC=os.environ.get('DICT_SRC',''); _db=None; _acc=None; _joyo=None; _han=None
def db():
    global _db
    if _db is None:
        import jamdict_data; _db=sqlite3.connect(jamdict_data.JAMDICT_DB_PATH)
    return _db
def h(s): return ''.join(chr(ord(c)-96) if 'ァ'<=c<='ヶ' else c for c in s)
def kanji(c):
    global _joyo,_han
    if c in C['k']: return C['k'][c]
    if _joyo is None:
        _joyo={};_han={}
        for l in open(f'{SRC}/joyo2010.txt',encoding='utf8'):
            if l[0]!='#':
                f=l.rstrip('\n').split('\t'); _joyo[f[0]]=f
        for l in open(f'{SRC}/hanja.txt',encoding='utf8'):
            f=l.strip().split(':')
            if len(f)==3 and len(f[1])==1: _han.setdefault(f[1],[]).append([f[0],f[2]])
    cu=db().cursor(); r=cu.execute('select ID,stroke_count,grade,freq,jlpt from character where literal=?',(c,)).fetchone()
    rad=cu.execute("select value from radical where cid=? and rad_type='classical'",(r[0],)).fetchone()
    gid=[x[0] for x in cu.execute('select ID from rm_group where cid=?',(r[0],))]
    rd=[];
    for g in gid: rd+=cu.execute('select r_type,value from reading where gid=?',(g,)).fetchall()
    j=_joyo.get(c); old=(j[1] if j else '')
    y=[x for x in (j[5] if j else '').split('、') if x]
    on=[x for x in y if 'ァ'<=re.sub('[（）]','',x)[0]<='ヶ']; kun=[x for x in y if x not in on]
    d=dict(sc=r[1],grade=r[2],freq=r[3],rad=int(rad[0]),on=on,kun=kun,old=old,
        on2=[v for t,v in rd if t=='ja_on' and v not in [re.sub('[（）]','',x) for x in on]],
        kun2=[v for t,v in rd if t=='ja_kun' and h(v).replace('.','-').strip('-') not in [re.sub('[（）]','',x) for x in kun]],
        ko=[v for t,v in rd if t=='korean_h'],han=_han.get(c,[])+(_han.get(old,[]) if old else []))
    C['k'][c]=d; return d
def word(kj,rd):
    """JMdict에 (표기, 읽기) 쌍이 있는지와 신문 빈도 구간(nfXX), ichi1/news1 여부"""
    key=f'{kj}|{rd}'
    if key in C['w']: return C['w'][key]
    cu=db().cursor(); out=dict(ok=False,pri=[])
    if re.search('[一-鿿々]',kj): ids=cu.execute('select distinct k.idseq,k.ID from Kanji k where k.text=?',(kj,)).fetchall()
    else: ids=[(i,None) for i,in cu.execute('select distinct idseq from Kana where text=?',(kj,))]
    for i,kid in ids:
        ks=cu.execute('select ID,text from Kana where idseq=?',(i,)).fetchall()
        m=[a for a,t in ks if h(t)==h(rd)]
        if m:
            out['ok']=True
            if kid: out['pri']+=[x for x, in cu.execute('select text from KJP where kid=?',(kid,))]
            for a in m: out['pri']+=[x for x, in cu.execute('select text from KNP where kid=?',(a,))]
    out['pri']=sorted(set(out['pri'])); C['w'][key]=out; return out
def accent(kj,rd):
    global _acc
    key=f'{kj}|{rd}'
    if key in C['a']: return C['a'][key]
    if _acc is None:
        _acc={}
        for l in open(f'{SRC}/accents.txt',encoding='utf8'):
            f=l.rstrip('\n').split('\t')
            if len(f)==3: _acc[(f[0],h(f[1]) or h(f[0]))]=f[2]
    C['a'][key]=_acc.get((kj,h(rd)),''); return C['a'][key]
def save(): json.dump(C,open(CP,'w'),ensure_ascii=False,sort_keys=True,separators=(',',':'))
RAD={}
def radical(n):
    return RADN.get(n,('?','?'))
# 강희부수 번호 → (형태, 일본어 부수명). 형태는 유니코드 강희부수 블록에서 계산
import unicodedata
def radform(n): return unicodedata.normalize('NFKC',chr(0x2F00+n-1))
