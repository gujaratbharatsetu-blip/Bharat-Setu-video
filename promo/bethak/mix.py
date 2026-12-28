import numpy as np,subprocess,json,sys
SR=48000;T=dict(A=0,B=4.8,C=13.1,D=19.85,E0=28,E1=30.7,E2=37.05,E3=41.95,E4=46.55,F=51.6,H=58.5,I=61.7,END=68.6);V0=.35
N=int(T['END']*SR);rs=np.random.default_rng(3)
def pcm(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af','loudnorm=I=-20:TP=-3','-ar',str(SR),'-ac','2','-f','f32le','-'],capture_output=True).stdout,'f4').reshape(-1,2)
m=pcm('lokdayro_instrumental_90s.mp3')[:N];M=np.zeros((N,2));M[:len(m)]=m;e=np.ones(N);k=int(.3*SR);e[:k]=np.linspace(0,1,k);k=int(1.6*SR);e[-k:]=np.linspace(1,0,k);M*=e[:,None]*.17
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
X=.5
def P(x,t,v=1): put(x,t,v*X)
for k in 'B C D E0 E1 E2 E3 E4 F H I'.split(): P(W,max(0,T[k]-.18),.9)
P(ding(),2.0);P(pop(),2.45)
for i in range(9): P(tick(),T['B']+.6+i*.29)
P(ding(880),T['B']+3.2,.7);P(pop(),T['B']+5.5);P(stamp(),T['B']+6.6)
for x in(.4,.62,.85): P(stamp(),T['C']+x,.45)
P(ding(),T['C']+.9);P(pop(),T['C']+3.5)
for i,x in enumerate((.15,1.1,2.2,2.65,3.1)): P(pop(460+70*i),T['D']+x)
P(ding(),T['D']+6.2);P(stamp(),T['E0']+1.45)
for k in('E1','E2','E3','E4'): P(ding(988),T[k]+.1,.8)
for x in(T['E1']+3.75,T['E2']+3.7,T['E3']+.9,T['E4']+2.15): P(tick(),x,2);P(pop(700),x+.02,.7)
P(W,T['E4']+2.25,.6);P(stamp(),T['E4']+3.75);P(ding(1318),T['E4']+3.9)
P(ding(),T['F']+.1);P(pop(),T['F']+1.7);P(stamp(),T['F']+3.3,1.1);P(W,T['F']+5.0,.7);P(ding(1318),T['F']+5.35,.7)
for j in(0,1.4):
    t=t_(.75);P((np.sin(2*np.pi*784*t)+np.sin(2*np.pi*988*t))*(np.sin(2*np.pi*20*t)>0)*np.minimum(1,(.75-t)*12)*.07,T['H']+j)
P(pop(),T['I']+3.1);P(ding(),T['I']+4.2)
vo=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voice.wav','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,'f4');put(vo,V0)
M=np.clip(M,-1,1);p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','mix.wav'],stdin=subprocess.PIPE);p.communicate(M.astype('f4').tobytes())
