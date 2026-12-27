"""JMdict의 빈도 표시로 상용한자마다 자주 쓰이는 낱말 셋을 뽑아 data/words2136.json에 저장 (jamdict 필요)"""
from base import *; import sqlite3,jamdict_data
db=sqlite3.connect(jamdict_data.JAMDICT_DB_PATH); q=lambda s,*a:db.execute(s,a).fetchall()
from collections import defaultdict
pr=defaultdict(set); [pr[i].add(t) for i,t in q('select kid,text from KJP')]
kp=defaultdict(set); [kp[i].add(t) for i,t in q('select kid,text from KNP')]
kana=defaultdict(list); [kana[s].append((i,t)) for i,s,t,n in q('select ID,idseq,text,nokanji from Kana') if not n]
sense={}; [sense.setdefault(s,i) for i,s in q('select ID,idseq from Sense order by ID')]
gl=defaultdict(list); [gl[s].append(t) for s,t in q("select sid,text from SenseGloss where lang='eng'")]
bad={s for s,t in q('select sid,text from misc') if re.search('obsolete|archa|vulgar|derog|rare|slang|historical|X-rated|coarse',t) }
uk={s for s,t in q('select sid,text from misc') if 'usually written using kana' in t}
W=defaultdict(list); seen=set()
for kid,seq,t in q('select ID,idseq,text from Kanji'):
    P=pr.get(kid)
    if not P or not re.search('[一-鿿]',t) or not re.fullmatch('[一-鿿々ぁ-ん]+',t) or len(t)>5: continue
    if any(c not in INFO for c in re.findall('[一-鿿]',t)): continue
    s=sense.get(seq)
    if s in bad or not gl[s]: continue
    nf=min([int(x[2:]) for x in P if x[:2]=='nf'],default=30)-(8 if 'ichi1' in P else 0)+(12 if s in uk else 0)
    r=next((x for i,x in kana[seq] if kp.get(i,set())&P),None)
    if not r or (t,r) in seen: continue
    seen.add((t,r)); g=re.sub(r' ?\([^)]*\)','',gl[s][0]).strip()
    if len(g)>26 or not g: continue
    sg=None if t in JUKU else seg(t,h(r))
    for c in set(re.findall('[一-鿿]',t)):
        x=next((z[3] for z in sg if z[0]==c),'') if sg else ''
        W[c].append((nf+(0 if x else 25)+len(t)*1.5,t,h(r),g,x))
O={}
for c in INFO:
    L=sorted(W[c]); o=[]; rs=set()
    for new in (True,False):
        for w in L:
            if len(o)<3 and w not in o and w[0]<(60 if new else 90) and (not new or w[4] not in rs): o.append(w); rs.add(w[4])
    O[c]=[w[1:4] for w in sorted(o)]
json.dump(O,open(f'{D}/words2136.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
from collections import Counter; print(Counter(map(len,O.values())),[c for c in O if len(O[c])==0][:80]); [print(c,O[c]) for c in '海生行淫塑丁上下令侍挨拶国虎悪']
