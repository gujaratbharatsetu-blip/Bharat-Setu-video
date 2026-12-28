import cv2,numpy as np,subprocess,http.server,threading,functools,sys,os,wave
from playwright.sync_api import sync_playwright
from scipy.signal import butter,sosfilt
NF=[(1,52),(2,36),(3,52),(4,64)];FZ=38;FPS=24
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='/home/claude/w/pub'));threading.Thread(target=sv.serve_forever,daemon=True).start()
CSS='''<!DOCTYPE html><meta charset=utf-8><style>@font-face{font-family:An;src:url(anek-gujarati-gujarati-standard-normal.woff2);font-weight:100 800;font-stretch:75%% 125%%}@font-face{font-family:Al;src:url(anek-gujarati-latin-standard-normal.woff2);font-weight:100 800;font-stretch:75%% 125%%}
body{margin:0;width:1080px;height:1920px;position:relative;font:800 100px An,Al;font-stretch:80%%;color:#fff;line-height:1.12}img{position:absolute;right:46px;top:170px;width:264px}
.t{position:absolute;-webkit-text-stroke:22px #101722;paint-order:stroke fill;filter:drop-shadow(0 8px 14px #0008)}.y{color:#ffd21f}.n{position:absolute;left:44px;bottom:60px;font:500 30px An,Al;opacity:.7;text-shadow:0 2px 6px #000}</style><img src=logo.png><div class=n>સાંકેતિક 3D ગ્રાફિક્સ</div>%s'''
TX=['','<div class=t style="left:56px;top:190px;font-size:104px">ટેન્કર પાછળ<br><span class=y style="font-size:150px">સાંકળ કેમ?</span></div>',
'<div class=t style="left:0;width:100%;text-align:center;top:1400px;font-size:112px">દોડતી ટાંકી પર<br><span class=y style="font-size:150px">વીજળી?</span></div>',
'<div class=t style="left:0;width:100%;text-align:center;top:1410px;font-size:112px">સાંકળ<br><span class=y style="font-size:150px">કાઢી નાખીએ તો?</span></div>']
ov=[]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920});g.goto(f'http://127.0.0.1:{sv.server_port}/index.html',wait_until='commit')
    for i,t in enumerate(TX):
        open('/home/claude/w/pub/_t.html','w').write(CSS%t);g.goto(f'http://127.0.0.1:{sv.server_port}/_t.html?{i}');g.evaluate('document.fonts.ready');g.wait_for_timeout(500);g.screenshot(path=f'ov{i}.png',omit_background=True);o=cv2.imread(f'ov{i}.png',-1);ov.append((o[...,:3],cv2.merge([o[...,3]]*3)))
    b.close()
seq=[(s,f) for s,n in NF for f in range(n)]
st={};k=0
for s,n in NF:st[s]=k;k+=n
def txt(i):
    s,f=seq[min(i,len(seq)-1)]
    if s==1 and i>=3 or s==2 and f<20:return 1
    if s==3 and f>=14:return 2
    if s==4 and (f>=36 or i>=len(seq)):return 3
    return 0
sel=[int(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else None
def frame(i):
    s,f=seq[min(i,len(seq)-1)];p=f'fr/{s}_{f:03d}.png'
    im=cv2.imread(p)
    if im is None:return None
    q=cv2.resize(im,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);m=cv2.subtract(q,(228,222,222,0) if s<3 else (215,190,200,0));gl=cv2.addWeighted(cv2.GaussianBlur(m,(0,0),5),1.1,cv2.GaussianBlur(m,(0,0),22),1.5,0)
    im=cv2.resize(im,(1080,1920),interpolation=cv2.INTER_LANCZOS4);im=cv2.addWeighted(im,1.45,cv2.GaussianBlur(im,(0,0),2.2),-.45,0);im=cv2.add(im,cv2.resize(gl,(1080,1920)))
    if i>=len(seq):
        z=1+.06*((i-len(seq))/FZ);im=cv2.warpAffine(im,np.float32([[z,0,540*(1-z)],[0,z,900*(1-z)]]),(1080,1920),borderMode=cv2.BORDER_REPLICATE)
    c,a=ov[txt(i)];im=cv2.add(cv2.multiply(im,cv2.bitwise_not(a),scale=1/255),cv2.multiply(c,a,scale=1/255))
    return im
if sel:
    for i in sel:
        x=frame(i)
        if x is not None:cv2.imwrite(f'p{i}.jpg',x)
    sys.exit()
T=len(seq)+FZ;D=T/FPS;R=48000;N=int(D*R);rng=np.random.default_rng(2);A=np.zeros((N,2))
fl=lambda x,k,f:sosfilt(butter(2,f,k,fs=R,output='sos'),x);tt=lambda d:np.arange(int(d*R))/R
def add(t,x,g,p=0):
    i=int(t*R);n=min(len(x),N-i)
    if n>0:A[i:i+n,0]+=x[:n]*g*(1-p);A[i:i+n,1]+=x[:n]*g*(1+p)
t=tt(D);cut=[st[k]/FPS for k in(1,2,3,4)];rel=(st[4]+34)/FPS;end=len(seq)/FPS
env=np.interp(t,[0,.1,cut[1],cut[1]+.05,cut[2],cut[2]+.05,cut[3],cut[3]+.05,end,end+.12,D],[.6,.9,.9,1.3,1.3,.7,.7,.5,.7,.05,0])
ph=2*np.pi*np.cumsum(31+1.5*np.sin(t*2.1))/R
eng=sum(np.sin(ph*m+m*m)/m**.8 for m in range(1,14))*(.75+.25*np.sin(ph*.5));eng=fl(np.tanh(eng),'low',900)
add(0,eng*env,.13);add(0,fl(rng.normal(size=N),'band',[90,900])*env,.33)
def clink():
    d=tt(.22);f=rng.uniform(1900,3600);return sum(a*np.sin(2*np.pi*f*m*d+m)*np.exp(-d*k) for m,a,k in((1,1,32),(1.53,.7,40),(2.41,.5,55),(3.7,.3,80)))
def chain(a,b,g):
    q=a
    while q<b:add(q,clink(),g*rng.uniform(.3,1),rng.uniform(-.3,.3));q+=rng.exponential(.045)
chain(0,cut[1],.10);chain(cut[2],cut[3],.05);chain(cut[3],rel,.15);chain(rel,rel+.5,.2)
def crack(a,b,g0,g1):
    n=int((b-a)*R);x=np.zeros(n);q=0
    while q<n:
        l=min(n-q,int(rng.uniform(.004,.03)*R));x[q:q+l]=rng.normal(size=l)*np.exp(-np.arange(l)/R*160)*rng.uniform(.3,1);q+=int(rng.exponential(.018)*R)+80
    u=np.arange(n)/R;x=fl(x,'high',1100)+.25*np.tanh(3*np.sin(2*np.pi*100*u))*(.6+.4*np.sin(u*31));add(a,x*np.linspace(g0,g1,n),1)
crack(cut[2]+.3,cut[3],.05,.3);crack((st[4]+46)/FPS,end+.05,.2,.5)
def boom(d=1.8):q=tt(d);return np.sin(2*np.pi*(40*q+3*(1-np.exp(-q*12))))*np.exp(-q*3)+.3*fl(rng.normal(size=len(q)),'low',500)*np.exp(-q*12)
def wh(d=.6):q=tt(d);return fl(rng.normal(size=len(q)),'band',[400,3200])*np.sin(np.pi*q/d)**2
for c in cut[1:]:add(c-.3,wh(),.35);add(c,boom(),.45)
add(0,boom(),.6);add(rel,boom(1.2),.6);add(rel,clink(),.5);add(end,boom(),1.0)
r=tt(end-cut[3]);add(cut[3],np.sin(2*np.pi*np.cumsum(np.geomspace(110,520,len(r)))/R)*(r/r[-1])**2,.09)
A=np.tanh(A/np.abs(A).max()*1.6)*.9
with wave.open('a.wav','wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((A*32000).astype('<i2').tobytes())
fp=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r {FPS} -i - -i a.wav -af loudnorm=I=-15:TP=-1.5 -ar 48000 -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t {D} out.mp4'.split(),stdin=subprocess.PIPE)
for i in range(T):fp.stdin.write(cv2.cvtColor(frame(i),cv2.COLOR_BGR2RGB).tobytes())
fp.stdin.close();print(fp.wait(),D)
