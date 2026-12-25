"""実用体 견본 글꼴: Zen Kurenaido(OFL)를 참고 손글씨 실측값에 맞춰 변형한다.
 - 가로획 우상향을 더함(전체 skewY) / 가나를 작게(한자 대비 높이 비율 조정) / 가나 자간을 좁힘"""
import sys, math
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools import subset
src,dst,chars=sys.argv[1:4]; SK=math.tan(math.radians(2.4)); KS=.86; KJ=.98
f=TTFont(src); o=subset.Options(); o.layout_features=['vert','ccmp']; o.name_IDs=['*']; o.hinting=False; o.notdef_outline=True
s=subset.Subsetter(o); s.populate(text=open(chars,encoding='utf8').read()); s.subset(f)
gs=f.getGlyphSet(); cm=f.getBestCmap(); kana=set()
for c,g in cm.items():
    if 0x3041<=c<=0x30fe and c not in(0x30fb,): kana.add(g)
for L in (f['GSUB'].table.LookupList.Lookup if 'GSUB' in f else []):
    for st in L.SubTable:
        st=getattr(st,'ExtSubTable',st)
        for a,b in getattr(st,'mapping',{}).items():
            if a in kana and isinstance(b,str): kana.add(b)
new={}; hm=f['hmtx'].metrics; vm=f['vmtx'].metrics; choon=set(g for g in kana if 'prolonged' in g.lower())|{cm.get(0x30fc)}
for g in f.getGlyphOrder():
    r=DecomposingRecordingPen(gs); gs[g].draw(r); p=TTGlyphPen(None)
    k=KS if g in kana else KJ; adv,_=hm[g]; cx=adv/2; cy=380
    full=adv>=900; sk=SK if full and g!='.notdef' else 0
    na=round(adv*.89) if (g in kana and full) else adv
    # x'=k(x-cx)+na/2 ; y'=k(y-cy)+cy+sk*(x-cx)
    r.replay(TransformPen(p,(k,sk*k,0,k,na/2-k*cx,cy-k*cy-sk*k*cx))); new[g]=(p.glyph(),na)
gl=f['glyf']; tops={g:(gl[g].yMax if gl[g].numberOfContours else 0)+vm[g][1] for g in new if g in vm}
for g,(G,na) in new.items():
    gl[g]=G; G.recalcBounds(gl); hm[g]=(na,G.xMin if G.numberOfContours else 0)
    if g in vm:
        av,_=vm[g]; nv=round(av*.90) if g in kana and av>=900 else av
        top=tops[g]-(av-nv)/2; vm[g]=(nv,round(top-(G.yMax if G.numberOfContours else 0)))
for t in ('fpgm','prep','cvt ','gasp','DSIG','VDMX','hdmx','LTSH'):
    if t in f: del f[t]
for n in f['name'].names:
    if n.nameID in(1,3,4,6,16): n.string='TenaraiJitsuyo' if n.nameID==6 else 'Tenarai Jitsuyo'
f.save(dst); print(len(new),'glyphs')
