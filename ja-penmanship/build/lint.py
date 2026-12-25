"""문맥에 따라 읽기가 갈리는 글자를 문장과 함께 출력(사람이 확인하기 위한 도구)"""
import glob,sys; from core import *
def allja():
    for d in parse(sorted(glob.glob(f'{ROOT}/data/days*.txt'))):
        for f in 'TQC':
            for x in d[f].split('|'): yield d['n'],x
        for k in d['K']: yield d['n'],k[4]; yield from ((d['n'],w.split('=')[0]) for w in k[3].split(';'))
        for v in d['V']:
            for i in(0,3,9,11,12): yield d['n'],v[i]
            for x in v[6].split(';')+[x.split('=')[0] for x in v[7].split(';')]: yield d['n'],x
        for g in d['G']: yield d['n'],g[5]; yield d['n'],g[7]
if __name__=='__main__':
    W=set(sys.argv[1]); seen=set()
    for n,x in allja():
        s=ruby.segs(x)
        for i,(a,b) in enumerate(s):
            if b and a in W:
                c=''.join(t for t,_ in s[max(0,i-2):i])+f'<{a}:{b}>'+''.join(t for t,_ in s[i+1:i+3])
                if c not in seen: seen.add(c); print(n,c,end=' | ')
