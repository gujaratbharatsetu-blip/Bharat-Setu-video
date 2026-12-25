import cv2,numpy as np
from jb import frames
f=list(frames("src.mp4",46.0,1))[0];f=f[:770];g=cv2.resize(f,None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC);s=f.copy();h,w=s.shape[:2]
m=np.full((h,w),cv2.GC_BGD,np.uint8)
P=lambda q:np.array(q,np.float32)/1.35
def fp(q,v): cv2.fillPoly(m,[P(q).astype(np.int32)],v)
fp([(170,110),(200,30),(320,5),(430,60),(475,140),(460,300),(420,350),(385,400),(420,385),(520,430),(645,520),(645,1040),(0,1040),(0,415),(190,390),(215,350),(180,290),(170,200)],cv2.GC_PR_FGD)
fp([(200,120),(240,60),(320,30),(400,65),(440,130),(435,230),(415,285),(385,335),(365,365),(360,420),(230,420),(235,365),(220,310),(200,250),(196,180)],cv2.GC_FGD)
fp([(30,450),(190,425),(410,425),(560,490),(600,600),(600,1000),(20,1000)],cv2.GC_FGD)
cv2.grabCut(s,m,None,np.zeros((1,65)),np.zeros((1,65)),8,cv2.GC_INIT_WITH_MASK);a=np.where((m==1)|(m==3),255,0).astype(np.uint8)
n,l,st,_=cv2.connectedComponentsWithStats(a);a=np.where(l==1+st[1:,4].argmax(),255,0).astype(np.uint8);a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((7,7)));a=cv2.resize(a,(g.shape[1],g.shape[0]),interpolation=cv2.INTER_CUBIC);a=cv2.GaussianBlur(a,(0,0),5);a=np.clip((a.astype(np.float32)-110)/90,0,1)
g=cv2.addWeighted(g,1.5,cv2.GaussianBlur(g,(0,0),3),-.5,0);cv2.imwrite("man.png",np.dstack([g,(a*255).astype(np.uint8)]));print(g.shape)
t=a[...,None];cv2.imwrite("mm.jpg",cv2.resize((g*t+np.array((90,200,90))*(1-t)).astype(np.uint8),None,fx=.45,fy=.45))
