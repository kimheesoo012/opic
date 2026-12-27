"""원고(data/units/*.txt) 읽기"""
import os,glob,json,re
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data')
KF='c hun core pic role org comp story write words ex exko diff'.split(); UF='ja ko mean pos ka form var how alike wr fast exc'.split()
INFO=json.load(open(f'{D}/kanji.json',encoding='utf8')); KVG=json.load(open(f'{D}/kvg.json',encoding='utf8'))
def load():
    U=[]; meta={}
    for l in open(f'{D}/units.txt',encoding='utf8'):
        if l[0]!='#': n,k,t,cs=l.strip().split('|'); meta[int(n)]=(k,t,cs)
    for n,(k,t,cs) in sorted(meta.items()):
        u=dict(n=n,kind=k,title=t,cs=cs,k=[],notes=[])
        for l in open(f'{D}/units/u{n:02d}.txt',encoding='utf8'):
            l=l.rstrip('\n'); f=l[2:].split('|')
            if l[:2]=='U ': assert len(f)==12,(n,len(f)); u.update(zip(UF,f))
            elif l[:2]=='N ': u['notes'].append(f)
            elif l[:2]=='K ':
                assert len(f)==13,(n,l[:20],len(f)); d=dict(zip(KF,f)); d['u']=n
                d['words']=[dict(zip(('w','r','m'),re.match(r'(.+?)/(.+?)=(.+)',x).groups())) for x in d['words'].split(';')]
                d['diff']=[x.split('=',1) for x in d['diff'].split(';')]; u['k'].append(d)
        assert ''.join(x['c'] for x in u['k'])==cs,(n,cs,''.join(x['c'] for x in u['k'])); U.append(u)
    return U
def h(s): return ''.join(chr(ord(c)-96) if 'ァ'<=c<='ヶ' else c for c in s)
