"""원고와 총람을 CSV·JSON·암기 카드용 TSV로 내보낸다 → data/export/"""
from base import *; import csv,unit
O=f'{D}/export'; os.makedirs(O,exist_ok=True); U=units.load(); WD=json.load(open(f'{D}/words2136.json',encoding='utf8'))
kana=lambda s:ruby.reading(re.sub(r'[\[\]]','',s))
def w(n,H,R,d=','):
    with open(f'{O}/{n}','w',encoding='utf-8-sig' if d==',' else 'utf8',newline='') as f: c=csv.writer(f,delimiter=d,lineterminator='\n'); (c.writerow(H) if H else None); c.writerows(R)
K=[(u,k) for u in U for k in u['k']]
w('kanji252.csv',['단원','한자','훈음','중심 뜻','음','훈','부수','획수','모양','구실','자원(문헌 확인)','이야기(창작)','쓰기','낱말','예문','예문 읽기','뜻','비교'],[[u['n'],k['c'],k['hun'],k['core'],'・'.join(INFO[k['c']]['on']),'・'.join(INFO[k['c']]['kun']),BUSHU[INFO[k['c']]['rad']-1][0],INFO[k['c']]['sc'],k['comp'],k['role'],k['org'],k['story'],k['write'],'; '.join(f"{x['w']}({x['r']}) {x['m']}" for x in k['words']),re.sub(r'[\[\]]','',k['ex']),kana(k['ex']),k['exko'],'; '.join(f'{a} {b}' for a,b in k['diff'])] for u,k in K])
w('words.csv',['단원','한자','낱말','읽기','뜻','소리 변화'],[[u['n'],k['c'],x['w'],x['r'],x['m'],winfo(x['w'],x['r'],k['c'])[0]] for u,k in K for x in k['words']])
w('joyo2136.csv',['한자','훈음','음','훈','부수','획수','학년','신문 빈도','낱말'],[[c,HUN[c],'・'.join(I['on']),'・'.join(I['kun']),BUSHU[I['rad']-1][0],I['sc'],I['grade'],I['freq'],'; '.join(f'{a}({b}) {g}' for a,b,g in WD[c])] for c,I in INFO.items()])
w('lookalikes.csv',['묶음','글자','훈음','낱말','읽기','뜻','구별'],[[p['cs'],c,HUN[c],*p['w'][c],p['d']] for p in unit.PAIRS for c in p['cs']])
# 앞면: 뜻과 읽기(손으로 쓰기) / 뒷면: 한자
w('cards_write.tsv',None,[[f"{k['hun']} · {k['core']} · "+' / '.join(f"{x['r']} {x['m']}" for x in k['words'][:3]),f"{k['c']} · "+' / '.join(x['w'] for x in k['words'][:3]),k['story'],f"{u['n']}단원"] for u,k in K],'\t')
json.dump([{**{a:b for a,b in u.items() if a!='k'},'kanji':u['k']} for u in U],open(f'{O}/units.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(os.listdir(O))
