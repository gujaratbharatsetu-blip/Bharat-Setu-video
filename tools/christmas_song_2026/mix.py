import numpy as np,subprocess
src=open('/home/claude/xmas/audio.py').read()
SR=44100
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout;return np.frombuffer(r,'f4').reshape(-1,2).copy()
DUR=51.4;N=int(SR*DUR);S=load('BharatSetu_Song_Kem_Chho_Christmas.mp3');c=load('/home/claude/bharat-setu-video/assets/brand/closing_voice.wav')
def put(b,a,t,g=1):
    i=int(t*SR);k=min(len(a),N-i);b[i:i+k]+=a[:k]*g
m=np.zeros((N,2),'f4');a=S[int(15.4*SR):].copy();f=int(.12*SR);a[:f]*=np.linspace(0,1,f)[:,None];put(m,a,0)
bed=S[int(2*SR):int(7.7*SR)].copy();n=len(bed);e=np.minimum(1,np.minimum(np.arange(n)/(.8*SR),(n-np.arange(n))/(1.0*SR)))[:,None];put(m,bed*e,45.6,.20)
v=np.zeros((N,2),'f4');put(v,c,46.05,np.sqrt((S[int(40*SR):int(50*SR)]**2).mean())/np.sqrt((c[np.abs(c)>.02]**2).mean())*1.05)
from scipy.signal import butter,sosfilt
rng=np.random.default_rng(3);x=np.zeros((N,2),'f4')
def whoosh(g):
    k=int(.55*SR);q=sosfilt(butter(2,[400,5000],'band',fs=SR,output='sos'),rng.standard_normal((k,2)),axis=0);t=np.linspace(0,1,k);return (q*np.where(t<.6,(t/.6)**2.5,((1-t)/.4)**1.5)[:,None]*g).astype('f4')
for t in(3.9,9.0,12.16,14.5,18.7,21.65,25.2,28.4,32.05,35.5,38.45,45.75):put(x,whoosh(.16),t-.33)
z=m+v+x;q=int(.35*SR);z[-q:]*=np.linspace(1,0,q)[:,None]
print('closing voice over bed dB',20*np.log10(v[int(46.1*SR):int(51*SR)].std()/(m)[int(46.1*SR):int(51*SR)].std()))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.9,loudnorm=I=-14:TP=-1.2:LRA=11','-ar',str(SR),'mix.wav'],input=z.tobytes())
