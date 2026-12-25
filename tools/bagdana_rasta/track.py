import cv2,numpy as np
B={"324":(.50,.48,.70,.75),"325":(.42,.48,.60,.75),"292":(.38,.44,.66,.60)}
out={}
for n,b in B.items():
    c=cv2.VideoCapture(f"raw/{n}.mp4");fps=c.get(5);F=[]
    while True:
        ok,f=c.read()
        if not ok:break
        F.append(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY))
    H,W=F[0].shape;x0,y0,x1,y1=[int(v*s) for v,s in zip(b,(W,H,W,H))];t=F[0][y0:y1,x0:x1];x,y=x0,y0;P=[];S=[]
    for f in F:
        r=40;a,q=max(0,x-r),max(0,y-r);roi=f[q:y1-y0+y+r,a:x1-x0+x+r];_,s,_,l=cv2.minMaxLoc(cv2.matchTemplate(roi,t,5))
        if s>.6:x,y=a+l[0],q+l[1]
        P.append(((x+(x1-x0)/2)/W,(y+(y1-y0)/2)/H));S.append(s)
    P=np.array(P);k=np.ones(5)/5;P=np.stack([np.convolve(np.pad(P[:,i],2,'edge'),k,'valid') for i in(0,1)],1)
    out[n]=P;out[n+"f"]=fps;print(n,fps,len(F),round(min(S),2),P[0],P[-1])
    im=cv2.imread if 0 else None
np.savez("track.npz",**out)
