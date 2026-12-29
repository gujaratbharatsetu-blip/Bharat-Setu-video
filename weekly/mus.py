import numpy as np,wave
SR=44100;rng=np.random.default_rng(7)
def N(m):return 440*2**((m-69)/12)
def env(n,a,r):
    e=np.ones(n);a=int(a*SR);r=int(r*SR);e[:a]=np.linspace(0,1,a);e[-r:]*=np.linspace(1,0,r);return e
def lp(x,k):
    k=int(k);c=np.cumsum(np.r_[np.zeros(k),x]);return (c[k:]-c[:-k])/k
def add(b,x,t,g=1.):
    i=int(t*SR);n=min(len(x),len(b)-i)
    if n>0:b[i:i+n]+=x[:n]*g
def strings(m,d,a=.5,r=.6):
    t=np.arange(int(d*SR))/SR;x=0
    for det in(-.12,-.05,.04,.11):
        p=(t*N(m+det)+rng.random())%1;x=x+(2*p-1)
    x=lp(lp(x/4,14),14);return x*env(len(t),a,r)
def boom(d=1.6,f0=95,f1=38):
    t=np.arange(int(d*SR))/SR;f=f1+(f0-f1)*np.exp(-t*9);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*3)+lp(rng.standard_normal(len(t)),30)*np.exp(-t*22)*1.4
def heart():
    x=np.zeros(int(.6*SR));add(x,boom(.35,80,42),0,.9);add(x,boom(.3,70,40),.2,.6);return x
def tick(hi=1):
    t=np.arange(int(.05*SR))/SR;return (np.sin(2*np.pi*(2300 if hi else 1750)*t)+.5*np.sin(2*np.pi*4100*t))*np.exp(-t*130)
def bell(m,d=1.6):
    t=np.arange(int(d*SR))/SR;return sum(g*np.sin(2*np.pi*N(m)*k*t)*np.exp(-t*q) for k,g,q in((1,1,3),(2,.5,4.5),(3,.28,6),(4.2,.15,9)))
def brass(m,d):
    t=np.arange(int(d*SR))/SR;x=sum(np.sin(2*np.pi*N(m)*k*t)/k**1.1 for k in range(1,9));return x*env(len(t),.03,min(.25,d/2))
def verb(x):
    o=x.copy()
    for d,g in((.031,.35),(.047,.3),(.071,.25),(.113,.2),(.171,.15),(.257,.1)):
        k=int(d*SR);o[k:]+=x[:-k]*g
    return o
def save(x,p,peak=.8):
    x=np.tanh(verb(x)*1.1/np.max(np.abs(verb(x))))*peak;k=int(.011*SR);r=np.r_[np.zeros(k),x[:-k]]*.3+x*.7;y=(np.stack([x,r],1)*32767).astype('<i2');w=wave.open(p,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(y.tobytes());w.close()
# opening sting 3 s: rising run and a hit
b=np.zeros(int(3.2*SR))
for i,m in enumerate((50,53,57,60,62,65,69)):add(b,strings(m,.5,.02,.2),i*.13,.5);add(b,bell(m+12,.8),i*.13,.12)
for m in(38,50,57,62,65):add(b,brass(m,1.9),1.0,.22)
add(b,boom(2),1.0,1.3);save(b,'qz/m_open.wav')
# suspense bed 40 s, 1 beat a second, chords change every 4 s; own chords
def bed(D):
    b=np.zeros(int(D*SR));ch=((38,50,53,57),(38,49,52,58),(36,48,51,57),(37,49,52,55))
    for k in range(int(D//4)+1):
        for m in ch[k%4]:add(b,strings(m,4.6,1.2,1.2),k*4,.34)
        add(b,strings(ch[k%4][3]+12,4.6,2,1.5),k*4,.08+.02*min(k,5))
    for s in range(int(D)):add(b,heart(),s,.75);add(b,tick(1),s,.16);add(b,tick(0),s+.5,.1)
    return b
save(bed(40),'qz/m_bed.wav',.7)
# last seconds: ticks twice as fast then a hit
b=bed(6)
for s in np.arange(0,5,.25):add(b,tick(int(s*4)%2),s,.22)
r=np.arange(int(5*SR))/SR;add(b,lp(rng.standard_normal(len(r)),6)*(r/5)**3,0,.9);add(b,boom(1.),5,1.4);save(b,'qz/m_end.wav')
# winner fanfare 6 s, major
b=np.zeros(int(6.5*SR));T=.17
for i,(m,d) in enumerate(((62,1),(62,1),(62,1),(66,2),(69,2),(66,1),(69,1),(74,8))):
    t=sum(x[1] for x in((62,1),(62,1),(62,1),(66,2),(69,2),(66,1),(69,1),(74,8))[:i])*T
    for h in(0,-12):add(b,brass(m+h,d*T+.12),t,.3)
for m in(50,57,62,66,69):add(b,strings(m,3.6,.05,1.6),9*T,.4)
add(b,boom(2),0,1);add(b,boom(2),9*T,1.3)
for i in range(16):add(b,bell(74+(0,4,7,12)[i%4]+12*(i//8),1),9*T+.1*i,.13)
n=lp(rng.standard_normal(int(3*SR)),2);t=np.arange(len(n))/SR;k=np.clip(np.sin(2*np.pi*9*t),0,1);add(b,n*k*np.exp(-t*.9),9*T,.16);save(b,'qz/m_win.wav')
