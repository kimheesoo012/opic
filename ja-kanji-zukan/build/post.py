"""책갈피·메타데이터·열기 설정을 넣고 링크·글꼴·칸 크기를 검사한다. python post.py in.pdf out.pdf 제목 [toc.json]"""
import fitz,sys,json,collections
d=fitz.open(sys.argv[1]); toc=json.load(open(sys.argv[4] if len(sys.argv)>4 else 'toc.json')); prev=0; T=[]
for l,t,p in toc: l=min(l,prev+1); T.append([l,t,p]); prev=l
d.set_toc(T,collapse=1); d.set_metadata({'title':sys.argv[3],'subject':'Kanji structure, memory, reading and handwriting workbook for Korean speakers','keywords':'日本語, 漢字, 部首, 形声, 筆順, 한자, 부수, 常用漢字','creator':'ja-kanji-zukan','producer':'Chromium / PyMuPDF'})
d.xref_set_key(d.pdf_catalog(),'PageMode','/UseOutlines'); d.xref_set_key(d.pdf_catalog(),'Lang','(ko)')
d.save(sys.argv[2],garbage=4,deflate=True,use_objstms=1); d=fitz.open(sys.argv[2])
c=collections.Counter(); ext=collections.Counter(); bad=[]; fonts=set(); nof=set()
for p in d:
    assert abs(p.rect.width-595.3)<1 and abs(p.rect.height-841.9)<1,p.rect
    for l in p.get_links():
        c[l['kind']]+=1
        if l['kind'] in (1,4) and not 0<=l.get('page',0)<len(d): bad.append(p.number+1)
        if l['kind']==2: ext[l['uri']]+=1
    for f in p.get_fonts(): fonts.add((f[3],f[1])); nof|={f[3]} if f[1]=='n/a' else set()
print(len(d),'pages; toc',len(T),'; links',dict(c),'bad',bad); print('external',len(ext),collections.Counter(u.split('/')[2] for u in ext)); print('fonts',sorted(fonts)); print('not embedded',nof)
