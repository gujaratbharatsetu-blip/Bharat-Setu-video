import cv2,numpy as np
f=cv2.imread("b101.png");h,w=f.shape[:2]
m=np.full((h,w),cv2.GC_BGD,np.uint8)
def fp(q,v): cv2.fillPoly(m,[(np.array(q)*2).astype(np.int32)],v)
fp([(240,150),(255,60),(290,18),(345,18),(385,50),(412,110),(440,185),(500,225),(570,362),(135,362),(170,235),(230,195)],cv2.GC_PR_FGD)
fp([(268,130),(272,70),(300,38),(345,38),(378,75),(385,150),(400,190),(412,160),(420,215),(455,240),(500,262),(530,358),(155,358),(185,245),(255,205)],cv2.GC_FGD)
cv2.grabCut(f,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
a=np.where((m==1)|(m==3),255,0).astype(np.uint8)
n,l,st,_=cv2.connectedComponentsWithStats(a);a=np.where(l==1+st[1:,4].argmax(),255,0).astype(np.uint8)
a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((5,5)));a=cv2.erode(a,np.ones((3,3)))
g=cv2.resize(f,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC);a=cv2.GaussianBlur(cv2.resize(a,None,fx=2,fy=2),(0,0),2.5)
g=cv2.addWeighted(g,1.35,cv2.GaussianBlur(g,(0,0),3),-.35,0)
c=np.zeros_like(a);cv2.ellipse(c,(1318,520),(290,424),0,0,360,255,-1);c[300:]=255;c=cv2.GaussianBlur(c,(0,0),3);a=(a.astype(np.float32)*c/255).astype(np.uint8)
cv2.imwrite("bapu.png",np.dstack([g,a])[:,250:2210])
