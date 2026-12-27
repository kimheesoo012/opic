from base import *
import unit
from unit import PAIRS,FORMCH,SHARE
from front import T,J,REV,big
ANS=[]
rj=lambda w,r:f'<span class="ja">{ruby.ruby("{%s:%s}"%(w,r))}</span>'
def items(U,a,b): return [k for u in U if a<=u['n']<=b for k in u['k']]
def best(k): return next((w for w in k['words'] if w['w'] not in JUKU and len(re.findall('[一-鿿々]',w['w']))>1),k['words'][0])
def blank(w,c): return re.sub(c,'<b class="q1">＿</b>',E(w))
class Rev:
    seen={}; pairs=set()
def review(B,U,i):
    a,b_=REV[i-1]; lo=1 if i==1 else REV[i-2][1]+1; rnd=random.Random(100+i)
    new=items(U,lo,b_); old=[k for k in items(U,1,lo-1)]; rnd.shuffle(new); rnd.shuffle(old); old.sort(key=lambda k:Rev.seen.get(k['c'],0))
    pool=(new+old)[:48]; rnd.shuffle(pool)
    for k in pool: Rev.seen[k['c']]=i
    A,Bq,C=pool[:24],pool[24:36],pool[36:]; C+=rnd.sample(A,12-len(C)); rt=f'누적 복습 {i}회 · 1~{b_}단원'
    tb=lambda on:'<div class="tabs">'+''.join(f'<a class="{"on" if on==j else ""}" href="#rv{i}-{j}">{t}</a>' for j,t in enumerate(['그림·뜻 → 한자','읽기·낱말','문장','구별·작문'],1))+f'<a href="#an-rv{i}">정답</a></div>'
    b=f'<h1>누적 복습 {i}회<small>1~{b_}단원을 섞어 냈습니다 · 쓴 날 ＿＿월 ＿＿일</small></h1><p class="sub">순서대로 나온 단원이 아니라 일부러 섞었습니다. 한 번에 떠오르지 않으면 △, 못 쓰면 ×를 표시하고 넘어가세요.</p><div class="rv">'
    for j,k in enumerate(A,1): b+=f'<div class="q">{unit.pics.icon(unit.res(k)[0])}<b>{j}</b> {E(k["core"].split(",")[0])}<div class="c"></div></div>'
    B.page(f'rv{i}-1',b+'</div>',rt,(2,f'{i}회 1~{b_}단원'),tb(1))
    W=[]; src=[k for k in items(U,1,b_)]; rnd.shuffle(src); src.sort(key=lambda k:0 if k in new else 1)
    pick=src[:20]+rnd.sample(src[20:],10); rnd.shuffle(pick)
    for k in pick:
        L=[w for w in k['words'] if w['w']!='時計の針']; W.append(rnd.choice([w for w in L if w['w'] not in {x['w'] for x in W}] or L))
    b=f'<h2 style="margin-top:0">1　읽기를 쓰세요</h2><div class="cols3">'+''.join(f'<div class="it" style="height:9.6mm"><span class="n">{j}</span><span class="ja">{E(w["w"])}</span><u></u></div>' for j,w in enumerate(W,1))+'</div>'
    b+='<h2 style="margin-top:6mm">2　뜻과 읽기를 보고 빈 글자를 쓰세요</h2><div class="cols2">'
    for j,k in enumerate(Bq,1): w=best(k); b+=f'<div class="it" style="height:17.5mm"><span class="n">{j}</span><span class="bx"></span><span class="ja">{blank(w["w"],k["c"])}</span><span class="jg">{w["r"]}</span> {E(w["m"])}</div>'
    B.page(f'rv{i}-2',b+'</div>',rt,None,tb(2))
    b='<h2 style="margin-top:0">3　읽기를 보고 한자로</h2>'+''.join(f'<div class="sq" style="height:18.6mm"><span class="no">{j}</span><span>{ex(k,"ask")}</span></div>' for j,k in enumerate(C,1))
    B.page(f'rv{i}-3',b,rt,None,tb(3))
    ok=set(k['c'] for k in items(U,1,b_)); P=sorted([p for p in PAIRS if p['cs'] not in Rev.pairs],key=lambda p:(-len(set(p['cs'])&ok)/len(p['cs'])))[:5]; Rev.pairs|={p['cs'] for p in P}; Q=[]
    for p in P:
        cs=list(p['cs']); rnd.shuffle(cs)
        for c in cs[:3]: Q.append((p,c))
    rnd.shuffle(Q); Q=Q[:12]
    b='<h2 style="margin-top:0">4　알맞은 글자를 골라 쓰세요</h2><div class="cols2">'
    for j,(p,c) in enumerate(Q,1): w=p['w'][c]; b+=f'<div class="it" style="height:16.4mm"><span class="n">{j}</span><span class="bx"></span><span class="ja">{blank(w[0],c)}</span><span class="jg">{w[1]}</span> {E(w[2])}<u></u><span class="ja" style="font-size:11pt;color:var(--g)">{"・".join(p["cs"])}</span></div>'
    six=rnd.sample(new,6); TH=['어제 있었던 일','내가 좋아하는 곳','요즘 자주 하는 일','고치고 싶은 버릇','친구에게 권하는 것','최근에 읽거나 본 것','앞으로 하고 싶은 일']
    b+=f'</div><h2 style="margin-top:6mm">5　여섯 글자로 짧은 글<small>주제: {TH[i-1]} · 네 글자 이상을 넣어 다섯 문장으로</small></h2><p class="ja" style="font-size:19pt;letter-spacing:.3em">{"".join(k["c"] for k in six)}</p>'+lines(9)+'<h2>6　되돌아보기</h2><p style="font-size:9.4pt;line-height:2">못 쓴 글자 ＿＿＿＿＿＿＿＿＿＿＿＿　헷갈린 짝 ＿＿＿＿＿＿＿＿　다음 복습일 ＿＿월 ＿＿일</p>'
    B.page(f'rv{i}-4',b,rt,None,tb(4))
    li=lambda L:'<p class="ans">'+''.join(f'<span><i>{j}</i>{x}</span> ' for j,x in enumerate(L,1))+'</p>'
    ANS.append((f'an-rv{i}',f'누적 복습 {i}회',f'<h3>그림·뜻 → 한자</h3>'+li([f'<a class="ja" href="#k-{k["c"]}">{k["c"]}</a>' for k in A])+'<h3>읽기</h3>'+li([w['r'] for w in W])+'<h3>빈 글자</h3>'+li([f'<a class="ja" href="#k-{k["c"]}">{best(k)["w"]}</a>' for k in Bq])+'<h3>문장</h3>'+li([J(ex(k)) for k in C])+'<h3>구별</h3>'+li([J(p['w'][c][0]) for p,c in Q])))
def atlas(B):
    n=4
    for i in range(0,len(PAIRS),n):
        j=i//n+1; B.page(f'pr{j}',('<h1>닮은 글자 도감<small>붉은 획이 구별점</small></h1>' if not i else '')+''.join(unit.pairhtml(p) for p in PAIRS[i:i+n]),'닮은 글자 도감',(1,'닮은 글자 도감') if not i else None)
def pquiz(B):
    Q=[(p,c) for p in PAIRS for c in p['cs']]; random.Random(7).shuffle(Q); N=60; o=[]
    for s in range(0,len(Q),N):
        j=s//N+1; h1='<h1>구별 문제<small>고른 글자를 빈칸에 써 넣으세요</small></h1>' if not s else ''
        B.page(f'pq{j}',h1+'<div class="cols3">'+''.join(f'<div class="it" style="height:{11.6 if j==1 else 12.2}mm"><span class="n">{t}</span><span style="line-height:1.25"><span class="ja">{blank(p["w"][c][0],c)}</span> <span class="jg" style="font-size:7.6pt">{p["w"][c][1]}</span><br><span class="ja" style="font-size:9.6pt;color:var(--g)">{"・".join(p["cs"])}</span></span></div>' for t,(p,c) in enumerate(Q[s:s+N],s+1))+'</div>','닮은 글자 도감',(1,'구별 문제') if not s else None)
    ANS.append(('an-pq','닮은 글자 구별 문제','<p class="ans">'+''.join(f'<span><i>{t}</i>{J(c)}</span> ' for t,(p,c) in enumerate(Q,1))+'</p>'))
def diag(B,U):
    D={u['n']:u for u in U}; rnd=random.Random(3); A=[(n,rnd.choice(D[n]['k'])) for n in range(1,21)]
    b='<h1>진단 검사<small>약 25분 · 사전 없이</small></h1><p style="font-size:9.4pt">어디서 시작할지 정하는 검사입니다. 점수보다 어떤 종류를 틀렸는지가 중요합니다. 번호 옆 파란 글씨를 누르면 그 글자를 배우는 단원이 열립니다.</p><h2>1　뜻과 읽기를 보고 쓰기</h2><div class="cols2">'
    for j,(n,k) in enumerate(A,1): w=best(k); b+=f'<div class="it" style="height:18.4mm"><span class="n">{j}</span><span class="bx"></span><span class="ja">{blank(w["w"],k["c"])}</span><span class="jg">{w["r"]}</span> {E(w["m"])}<u></u><a class="lk" style="font-size:7.4pt" href="#u{n:02d}-z">{n}단원</a></div>'
    B.page('diag1',b+'</div>','진단 검사',(1,'진단 검사'))
    C=[(n,rnd.choice([(k,w) for k in D[n]['k'] for w in k['words'] if w['w'] not in JUKU])) for n in range(21,33)]; P=rnd.sample(PAIRS,10); Q=[(p,rnd.choice(p['cs'])) for p in P]
    b='<h2 style="margin-top:0">2　읽기 쓰기</h2><div class="cols3">'+''.join(f'<div class="it" style="height:12mm"><span class="n">{j}</span><span class="ja">{E(kw[1]["w"])}</span><u></u><a class="lk" style="font-size:7pt" href="#u{n:02d}-z">{n}단원</a></div>' for j,(n,kw) in enumerate(C,21))+'</div>'
    b+='<h2 style="margin-top:6mm">3　알맞은 글자 고르기</h2><div class="cols2">'+''.join(f'<div class="it" style="height:14.4mm"><span class="n">{j}</span><span class="ja">{blank(p["w"][c][0],c)}</span><span class="jg">{p["w"][c][1]}</span> {E(p["w"][c][2])}<u></u><span class="ja" style="color:var(--g)">{"・".join(p["cs"])}</span></div>' for j,(p,c) in enumerate(Q,33))+'</div>'
    b+='<h2 style="margin-top:6mm">결과로 시작할 곳 정하기</h2>'+T(['틀린 곳','먼저 할 일'],[['1번에서 6개 이상','1단원부터 차례로. 22mm 칸을 모두 쓰고 ‘안 보고 쓰기’를 거르지 않습니다'],['1번은 맞고 2번에서 4개 이상','21단원(소리 부품)부터 하고, 부수 단원은 도감과 안 보고 쓰기만'],['3번에서 3개 이상','단원을 나가면서 닮은 글자 도감을 하루 한 묶음씩'],['모두 합해 5개 이하','틀린 단원만 하고 누적 복습 7회 → 낱말 가족 → 실제로 쓰기로']],[56,126])+'<p style="font-size:9.6pt;margin-top:3mm">쓰기 ＿＿/20　읽기 ＿＿/12　구별 ＿＿/10　시작할 단원 ＿＿　날짜 ＿＿월 ＿＿일</p><p class="sub">검사 범위는 이 책의 252자입니다. 상용한자 전체나 JLPT 급수를 판정하지 않습니다.</p>'
    B.page('diag2',b,'진단 검사')
    s=lambda L,a:'<p class="ans">'+''.join(f'<span><i>{j}</i>{x}</span> ' for j,x in enumerate(L,a))+'</p>'
    ANS.insert(0,('an-diag','진단 검사',s([J(best(k)['w']) for n,k in A],1)+s([kw[1]['r'] for n,kw in C],21)+s([J(p['w'][c][0]) for p,c in Q],33)))
def early():
    on=lambda c:re.sub('[（）]','',INFO[c]['on'][0])
    ANS.insert(1,('an-front','처음에 나온 연습','<h3>스스로 나누어 보기</h3><p class="ans">'+''.join(f'<span>{J(x)}</span> ' for x in ['想=木+目+心 (부수 心)','努=女+又+力 (부수 力)','空=穴+工 (부수 穴)','築=竹+工+凡+木 (부수 竹)','慕=莫+⺗ (부수 心)','導=道+寸 (부수 寸)'])+'</p><h3>소리 부분으로 짐작하기</h3><p class="ans">'+''.join(f'<span>{J(w)}</span> ' for w in ['漠 バク','胞 ホウ','嬢 ジョウ','購 コウ','膜 マク','販 ハン'])+'</p><h3>한국 한자음에서 짐작하기</h3><p class="ans">'+''.join(rj(*w)+' ' for w in [('約束','やくそく'),('決心','けっしん'),('親切','しんせつ'),('完成','かんせい'),('確実','かくじつ'),('急行','きゅうこう'),('特別','とくべつ'),('観察','かんさつ')])+'</p>'))
def answers(B):
    # 높이를 어림해 쪽을 나눈다
    pg=[];cur='';h_=0
    for id,t,b in ANS:
        n=len(re.sub('<[^>]+>','',b)); est=16+n*.3+b.count('<h3>')*7
        if 'rv' in id: est=126 if h_ else 124
        if h_+est>(236 if not pg else 251) and cur: pg.append(cur); cur='';h_=0
        cur+=f'<h2 id="{id}">{t}</h2>{b}'; h_+=est
    pg.append(cur)
    for i,x in enumerate(pg,1): B.page(f'an{i}',('<h1>정답<small>한자를 누르면 그 글자의 쪽으로 갑니다</small></h1>' if i==1 else '')+x,'정답',(1,'정답') if i==1 else None)
def family(B):
    F={}
    for l in open(f'{D}/family.txt',encoding='utf8'): c,w,n=l.rstrip().split('|'); F.setdefault(c,[]).append((*w.split('/'),n))
    K=list(F); 
    for i in range(0,len(K),3):
        b='<h1>낱말 가족<small>한 글자에서 뻗어 나가는 낱말과 말맛</small></h1>' if not i else ''
        for c in K[i:i+3]:
            tt=''.join(f'<tr><td>{rj(w,r)}</td><td><b>{E(m)}</b>　{E(n)}</td><td style="width:34mm;border-left:.2mm dashed var(--r)"></td></tr>' for w,r,m,n in F[c][:6]); more=' '.join(f'{rj(w,r)} {E(m)}' for w,r,m,n in F[c][6:])
            b+=f'<div class="fw"><div><a href="#k-{c}">{big(c,36,c not in "切結")}</a>{E(HUN[c])}<br><span class="sub">{more}</span></div><table>{tt}</table></div>'
        B.page(f'fa{i//3+1}',b,'낱말 가족',(1,'낱말 가족') if not i else None)
US=[('하루 일기','있었던 일 하나, 그때의 기분, 내일 할 일을 세 문장씩 씁니다.',['今日は、朝から雨が降っていた。','思ったより早く終わって、ほっとした。'],'海話進落情寝'),
('메모 남기기','집을 비우는 동안 부탁할 일을 식구에게 쪽지로 남깁니다.',['冷蔵庫にお茶が入っています。','遅くなるので、先に寝ていてください。'],'茶冷遅帰押開'),
('방법 설명','라면 끓이기, 자전거 타기처럼 잘 아는 일을 순서대로 설명합니다.',['まず、お湯を沸かします。','最後に、火を止めて三分待ちます。'],'熱煮切待投包'),
('강의 필기','영상이나 강의를 5분 듣고 핵심 낱말만 받아 적은 뒤, 세 문장으로 정리합니다.',['つまり、原因は二つある。','次の点に注意が必要だ。'],'講議識構説較'),
('글 요약','신문 기사나 책의 한 단락을 읽고 덮은 다음, 세 문장으로 요약합니다.',['筆者は、読書の効果について述べている。','結論として、習慣が大切だという。'],'結続進認効験'),
('의견 쓰기','‘손글씨는 계속 필요한가’에 대해 까닭 둘을 들어 씁니다.',['私は、必要だと思う。その理由は二つある。','確かに不便な面もあるが、それでも価値がある。'],'価効利認持組'),
('엽서','여행지에서 친구에게 보내는 엽서입니다. 풍경 하나, 먹은 것 하나, 인사로 끝냅니다.',['お元気ですか。私は今、海の近くの町にいます。','帰ったら、またゆっくり話しましょう。'],'海湖桜橋宿紅'),
('그림을 말로','방의 모습을 그림 없이 글로만 설명합니다. 위치를 나타내는 말을 넣습니다.',['窓の横に、古い机が置いてある。','棚の上には、小さな時計がある。'],'板鏡紙館階管'),
('몸 상태 설명','병원 접수 종이에 쓰듯 증상을 씁니다.',['昨日の夜から、頭が痛いです。','熱はありませんが、せきが続いています。'],'症痛熱腹薬吐'),
('감사 편지','도와준 사람에게 고마움을 전합니다. 무엇이 어떻게 도움이 되었는지 구체적으로 씁니다.',['先日は、お忙しい中ありがとうございました。','おかげさまで、無事に終えることができました。'],'礼忙情貸返福'),
('약속 정하기','만날 날과 곳을 정하는 글을 씁니다. 안 되는 날의 까닭도 적습니다.',['土曜日の午後は、空いていますか。','駅の改札の前で待っています。'],'待都郵近遅時'),
('받아쓴 뒤 고치기','뉴스나 짧은 영상의 한 문장을 받아쓰고, 자막이나 원문과 견주어 고칩니다.',['聞き取れなかった所は、かなで書いておく。','直した字を、もう一度だけ書く。'],'聞誤検認放情')]
def usage(B):
    for i in range(0,12,2):
        b='<h1>실제로 쓰기<small>사전을 보지 않고 먼저, 확인은 나중에</small></h1><p class="sub">예문은 이 책이 만든 문장입니다. 그대로 베끼지 말고 자기 일로 바꾸어 쓰세요. 기억나지 않는 한자는 가나로 쓰고 나중에 붉은 펜으로 고칩니다.</p>' if not i else ''
        for j in (i,i+1):
            t,d,e,k=US[j]; b+=f'<div style="height:{118 if i else 111}mm;border-top:.3mm solid var(--r);padding-top:2mm"><h2 style="margin-top:0">과제 {j+1}　{t}</h2><p style="font-size:9.4pt">{d}</p><p style="font-size:9.4pt"><span class="tag">쓸 만한 표현</span>{"　".join(J(R(x)) for x in e)}</p><p style="font-size:9.4pt"><span class="tag">넣어 볼 한자</span><span class="ja" style="font-size:15pt;letter-spacing:.2em">{k}</span></p>{lines(7 if i else 6)}<p class="sub">전체 한자 ＿＿자 · 안 보고 쓴 한자 ＿＿자 · 다시 볼 글자 ＿＿＿＿＿＿</p></div>'
        B.page(f'us{i//2+1}',b,'실제로 쓰기',(1,'실제로 쓰기 12과제') if not i else None)
    b='<h1>속도와 정확도 기록</h1><p style="font-size:9.6pt;line-height:1.75">같은 문장을 다시 쓸 때만 견줄 수 있습니다. 문장 하나를 정해 두고 한 달에 두 번 재세요. 1분에 쓴 글자 수 = 글자 수 ÷ 초 × 60. 틀린 획이 있거나 읽히지 않으면 속도 칸을 비워 둡니다.</p><p class="ja" style="font-size:14pt;line-height:2">기준 문장　'+R('友人と話しながら、駅までの道をゆっくり歩いて帰った。')+'</p><p class="sub">부호를 뺀 글자 수 24자</p>'
    b+='<table class="b2" style="margin-top:3mm"><tr>'+''.join(f'<th>{x}</th>' for x in ['날짜','걸린 시간(초)','1분에 쓴 글자','틀린 글자','남이 읽을 수 있나 ○△×','무너진 부품·다음에 고칠 곳'])+'</tr>'+('<tr>'+'<td style="height:9.6mm;border-left:.2mm solid var(--r)"></td>'*6+'</tr>')*20+'</table>'
    B.page('sp',b,'실제로 쓰기',(1,'속도와 정확도 기록'))
MAS=['모양','뜻','읽기','음훈','안 보고','문장','빨리']
def mtable(rows): return '<table class="mt"><tr><th style="width:8mm">字</th><th>훈음</th>'+''.join(f'<th style="width:6.7mm">{x.replace(" ","<br>")}</th>' for x in MAS)+'</tr>'+rows+'</table>'
def records(B,U):
    K=[k for u in U for k in u['k']]; n=80
    for i in range(0,len(K),n):
        f=lambda L:mtable(''.join(f'<tr><td><a class="ja" style="font-size:12pt;line-height:1" href="#k-{k["c"]}">{k["c"]}</a></td><td>{E(k["hun"])}</td>'+'<td></td>'*7+'</tr>' for k in L)); L=K[i:i+n]
        B.page(f'ms{i//n+1}',('<h1>숙달표<small>할 수 있는 것에만 날짜나 ○</small></h1>' if not i else '')+f'<div class="cols2">{f(L[:40])}{f(L[40:])}</div>','숙달표',(1,'숙달표 252자') if not i else None)
    for j in (1,2): B.page(f'er{j}',err(j==1),'오답 기록',(1,'오답 기록') if j==1 else None)
def err(h1=True): return ('<h1>오답 기록</h1><p class="sub">갈래: 가 부품을 빠뜨림 · 나 닮은 글자와 섞음 · 다 획의 길이나 방향 · 라 소리가 같은 다른 글자 · 마 送り仮名 · 바 아예 떠오르지 않음 · 사 한국식 옛 글자</p>' if h1 else '')+'<table class="b2"><tr>'+''.join(f'<th>{x}</th>' for x in ['날짜','틀리게 쓴 것','바르게(크게)','갈래','막힌 부품·까닭','다시 쓴 날 1·3·7·30일'])+'</tr>'+('<tr><td style="height:15.6mm;width:15mm"></td><td style="border-left:.2mm solid var(--r);width:30mm"></td><td style="border-left:.2mm solid var(--r);width:30mm"></td><td style="border-left:.2mm solid var(--r);width:13mm"></td><td style="border-left:.2mm solid var(--r)"></td><td style="border-left:.2mm solid var(--r);width:44mm"></td></tr>')*(14 if h1 else 15)+'</table>'
def forms(B,toc=1):
    rt='빈 양식'; g=lambda n,c,r:'<div class="gr %s" style="margin-top:0">%s</div>'%({'':'','c25':'g25'}[c],f'<div class="c {c}"></div>'*n*r)
    B.page('fo1','<h1>빈 양식<small>22mm 칸</small></h1>'+g(8,'',11),rt,(toc,'빈 양식'))
    B.page('fo2','<h1>빈 양식<small>25mm 칸</small></h1>'+g(7,'c25',9),rt)
    B.page('fo3','<h1>빈 양식<small>노트 크기 줄</small></h1>'+lines(27,'s'),rt)
    card='<div style="border:.3mm solid var(--r);border-radius:1.5mm;height:121mm;padding:3mm;font-size:8.6pt;line-height:1.5"><div style="display:flex;gap:3mm"><div class="c c25"></div><div style="flex:1">훈음 ＿＿＿＿＿＿＿<br>음 ＿＿＿＿ 훈 ＿＿＿＿<br>부수 ＿＿ 획수 ＿＿<br>닮은 글자 ＿＿＿＿＿</div></div><p style="margin-top:2mm">부품으로 나누면</p><div class="ln s"></div><p>확인한 자원과 본 곳</p><div class="ln s"></div><p>내가 지은 이야기(창작)</p><div class="ln s"></div><p>기억 그림</p><div style="border:.2mm dashed var(--r);height:21mm"></div><p>낱말과 문장</p><div class="ln s"></div></div>'
    B.page('fo4','<h1>기억 카드</h1><div class="cols2" style="gap:4mm">'+card*4+'</div>',rt)
    B.page('fo5',err().replace('<h1>오답 기록','<h1>빈 양식<small>오답 기록</small>'),rt)
    row='<tr><td></td><td></td>'+'<td></td>'*7+'</tr>'
    B.page('fo6','<h1>빈 양식<small>숙달표</small></h1><div class="cols2">'+mtable(row*40)*2+'</div>',rt)
    B.page('fo7','<h1>빈 양식<small>복습 달력</small></h1><table class="b2"><tr>'+''.join(f'<th>{x}</th>' for x in ['공부한 것','첫날','1일 뒤','3일 뒤','7일 뒤','14일 뒤','30일 뒤','60일 뒤'])+'</tr>'+('<tr><td style="height:8.4mm;width:44mm"></td>'+'<td style="border-left:.2mm solid var(--r)"></td>'*7+'</tr>')*28+'</table>',rt)
def bushu(B,U):
    un={r:u for u in U if u['kind']=='R' for r in unit.RADNO[u['n']]}; rows=[]
    for i,(c,jn,kn) in enumerate(BUSHU,1):
        L=sorted((x for x in INFO if INFO[x]['rad']==i),key=lambda x:int(INFO[x]['freq'] or 9999)); f=f'<a class="lk" href="#{unit.pid(un[i],"z")}">{un[i]["n"]}단원</a>' if i in un else ''
        rows.append(f'<tr><td style="color:var(--g);font-size:7pt">{i}</td><td class="ja" style="font-size:12.5pt">{c}</td><td style="line-height:1.15;white-space:normal"><span class="jg" style="font-size:7.6pt">{"・".join(jn.split("・")[:2])}</span><br><span style="font-size:7.2pt;color:var(--g)">{kn}</span></td><td style="font-size:7.4pt;text-align:right">{len(L) or "–"}</td><td class="ja" style="font-size:9.6pt">{"".join(L[:4])}</td><td style="font-size:7pt">{f}</td></tr>')
    n=72
    for s in range(0,214,n):
        t=lambda R_:'<table class="b2 bu"><tr><th>번호</th><th>부수</th><th>이름</th><th>자수</th><th>보기</th><th></th></tr>'+''.join(R_)+'</table>'; q=rows[s:s+n]
        B.page(f'bu{s//n+1}',('<h1>214 부수 색인<small>자수는 상용한자 안에서 그 부수에 드는 글자 수</small></h1>' if not s else '')+f'<div class="cols2">{t(q[:n//2])}{t(q[n//2:])}</div>','부수 색인',(1,'214 부수 색인') if not s else None)
def soundfam(B):
    F={}
    for c in INFO:
        for g in KVG[c]['g']:
            if g.get('ph') and g.get('d'): F.setdefault(re.split(r'[V\s\d/]',g['ph'])[0],[]).append(c); break
    F={k:v for k,v in F.items() if len(v)>=3 and len(k)==1}; KS=sorted(F,key=lambda k:-len(F[k])); H=[];tot=0
    g=lambda k:f'<div class="sfx"><b>{k}</b><div>'+''.join(f'<span>{"<a href=#k-"+c+">" if c in unit.KIDS else ""}<i{" style=color:var(--b)" if c in unit.KIDS else ""}>{c}</i>{re.sub("[（）]","",INFO[c]["on"][0]) if INFO[c]["on"] else "–"}{"</a>" if c in unit.KIDS else ""}</span>' for c in F[k])+'</div></div>'
    cols=[[]];hh=0
    for k in KS:
        z=1.4+9.1*(-(-len(F[k])//6)); lim=(232 if len(cols)<3 else 250)
        if hh+z>lim: cols.append([]); hh=0
        cols[-1].append(g(k)); hh+=z
    for i in range(0,len(cols),2): B.page(f'sf{i//2+1}',(f'<h1>소리 가족표<small>소리 부분 {len(F)}개 · 상용한자 {sum(map(len,F.values()))}자</small></h1><p class="sub">KanjiVG가 소리 부분으로 표시한 정보에서 셋 이상 모인 것만 뽑았습니다. 글자 아래는 대표 음독 하나입니다. 빠진 가족이 있을 수 있습니다.</p>' if not i else '')+f'<div class="cols2"><div>{"".join(cols[i])}</div><div>{"".join(cols[i+1]) if i+1<len(cols) else ""}</div></div>','소리 가족표',(1,'소리 가족표') if not i else None)
def index(B,U):
    K=[k for u in U for k in u['k']]
    def put(id,title,rows,ncol,mm,first,small=''):
        cap=int(first//mm); cap2=int(252//mm); s=0;j=1
        while s<len(rows):
            c=cap if j==1 else cap2; q=rows[s:s+c*ncol]
            B.page(f'{id}{j}',(f'<h1>{title}<small>{small}</small></h1>' if j==1 else '')+f'<div class="cols{ncol}">'+''.join(f'<div>{"".join(q[x*c:(x+1)*c])}</div>' for x in range(ncol))+'</div>','색인',(1,title) if j==1 else None); s+=c*ncol; j+=1
    r=lambda a,b_,p,mm:f'<div class="it" style="height:{mm}mm;border:0">{a} {b_}<u></u><a class="lk" href="#{p}">@@{p}@@</a></div>'
    put('ix','한자 색인',[r(f'<span class="ja" style="font-size:12pt">{k["c"]}</span>',E(k['hun']),f'k-{k["c"]}',5.5) for k in sorted(K,key=lambda k:(k['hun'].split()[-1],k['c']))],4,5.5,236,'한국 음의 가나다 차례')
    S={}
    for k in K:
        for w in k['words']:
            x=winfo(w['w'],w['r'],k['c'])[1]
            if x: S.setdefault((h(re.sub('[（）]','',x)).replace('-',''),x),set()).add(k['c'])
    L=[(y,x,c) for (y,x),cs in S.items() for c in cs]; L.sort()
    put('iy','음훈 색인',[r(f'<span class="jg" style="font-size:8pt">{rd(x)}</span>',f'<span class="ja" style="font-size:11.4pt">{c}</span>',f'k-{c}',4.9) for y,x,c in L],5,4.9,234,'이 책의 낱말에 나온 읽기 · 가타카나는 음, 히라가나는 훈')
    P={}
    for k in K:
        for g in KVG[k['c']]['g']:
            e=g.get('e') or ''
            if len(e)==1 and e!=k['c'] and ord(e)>0x2E00: P.setdefault(e,[]).append(k['c'])
    P={e:list(dict.fromkeys(v)) for e,v in P.items()}; P={e:v for e,v in P.items() if len(v)>=3 and e in unit.KLEE and e not in '丶丿一丨亅乙'}
    rows=[]
    for e in sorted(P,key=lambda e:(-len(P[e]),e)):
        v=P[e]; rows.append(f'<div class="sfx" style="align-items:center"><b>{e}</b><div style="font-size:12.4pt;line-height:1.35" class="ja">'+' '.join(f'<a href="#k-{c}">{c}</a>' for c in v)+'</div></div>')
    est=[1.4+max(8,5.95*(-(-len(P[e])//13))) for e in sorted(P,key=lambda e:(-len(P[e]),e))]; cols=[[]];hh=0
    for x,z in zip(rows,est):
        if hh+z>(236 if len(cols)<3 else 250): cols.append([]);hh=0
        cols[-1].append(x);hh+=z
    for i in range(0,len(cols),2): B.page(f'cx{i//2+1}',('<h1>구성 요소 색인<small>이 책의 252자에 세 번 이상 나오는 부품</small></h1>' if not i else '')+f'<div class="cols2"><div>{"".join(cols[i])}</div><div>{"".join(cols[i+1]) if i+1<len(cols) else ""}</div></div>','색인',(1,'구성 요소 색인') if not i else None)
def sources(B):
    a=lambda u,t:f'<a class="lk" href="{u}">{t}</a>'
    b='<h1>출처와 이용 조건</h1><h2>자료</h2>'+T(['무엇','어디서','이용 조건'],[
    ['획순·획의 모양·부품 정보',a('https://kanjivg.tagaini.net/','KanjiVG')+' © Ulrich Apel. 획을 색과 화살표로 다시 그림','CC BY-SA 3.0'],
    ['음훈·획수·부수 번호·낱말 대조',a('https://www.edrdg.org/wiki/index.php/KANJIDIC_Project','KANJIDIC2')+' · '+a('https://www.edrdg.org/jmdict/j_jmdict.html','JMdict')+', Electronic Dictionary Research and Development Group','CC BY-SA 4.0'],
    ['음훈의 범위·자형',a('https://www.bunka.go.jp/kokugo_nihongo/sisaku/joho/joho/kijun/naikaku/kanji/','문화청 常用漢字表')+' · 常用漢字表の字体・字形に関する指針','내용 확인에 사용'],
    ['자원의 확인',a('https://www.kanjipedia.jp/','漢字ペディア')+' 「なりたち」(『角川新字源 改訂新版』). 사실만 확인하고 문장은 새로 씀','링크와 확인'],
    ['부수의 옛 모양 그림',a('https://kanjialive.com/214-traditional-kanji-radicals/','Kanji alive')+' © Harumi Hibino Lory and Arno Bosse','CC BY 4.0'],
    ['기억 그림',a('https://openmoji.org/','OpenMoji')+' 선 그림. 색을 바꾸어 씀','CC BY-SA 4.0'],
    ['한국 한자음 대조',a('https://github.com/libhangul/libhangul','libhangul')+' 한자 사전','BSD'],
    ['글꼴','Klee One · 手習い実用体(Zen Kurenaido를 줄여 이름을 바꿈) · Zen Old Mincho · Zen Kaku Gothic New · Pretendard. 드문 부품 글자 몇은 IPAゴシック','SIL OFL 1.1 / IPA Font License'],
    ['받아쓰기 음성','Open JTalk + HTS Voice “Mei”(MMDAgent Project Team, 나고야공업대학). 합성 음성이며 사람의 녹음이 아님','CC BY 3.0']],[36,108,38])
    b+='<h2>더 찾아볼 곳</h2>'+T(['사이트','쓰는 때'],[[a('https://nihongokanji.com/2306','nihongokanji.com'),'부품으로 나누어 외우는 설명과 암기 자료. 글자별 주소가 일정하지 않아 검색 링크로 이음'],[a('https://www.kanshudo.com/components','Kanshudo Components'),'부품으로 글자 찾기'],[a('https://kanjialive.com/','Kanji alive'),'획순 영상과 사람이 녹음한 낱말 발음'],[a('https://tsukubawebcorpus.jp/search/','筑波ウェブコーパス')+' · '+a('https://clrd.ninjal.ac.jp/bccwj/en/','BCCWJ'),'낱말이 실제로 어떻게 이어지는지 확인'],[a('https://www.ninjal.ac.jp/','国立国語研究所')+' · '+a('https://www.jpf.go.jp/','国際交流基金'),'일본어 연구와 교육 자료']],[58,124])
    B.page('src',b,'출처',(1,'출처와 이용 조건'))
    b='<h2 style="margin-top:0">연구</h2><ul style="font-size:9.2pt;line-height:1.75">'+''.join(f'<li>{x}</li>' for x in [
    'Cepeda 외(2006) 분산 학습의 종합 분석. '+a('https://pubmed.ncbi.nlm.nih.gov/16719566/','PubMed'),
    'Wiley·Rapp(2021) 손으로 쓰기와 글자 학습. '+a('https://journals.sagepub.com/doi/abs/10.1177/0956797621993111','Psychological Science'),
    '섞어 익히기와 범주의 닮음. '+a('https://link.springer.com/article/10.3758/s13421-013-0371-0','Memory & Cognition'),
    '되풀이 쓰기와 기억. '+a('https://pubmed.ncbi.nlm.nih.gov/7731365/','PubMed'),
    'Thomas, 허공에 쓰기와 한자 학습. '+a('https://www.researchgate.net/publication/280914664_Air_Writing_as_a_Technique_for_the_Acquisition_of_Sino-Japanese_Characters_by_Second_Language_Learners','ResearchGate'),
    '상용한자의 형성자 비율(石沢의 조사 인용). '+a('https://www.jstage.jst.go.jp/article/jslk/10/0/10_46/_pdf/-char/en','J-STAGE'),
    '소리 부분을 쓰는 한자 지도. '+a('https://cir.nii.ac.jp/crid/1390282680811501824','CiNii'),
    '자원 그림을 넣은 한자 교재. '+a('https://www.jstage.jst.go.jp/article/jslk/11/0/11_36/_pdf/-char/en','J-STAGE'),
    '한국인 학습자의 한자 쓰기 오류. '+a('https://www.kci.go.kr/kciportal/landing/article.kci?arti_id=ART001744694','KCI')])+'</ul>'
    b+='<h2>확인한 것과 확인하지 못한 것</h2><ul style="font-size:9.2pt;line-height:1.75"><li>252자의 자원 갈래(상형·지사·회의·형성)는 漢字ペディア와 하나씩 맞추어 보았습니다. 학설이 갈리는 글자가 있으므로 하나의 사전에 따른 설명으로 읽어 주세요.</li><li>낱말의 읽기는 JMdict로, 음훈의 범위는 상용한자표를 옮긴 자료로 대조했습니다.</li><li>획순은 KanjiVG를 그대로 따랐습니다. 문부과학성의 지침도 획순은 하나로 못 박지 않으므로 다른 책과 다를 수 있습니다.</li><li>예문과 이야기는 이 책을 위해 인공지능의 도움으로 새로 지은 것입니다. 일본어 원어민이나 교사의 감수는 받지 않았습니다. 어색한 문장이 있으면 사전과 말뭉치로 확인하세요.</li><li>연구는 초록과 요약으로 확인했습니다. 논문 전체를 검토한 것이 아닙니다.</li><li>筑波ウェブコーパス는 이 책을 만드는 동안 접속이 되지 않아 자료로 쓰지 못했고, nihongokanji.com의 설명 글은 옮기지 않았습니다.</li></ul><h2>이 책의 이용 조건</h2><p style="font-size:9.2pt;line-height:1.75">KanjiVG의 획 자료(CC BY-SA 3.0)와 KANJIDIC2·JMdict·OpenMoji(CC BY-SA 4.0)를 가공해 담았으므로, 이 책과 원자료는 CC BY-SA 4.0으로 나눕니다. 위 출처를 함께 적으면 고치거나 나누어 쓸 수 있습니다. 글꼴은 각각의 OFL을 따릅니다.</p>'
    B.page('src2',b,'출처')
