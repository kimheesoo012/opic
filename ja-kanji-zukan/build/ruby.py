"""후리가나 생성: SudachiPy 사전 읽기를 쓰되, {표기:읽기}로 지정한 부분을 우선한다."""
import re, html, collections
from sudachipy import Dictionary, SplitMode
T=Dictionary(dict='core').create(); LOG=collections.OrderedDict()
KJ='一-鿿々〆ヶ'; HK=re.compile(f'[{KJ}]')
h=lambda s:''.join(chr(ord(c)-96) if 'ァ'<=c<='ヶ' else c for c in s)
def align(sf,rd):
    parts=re.findall(f'[{KJ}]+|[^{KJ}]+',sf); pat=''.join('(.+?)' if HK.match(p) else re.escape(h(p)) for p in parts)
    m=re.fullmatch(pat,h(rd))
    if not m: return None
    g=iter(m.groups()); return [(p,next(g) if HK.match(p) else None) for p in parts]
# 사전 분석이 문맥을 놓치는 표현: 직접 확인한 읽기로 고정
PRE=[('日本(?!橋)','にほん'),('二十四節気','にじゅうしせっき'),('雨水','うすい'),('一本一本','いっぽんいっぽん'),('見る間','みるま'),(r'(?<=（)火(?=）)','か'),(r'(?<=（)木(?=）)','もく'),(r'(?<=時々)人','ひと'),(r'(?<=代理の)方','かた'),(r'(?<![一二三四五六七八九十])一年後','いちねんご'),('十三日','じゅうさんにち'),('箱','はこ'),(r'何(?=[かもをがに]|より)','なに'),(r'私(?!た[ちた]|立|学|鉄|服|語|生活)','わたし'),(r'角(?=が立|のある)','かど'),(r'(?<![一二三四五六七八九十百千数何第])三日(?![月間])','みっか'),(r'(?<![一二三四五六七八九十百千数何第])二十日','はつか'),
 ('感慨深','かんがいぶか'),('重(?=そう)','おも'),('何時(?=から|に|まで)','なんじ'),('種(?=をま)','たね'),('一軒','いっけん'),('一晩','ひとばん'),('一本(?!一)','いっぽん'),('暮(?=らしにも)','ぐ'),('明日','あした'),
 ('御社','おんしゃ'),('正念場','しょうねんば'),(r'(?<![一二三四五六七八九十百千数何第])一回','いっかい'),(r'(?<![一二三四五六七八九十百千数何第])一週間','いっしゅうかん'),(r'(?<![一二三四五六七八九十百千数何第])一杯','いっぱい'),(r'(?<![一二三四五六七八九十百千数何第])三十分','さんじゅっぷん'),(r'(?<![一二三四五六七八九十百千数何第])十分(?=遅|後|前|早|ほど|かか)','じゅっぷん'),(r'(?<![一二三四五六七八九十百千数何第])一分','いっぷん'),(r'(?<![一二三四五六七八九十百千数何第])三分','さんぷん'),(r'(?<![一二三四五六七八九十百千数何第])五分','ごふん'),
 ('九時','くじ'),(r'(?<![一二三四五六七八九十百千数何第])四月','しがつ'),(r'(?<![一二三四五六七八九十百千数何第])七月','しちがつ'),('四時','よじ'),(r'(?<=[道界]が)開(?=け)','ひら'),(r'(?<=道は)開(?=け)','ひら'),('言う','いう'),('山道','やまみち'),('百年','ひゃくねん'),(r'(?<![一二三四五六七八九十百千数何第])十年','じゅうねん'),(r'(?<![一二三四五六七八九十百千数何第])一年','いちねん'),(r'(?<![一二三四五六七八九十百千数何第])二人','ふたり'),(r'(?<![一二三四五六七八九十百千数何第])一人','ひとり')]
def pre(p):
    for a,b in PRE: p=re.sub(f'(?:{a})(?![^{{]*}})',lambda m:'{%s:%s}'%(m[0],b),p) 
    return p
def segs(t):
    out=[]
    t=''.join(x if x[:1]=='{' else pre(x) for x in re.split(r'(\{[^}]*\})',t))
    for piece in re.split(r'(\{[^}]*\})',t):
        if not piece: continue
        if piece[0]=='{':
            a,b=piece[1:-1].split(':'); r=align(a,b); out+= r if r else [(a,b)]; continue
        for m in T.tokenize(piece,SplitMode.C):
            s=m.surface()
            if not HK.search(s): out.append((s,None)); continue
            r=align(s,m.reading_form())
            if not r: r=[(s,h(m.reading_form()))]; LOG[('!!'+s,h(m.reading_form()))]=t[:20]
            LOG.setdefault((s,h(m.reading_form())),t); out+=r
    return out
def ruby(t): return ''.join(f'<ruby>{html.escape(a)}<rt>{b}</rt></ruby>' if b else html.escape(a) for a,b in segs(t))
def plain(t): return re.sub(r'\{([^:}]*):[^}]*\}',r'\1',t)
def reading(t): return ''.join(b or h(a) for a,b in segs(t))
