import numpy as np,subprocess,json,sys
SR=48000;T=dict(A=0,B=5.4,C=15.4,D=23.4,E1=33.4,E2=41.4,E3=46.6,E4=53,F=59.4,H=68.6,I=73.2,END=80.5)
N=int(T['END']*SR);rs=np.random.default_rng(3)
def pcm(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af','loudnorm=I=-20:TP=-3','-ar',str(SR),'-ac','2','-f','f32le','-'],capture_output=True).stdout,'f4').reshape(-1,2)
m=pcm('lokdayro_instrumental_90s.mp3')[:N];M=np.zeros((N,2));M[:len(m)]=m;e=np.ones(N);k=int(.3*SR);e[:k]=np.linspace(0,1,k);k=int(1.6*SR);e[-k:]=np.linspace(1,0,k);M*=e[:,None]*.62
def put(x,t,v=1):
    i=int(t*SR);x=x[:N-i];M[i:i+len(x)]+=(x*v)[:,None]
def t_(d): return np.arange(int(d*SR))/SR
def whoosh(d=.42):
    t=t_(d);n=rs.normal(size=len(t));y=np.zeros(len(t));a=0
    f=.03+.25*np.sin(np.pi*t/d)**2
    for i in range(len(t)): a+=f[i]*(n[i]-a);y[i]=a
    return y*np.sin(np.pi*t/d)**2*.5
W=whoosh();ding=lambda f=1174:sum(np.sin(2*np.pi*f*k*t_(1))*np.exp(-t_(1)*(5+k*3))/k for k in(1,2,3))*.16
pop=lambda f=520:np.sin(2*np.pi*(f*t_(.13)+900*t_(.13)**2))*np.exp(-t_(.13)*28)*.4
def stamp(): t=t_(.4);return np.sin(2*np.pi*(95*t-60*t*t))*np.exp(-t*14)*.8+rs.normal(size=len(t))*np.exp(-t*60)*.25
tick=lambda:np.sin(2*np.pi*2100*t_(.03))*np.exp(-t_(.03)*160)*.3
for k in 'B C D E1 E2 E3 E4 F H I'.split(): put(W,max(0,T[k]-.18),.9)
put(ding(),2.25);put(pop(),2.7)
for i in range(9): put(tick(),T['B']+.6+i*.29)
put(ding(880),T['B']+3.2,.8);put(pop(),T['B']+6.2);put(stamp(),T['B']+6.8)
for x in(.5,.75,1.0): put(stamp(),T['C']+x,.5)
put(ding(),T['C']+1.05);put(pop(),T['C']+4.6)
for i,x in enumerate((.3,1.3,2.4,3,3.7)): put(pop(460+70*i),T['D']+x)
put(ding(),T['D']+6.4)
for k in('E1','E2','E3','E4'): put(ding(988),T[k]+.1,.8)
for x in(T['E2']-1.3,T['E3']-1.2,T['E3']+.9,T['E4']+1.5): put(tick(),x,2);put(pop(700),x+.02,.7)
put(W,T['E4']+1.6,.6);put(stamp(),T['E4']+3.1);put(ding(1318),T['E4']+3.25)
put(ding(),T['F']+.1);put(pop(),T['F']+2.1);put(stamp(),T['F']+3.8,1.1);put(W,T['F']+6.05,.7);put(ding(1318),T['F']+6.4,.7)
for j in(0,1.4,2.8):   # ring
    t=t_(.75);put((np.sin(2*np.pi*784*t)+np.sin(2*np.pi*988*t))*(np.sin(2*np.pi*20*t)>0)*np.minimum(1,(.75-t)*12)*.07,T['H']+j)
put(pop(),T['I']+2.6);put(ding(),T['I']+3.4)
M=np.clip(M,-1,1);p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-17:TP=-1.5','-ar','48000','mix.wav'],stdin=subprocess.PIPE);p.communicate(M.astype('f4').tobytes())
