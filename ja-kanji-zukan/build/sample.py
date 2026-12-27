import sys; from base import *; import unit
U=units.load(); unit.KIDS|={k['c'] for u in U for k in u['k']}; B=Book([('목차','toc')],TITLE)
for u in U:
    if u['n'] in map(int,sys.argv[1].split(',')): unit.build(B,u)
open('out.html','w',encoding='utf8').write(B.render(TITLE)); print(len(B.P))
