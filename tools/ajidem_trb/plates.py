import cv2,numpy as np,subprocess
c=cv2.VideoCapture('raw/cfr.mp4');fr=[]
while 1:
    ok,f=c.read()
    if not ok:break
    fr.append(f)
g=[cv2.cvtColor(f,cv2.COLOR_BGR2GRAY) for f in fr];N=len(fr);print(N,fr[0].shape,c.get(5))
# t:(cx,cy,w,h) in 640 scale
K={'sc':{4.5:(197,245,24,16),5:(180,254,26,16),5.5:(237,235,28,18),6:(265,226,30,18),6.5:(267,230,30,18),7:(250,240,32,20),7.5:(245,254,34,20),8:(255,267,38,22),8.5:(268,280,42,24),9:(284,297,46,28),9.5:(316,317,52,32),10:(362,345,58,36)},
'tv':{9:(243,168,50,22),9.5:(208,172,56,24),10:(172,177,64,28),10.5:(80,192,78,30)},
'pk':{11:(605,230,46,18),11.5:(571,226,46,18),12:(547,220,42,18),12.5:(533,193,40,18)}}
B=[[] for _ in fr]
TL=cv2.imread('t.jpg');sm=[cv2.resize(f,(640,360),interpolation=cv2.INTER_AREA) for f in fr]
def idx(t):
    n=int(round(t*2));q=TL[(n//3)*360:(n//3)*360+360,(n%3)*640:(n%3)*640+640][40:].astype('f4');i=int(t*30);r=range(max(0,i-20),min(N,i+21));return min(r,key=lambda j:np.abs(sm[j][40:].astype('f4')-q).mean())
print({t:idx(t)-t*30 for t in K['sc']|K['pk']})
def chain(i0,i1,b):
    s=1 if i1>i0 else -1;cx,cy,w,h=b;p=np.float32([[cx+dx*w,cy+dy*h] for dx in np.linspace(-.5,.5,6) for dy in np.linspace(-.5,.5,5)]);o={i0:(cx,cy)};q=p.copy()
    for i in range(i0,i1,s):
        n,st,e=cv2.calcOpticalFlowPyrLK(g[i],g[i+s],q[:,None],None,winSize=(25,25),maxLevel=3);d=np.median((n[:,0]-q)[st[:,0]>0],0) if st.any() else np.zeros(2);q=(q+d).astype('f4');o[i+s]=tuple(q.mean(0))
    return o
for k,d in K.items():
    ts=sorted(d);P=[(idx(t),tuple(2*v for v in d[t])) for t in ts]
    for (a,ba),(b,bb) in zip(P,P[1:]):
        F_=chain(a,b,ba);R_=chain(b,a,bb)
        for i in range(a,b+(b==P[-1][0])):
            u=(i-a)/(b-a);x=[(1-u)*F_[i][j]+u*R_[i][j] for j in(0,1)];B[i].append((x[0],x[1],(1-u)*ba[2]+u*bb[2],(1-u)*ba[3]+u*bb[3]))
    a,ba=P[0];o=chain(a,max(0,a-24),ba)
    for i in o:
        if i<a:B[i].append((*o[i],ba[2]*1.1,ba[3]*1.1))
    b,bb=P[-1];o=chain(b,min(N-1,b+(17 if k!='tv' else 12)),bb)
    for i in o:
        if i>b:B[i].append((*o[i],bb[2]*1.35,bb[3]*1.35))
e=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1280x720 -r 30 -i - -c:v libx264 -preset fast -crf 10 -pix_fmt yuv420p raw/t60.mp4'.split(),stdin=subprocess.PIPE);S=[]
for i,f in enumerate(fr):
    for x,y,w,h in B[i]:
        w*=1.25;h*=1.35;x0,y0,x1,y1=[int(v) for v in(max(0,x-w/2),max(0,y-h/2),min(1280,x+w/2),min(720,y+h/2))]
        if x1-x0<4 or y1-y0<4: continue
        r=f[y0:y1,x0:x1];f[y0:y1,x0:x1]=cv2.GaussianBlur(cv2.resize(cv2.resize(r,(4,3),interpolation=cv2.INTER_AREA),(r.shape[1],r.shape[0])),(0,0),3)
    e.stdin.write(f.tobytes())
    if i>=125 and i%9==0:S.append(cv2.resize(f,(480,270)))
e.stdin.close();e.wait()
while len(S)%5:S.append(S[0]*0)
cv2.imwrite('pl.jpg',np.vstack([np.hstack(S[i:i+5]) for i in range(0,len(S),5)]))
