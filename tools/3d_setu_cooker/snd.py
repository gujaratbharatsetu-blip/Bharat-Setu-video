import numpy as np,json,wave,subprocess
TE=61.15;src=open('sndlib.py').read().split('import json')[0].replace('D=62.7','D=67.4');exec(src)
c=[0,2.7,4.0,6.2,10.15,11.75,16.8,18.8,20.6,22.5,25.9,27.25,31.75,33.65,37.7,43.55,48.5,51.9,53.9,57.0,TE]
def hiss(d,lo=1800,hi=9000):t=T(d);return fade(flt(rng.normal(size=len(t)),'band',[lo,hi]),.05,.2)
def whistle(d=1.0):t=T(d);f=2100+60*np.sin(2*np.pi*31*t);return fade(.5*np.sin(2*np.pi*np.cumsum(f)/R)+.6*flt(rng.normal(size=len(t)),'band',[1500,5000]),.06,.25)
def boil(d):
    t=T(d);o=.25*flt(rng.normal(size=len(t)),'low',500)
    for k in range(int(d*14)):
        i=int(rng.uniform(0,d-.1)*R);q=T(.06);f=rng.uniform(300,900);o[i:i+len(q)]+=np.sin(2*np.pi*(f*q+2500*q*q))*np.exp(-q*60)*.5
    return fade(o,.2,.3)
for q in c[1:-1]:add(L,q-.3,whoosh(.6),.13,rng.uniform(-.4,.4))
add(L,0,whistle(1.3),.35);add(L,2.75,boom(),.8);add(L,2.75,twang(98),.4)
add(L,6.3,boil(3.8),.35);add(L,8.5,hiss(1.5),.15)
add(L,10.9,ding(660),.45);add(L,10.9,boom(),.5)
add(L,11.8,boil(9),.28);add(L,11.9,hiss(5,600,2500),.1)
for i in range(6):add(L,14.4+.25*i,tick(),.5)
add(L,16.95,ding(1046),.35);add(L,19.0,creak(1.6),.6)
add(L,20.9,pop(),.4);add(L,21.6,ding(988),.35)
add(L,23.7,whistle(1.8),.5)
add(L,26.1,boom(),.9);add(L,26.1,twang(98),.6)
add(L,27.3,boil(4.4),.25);add(L,29.65,pop(),.6);add(L,29.65,boom(),.4)
add(L,31.9,creak(1.8),.7)
for k in np.arange(31.9,33.6,.42):add(L,k,boom(.4),.4)
add(L,34.9,ding(880),.35);add(L,36.0,pop(),.6);add(L,36.05,hiss(1.5),.4)
add(L,39.4,ding(784),.3);add(L,40.3,pop(),.6);add(L,40.35,hiss(2.6),.3)
add(L,43.7,boom(),.9)
for k in np.arange(44.0,48.3,.6):add(L,k,boom(.4),.35)
add(L,44.8,pop(),.4);add(L,46.4,pop(),.4)
add(L,49.5,hiss(.7,500,2000),.25);add(L,50.45,ding(1320),.45)
add(L,53.0,ding(784),.35);add(L,55.45,boom(),.8);add(L,55.45,twang(98),.6)
add(L,59.6,pop(),.45);add(L,TE,ding(1046),.3);add(L,TE+2.6,pop(),.35)
# score: light pluck, soft bass and shaker (no dhol), A minor/C, 112 bpm
st=60/112/4;hz=lambda m:440*2**((m-69)/12);ch=[(45,57,60,64),(41,53,57,60),(48,55,60,64),(43,55,59,62)]
def pad(m,d):t=T(d);return fade(sum(np.sin(2*np.pi*hz(m)*q*t*(1+dt)+k)/q for q in(1,2,3) for k,dt in((0,.002),(1,-.002))),.3,.4)*.09
def pl(m):t=T(.4);return(np.sin(2*np.pi*hz(m)*t)+.3*np.sin(8*np.pi*hz(m)*t)*np.exp(-t*22))*np.exp(-t*11)
def bs(m):t=T(.3);return np.tanh(1.5*np.sin(2*np.pi*hz(m)*t))*np.exp(-t*8)
def shk():t=T(.05);return flt(rng.normal(size=len(t)),'high',6500)*np.exp(-t*80)
bar=st*16;k=0;t0=0
while t0<TE-.2:
    C=ch[k%4]
    for m in C[1:]:add(mus,t0,pad(m,bar+.4),.5)
    for i in range(16):
        q=t0+i*st
        if q>TE-.2:break
        if i not in(1,5,9,13):add(mus,q,pl(C[1+[0,1,2,1,2,0,1,2][i%8]]+12),.2,.45*np.sin(i*1.7))
        if i in(0,3,6,8,11,14):add(mus,q,bs(C[0]-0),.2)
        if i%2:add(mus,q,shk(),.09)
    t0+=bar;k+=1
for m in(48,55,60,64,67):add(mus,TE,pad(m,5.3),.8)
ch1='highpass=f=80,equalizer=f=250:t=q:w=1:g=-2.5,equalizer=f=3200:t=q:w=1:g=3,equalizer=f=9000:t=q:w=1:g=1.5,deesser=i=0.3,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,aecho=0.8:0.5:18:0.06,loudnorm=I=-16:TP=-1.5'
subprocess.run(['ffmpeg','-v','error','-y','-i','voice/raw.mp3','-af',ch1,'-ar','48000','-ac','1','voice/bh.wav'],check=True)
import sys
for nm,f in(('yt','closing_voice_youtube'),('ig','closing_voice')):subprocess.run(f'ffmpeg -v error -y -i /home/claude/bharat-setu-video/assets/brand/{f}.wav -af loudnorm=I=-16:TP=-1.5 -ar 48000 -ac 1 voice/close_{nm}.wav'.split(),check=True)
rd=lambda f:np.frombuffer(wave.open(f).readframes(10**9),np.int16)/32768.
for nm in('yt','ig'):
 v=rd('voice/bh.wav');v=np.pad(v,(0,max(0,N-len(v))))[:N].copy();cl=rd(f'voice/close_{nm}.wav');print(nm,len(cl)/R);a=int((TE+.15)*R);n=min(len(cl),N-a);v[a:a+n]+=cl[:n]
 rm=lambda x:np.sqrt((x**2).mean());kk=int(.15*R);e=np.convolve(np.abs(v),np.ones(kk)/kk,'same');duck=1-.5*np.clip(e/.05,0,1)
 bed=mus*rm(v)*.12/rm(mus);fx=L*duck[:,None];fx*=rm(v)*.28/rm(fx)
 mx=v[:,None]+bed+fx;mx*=np.minimum(1,(D-np.arange(N)/R)/.5)[:,None];mx=np.tanh(mx)*.95
 q=wave.open(f'mix_{nm}.wav','wb');q.setnchannels(2);q.setsampwidth(2);q.setframerate(R);q.writeframes((mx*32767).astype(np.int16).tobytes());print('ok')
