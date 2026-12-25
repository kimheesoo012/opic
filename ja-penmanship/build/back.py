"""색인·양식·출처"""
from core import *; from lesson import words; from front import grid,tr
def idx(id,title,sub,L,cols,rh=5,per=248,fs=8.6):
    for p in range(0,len(L),per):
        page(id+('' if p==0 else 'bcdef'[p//per-1]),f'<h1>{title}<small>{sub}</small></h1><div class="idx" style="columns:{cols};font-size:{fs}pt;margin-top:3mm;--h:{rh}mm">'+''.join(L[p:p+per])+'</div>','색인',(2 if id!='ix-k' else 1,title) if p==0 else None)
def index(days):
    a=lambda i,t,e='':f'<p><span>{t}</span><a href="#{i}">@@{i}@@</a></p>'
    K=sorted(((dicts.kanji(k[0])['on'] or dicts.kanji(k[0])['kun'] or ['ん'])[0],k,f'd{d["n"]:02d}-k{i//2+1}') for d in days for i,k in enumerate(d['K']))
    K=sorted(K,key=lambda x:ruby.h(x[0]))
    idx('ix-k','漢字 색인','음독의 오십음순(음독이 없으면 훈독) · 180자',[a(i,f'<span class="ja" style="font-size:12pt">{k[0]}</span>　{E(rd)}　<span class="sub">{E(k[1])}</span>') for rd,k,i in K],4,rh=5.3,per=180,fs=8.8)
    V=[]
    for d in days:
        for i,v in enumerate(d['V']): V.append((ruby.reading(re.sub('（.*','',v[0])),v,f'd{d["n"]:02d}-v{i//2+1}'))
    V.sort(key=lambda x:x[0].strip('〜')); idx('ix-v','語彙 색인','오십음순 · 120항목',[a(i,f'<span class="ja" style="font-size:10.5pt">{E(P(v[0]))}</span>　<span class="sub">{E(v[2].split(",")[0])}</span>') for _,v,i in V],3,rh=5.9,per=120)
    G=[(g,f'd{d["n"]:02d}-g') for d in days for g in d['G']]; G.sort(key=lambda x:ruby.h(ruby.reading(re.sub('[〜（）()ABＡＢ、／]','',x[0][0]))))
    idx('ix-g','文法 색인','오십음순 · 60항목',[a(i,f'<span class="ja" style="font-size:10.5pt;font-family:KL,KR">{E(g[0])}</span>　<span class="sub" style="font-size:7.6pt">{E(g[1].split(' / ')[0].split(', ')[0])}</span>') for g,i in G],2,rh=7.8,per=60)
    W={}
    for d in days:
        for i,k in enumerate(d['K']):
            for w in words(k): W.setdefault((ruby.reading(w[0]),P(w[0])),f'd{d["n"]:02d}-k{i//2+1}')
    idx('ix-w','단어 색인',f'한자 해설에 나온 낱말 {len(W)}개 · 오십음순',[a(i,f'<span class="ja" style="font-size:9.6pt">{E(w)}</span> <span class="sub" style="font-size:7.4pt">{E(r)}</span>') for (r,w),i in sorted(W.items())],4,rh=3.68,per=264,fs=8)
def forms():
    C='<div class="c"></div>'; ln=lines; X=[]
    F=lambda n,t,s,b:page(f'form{n}',f'<h1>{t}<small>양식 {n} · {s}</small></h1>{b}','쓰기 양식',(1,'쓰기 양식 13종') if n==1 else None)
    col=lambda n,h,w=13:f'<div class="tate" style="height:{h}mm">'+f'<div class="col" style="height:{h}mm;width:{w}mm"></div>'*n+'</div>'
    F(1,'큰 한자 연습','22 mm · 첫 칸에 견본, 아래에 낱말',''.join(f'{grid(C*16)}<div style="display:flex;gap:5mm;height:10mm;align-items:flex-end;margin-bottom:2.4mm"><span class="tag">音</span><u style="flex:1;border-bottom:.2mm solid #9FB2BF"></u><span class="tag">訓</span><u style="flex:1;border-bottom:.2mm solid #9FB2BF"></u><span class="tag">낱말</span><u style="flex:2;border-bottom:.2mm solid #9FB2BF"></u></div>' for _ in range(4)))
    F(2,'가나 연습','22 mm · 두 글자씩 대비하기',grid(C*88))
    F(3,'획순 기록','틀린 한자를 한 획씩 다시 쓰기',''.join(f'<div style="display:flex;gap:3mm;margin-bottom:2.6mm"><div class="c" style="border:.3mm solid #8FA6B5;flex:none"></div><div style="display:grid;grid-template-columns:repeat(12,12.6mm)">{"<div class=\'c\' style=\'width:12.6mm;height:12.6mm;border:.2mm solid #A9BBC7\'></div>"*24}</div></div>' for _ in range(8))+'<div class="sub">왼쪽: 완성된 글자　오른쪽: 1획부터 차례로(최대 24획)　날짜 ________</div>')
    F(4,'横書き 노트','7 mm 간격 · 한자 4.5–5 mm, 가나 3.5 mm','<div class="sub">날짜 ________　제목 ______________________________</div>'+'<div class="ln" style="height:7mm"></div>'*34)
    F(5,'縦書き 노트','13 mm 간격 · 오른쪽 줄부터',col(14,240))
    F(6,'어휘 정리','한 장에 세 낱말',''.join(f'<div style="border:.3mm solid var(--r);padding:2.4mm 3.4mm;margin-bottom:2.6mm;height:77mm"><div style="display:flex;gap:4mm"><span class="tag">표제어</span><u style="flex:2;border-bottom:.2mm solid #9FB2BF;height:8mm"></u><span class="tag">읽기·악센트</span><u style="flex:2;border-bottom:.2mm solid #9FB2BF"></u><span class="tag">품사</span><u style="flex:1;border-bottom:.2mm solid #9FB2BF"></u></div>'+''.join(f'<div style="display:flex;gap:3mm;height:10.6mm;align-items:flex-end;border-bottom:.2mm solid #9FB2BF"><span class="tag" style="width:23mm">{t}</span></div>' for t in ('日本語の説明','한국어·뉘앙스','함께 쓰는 말','비슷한 말과 차이','例文','내 문장'))+'</div>' for _ in range(3)))
    F(7,'유의어 비교','비슷한 말 세 개를 나란히',''.join(f'<table style="margin-bottom:4mm"><tr><th style="width:30mm">주제 ________</th><th>① </th><th>②</th><th>③</th></tr>'+''.join(f'<tr style="height:{h}mm"><td><b>{t}</b></td><td style="border-left:.2mm solid var(--r)"></td><td style="border-left:.2mm solid var(--r)"></td><td style="border-left:.2mm solid var(--r)"></td></tr>' for t,h in (('뜻의 중심',15),('문체·장면',13),('함께 쓰는 말',15),('例文',24),('쓸 수 없는 경우',16),('바꿀 수 있는가',12)))+'</table>' for _ in range(2)))
    F(8,'문법 정리','한 장에 두 항목',''.join('<div style="height:122mm">'+''.join(f'<div style="display:flex;gap:3mm;height:{h}mm;align-items:flex-start;border-bottom:.2mm solid #9FB2BF;padding-top:2mm"><span class="tag" style="width:24mm">{t}</span></div>' for t,h in (('문형·의미',12),('접속',11),('쓰는 조건',14),('비슷한 문형과 차이',19),('例文 1',12),('例文 2',12),('바꿔 쓰기',12),('자주 하는 실수',13),('내 문장',14)))+'</div>' for _ in range(2)))
    F(9,'좋은 문장 모음','읽은 글에서 한 문장을 남기기',''.join('<div style="border-top:.4mm solid var(--b);height:81mm"><div class="sub" style="margin-top:1.6mm">날짜 ________　작품·저자 ______________________　쪽 ______</div>'+ln(3)+'<div class="tag" style="margin-top:2mm">왜 골랐는가 · 배운 표현</div>'+ln(2)+'<div class="tag" style="margin-top:2mm">같은 틀로 내 문장</div>'+ln(1)+'</div>' for _ in range(3)))
    F(10,'일기','날짜·날씨·한 문장의 제목','<div style="display:flex;gap:4mm;font-size:12pt;margin-top:2mm" class="ja"><span>　　　年　　月　　日　（　　）</span><span>天気　　　　　</span></div><div class="tag" style="margin-top:3mm">題</div>'+ln(1)+'<div style="height:2mm"></div>'+ln(16)+'<div class="tag" style="margin-top:3mm">오늘 새로 쓴 말</div>'+ln(1)+'<div class="tag" style="margin-top:2mm">내일 써 보고 싶은 것</div>'+ln(2))
    F(11,'독해 노트','긴 글을 읽은 뒤',''.join(f'<h2>{t}</h2>{ln(k)}' for t,k in (('제목 · 저자 · 읽은 날',1),('단락별 요점',6),('핵심 문장 옮겨 쓰기',3),('모르던 낱말과 뜻',4),('요약(80자)',3),('내 의견',4))))
    F(12,'점 노트','5 mm 간격 · 그림이나 표와 함께','<div class="dot" style="height:240mm;margin-top:2mm;width:180mm"></div>')
    F(13,'글씨 전후 기록','같은 문장을 간격을 두고 다시 쓰기','<div class="sub">쓸 문장</div>'+ln(1)+''.join(f'<h2>{t}</h2><div class="sub">날짜 ________　걸린 시간 ________　펜 ________</div>{ln(4)}<div class="sub" style="margin-top:1.4mm">각도 □　가나 크기 □　간격 □　중심 □　획 끝 □　　가장 좋아진 글자 ____　고칠 글자 ____</div>' for t in ('첫 기록','한 달 뒤','석 달 뒤','여섯 달 뒤'))) 
def sources(days,longs):
    a=lambda u,t:f'<a class="lk" href="{u}">{t} ↗</a>'
    B='https://www.bunka.go.jp/seisaku/'
    page('src1','<h1>출처와 검증<small>무엇을 어디에서 가져왔는가</small></h1>'+f'''<h2>글씨와 자형</h2><table class="srct" style="font-size:8.6pt">{tr([
['[1]','文化審議会国語分科会「常用漢字表の字体・字形に関する指針」(2016)',a(B+'bunkashingikai/kokugo/hokoku/pdf/jitai_jikei_shishin.pdf','PDF')+'<br>'+a(B+'kokugo_nihongo/kokugo_shisaku/joyokanjihyo_sakuin/','常用漢字表'),'뼈대가 같으면 길이·방향·붙임·획 끝의 차이만으로 틀린 글자로 보지 않는다는 원칙. 이 책의 견본은 여러 허용형 가운데 하나이고, 획순은 공식 표가 정한 것이 아닙니다.'],
['[2]','手書き文字の読みやすさに関する研究',a('https://yamagata.repo.nii.ac.jp/record/1286/files/lsar_1_00890100.pdf','山形大学')+'<br>'+a('https://juen.repo.nii.ac.jp/record/4934/files/shosha20-11.pdf','書写書道教育研究'),'전체의 일그러짐, 중심부의 혼잡, 글자가 차지하는 면적과 안쪽 공간 등을 다룸.'],
['[3]','手書き文字の美しさ・見やすさの分析',a('https://www.ieice.org/publications/conference-FIT-DVDs/FIT2016/data/pdf/H-015.pdf','FIT2016')+'<br>'+a('https://ipsj.ixsq.nii.ac.jp/record/193933/files/IPSJ-HCI19181024.pdf','情報処理学会'),'기울기의 일관성, 중심의 정렬, 간격의 균일함을 요소로 다룸.'],
['[4]','中学校学習指導要領 国語(書写)',a('https://www.mext.go.jp/content/20220606-mxt_kyoiku02-100002607_002.pdf','文部科学省'),'行書와 그에 어울리는 가나, 읽기 쉽고 빠르게 쓰기.']])}</table>
<div class="box" style="margin-top:1.5mm"><b>확인의 한계</b> — [1]은 원문의 제2장 4절(길이·방향·붙임·획 끝의 여러 가지 쓰기)을 직접 읽고 이 책의 자형 설명과 대조했습니다. [2]–[4]는 검색 결과의 요약과 발췌로 요지만 확인했고, 원문 전체를 읽지는 못했습니다. 세부 수치는 인용하지 않았습니다. 기초편의 각도·크기 기준은 이 연구들의 수치가 아니라 참고한 손글씨 사진을 직접 잰 값입니다. 한자와 가나의 비율에 관한 공식 기준은 찾지 못했습니다.</div>
<h2>데이터</h2><table style="font-size:8.6pt">{tr([
['획순·획의 모양',a('https://kanjivg.tagaini.net/','KanjiVG')+' — © Ulrich Apel, CC BY-SA 3.0','모든 획순 그림, 붓길, 획순 문제. 선의 모양과 순서는 바꾸지 않고 색·번호·화살표만 더했습니다. 총 획수를 KANJIDIC2와 대조했습니다.'],
['음훈·획수·부수·빈도',a('https://www.edrdg.org/wiki/index.php/KANJIDIC_Project','KANJIDIC2')+' — EDRDG, CC BY-SA 4.0','상용한자표의 음훈을 우선하고, 표 밖의 읽기는 「드문 읽기」로 나누었습니다.'],
['단어의 표기와 읽기',a('https://www.edrdg.org/jmdict/j_jmdict.html','JMdict')+' — EDRDG, CC BY-SA 4.0','한자 해설의 모든 낱말을 표기와 읽기의 쌍으로 대조했습니다.'],
['악센트',a('https://github.com/mifunetoshiro/kanjium','Kanjium')+' — Uros O., CC BY-SA 4.0','도쿄식. 데이터에 없는 말에는 표시하지 않았습니다.'],
['한국 한자음','libhangul 한자 사전·KANJIDIC2','훈음의 음을 대조했습니다. 훈(새김)은 널리 쓰이는 것을 골랐습니다.'],
['후리가나','SudachiPy 사전 분석 + 사람이 지정한 읽기','문맥에 따라 갈리는 말은 직접 지정했습니다.']])}</table>
<h2>글꼴<small>모두 SIL Open Font License 1.1</small></h2><p>Klee One(楷書 견본) · Zen Kurenaido를 변형한 「Tenarai Jitsuyo」(실용체 견본: 기울기 2.4° 추가, 가나 86%로 축소, 가나의 폭 조정) · Zen Old Mincho(인쇄체) · Zen Kaku Gothic New(일본어 화면 글자) · Pretendard(한국어). 견본 글씨는 글꼴이며, 실제 사람이 쓴 글씨가 아닙니다.</p>
<h2>손글씨 연습 사이트<small>2026년 12월에 각 사이트에서 직접 확인. 자료는 이 책에 싣지 않았습니다</small></h2><table style="font-size:8.6pt">{tr([
[a('https://www.sei-sho.jp/tehon.html/','青霄書法会'),'사람이 쓴 견본 PDF 18종. 볼펜 글씨는 가나·漢字のくずし方·一筆箋·手紙·詩','무료, 개인 연습용. 재배포 금지'],
[a('https://penji-lab.com/','ペン字ラボ'),'입력한 문장으로 가로·세로 따라 쓰기 PDF 만들기','무료, 가입 불필요. 비상업적 이용'],
[a('https://hiyoriclub.tokyo/pen/','日和ラボ'),'문학 작품 39편의 따라 쓰기 PDF','개인·교육용 무료. 재배포 금지'],
['ペンにゃる','사이트의 보안 차단으로 열지 못해 확인하지 못했습니다.','—']])}</table>''','부록',(1,'출처·검증·라이선스'))
    lit=[(f'<a class="lk" href="#d{d["n"]:02d}-r">DAY {d["n"]:02d}</a>',d['src'],d['card']) for d in days if d['kind']=='L']+[(f'<a class="lk" href="#long{x["n"]}">長文 {x["n"]}</a>',x['src'],tuple(x['file'].split('/'))) for x in longs if x['kind']=='L']
    from lesson import SRCURL
    page('src2','<h1>문학 작품과 이용 조건<small>저작권이 소멸한 작품만 실었습니다</small></h1><table style="font-size:8.8pt;margin-top:2mm"><tr><th>쪽</th><th>작품</th><th>靑空文庫</th></tr>'.replace('靑','青')+tr([[p,f'<span class="ja" style="font-size:10pt">{E(s)}</span>',a(SRCURL%c,'図書カード')] for p,s,c in lit])+'''</table>
<ul style="margin-top:2.5mm;line-height:1.8"><li>본문은 青空文庫의 공개 텍스트와 글자 단위로 대조했습니다. 옛 표기는 그대로 두고 후리가나만 더했습니다. 일부만 실은 글에는 앞뒤가 있으므로 원문 전체를 읽어 보세요.</li><li>작가 이름이 없는 글과 모든 예문·모범 답안은 이 교재를 위해 AI의 도움으로 새로 쓴 것입니다. 사전과 자동 대조를 거쳤지만 <b>일본어 모어 화자의 감수는 받지 않았습니다.</b> 어색한 문장을 발견하면 사전과 용례로 다시 확인해 주세요.</li><li>작품의 권리 상태는 青空文庫가 일본에서 저작권이 소멸한 작품으로 공개한 것을 근거로 했습니다. 번역인 『茶の本』(村岡博 訳)도 같습니다. 일본 밖에서 다시 배포할 때는 그 나라의 보호 기간을 확인하세요.</li><li>참고한 손글씨 사진은 측정에만 썼고 이 책에 싣지 않았습니다.</li></ul>
<h2>이 책의 이용 조건</h2><p>KanjiVG·KANJIDIC2·JMdict·Kanjium의 데이터를 포함하므로, 이 책의 획순 그림과 사전 정보를 다시 배포할 때는 위 출처를 밝히고 같은 조건(CC BY-SA)을 지켜야 합니다. 개인 학습과 인쇄는 자유입니다.</p>
<h2>더 찾아보기</h2><div class="two" style="line-height:2">'''+''.join(f'<div>{a(u,t)}<br><span class="sub">{s}</span></div>' for u,t,s in [('https://www.aozora.gr.jp/','青空文庫','저작권이 소멸한 일본 문학'),(B+'kokugo_nihongo/kokugo_shisaku/joyokanjihyo_sakuin/','常用漢字表の音訓索引','문화청의 공식 음훈'),('https://kanjivg.tagaini.net/viewer.html','KanjiVG Viewer','이 책에 없는 한자의 획순'),('https://shonagon.ninjal.ac.jp/','少納言','국립국어연구소의 말뭉치 검색')])+'</div>','부록')
