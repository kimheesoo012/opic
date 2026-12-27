"""받아쓰기 음성: python audio.py 확인 | python audio.py 출력폴더 [단원…]. Open JTalk + HTS Voice Mei (합성 음성)"""
import sys,os,subprocess,numpy as np,pyopenjtalk; from base import *
U=units.load(); n=lambda s:re.sub('[、。？「」ー ・！’]','',h(s))
def norm(s):  # 장음·조사 표기를 맞춘다
    s=n(s); return re.sub('[はへをぢづ]',lambda m:dict(は='わ',へ='え',を='お',ぢ='じ',づ='ず')[m[0]],s)
FIX={'壌':'この地方の土壌は、こめづくりに向いている。'}
def text(k): p=re.sub(r'[\[\]]','',k['ex']); return FIX.get(k['c'],ruby.plain(p)),p
def check():
    for u in U:
        for k in u['k']:
            t,p=text(k); a=norm(pyopenjtalk.g2p(t,kana=True)); b=norm(ruby.reading(p)); f=lambda s:re.sub('(?<=[えけせてねめれげぜでべいきしちにひみりぎじびぴょゅおこそとのもろごぞどぼうくすつぬふむゆるぐずぶぷ])[うい](?![んっ])','',s)
            if f(a)!=f(b): print(k['c'],t,'\n   ',a,'\n   ',b)
if sys.argv[1]=='check': check(); sys.exit()
out=sys.argv[1]; want=set(map(int,sys.argv[2:])); os.makedirs(out,exist_ok=True); gap=lambda s,sr:np.zeros(int(s*sr))
for u in U:
    if want and u['n'] not in want: continue
    w=[]
    for i,k in enumerate(u['k'],1):
        t,_=text(k); a,sr=pyopenjtalk.tts(f'{i}番。',speed=1.0); s,_=pyopenjtalk.tts(t,speed=.72); q,_=pyopenjtalk.tts(t,speed=1.0)
        L=max(8,len(t)*.75); w+=[a,gap(.6,sr),q,gap(1.5,sr),s,gap(L,sr),q,gap(2.5,sr)]
    x=np.concatenate(w); x=np.clip(x/np.abs(x).max()*29000,-32767,32767).astype('<i2')
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(sr),'-ac','1','-i','-','-ac','1','-ar','24000','-b:a','32k','-metadata',f'title=日本語の漢字図鑑 {u["n"]}',f'{out}/u{u["n"]:02d}.mp3'],input=x.tobytes(),check=True)
