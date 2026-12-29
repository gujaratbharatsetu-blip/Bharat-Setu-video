import numpy as np,json,wave,subprocess
src=open('/home/claude/bharat-setu-video/tools/3d_setu_patang/snd.py').read().split('import json')[0].replace('D=62.7','D=73.0');exec(src)
W=json.load(open('pub/words.json'));w=lambda i:W[i][1]
def eng(f0,f1,d):
    t=T(d);p=2*np.pi*np.cumsum(np.linspace(f0,f1,len(t)))/R;x=np.tanh(2.2*(np.sin(p)+.6*np.sin(2*p+.4)+.35*np.sin(3*p)))*(.7+.3*np.sin(p/2));return flt(x,'low',700)+.25*flt(rng.normal(size=len(t)),'band',[300,1400])
def hiss(d,up=1):t=T(d);e=np.minimum(1,t*20)*np.minimum(1,(d-t)*8);return flt(rng.normal(size=len(t)),'band',[1800,7500])*e*(np.linspace(1,.4,len(t)) if up else 1)
def thud():t=T(.5);return np.sin(2*np.pi*(62*t+8*(1-np.exp(-t*30))))*np.exp(-t*9)+.5*flt(rng.normal(size=len(t)),'low',600)*np.exp(-t*18)
def horn(d,f=311):t=T(d);return fade(sum(np.tanh(2*np.sin(2*np.pi*f*q*t)) for q in(1,1.26)),.02,.05)*.4
def boing():t=T(.7);return np.sin(2*np.pi*(260*t+1.2*np.sin(2*np.pi*9*t)*np.exp(-t*4)))*np.exp(-t*5)
def crackS():
    x=np.zeros(int(.6*R))
    for q in range(9):
        i=int(rng.uniform(0,.35)*R);n=int(.12*R);x[i:i+n]+=rng.normal(size=n)*np.exp(-np.arange(n)/R*70)*rng.uniform(.5,1)
    return flt(x,'band',[300,6000])
idx=[7,9,12,16,20,24,32,36,46,52,56,61,68,72,77,83,87,90,99,101,113,120,123,133,138,143,152,158];cuts=[0]+[w(i)-.06 for i in idx]+[67.45]
# cuts[n] = start of shot n in main.js
for c in cuts[1:]:add(L,c-.35,whoosh(.65),.22,rng.uniform(-.4,.4))
for n in(0,1,3,4,5,8,9,10,13,15,22,23,26,28):
    a,b=cuts[n],cuts[n+1];add(L,a-.05,fade(eng(56,64,b-a+.1),.06,.1),.36)
P=lambda t,g=.4:add(L,t,pop(),g)
for t in [cuts[0],cuts[1],cuts[2],cuts[3],cuts[4],w(22)-.1,cuts[8],w(39),w(48),cuts[10],w(58),cuts[12],w(65),cuts[13],w(70),cuts[14],cuts[15],cuts[16],cuts[18],w(94),cuts[20],cuts[21],w(127),w(134),w(145),cuts[28],w(165)]:P(t+.05)
add(L,0,boom(),.6);add(L,.45,ding(1046),.2);add(L,cuts[2]+.15,boing(),.3)
add(L,w(27)-.05,hiss(.5),.5);add(L,w(28)+.4,hiss(.35,0),.35);add(L,w(28)+.75,thud(),.5);add(L,w(30),hiss(.35),.4)
add(L,w(34),boom(),.7);add(L,w(34),ding(880),.3);add(L,cuts[7],whoosh(.6,300,2500),.4)
d=cuts[10]-cuts[9];t=T(d);add(L,cuts[9]+.1,fade(flt(rng.normal(size=len(t)),'band',[900,3800])*(.7+.3*np.sin(2*np.pi*13*t)),.1,.1),.4)
add(L,w(59)+.17,tick(),1.4);add(L,w(59)+.2,thud(),.4)
add(L,w(64)-.05,hiss(.9),.75);add(L,w(64),creak(.7),.2);add(L,w(67),ding(1318),.3)
add(L,cuts[13]+.05,ding(1318),.25);add(L,w(70),ding(1568),.25)
add(L,w(75)-.05,boing(),.5);add(L,w(81),hiss(.4),.4);add(L,w(81)+.05,boing(),.4)
for q in range(9):add(L,cuts[16]+.12+q*.17,thud(),.45,rng.uniform(-.4,.4))
add(L,w(88),hiss(.3,0),.5);add(L,w(88)+.28,thud(),1.0)
add(L,w(91),thud(),.6);add(L,w(94),ding(1318),.25);add(L,w(99),twang(147),.35)
for q in np.arange(w(107),w(110),.07):add(L,q,tick(),.3)
add(L,w(110),ding(1046),.35)
for q in np.arange(w(114),w(119),.09):add(L,q,tick(),.3)
add(L,cuts[21]+.1,hiss(.4),.4);add(L,w(119),boom(),.6)
add(L,cuts[22]+.1,horn(.5),.3);add(L,cuts[22],boom(),.6);add(L,cuts[23]+.3,creak(1.4),.4);add(L,w(129),creak(.9),.35)
for t in(w(134),w(136),w(136)+.8,w(139),w(141)):add(L,t,thud(),.8);add(L,t+.03,crackS(),.8)
rn=T(cuts[27]-cuts[26]-.1);add(L,cuts[26]+.2,fade(flt(rng.normal(size=len(rn)),'high',1500),.6,.2),.22);add(L,w(146),boom(1.8),.6)
add(L,w(155)-.1,twang(110),.5);add(L,cuts[28]+.7,horn(.18),.16);add(L,cuts[28]+.95,horn(.4),.16);add(L,w(166),ding(1568),.3);add(L,67.45,ding(1046),.3);add(L,70.05,pop(),.35)
# score: playful pluck + dhol, 108 bpm
st=60/108/4;hz=lambda m:440*2**((m-69)/12);ch=[(48,55,60,64),(45,52,57,60),(41,48,57,60),(43,50,59,62)]
def pad(m,d):t=T(d);return fade(sum(np.sin(2*np.pi*hz(m)*q*t*(1+dt)+k)/q for q in(1,2,3) for k,dt in((0,.002),(1,-.002))),.3,.4)*.09
def pl(m):t=T(.4);return(np.sin(2*np.pi*hz(m)*t)+.3*np.sin(8*np.pi*hz(m)*t)*np.exp(-t*22))*np.exp(-t*11)
def kick():t=T(.3);return np.sin(2*np.pi*(48*t+6*(1-np.exp(-t*30))))*np.exp(-t*10)
def dhol(h):t=T(.2);return np.sin(2*np.pi*((200 if h else 110)*t+3*(1-np.exp(-t*40))))*np.exp(-t*(22 if h else 15))
def shk():t=T(.05);return flt(rng.normal(size=len(t)),'high',6500)*np.exp(-t*80)
bar=st*16;k=0;t0=0
while t0<67.2:
    c=ch[k%4]
    for m in c:add(mus,t0,pad(m,bar+.4),.5)
    for i in range(16):
        q=t0+i*st+(st*.12 if i%2 else 0)
        if q>67.2:break
        if i not in(1,5,9,13,15):add(mus,q,pl(c[[0,2,3,1,2,3,1,2][i%8]]+12+(12 if i in(6,14) else 0)),.22,.45*np.sin(i*1.7))
        if i%8==0:add(mus,q,kick(),.5)
        if i%2:add(mus,q,shk(),.09)
        if i in(4,7,10,12):add(mus,q,dhol(i in(4,12)),.18,.2)
    t0+=bar;k+=1
for m in(48,55,60,64,67):add(mus,67.4,pad(m,5.4),.8)
ch1='highpass=f=80,equalizer=f=250:t=q:w=1:g=-2.5,equalizer=f=3200:t=q:w=1:g=3,equalizer=f=9000:t=q:w=1:g=1.5,deesser=i=0.3,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,aecho=0.8:0.5:18:0.06,loudnorm=I=-16:TP=-1.5'
subprocess.run(['ffmpeg','-v','error','-y','-i','voice/cut.wav','-af',ch1,'-ar','48000','-ac','1','voice/bh.wav'],check=True)
subprocess.run('ffmpeg -v error -y -i /home/claude/bharat-setu-video/assets/brand/closing_voice.wav -af loudnorm=I=-16:TP=-1.5 -ar 48000 -ac 1 voice/close.wav'.split(),check=True)
rd=lambda f:np.frombuffer(wave.open(f).readframes(10**9),np.int16)/32768.
v=rd('voice/bh.wav');v=np.pad(v,(0,max(0,N-len(v))))[:N].copy();cl=rd('voice/close.wav');print('close',len(cl)/R);a=int(67.6*R);n=min(len(cl),N-a);v[a:a+n]+=cl[:n]
rm=lambda x:np.sqrt((x**2).mean());kk=int(.15*R);e=np.convolve(np.abs(v),np.ones(kk)/kk,'same');duck=1-.5*np.clip(e/.05,0,1)
bed=mus*rm(v)*.13/rm(mus);fx=L*duck[:,None];fx*=rm(v)*.28/rm(fx)
mx=v[:,None]+bed+fx;mx*=np.minimum(1,(D-np.arange(N)/R)/.5)[:,None];mx=np.tanh(mx)*.95
q=wave.open('mix.wav','wb');q.setnchannels(2);q.setsampwidth(2);q.setframerate(R);q.writeframes((mx*32767).astype(np.int16).tobytes())
