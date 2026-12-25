"""data/*.txt 를 다른 도구에서 쓰기 쉬운 CSV·JSON(data/export/)으로 내보낸다. python export.py"""
import csv,glob,json
from core import *; import longread
D=parse(sorted(glob.glob(f'{ROOT}/data/days*.txt'))); O=f'{ROOT}/data/export'; os.makedirs(O,exist_ok=True)
def w(name,head,rows):
    with open(f'{O}/{name}','w',encoding='utf-8-sig',newline='') as f: c=csv.writer(f); c.writerow(head); c.writerows(rows)
rd=lambda t:''.join(f'{a}[{b}]' if b else a for a,b in ruby.segs(t))
rows=[]
for d in D:
    for k in d['K']:
        q=dicts.kanji(k[0]); K=kvg.load(k[0])
        rows.append([d['n'],k[0],k[1],k[2],'・'.join(q['on']),'・'.join(q['kun']),dicts.radform(q['rad']),len(K['strokes']),kvg.structure(K),q['freq'] or '',k[3],P(k[4]),k[5],k[6],k[7],k[8]])
w('kanji.csv',['day','漢字','훈음','뜻','音読み','訓読み','부수','획수','구조','신문빈도순위','단어','例文','해석','쓰는 법','주의','구별'],rows)
w('vocab.csv',['day','語','読み','품사','뜻','日本語の説明','뉘앙스','문체','함께 쓰는 말','비슷한 말','파생·관련','例文','해석'],[[d['n'],P(v[0]),ruby.reading(v[0]),v[1],v[2],P(v[3]),v[4],v[5],P(v[6]),P(v[7]),';'.join(f'{w}({r})={m}' if w!=r else f'{w}={m}' for _,w,r,m,_ in rel),P(re.sub(r'[\[\]]','',v[9])),v[10]] for d in D for v,rel in zip(d['V'],d['REL'])])
w('grammar.csv',['day','文型','뜻','접속','쓰임','비교','例文1','해석1','例文2','해석2'],[[d['n'],P(g[0]),*g[1:5],P(g[5]),g[6],P(g[7]),g[8]] for d in D for g in d['G']])
J=[dict(day=d['n'],topic=d['topic'],title=d['title'],title_ko=d['tko'],original=d['kind']!='L',source=d['src'] if d['kind']=='L' else '이 교재를 위해 새로 쓴 문장',text=P(d['T']),text_with_reading=rd(d['T']),ko=d['R']) for d in D]
J+=[dict(long=x['n'],genre=x.get('genre',''),title=x['title'],original=x['kind']!='L',source=x['src'],paragraphs=[P(p) for p in x['T']],paragraphs_with_reading=[rd(p) for p in x['T']]) for x in longread.load()]
json.dump(J,open(f'{O}/texts.json','w',encoding='utf8'),ensure_ascii=False,indent=1); print(len(rows),len(J))
