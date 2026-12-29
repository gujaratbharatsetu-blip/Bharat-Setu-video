import cv2,numpy as np
def ref(n,poly,k,out,crop=None):
    q=cv2.imread(f'c_{n}.png',-1);h,w=q.shape[:2];s=h/600;S=.5;g=cv2.resize(q[...,:3],None,fx=S,fy=S,interpolation=cv2.INTER_AREA);P=(np.array(poly)*s*S).astype(np.int32)
    z=np.zeros(g.shape[:2],np.uint8);cv2.fillPoly(z,[P],1);o=cv2.dilate(z,np.ones((k,k)));i=cv2.erode(z,np.ones((k,k)));m=np.zeros_like(z);m[o>0]=2;m[z>0]=3;m[i>0]=1
    cv2.grabCut(g,m,None,np.zeros((1,65)),np.zeros((1,65)),5,cv2.GC_INIT_WITH_MASK);a=((m==1)|(m==3)).astype('u1');a=cv2.morphologyEx(cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((5,5))),cv2.MORPH_CLOSE,np.ones((9,9)))
    _,l,st,_=cv2.connectedComponentsWithStats(a);a=(l==1+st[1:,4].argmax()).astype(np.float32);a=(cv2.GaussianBlur(a,(0,0),2.2)>.5).astype(np.float32);A=np.clip((cv2.resize(cv2.GaussianBlur(a,(0,0),1.4),(w,h))-.4)/.4,0,1)
    b=q[...,:3]
    if n=='acc': b=cv2.convertScaleAbs(cv2.addWeighted(b,1.25,cv2.GaussianBlur(b,(0,0),3),-.25,0),alpha=1.12,beta=6)
    r=np.dstack([b,(A*255).astype('u1')]);
    if crop: r=r[:int(crop*s)]
    ys,xs=np.where(r[...,3]>40);cv2.imwrite(out,r[ys.min():ys.max()+1,xs.min():xs.max()+1]);A=r[...,3:]/255.;return cv2.resize((r[...,:3]*A+np.array([80,200,80])*(1-A)).astype('u1'),(int(w*.55*600/h*1),int(r.shape[0]*.55*600/h)))
D='../../assets/people/'
x=ref('acc',[(228,95),(235,55),(275,40),(320,45),(343,75),(345,122),(395,140),(405,165),(390,185),(425,210),(450,280),(470,400),(470,450),(505,515),(500,560),(420,598),(60,598),(32,520),(60,465),(125,445),(122,330),(140,220),(205,170),(212,135),(228,150)],19,D+'jesawada_accused_kalidas_haldar_cutout.png',578)
# minister polygon in the same 600-high scale
y=ref('min',[(142,110),(140,70),(170,45),(230,42),(285,45),(303,80),(306,150),(315,210),(400,255),(440,320),(462,430),(465,520),(400,560),(385,598),(150,598),(110,560),(42,490),(70,330),(110,270),(200,215),(170,190),(158,160)],19,D+'praful_pansheriya_health_minister_cutout.png',565)
h=max(x.shape[0],y.shape[0]);cv2.imwrite('m.jpg',np.hstack([cv2.copyMakeBorder(v,0,h-v.shape[0],0,10,0) for v in(x,y)]))
