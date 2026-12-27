import sys; from base import *; import unit,front,back
U=units.load(); unit.KIDS|={k['c'] for u in U for k in u['k']}
if os.environ.get('FORMS'):
    B=Book([],'빈 양식'); back.forms(B); open('out.html','w',encoding='utf8').write(B.render('빈 양식')); json.dump(B.toc(),open('toc.json','w'),ensure_ascii=False); sys.exit()
B=Book([('목차','toc'),('부수','rmap'),('소리','smap'),('닮은 글자','pr1'),('계획','plan'),('숙달표','ms1'),('오답','er1'),('색인','ix1'),('양식','fo1')],TITLE)
front.cover(B); front.toc(B,U); front.intro(B,U); front.sound(B,U); front.method(B,U); back.diag(B,U); front.maps(B,U)
for u in U:
    if u['n'] in (1,21,33): B.sec={1:'부수로 묶은 한자',21:'소리 부품으로 묶은 한자',33:'닮은 글자'}[u['n']]; i=len(B.P)
    unit.build(B,u)
    if u['n'] in (1,21,33): B.P[i]['sec']=B.sec
    if u['n'] in front.REVAT: back.review(B,U,front.REVAT[u['n']])
back.atlas(B); back.pquiz(B); back.family(B); back.usage(B); back.records(B,U); back.forms(B); back.early(); back.answers(B); back.bushu(B,U); back.soundfam(B); back.index(B,U); back.sources(B)
open('out.html','w',encoding='utf8').write(B.render(TITLE)); T=[]
for i,p in enumerate(B.P):
    if p.get('sec'): T.append([1,p['sec'],i+1])
    if p['toc']: T.append([*p['toc'],i+1])
json.dump(T,open('toc.json','w'),ensure_ascii=False); print(len(B.P),'pages')
print(sorted({w[1:] for w in WIDE}))
