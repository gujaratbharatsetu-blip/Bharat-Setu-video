import cv2,numpy as np,json
def rd(p):
    c=cv2.VideoCapture(p);o=[]
    while 1:
        k,f=c.read()
        if not k:break
        o.append(f)
    return o
def sm(a,n=7):
    k=np.hanning(n+2)[1:-1];k/=k.sum();a=np.array(a,float)
    return np.stack([np.convolve(np.pad(a[:,j],n//2,"edge"),k,"valid") for j in range(a.shape[1])],1)
B=rd("b.mp4");o=[];pr=None
for i,f in enumerate(B):
    b,g,r=[x.astype(int) for x in cv2.split(cv2.GaussianBlur(f,(5,5),0))]
    m=((r>1.75*g)&(r>1.5*b)&(r>75)).astype(np.uint8);m[:300]=0;m[820:]=0
    m[:, :20]=0
    n,l,s,c=cv2.connectedComponentsWithStats(cv2.dilate(m,np.ones((9,9))))
    if n>1:
        k=1+s[1:,4].argmax();pr=(c[k][0],c[k][1],s[k][2],s[k][3]) 
    o.append(pr if pr else (np.nan,)*4)
o=np.array(o,float);ok=~np.isnan(o[:,0]);
for j in range(4): o[:,j]=np.interp(np.arange(len(o)),np.where(ok)[0],o[ok,j])
o[:,2]=np.array([o[max(0,i-8):i+9,2].max() for i in range(len(o))]);o[:,3]=np.array([o[max(0,i-8):i+9,3].max() for i in range(len(o))])
tb=sm(o)
A=rd("a.mp4");p=[]
t1=A[15][400:560,90:460];t2=A[int(16.5*30)][380:580,120:520]
for i,f in enumerate(A):
    if i<8.6*30: t,(ox,oy)=t1,(120,95)
    else: t,(ox,oy)=t1,(120,95)
    g=cv2.copyMakeBorder(f,0,0,200,250,cv2.BORDER_REPLICATE);_,v,_,l=cv2.minMaxLoc(cv2.matchTemplate(g[:900],t,cv2.TM_CCOEFF_NORMED));p.append((l[0]-200+ox,l[1]+oy,v))
ta=np.array(p);sc=ta[:,2].copy()
json.dump(dict(a=ta.tolist(),b=tb.tolist()),open("track.json","w"))
im=[]
for F,TT,ts in((B,tb,(0,2,6,10,16,22,26,28,30,33)),(A,ta,(0,1.5,3,4.5,6,7.5,13,15,18,21))):
    r=[]
    for t in ts:
        i=min(len(F)-1,int(t*30));f=F[i].copy();x,y=TT[i][:2];cv2.circle(f,(int(x),int(y)),20,(0,255,0),3)
        if F is B: cv2.ellipse(f,(int(x),int(y)),(int(TT[i][2]*.6),int(TT[i][3]*.7)),0,0,360,(255,255,0),2)
        cv2.putText(f,f"{t} {TT[i][2]:.2f}",(10,60),0,1.4,(255,255,255),3);r.append(cv2.resize(f[200:900],(230,280)))
    im.append(np.hstack(r))
cv2.imwrite("trk.jpg",np.vstack(im));print(len(A),len(B))
