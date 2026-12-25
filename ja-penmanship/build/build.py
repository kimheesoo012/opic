import sys,glob
from core import *; import lesson,front,review,longread,back
days=parse(sorted(glob.glob(f'{ROOT}/data/days*.txt'))); longs=longread.load()
for d in days:
    if d['kind']=='L':
        m=re.match(r'(\d+)/(\d+)',d['file']); d['card']=(m[1],m[2]) if m else ('000148','776')
def fam(h):
    # 어느 글꼴에 없는 글자(부수·한글)는 책에 넣은 다른 글꼴로만 대체한다
    def f(m):
        v=m[1].split(','); return 'font-family:'+','.join(v+[x for x in ('KR','JG','KL') if x not in v])
    return re.sub(r'(?<!@font-face{)font-family:([A-Za-z]+(?:,[A-Za-z]+)*)',f,h)
if os.environ.get('FORMS'):
    back.forms(); open('out.html','w',encoding='utf8').write(fam(render())); json.dump([[1,p['toc'][1] if p['toc'] else re.search('<h1>(.*?)<',p['body'])[1],i+1] for i,p in enumerate(PAGES)],open('toc.json','w'),ensure_ascii=False); sys.exit()
front.build(days,longs)
WHEN={1:(1,2),2:(3,4),3:(5,6),4:(7,),5:(8,)}
for d in days:
    lesson.day(d)
    if d['n']%6==0:
        i=d['n']//6; review.rev(i,days)
        for x in longs:
            if x['n'] in WHEN[i]: longread.build1(x)
review.final(days); review.dayans(days); review.answers(); longread.answers(longs); review.fans(); back.index(days); back.forms(); back.sources(days,longs)
open('out.html','w',encoding='utf8').write(fam(render())); dicts.save()
json.dump([[p['toc'][0],p['toc'][1],i+1] for i,p in enumerate(PAGES) if p['toc']],open('toc.json','w'),ensure_ascii=False)
print(len(PAGES),'pages')
