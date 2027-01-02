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

