import cv2,numpy as np,json
S=2.39
A={"a":[(75,100),(127,133),(143,121),(82,121),(72,108),(82,103),(98,99),(106,100),(92,120),(80,115),(66,103),(58,106),(80,120),(104,139)],
"b":[(116,116),(113,116),(112,114),(116,92),(116,89),(116,106),(120,126),(122,128),(121,132),(128,136),(137,136),(136,137),(136,140),(138,140),(139,141),(141,139),(146,139),(151,141),(151,143),(152,146),(152,142),(142,141),(126,111)]}
o={}
for k,P in A.items():
    c=cv2.VideoCapture(k+".mp4");F=[]
    while 1:
        r,f=c.read()
        if not r:break
        F.append(f)
    pts=[];n=len(P)
    def patch(i,w):
        x,y=(np.array(P[i])*S).astype(int);f=F[min(len(F)-1,i*20)];x0,y0=max(0,x-w),max(0,y-w);return f[y0:y+w,x0:x+w],x-x0,y-y0
    for j in range((n-1)*20+1):
        i=min(n-2,j//20);u=(j-i*20)/20;e=(np.array(P[i])*(1-u)+np.array(P[i+1])*u)*S;res=[]
        for ii,wt in((i,1-u),(i+1,u)):
            w=(75 if k=="a" else int(18+60*(ii/22)**2));q,dx,dy=patch(ii,w);R=40
            x0=max(0,int(e[0]-w-R));y0=max(0,int(e[1]-w-R));g=F[j][y0:y0+2*(w+R),x0:x0+2*(w+R)]
            if g.shape[0]<q.shape[0] or g.shape[1]<q.shape[1]: res.append((e,wt*.1));continue
            _,v,_,l=cv2.minMaxLoc(cv2.matchTemplate(g,q,cv2.TM_CCOEFF_NORMED));res.append((np.array([x0+l[0]+dx,y0+l[1]+dy]),wt*max(.01,v)))
        s=sum(w for _,w in res);pts.append(sum(p*w for p,w in res)/s)
    a=np.array(pts);h=np.hanning(9);h/=h.sum()
    a=np.stack([np.convolve(np.pad(a[:,q],4,"edge"),h,"valid") for q in(0,1)],1);o[k]=a.tolist()
    t=[]
    for j in range(10,len(a),20):
        f=F[j].copy();cv2.circle(f,tuple(a[j].astype(int)),6,(0,0,255),-1);t.append(cv2.resize(f[:520],(200,218)))
    while len(t)%12:t.append(t[0]*0)
    cv2.imwrite(f"tr_{k}.jpg",np.vstack([np.hstack(t[i:i+12]) for i in range(0,len(t),12)]))
json.dump(o,open("track.json","w"))
