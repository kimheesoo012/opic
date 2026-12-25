"""콘텐츠 대조 검사: 원문·획수·한국 음·읽기·후리가나"""
import glob, collections, sys
from core import *
D=parse(sorted(glob.glob(f'{ROOT}/data/days*.txt'))); AZ=os.environ.get('AZ_SRC'); W=[]
print('days',len(D),'kanji',len({k[0] for d in D for k in d['K']}),'vocab',sum(len(d['V']) for d in D),'grammar',sum(len(d['G']) for d in D))
c=collections.Counter(k[0] for d in D for k in d['K']); print('중복한자',[k for k,v in c.items() if v>1])
for d in D:
    T=P(d['T'])
    if d['kind']=='L' and AZ:
        src=glob.glob(f'{AZ}/{d["file"].split("/")[1]}_*.txt') or [f'{AZ}/{d["file"]}_x.txt'] if '/' in d['file'] else [f'{AZ}/{d["file"]}.txt']
        ok=False
        for s in src:
            t=open(s,'rb').read().decode('cp932','ignore').replace('\r',''); t=re.sub('《.*?》|［＃.*?］|｜|\n　?','',t); ok|= T in t
        if not ok: print('!! 원문 불일치',d['n'],d['file'],src)
    for k in d['K']:
        K=kvg.load(k[0]); q=dicts.kanji(k[0])
        if k[0] not in T: print('!! 본문에 없음',d['n'],k[0])
        if len(K['strokes'])!=q['sc']: print('!! 획수',k[0],len(K['strokes']),q['sc'])
        h=[re.sub('[^가-힣]','',x.split()[-1]) if x.strip() else '' for x in re.split('[/·,]',k[1])]
        for x in h:
            if x and x not in q['ko']+[a for a,_ in q['han']]: print('!! 한국음',k[0],k[1],q['ko'],q['han'][:3])
        for w in k[3].split(';'):
            w0=w.split('=')[0]; p=P(w0); r=ruby.reading(w0)
            if k[0] not in p and d['n']: print('?? 단어에 한자 없음',k[0],p)
            if not dicts.word(p,r)['ok']: print('?? JMdict에 없음',d['n'],k[0],p,r)
    for v in d['V']:
        if '[' not in v[9]: print('!! 빈칸표시 없음',d['n'],v[0])
        p=re.sub('（.*','',P(v[0])); r=ruby.reading(re.sub('（.*','',v[0]))
        if not dicts.word(p,r)['ok']: print('?? 어휘 JMdict',d['n'],p,r)
    for v,rel in zip(d['V'],d['REL']):
        syn=P(v[7])
        for a,w,r,m,c in rel:
            if c and not dicts.word(w,r)['ok']: print('!! 파생어 JMdict',d['n'],P(v[0]),w,r)
            if dicts.h(ruby.reading(a))!=dicts.h(r) and c: print('!! 파생어 후리가나',d['n'],w,r,ruby.reading(a))
            if w in [x.split('=')[0] for x in syn.split(';')] or w==P(v[0]): print('?? 비슷한 말과 겹침',d['n'],P(v[0]),w)
dicts.save()
