# sound for Final_NewYear_Logo.mp4 (27 s)
import numpy as np,subprocess
SR=44100;M=np.zeros(27*SR);T=lambda d:np.arange(int(d*SR))/SR;R=np.random.default_rng(3)
def put(x,t,g):i=int(t*SR);x=x[:len(M)-i];M[i:i+len(x)]+=x*g
to=lambda f,d,k:np.sin(2*np.pi*f*T(d))*np.minimum(1,T(d)*300)*np.exp(-T(d)*k)
n=np.convolve(R.standard_normal(int(.5*SR)),np.ones(12)/12,"same")*np.sin(np.linspace(0,np.pi,int(.5*SR)))**2;n/=abs(n).max()
for o in(0,12.5):
    for t in(.6,.8):put(to(1900,.09,12),o+t,.1)
    put(n,o+3.9,.25)
    for f,g in((1047,.16),(1319,.12),(1568,.12),(2093,.08)):put(to(f,1.4,3.2),o+4.5,g)
for k in range(54):put(to([262,330,392,523,392,330][k%6],.45,7),k*.5,.06)
M*=np.clip((27-np.arange(len(M))/SR)/.6,0,1)
subprocess.run("ffmpeg -v error -y -f f32le -ac 1 -ar 44100 -i - s.wav".split(),input=(M*1.4).astype(np.float32).tobytes())
