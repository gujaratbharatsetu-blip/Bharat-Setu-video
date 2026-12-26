import numpy as np,subprocess as sp
R=44100;N=int(34.2*R);rng=np.random.default_rng(1)
def rd(c): return np.frombuffer(sp.run(c.split(),capture_output=True).stdout,np.float32).copy()
v=rd(f"ffmpeg -v error -i v.wav -ac 1 -ar {R} -f f32le -");m=rd(f"ffmpeg -v error -ss 0 -i ../repo/assets/music/josh_dhol_beat_75s.mp3 -ac 1 -ar {R} -t 34.2 -f f32le -")
o=np.zeros(N);o[:len(v)]+=v[:N]
m=m[:N];m/=np.sqrt((m**2).mean())+1e-9;m*=.026;m[-R:]*=np.linspace(1,0,R);o[:len(m)]+=m
t=lambda d:np.arange(int(d*R))/R
def whoosh(d=.34):
    x=t(d);n=rng.standard_normal(len(x));k=np.linspace(60,8,len(x));c=np.cumsum(n);y=np.zeros(len(x))
    for i in range(len(x)): a=max(0,i-int(k[i]));y[i]=(c[i]-c[a])/k[i]**.5
    y=np.diff(y,prepend=0);return y/np.abs(y).max()*np.sin(np.pi*x/d)**2*.11
def ding(f=1318,d=.7,g=.09): x=t(d);return g*np.exp(-6*x)*(np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*f*2.01*x))
def tap(): x=t(.07);return .2*np.exp(-60*x)*np.sin(2*np.pi*900*x)
def boom(): x=t(.45);return .25*np.exp(-9*x)*np.sin(2*np.pi*(85*x-40*x*x))
def add(a,y): i=int(a*R);y=y[:N-i];o[i:i+len(y)]+=y
for a in[2.35,4.2,6.1,8.15,10.7,12.3,14.0,16.55,17.8,18.7,21.0,22.25,23.3,24.4]: add(a,whoosh())
for a in[9.4,10.45,11.3,12.1,17.5,24.2]: add(a,tap())
for a in[2.6,14.2]: add(a,ding(1046));add(a+.13,ding(1568))
for a in[9.75,17.0,19.2,28.2]: add(a,ding())
for a in[0,8.2,25.85,27.55]: add(a,boom())
import wave;o=np.clip(o,-1,1);w=wave.open('mix0.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((o*32000).astype(np.int16).tobytes());w.close()
