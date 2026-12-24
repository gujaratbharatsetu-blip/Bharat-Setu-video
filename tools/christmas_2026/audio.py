import numpy as np,subprocess
from scipy.signal import butter,sosfilt
SR=44100;DUR=32.5;N=int(SR*DUR)
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout
    return np.frombuffer(r,'f4').reshape(-1,2).copy()
v=load('voice.wav');c=load('/home/claude/bharat-setu-video/assets/brand/closing_voice.wav');m=load('music.mp3')
voice=np.zeros((N,2),'f4')
def put(b,a,t,g=1):
    i=int(t*SR);k=min(len(a),N-i);b[i:i+k]+=a[:k]*g
def seg(a,s,e):
    x=a[int(s*SR):int(e*SR)].copy();f=int(.03*SR);r=np.linspace(0,1,f)[:,None];x[:f]*=r;x[-f:]*=r[::-1];return x
put(voice,seg(v,0,1.5),.7);put(voice,seg(v,1.52,4.4),3.9)
put(voice,seg(v,4.42,5.95),8.0);put(voice,seg(v,5.95,8.75),10.1)
put(voice,seg(v,8.76,13.1),14.0);put(voice,seg(v,13.12,18.75),19.8)
rms=lambda x:np.sqrt((x[np.abs(x)>.02]**2).mean())
put(voice,c,26.95,rms(v)/rms(c))
mus=np.zeros((N,2),'f4');put(mus,m[int(1.5*SR):],0)
f=int(.25*SR);mus[:f]*=np.linspace(0,1,f)[:,None]
tail=m[int(.2*SR):int(4.6*SR)].copy();fi=int(1.2*SR);tail[:fi]*=np.linspace(0,1,fi)[:,None];fo=int(1.5*SR);tail[-fo:]*=np.linspace(1,0,fo)[:,None]
put(mus,tail,28.1,.8)
# duck under voice
env=np.abs(voice).max(1);k=int(.05*SR);env=np.convolve(env,np.ones(k)/k,'same')
act=(env>.012).astype('f');w=int(.45*SR);act=np.clip(np.convolve(act,np.ones(w)/w,'same')*1.6,0,1)
mus*=(1.75*(1-.60*act))[:,None]
tt=np.arange(N)/SR;mus*=np.interp(tt,[26.75,27.0,32.5],[1,.36,.45])[:,None].astype('f4')
# sfx: own synthesis
rng=np.random.default_rng(3);sfx=np.zeros((N,2),'f4')
def bell(f0,d,g):
    t=np.arange(int(d*SR))/SR;x=0
    for r,a,q in [(.5,.5,1),(1,1,1.2),(1.19,.5,1.8),(1.5,.35,2),(2,.6,2.4),(2.74,.3,3.5),(3.76,.18,5)]: x=x+a*np.sin(2*np.pi*f0*r*t)*np.exp(-t*q*3/d)
    x*=np.minimum(1,t/.004);return (np.stack([x,x],1)*g).astype('f')
def shimmer(g=.05):
    o=np.zeros((int(2.2*SR),2),'f')
    for i in range(16):
        f0=rng.choice([1568,1760,2093,2349,2637,3136,3520]);t=np.arange(int(.7*SR))/SR
        x=np.sin(2*np.pi*f0*t)*np.exp(-t*7)*np.minimum(1,t/.003);p=rng.random();j=int((.2+i*.07)*SR);o[j:j+len(x)]+=np.stack([x*(1-p),x*p],1)*g
    return o
def whoosh(g):
    n=int(1.1*SR);x=rng.standard_normal((n,2));x=sosfilt(butter(2,[250,3500],'band',fs=SR,output='sos'),x,axis=0)
    t=np.linspace(0,1,n);return (x*(np.where(t<.6,(t/.6)**2.5,((1-t)/.4)**1.5))[:,None]*g).astype('f')
for cut in (3.3,7.6,13.0,18.9): put(sfx,whoosh(.10),cut-.66);put(sfx,shimmer(),cut-.3)
put(sfx,whoosh(.12),25.85);put(sfx,shimmer(.06),.05);put(sfx,shimmer(.06),23.0)
put(sfx,bell(261.6,4.5,.03),26.5)
mix=voice*.95+mus+sfx;mix[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR))[:,None]
print('mus/voice rms',mus.std(),voice.std(),np.abs(mix).max())
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.89,loudnorm=I=-15:TP=-1.5:LRA=11','-ar',str(SR),'mix.wav'],input=mix.astype('f4').tobytes())
for a,b in [(.7,2),(3.9,6.7),(8,9.4),(10.1,12.4),(14,18),(19.8,25.3),(27,32)]:
    q=slice(int(a*SR),int(b*SR));print(a,'voice over music+sfx dB',round(20*np.log10(voice[q].std()/(mus+sfx)[q].std()),1))
