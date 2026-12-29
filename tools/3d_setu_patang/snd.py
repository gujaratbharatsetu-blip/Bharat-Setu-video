import numpy as np,wave
from scipy.signal import butter,sosfilt,fftconvolve
R=48000;D=62.7;N=int(R*D);rng=np.random.default_rng(1);L=np.zeros((N,2));mus=np.zeros((N,2))
def flt(x,k,f):return sosfilt(butter(2,f,k,fs=R,output='sos'),x)
def add(b,t,x,g=1,p=0):
    i=int(t*R);
    if i<0:x=x[-i:];i=0
    n=min(len(x),N-i)
    if n>0:b[i:i+n,0]+=x[:n]*g*np.sqrt((1-p)/2)*1.4;b[i:i+n,1]+=x[:n]*g*np.sqrt((1+p)/2)*1.4
T=lambda d:np.arange(int(d*R))/R
def whoosh(d=.9,f0=300,f1=3500):
    t=T(d);n=rng.normal(size=len(t));o=np.zeros_like(t);env=np.sin(np.pi*t/d)**2.2
    for k in range(8):
        a=f0*(f1/f0)**(k/8);w=np.exp(-((t/d-(k+.5)/8)/.13)**2);o+=flt(n,'band',[a*.7,a*1.5])*w
    return o*env*1.3
def boom(d=2.2):t=T(d);return np.sin(2*np.pi*(38*t+26*(1-np.exp(-t*9))/9*3))*np.exp(-t*2.6)+.25*flt(rng.normal(size=len(t)),'low',300)*np.exp(-t*14)
def pop():t=T(.16);return np.sin(2*np.pi*(420*t+1500*t*t))*np.exp(-t*24)
def ding(f=1320):t=T(1.2);return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*k) for m,a,k in((1,1,4),(2.76,.4,7),(5.4,.15,12)))*.6
def twang(f):t=T(1.1);return sum(np.sin(2*np.pi*f*m*(1+.0006*m*m)*t)*np.exp(-t*(3+m*1.6))/m for m in range(1,9))*.6
def tick():t=T(.03);return np.sin(2*np.pi*2600*t)*np.exp(-t*160)
def creak(d=1.4):t=T(d);f=np.cumsum(70+40*np.sin(t*5)+rng.normal(size=len(t)).cumsum()*.02)/R;return flt(np.sign(np.sin(2*np.pi*f)),'band',[250,1400])*np.sin(np.pi*t/d)*.6
fade=lambda x,a,b:x*np.minimum(1,np.minimum(np.arange(len(x))/(a*R),(len(x)-np.arange(len(x)))/(b*R)))
def sea(d):t=T(d);n=rng.normal(size=len(t));return flt(n,'band',[180,1600])*(.55+.45*np.sin(2*np.pi*t/4.1+1)**2)
def road(d):t=T(d);return flt(rng.normal(size=len(t)),'low',260)*1.6+.12*np.sin(2*np.pi*88*t)*(1+.4*np.sin(t*7))

import json
W=json.load(open('pub/words.json'));w=lambda i:W[i][1]
def wind(d,a=1):t=T(d);return flt(rng.normal(size=len(t)),'band',[160,1500])*(.7+.3*np.sin(t*9))*a+.5*np.sin(2*np.pi*np.cumsum(60+20*t/d)/R)
def hum(d):t=T(d);return (np.sin(2*np.pi*100*t)+.5*np.sin(2*np.pi*200*t)+.3*np.sin(2*np.pi*50*t))*.35+flt(rng.normal(size=len(t)),'low',300)*.4
def snapS():t=T(1.3);return (flt(rng.normal(size=len(t)),'high',1500)*np.exp(-t*55)*2+sum(np.sin(2*np.pi*f*t*(1-.05*t))*np.exp(-t*k) for f,k in((310,4),(823,6),(1490,8),(2350,11)))*.7)
def metal(d):t=T(d);x=flt(rng.normal(size=len(t)),'band',[1800,5200])+.6*np.sin(2*np.pi*np.cumsum(2600+300*np.sin(t*70)+rng.normal(size=len(t))*200)/R);return x*np.linspace(.5,1,len(t))
def clang():t=T(1.6);return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,a,k in((146,1.2,4),(392,.8,5),(671,.6,7),(1130,.4,9),(1900,.3,14)))+flt(rng.normal(size=len(t)),'low',900)*np.exp(-t*25)*2
def alarm():t=T(1.0);return np.sign(np.sin(2*np.pi*22*t))*.0+np.sin(2*np.pi*2150*t)*(np.sin(2*np.pi*24*t)>0)*np.minimum(1,(1.0-t)*4)*.5
hit=w(13)+.12
def eng(f0,f1,d):
    t=T(d);f=np.linspace(f0,f1,len(t));p=2*np.pi*np.cumsum(f)/R;x=np.tanh(2.2*(np.sin(p)+.6*np.sin(2*p+.4)+.35*np.sin(3*p)))*(.7+.3*np.sin(p/2));return flt(x,'low',900)+.25*flt(rng.normal(size=len(t)),'band',[300,1600])
def zing():t=T(1.0);return (np.sin(2*np.pi*(2900*t-500*t*t))+.6*np.sin(2*np.pi*4310*t))*np.exp(-t*6)*.5+flt(rng.normal(size=len(t)),'high',3500)*np.exp(-t*16)
def glass():
    t=T(1.0);o=np.zeros(len(t))
    for q in range(14):
        i=int(rng.uniform(0,.45)*R);z=t[:len(t)-i];o[i:]+=np.sin(2*np.pi*rng.uniform(2600,7400)*z)*np.exp(-z*rng.uniform(14,34))*rng.uniform(.2,.6)
    return o
def sawS(d=.42):t=T(d);return flt(rng.normal(size=len(t)),'band',[1200,5200])*(np.sin(2*np.pi*26*t)>-.2)*np.sin(np.pi*t/d)
cuts=[w(9),w(14),w(16),w(18),w(26),w(30),w(38),w(43),w(54),w(60),w(67),w(70),w(83),w(87),w(93),w(99),w(103),w(106),w(111),w(120),w(129),57.25]
for c in cuts:add(L,c-.5,whoosh(),.24,rng.uniform(-.4,.4));add(L,c-.05,boom(),.18)
add(L,0,boom(),.6);add(L,0,fade(eng(82,96,w(9)),.05,.1),.42);add(L,w(9)-.05,fade(eng(60,52,hit-w(9)+.05),.05,.03),.25);add(L,w(2),ding(1046),.15)
add(L,hit-.35,whoosh(.4,800,6000),.6);add(L,hit,zing(),1.0);add(L,hit,boom(),1.1)
for q in range(5):add(L,hit+.35+q*.62,boom(.5),.32)
add(L,w(17),zing(),.35);add(L,w(22),twang(147),.35);add(L,w(26),fade(wind(2.2),.2,.3),.35)
for q in range(5):add(L,w(28)-.05+q*.15,pop(),.28)
add(L,w(33),creak(.9),.15);add(L,w(36)-.1,sawS(),.8);add(L,w(36)+.38,sawS(),.7);add(L,w(38)+.1,glass(),.45);add(L,w(41),glass(),.9)
add(L,w(43)-.05,fade(eng(55,150,w(54)-w(43)),.05,.15),.5);add(L,w(47),twang(196),.3);add(L,w(51),whoosh(1.0,300,5000),.5)
add(L,w(54),creak(2.0),.45);add(L,w(57),zing(),.3)
for q in(0,.7):add(L,w(64)+q,twang(110),.55);add(L,w(64)+q,creak(.6),.25)
add(L,w(68),zing(),.8);add(L,w(68)+.03,boom(),.7);add(L,w(68)+.05,flt(rng.normal(size=int(.35*R)),'low',1100)*np.exp(-T(.35)*13),1.1)
add(L,w(70)+.2,pop(),.45);add(L,w(73),boom(),.7);add(L,w(73),pop(),.6);add(L,w(74),alarm(),.18)
add(L,w(83),ding(),.2);add(L,w(89)+.42,clang(),.6);add(L,w(89)+.5,ding(1568),.25)
add(L,w(93)-.05,fade(eng(78,62,w(99)-w(93)),.05,.1),.35);add(L,w(96)+.05,clang(),.55);add(L,w(96)+.05,twang(220),.6);add(L,w(97),ding(1318),.35);add(L,w(97)+.12,ding(1760),.3)
add(L,w(99)+.2,whoosh(.5,300,1800),.45);add(L,w(100)+.3,ding(1318),.2);add(L,w(103)-.05,fade(eng(120,62,1.5),.05,.1),.45)
add(L,w(109),pop(),.6);add(L,w(109)+.05,alarm(),.25);add(L,w(115),clang(),.5);add(L,w(115),boom(),1.0);add(L,w(118),ding(),.2)
for q in np.arange(w(122),w(129),.24):add(L,q,tick(),.14)
add(L,w(127),boom(),.5);add(L,w(133),ding(1568),.25);add(L,59.9,pop(),.3)
# --- original score: D minor pulse, 104 bpm
st=60/104/4;ch=[(50,57,62,65),(46,53,58,62),(53,60,65,69),(48,55,60,64)];hz=lambda m:440*2**((m-69)/12)
def pad(m,d):t=T(d);x=sum(np.sin(2*np.pi*hz(m)*q*t*(1+dt)+k)/q for q in(1,2,3) for k,dt in((0,.002),(1,-.002)));return fade(x,.35,.5)*.12
def pl(m):t=T(.5);return(np.sin(2*np.pi*hz(m)*t)+.35*np.sin(4*np.pi*hz(m)*t)*np.exp(-t*8))*np.exp(-t*9)
def kick():t=T(.35);return np.sin(2*np.pi*(46*t+7*(1-np.exp(-t*30))))*np.exp(-t*9)
def hat():t=T(.06);return flt(rng.normal(size=len(t)),'high',7000)*np.exp(-t*70)
def dhol(h=0):t=T(.22);return np.sin(2*np.pi*((190 if h else 105)*t+3*(1-np.exp(-t*40))))*np.exp(-t*(20 if h else 14))
bar=st*16;k=0;t=0
while t<57.0:
    c=ch[k%4];quiet=False
    for m in c:add(mus,t,pad(m,bar+.5),.55)
    b=T(bar);add(mus,t,fade(np.tanh(2*np.sin(2*np.pi*hz(c[0]-12)*b))*(.6+.4*np.abs(np.sin(np.pi*b/(st*2)))),.02,.1),.16)
    for i in range(16):
        q=t+i*st
        if q>57.0:break
        add(mus,q,pl(c[[0,2,3,2,1,3,2,3][i%8]]+12),.15,.5*np.sin(i))
        if not quiet:
            if i%4==0:add(mus,q,kick(),.55)
            if i%4==2:add(mus,q,hat(),.12)
            if i in(3,6,10,11,14):add(mus,q,dhol(i in(6,11,14)),.22,.25)
    t+=bar;k+=1
for m in(50,57,62,66,69):add(mus,57.25,pad(m,5.6),.6)
ir=rng.normal(size=int(1.6*R))*np.exp(-np.arange(int(1.6*R))/R*4.2);ir=flt(ir,'band',[250,5000]);ir/=np.sqrt((ir**2).sum())
wet=np.stack([fftconvolve(mus[:,j]*.6+L[:,j]*.35,np.roll(ir,j*300))[:N] for j in(0,1)],1)
import subprocess
subprocess.run('ffmpeg -v error -y -i /home/claude/repo/assets/brand/closing_voice.wav -af loudnorm=I=-16:TP=-1.5 -ar 48000 -ac 1 voice/close.wav'.split(),check=True)
subprocess.run('ffmpeg -v error -y -i voice/cut.wav -af highpass=f=80,equalizer=f=250:t=q:w=1:g=-2.5,equalizer=f=3200:t=q:w=1:g=3,equalizer=f=9000:t=q:w=1:g=1.5,deesser=i=0.3,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,aecho=0.8:0.5:18:0.06,loudnorm=I=-16:TP=-1.5 -ar 48000 -ac 1 voice/bh.wav'.split(),check=True)
v=np.frombuffer(wave.open('voice/bh.wav').readframes(10**9),np.int16)/32768.;v=np.pad(v,(0,max(0,N-len(v))))[:N]
cl=np.frombuffer(wave.open('voice/close.wav').readframes(10**9),np.int16)/32768.;a=int(57.35*R);v=v.copy();n=min(len(cl),N-a);v[a:a+n]+=cl[:n]
rm=lambda x:np.sqrt((x**2).mean());k=int(.15*R);e=np.convolve(np.abs(v),np.ones(k)/k,'same');duck=1-.5*np.clip(e/.05,0,1)
bed=mus+wet*.4;bed*=rm(v)*.14/rm(bed);fx=L*duck[:,None];fx*=rm(v)*.38/rm(fx)
print('voice/music dB',20*np.log10(rm(v)/rm(bed)),'voice/fx dB',20*np.log10(rm(v)/rm(fx)))
mx=v[:,None]+bed+fx;mx*=np.minimum(1,(D-np.arange(N)/R)/.6)[:,None];mx=np.tanh(mx)*.95
w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((mx*32767).astype(np.int16).tobytes())
