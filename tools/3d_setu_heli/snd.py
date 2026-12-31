import numpy as np,json,wave,subprocess
TE=json.load(open('pub/words.json'))[162][1]-.1;src=open('/home/claude/bharat-setu-video/tools/3d_setu_patang/snd.py').read().split('import json')[0].replace('D=62.7','D=77.4');exec(src)
W=json.load(open('pub/words.json'));w=lambda i:W[i][1]
IX=[4,6,9,15,21,25,32,40,43,54,62,71,83,85,88,97,103,112,115,128,137,150];c=[0]+[w(i)-.06 for i in IX]+[TE]
def chop(d,f0,f1):
    t=T(d);f=np.linspace(f0,f1,len(t));ph=np.cumsum(f)/48000
    return fade(flt(rng.normal(size=len(t)),'low',400)*(0.5+0.5*np.sin(2*np.pi*ph))**4*3,.1,.2)
def eng(d):t=T(d);return fade(flt(rng.normal(size=len(t)),'band',[120,900])+.25*np.sin(2*np.pi*170*t),.1,.15)
def wind(d):t=T(d);return fade(flt(rng.normal(size=len(t)),'band',[300,1600]),.3,.3)
for q in c[1:-1]:add(L,q-.35,whoosh(.65),.18,rng.uniform(-.4,.4))
add(L,0,boom(),.5);add(L,0,eng(w(2)),.3)
for n in(0,1,2,3,4,5,6,7,8,12,14,15,17,18,20,22):add(L,c[n],chop(c[n+1]-c[n]+.1,11,11 if n not in(0,8,18) else 7),.45)
add(L,w(34),wind(w(40)-w(34)),.25);add(L,w(74),wind(w(83)-w(74)),.3);add(L,c[13],wind(c[14]-c[13]),.25);add(L,c[6],eng(c[8]-c[6]),.15)
add(L,w(2),boom(),.8);add(L,w(41),boom(),.7);add(L,w(14),boom(),.6);add(L,w(146),boom(),.6)
for q in(w(7),w(47),w(56),w(68),w(92),w(101),w(120),w(125),w(155)):add(L,q,pop(),.4)
for q in(w(30),w(50),w(59),w(79),w(87),w(113),w(114),w(133),w(160)):add(L,q,ding(1318),.3)
add(L,w(149),twang(98),.6);add(L,w(149)+.1,boom(),.7)
add(L,TE,ding(1046),.3);add(L,TE+2.6,pop(),.35)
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
for m in(48,55,60,64,67):add(mus,TE,pad(m,D-TE),.8)
ch1='highpass=f=80,equalizer=f=250:t=q:w=1:g=-2.5,equalizer=f=3200:t=q:w=1:g=3,equalizer=f=9000:t=q:w=1:g=1.5,deesser=i=0.3,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,aecho=0.8:0.5:18:0.06,loudnorm=I=-16:TP=-1.5'
subprocess.run(['ffmpeg','-v','error','-y','-i','voice/cut.wav','-af',ch1,'-ar','48000','-ac','1','voice/bh.wav'],check=True)
rd=lambda f:np.frombuffer(wave.open(f).readframes(10**9),np.int16)/32768.
v=rd('voice/bh.wav');v=np.pad(v,(0,max(0,N-len(v))))[:N].copy();
rm=lambda x:np.sqrt((x**2).mean());kk=int(.15*R);e=np.convolve(np.abs(v),np.ones(kk)/kk,'same');duck=1-.5*np.clip(e/.05,0,1)
bed=mus*rm(v)*.12/rm(mus);fx=L*duck[:,None];fx*=rm(v)*.28/rm(fx)
mx=v[:,None]+bed+fx;mx*=np.minimum(1,(D-np.arange(N)/R)/.5)[:,None];mx=np.tanh(mx)*.95
q=wave.open('mix.wav','wb');q.setnchannels(2);q.setsampwidth(2);q.setframerate(R);q.writeframes((mx*32767).astype(np.int16).tobytes());print('ok')
