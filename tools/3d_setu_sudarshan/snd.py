import numpy as np,wave
from scipy.signal import butter,sosfilt,fftconvolve
R=48000;D=65.6;N=int(R*D);rng=np.random.default_rng(1);L=np.zeros((N,2));mus=np.zeros((N,2))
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
add(L,0,fade(road(2.75),.05,.2),.30);add(L,4.5,fade(road(2.1),.1,.2),.30);add(L,2.6,fade(sea(12.2),.2,.5),.24);add(L,14.6,fade(sea(6),.4,.5),.12);add(L,40.3,fade(sea(19.5),.3,.6),.22);add(L,45.4,fade(road(4.7),.3,.4),.14)
for c in(2.66,4.63,6.5,8.45,14.68,20.53,40.42,45.5,49.98,59.74):add(L,c-.5,whoosh(),.36,rng.uniform(-.4,.4));add(L,c,boom(),.28)
add(L,0,boom(),.75)
for t in(.02,8.6,14.9,16.98,20.7,22.9,25.7,31.0,33.2,35.45,38.0,39.3,40.6,45.65,50.1,55.23,57.63):add(L,t,pop(),.34)
for t in(15.4,15.6,18.3,23.6,23.8,27.6,29.0):add(L,t,pop(),.22,rng.uniform(-.5,.5))
for i in range(9):
    f=[196,220,261.6,293.7,329.6,392,440,523.3,587.3][i]
    for q in(-1,1):add(L,22.9+i*.13+(q>0)*.04,twang(f),.17,q*.6)
add(L,20.7,creak(1.8),.14);add(L,25.0,ding(990),.18);add(L,31.3,whoosh(.5,2500,200),.3);add(L,31.5,creak(1.5),.22);add(L,31.6,boom(),.45);add(L,33.4,boom(),.3);add(L,34.0,ding(),.2)
for t in np.arange(25.8,30.1,.17):add(L,t,tick(),.09,rng.uniform(-.7,.7))
for a,b in((40.7,42.6),(50.6,52.3),(17,18.2)):
    for t in np.arange(a,b,.075):add(L,t,tick(),.10)
add(L,42.6,ding(),.2);add(L,52.3,ding(1100),.24);add(L,62.4,ding(1568),.2)
# --- original score: D minor pulse, 104 bpm
st=60/104/4;ch=[(50,57,62,65),(46,53,58,62),(53,60,65,69),(48,55,60,64)];hz=lambda m:440*2**((m-69)/12)
def pad(m,d):t=T(d);x=sum(np.sin(2*np.pi*hz(m)*q*t*(1+dt)+k)/q for q in(1,2,3) for k,dt in((0,.002),(1,-.002)));return fade(x,.35,.5)*.12
def pl(m):t=T(.5);return(np.sin(2*np.pi*hz(m)*t)+.35*np.sin(4*np.pi*hz(m)*t)*np.exp(-t*8))*np.exp(-t*9)
def kick():t=T(.35);return np.sin(2*np.pi*(46*t+7*(1-np.exp(-t*30))))*np.exp(-t*9)
def hat():t=T(.06);return flt(rng.normal(size=len(t)),'high',7000)*np.exp(-t*70)
def dhol(h=0):t=T(.22);return np.sin(2*np.pi*((190 if h else 105)*t+3*(1-np.exp(-t*40))))*np.exp(-t*(20 if h else 14))
bar=st*16;k=0;t=0
while t<59.7:
    c=ch[k%4];quiet=False
    for m in c:add(mus,t,pad(m,bar+.5),.55)
    b=T(bar);add(mus,t,fade(np.tanh(2*np.sin(2*np.pi*hz(c[0]-12)*b))*(.6+.4*np.abs(np.sin(np.pi*b/(st*2)))),.02,.1),.16)
    for i in range(16):
        q=t+i*st
        if q>59.6:break
        add(mus,q,pl(c[[0,2,3,2,1,3,2,3][i%8]]+12),.15,.5*np.sin(i))
        if not quiet:
            if i%4==0:add(mus,q,kick(),.55)
            if i%4==2:add(mus,q,hat(),.12)
            if i in(3,6,10,11,14):add(mus,q,dhol(i in(6,11,14)),.22,.25)
    t+=bar;k+=1
for m in(50,57,62,66,69):add(mus,59.74,pad(m,5.6),.6)
ir=rng.normal(size=int(1.6*R))*np.exp(-np.arange(int(1.6*R))/R*4.2);ir=flt(ir,'band',[250,5000]);ir/=np.sqrt((ir**2).sum())
wet=np.stack([fftconvolve(mus[:,j]*.6+L[:,j]*.35,np.roll(ir,j*300))[:N] for j in(0,1)],1)
import subprocess
subprocess.run('ffmpeg -v error -y -i voice/hetal_raw.mp3 -af highpass=f=80,equalizer=f=250:t=q:w=1:g=-2.5,equalizer=f=3200:t=q:w=1:g=3,equalizer=f=9000:t=q:w=1:g=1.5,deesser=i=0.3,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,aecho=0.8:0.5:18:0.06,loudnorm=I=-16:TP=-1.5 -ar 48000 -ac 1 voice/hetal.wav'.split(),check=True)
v=np.frombuffer(wave.open('voice/hetal.wav').readframes(10**9),np.int16)/32768.;v=np.pad(v,(0,max(0,N-len(v))))[:N]
rm=lambda x:np.sqrt((x**2).mean());k=int(.15*R);e=np.convolve(np.abs(v),np.ones(k)/k,'same');duck=1-.5*np.clip(e/.05,0,1)
bed=mus+wet*.4;bed*=rm(v)*.14/rm(bed);fx=L*duck[:,None];fx*=rm(v)*.38/rm(fx)
print('voice/music dB',20*np.log10(rm(v)/rm(bed)),'voice/fx dB',20*np.log10(rm(v)/rm(fx)))
mx=v[:,None]+bed+fx;mx*=np.minimum(1,(D-np.arange(N)/R)/.6)[:,None];mx=np.tanh(mx)*.95
w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((mx*32767).astype(np.int16).tobytes())
