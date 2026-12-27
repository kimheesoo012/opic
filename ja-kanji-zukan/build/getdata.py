"""원자료(KanjiVG·KANJIDIC2/JMdict·常用漢字表·libhangul)에서 상용한자 2,136자에 필요한 부분만 뽑아 data/kvg.json, data/kanji.json 으로 저장한다.
   KVG_SRC=kanjivg 저장소 / DICT_SRC=사전 폴더"""
import os,re,json,sys
import xml.etree.ElementTree as ET
import dicts
K='{http://kanjivg.tagaini.net}'; S='{http://www.w3.org/2000/svg}'; D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data')
def load(ch):
    s=open(f'{os.environ["KVG_SRC"]}/kanji/{ord(ch):05x}.svg',encoding='utf8').read()
    s=re.sub(r'<!DOCTYPE.*?\]>','',s,flags=re.S); s=re.sub(r'\sxmlns:kvg="[^"]*"','',s).replace('<svg ','<svg xmlns:kvg="http://kanjivg.tagaini.net" ',1)
    r=ET.fromstring(s); gs=r.findall(S+'g'); st=[]; gr=[]
    def walk(g,dep):
        me=dict(a=len(st),d=dep,**{k:g.get(K+v) for k,v in dict(e='element',o='original',p='position',r='radical',ph='phon',v='variant',n='part').items() if g.get(K+v)}); gr.append(me)
        for c in g:
            if c.tag==S+'g': walk(c,dep+1)
            elif c.tag==S+'path': st.append([c.get('d'),c.get(K+'type') or ''])
        me['b']=len(st)
    walk(gs[0].find(S+'g'),0); n=[]
    for t in gs[1].iter(S+'text'):
        m=[float(x) for x in re.findall(r'-?[\d.]+',t.get('transform'))]; n.append([round(m[4],1),round(m[5],1)])
    return dict(s=[a+[b] for a,b in zip(st,n)],g=gr)
if __name__=='__main__':
    J=[l.split('\t')[0] for l in open(os.environ['DICT_SRC']+'/joyo2010.txt',encoding='utf8') if l[0]!='#' and l.strip()]; J=[c for c in J if len(c)==1]
    extra='氵扌忄訁木糹釒辶艹礻衤亻灬犭月口疒阝刂貝宀水手心言糸金示衣人火犬肉刀冫彳竹⺮寸士冖穴广囗幺纟禾牜食飠⺗小見頁攵力日目'
    V={}; miss=[]
    for c in J+[x for x in dict.fromkeys(extra) if x not in J]:
        if os.path.exists(f'{os.environ["KVG_SRC"]}/kanji/{ord(c):05x}.svg'): V[c]=load(c)
        else: miss.append(c)
    json.dump(V,open(f'{D}/kvg.json','w'),ensure_ascii=False,separators=(',',':'))
    I={c:dicts.kanji(c) for c in J}; json.dump(I,open(f'{D}/kanji.json','w'),ensure_ascii=False,separators=(',',':')); dicts.C['k']={}; print(len(J),len(V),'없음',miss,'획수차',[(c,I[c]['sc'],len(V[c]['s'])) for c in J if I[c]['sc']!=len(V[c]['s'])])
