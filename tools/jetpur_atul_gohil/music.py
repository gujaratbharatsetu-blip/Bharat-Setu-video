# original sad bansuri + tanpura bed (raag Shivranjani), 0 credits
import numpy as np,subprocess
SR=44100;r=np.random.default_rng(3)
def make(T):
    n=int((T+4)*SR);t=np.arange(n)/SR;sa=138.59;o=np.zeros(n)
    # tanpura: Pa Sa Sa Sa(low)
    for i,b in enumerate(np.arange(0,T,1.15)):
        f=sa*(1.5 if i%4==0 else 2 if i%4<3 else 1)*(1 if i%4 else .5*2);k=int(b*SR);m=min(n-k,int(5*SR));u=np.arange(m)/SR
        s=sum(np.sin(2*np.pi*f*h*u*(1+.00006*h*h)+h)*np.exp(-u*(.55+.09*h))/h**1.05*(1+.35*np.sin(2*np.pi*(.5+.13*h)*u)) for h in range(1,13));o[k:k+m]+=s*(1-np.exp(-u*60))*.10
    # flute phrases: (semitone, beats); None = breath
    ph=[(7,2),(8.8,.7),(7,1.6),(3,2.6),(None,.7),(3,.8),(2,.8),(0,3),(None,1),(0,.9),(2,.9),(3,1.4),(7,2.8),(None,.7),(9,1.2),(7,.8),(3,1.4),(2,.7),(3,.7),(0,3.2),(None,1.2),(12,2.2),(9,1),(7,1.8),(3,2.4),(None,.6),(2,1),(3,.6),(2,.7),(0,3.4),(None,1.4)]
    F=np.zeros(n);A=np.zeros(n);p=1.2;last=7;i=0
    while p<T+1:
        s,d=ph[i%len(ph)];i+=1;d*=.78;a,b=int(p*SR),min(n,int((p+d)*SR))
        if s is None: F[a:b]=last;A[a:b]=0
        else: F[a:b]=s;A[a:b]=1;last=s
        p+=d
        if a>=n: break
    F[:int(1.2*SR)]=7
    def sm(x,w): 
        k=int(w*SR);c=np.cumsum(np.r_[np.full(k,x[0]),x]);return (c[k:]-c[:-k])/k
    F=sm(sm(F,.07),.07);A=sm(sm(A,.10),.12)
    vib=.22*np.sin(2*np.pi*5.1*t+.8*np.sin(.7*t))*sm(A,.5)
    q=2*np.pi*np.cumsum(sa*4*2**((F+vib)/12))/SR
    fl=np.sin(q)+.34*np.sin(2*q)+.13*np.sin(3*q)+.04*np.sin(4*q)
    z=r.standard_normal(n);z=z-sm(z,.0006);z=sm(z,.00012)
    o=o/abs(o).max()*.42+(fl*(1+.08*np.sin(2*np.pi*5.1*t))+z*.10)*A**1.4*.30
    # hall
    L=int(2.6*SR);u=np.arange(L)/SR;out=[]
    for c in range(2):
        ir=r.standard_normal(L)*np.exp(-u*2.3);ir=sm(ir,.0003);ir/=np.sqrt((ir**2).sum())
        N=2**int(np.ceil(np.log2(n+L)));w=np.fft.irfft(np.fft.rfft(o,N)*np.fft.rfft(ir,N),N)[:n];out.append(o*.75+w*.42)
    x=np.stack(out,1)[:int(T*SR)];return (x/abs(x).max()).astype(np.float32)
if __name__=="__main__":
    x=make(75)*.9;subprocess.run("ffmpeg -v error -y -f f32le -ac 2 -ar 44100 -i - -af lowpass=f=7000,loudnorm=I=-18:TP=-2 -ar 44100 sad.wav".split(),input=x.tobytes())
