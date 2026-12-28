import cv2,numpy as np,json
exec(open("trk.py").read().split('B=rd("b.mp4")')[0])
D=json.load(open("track.json"));B=rd("b.mp4")
h=[cv2.resize(f,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA) for f in B]
T0=h[480];red=np.array(D["b"][480][:2])/2
x0,y0,x1,y1=int(red[0]-72),int(red[1]-65),int(red[0]+85),int(red[1]+28);t=T0[y0:y1,x0:x1];ox,oy=red[0]-x0,red[1]-y0
o=[];ps=1.
for f in h:
    g=cv2.copyMakeBorder(f,0,0,60,120,cv2.BORDER_REPLICATE)[:460];best=(-1,)
    for s in np.arange(max(.8,ps-.15),min(1.9,ps+.16),.05):
        q=cv2.resize(t,None,fx=s,fy=s)
        if q.shape[1]>g.shape[1]: continue
        _,v,_,l=cv2.minMaxLoc(cv2.matchTemplate(g,q,cv2.TM_CCOEFF_NORMED))
        if v>best[0]: best=(v,s,l)
    v,s,l=best;ps=s;o.append(((l[0]-60+ox*s)*2,(l[1]+oy*s)*2,s,v))
o=np.array(o);b=sm(o,9);D["b"]=b.tolist();json.dump(D,open("track.json","w"))
print(np.round(o[::30],2).tolist())
r=[]
def bl(f,c,a):
    m=np.zeros(f.shape[:2],np.uint8);cv2.ellipse(m,(int(c[0]),int(c[1])),(int(a[0]),int(a[1])),0,0,360,255,-1);m=cv2.GaussianBlur(m,(0,0),7);m=cv2.merge([m]*3)/255.;return (cv2.GaussianBlur(f,(0,0),13)*m+f*(1-m)).astype(np.uint8)
for q in (0,1,4,8,13,16,20,22,25,26,27,28,29,29.5,30,31,32,33.5):
    i=int(q*30);x,y,s,v=b[i];f=bl(B[i],(x-8*s,y+8*s),(95*s,44*s));cv2.putText(f,f"{q} {v:.2f}",(10,260),0,1.4,(255,255,255),3);r.append(cv2.resize(f[200:900],(230,280)))
cv2.imwrite("trk.jpg",np.vstack([np.hstack(r[:9]),np.hstack(r[9:])]))
