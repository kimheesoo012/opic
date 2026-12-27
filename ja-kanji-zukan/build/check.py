"""원고를 사전 자료와 대조한다. KP=漢字ペディア에서 옮긴 자원 분류(있을 때만)"""
import os,json,re,itertools
import units,dicts,ruby
from units import INFO,KVG,h
U=units.load(); n=0
KP=json.load(open(os.environ['KP'])) if os.environ.get('KP') else {}
VOI=dict(zip('かきくけこさしすせそたちつてとはひふへほ','がぎぐげござじずぜぞだぢづでどばびぶべぼ')); SEMI=dict(zip('はひふへほ','ぱぴぷぺぽ'))
def reads(c):
    I=INFO.get(c); o=set()
    if not I: return o
    for x in I['on']+I['kun']:
        x=h(re.sub('[（）]','',x)).split('-')[0]; o.add(x)
        for a in x and [VOI.get(x[0]),SEMI.get(x[0])]:
            if a: o.add(a+x[1:])
        for y in list(o):
            if len(y)>1 and y[-1] in 'つくきち': o.add(y[:-1]+'っ')
    for x in I['kun']:   # 送り仮名가 생략된 복합어
        a=h(x).replace('-','')
        for y in [a,a[:-1]]: 
            o.add(y); 
            if y and y[0] in VOI: o.add(VOI[y[0]]+y[1:])
    return o
def ok(w,r):
    # w의 한자들을 상용 음훈으로 나누어 읽을 수 있는가
    if not w: return r==''
    c=w[0]
    if not re.match('[一-鿿々]',c): return r[:1]==h(c) and ok(w[1:],r[1:])
    return any(x and r.startswith(x) and ok(w[1:],r[len(x):]) for x in reads(c))
for u in U:
    for k in u['k']:
        c=k['c']; I=INFO[c]; er=[]
        hk=[y for a in I['han'] for y in a[1].replace('，',',').split(', ')]
        if k['hun'] not in hk and not any(k['hun'].split()[-1]==a[0] and k['hun'].rsplit(' ',1)[0] in a[1] for a in I['han']): er.append(('훈음',k['hun'],hk))
        for w in k['words']:
            if c not in w['w'] : er.append(('글자없음',w['w']))
            b=re.sub(r'の.*$','',w['w']) if w['w']=='時計の針' else w['w']
            base=w['w']; r=w['r']
            cand=[(base,r)]
            if base.endswith('する'): cand.append((base[:-2],r[:-2]))
            if base[0] in 'おご': cand.append((base[1:],r[1:]))
            if base.endswith(('的','と')): cand.append((base[:-1],r[:-2] if base[-1]=='的' else r[:-1]))
            if not any(dicts.word(a,b)['ok'] for a,b in cand): er.append(('사전없음',base,r))
            if not ok(base,h(r)): er.append(('표외읽기',base,r))
        s=k['ex']; m=re.findall(r'\[(.+?)\]',s)
        if not m or not any(c in x for x in m): er.append(('예문표시',s))
        p=re.sub(r'[\[\]]','',s)
        for x in p:
            if re.match('[一-鿿]',x) and x not in INFO: er.append(('표외자',x,p))
        for a,b in k['diff']:
            x=a[0]
            if '상용한자가 아닌' in b:
                if x in INFO: er.append(('상용자임',a))
            elif x not in INFO and '표외' not in b: er.append(('비교 표외',a,b))
            mm=re.match(r'(.)\((.+)\)',a)
            if mm and mm[1] in INFO and not any(mm[2].split()[-1]==y[0] and mm[2].rsplit(' ',1)[0] in y[1] for y in INFO[mm[1]]['han']): er.append(('비교훈음',a,INFO[mm[1]]['han']))
        t=KP.get(c,{}).get('t','')
        if t:
            ty=[('회의형성','会意形声'),('형성','形声'),('회의','会意'),('상형','象形'),('지사','指事')]
            mine=next((j for ko,j in ty if re.search(ko+'[.,)·]|'+ko+'\\b',k['org'])),'-'); kp=re.search('会意形声|形声|会意|象形|指事',t)
            if mine!=(kp[0] if kp else '-'): er.append(('분류',mine,kp and kp[0],k['org'][:40]))
        for e in er: n+=1; print(u['n'],c,*e)
print('확인 필요',n)
