import cv2,numpy as np
o=cv2.imread("officer.jpg");m=cv2.imread("offm.png",0);c=cv2.imread("a.png")[270:760]
h,w=o.shape[:2];x0,y0,x1,y1=508,0,1074,400;k=max((x1-x0)/c.shape[1],(y1-y0)/c.shape[0]);c=cv2.resize(c,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
L=o.copy();q=c[-(y1-y0):,:x1-x0];L[y0:y0+q.shape[0],x0:x0+q.shape[1]]=cv2.convertScaleAbs(q,alpha=1.05,beta=8)
p=np.zeros((h,w),np.uint8);cv2.fillPoly(p,[np.array([[516,38],[910,0],[1071,0],[1071,397],[510,388]])],255)
p=cv2.GaussianBlur(p,(0,0),1);a=(p/255.*(1-np.clip((m.astype(float)-60)/140,0,1)))[...,None]
r=(o*(1-a)+L*a).astype(np.uint8);cv2.imwrite("off2.png",cv2.resize(r,None,fx=1,fy=1))
cut=np.dstack([o,m]);cut=cut[180:432,0:395].copy();cut[:,:,3]=np.clip((cut[:,:,3].astype(float)-60)*1.6,0,255);cv2.imwrite("cut.png",cut)
