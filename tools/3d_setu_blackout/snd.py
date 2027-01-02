import numpy as np,json,wave,subprocess
TE=73.35;src=open('sndlib.py').read().split('import json')[0].replace('D=62.7','D=80.0');exec(src)

c=[0,4.15,8.05,10.55,14.55,17.2,19.9,22,27.6,30.75,32.45,37.35,40,44.4,46.55,48.9,55.25,59.9,61.9,65.15,68.65,TE]
def zap(d=.8):t=T(d);return fade(np.tanh(3*np.sin(2*np.pi*110*t))*(rng.random(len(t))>.55)*.4+flt(rng.normal(size=len(t)),'band',[2000,6000])*(np.sin(2*np.pi*37*t)>0),.02,.2)
def hum(d):t=T(d);return fade(flt(rng.normal(size=len(t)),'band',[90,700])+.2*np.sin(2*np.pi*180*t),.15,.2)
for q in c[1:-1]:add(L,q-.3,whoosh(.6),.16,rng.uniform(-.4,.4))
add(L,0,boom(),.5);add(L,5.05,boom(),.8);add(L,5.05,twang(98),.5)
for n in(3,8,9):add(L,c[n],hum(c[n+1]-c[n]),.25)
add(L,27.75,whoosh(1.1),.4);add(L,28.7,hum(3.6),.5)
for q in(30.9,32.6,34.0,61.9):add(L,q,zap(.6),.35)
add(L,42.75,boom(),.8);add(L,42.75,twang(98),.6)
for i in range(5):add(L,44.4+.36*i,ding(784+i*110),.3)
add(L,60.0,boom(),.7);add(L,63.4,ding(1046),.4)
for q in(1.9,11.6,12.2,25,57.05,72.3):add(L,q,pop(),.35)
add(L,55.3,boom(),.6);add(L,TE,ding(1046),.3);add(L,TE+2.6,pop(),.35)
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
