import cv2,numpy as np
q=cv2.imread('c_c.png',-1);h,w=q.shape[:2];s=h/420;m=np.zeros((h,w),np.uint8)
cv2.fillPoly(m,[np.int32(np.array([(0,232),(78,236),(112,284),(137,302),(138,420),(0,420)])*s)],255);q[...,3]=np.minimum(q[...,3],255-cv2.GaussianBlur(m,(0,0),1.5))
n,l,st,_=cv2.connectedComponentsWithStats((q[...,3]>60).astype('u1'));j=1+st[1:,4].argmax();q[...,3]=q[...,3]*cv2.dilate((l==j).astype('u1'),np.ones((7,7)));q=q[:int(h*.975)]
b=q[...,:3].astype(np.float32)/255;b=np.clip((b-.13)/.62,0,1)**.86
hs=cv2.cvtColor(b,cv2.COLOR_BGR2HSV);hs[...,1]=np.clip(hs[...,1]*1.12,0,1);b=cv2.cvtColor(hs,cv2.COLOR_HSV2BGR);b*=np.array([.93,1.,1.05]);q[...,:3]=(np.clip(b,0,1)*255).astype('u1')
ys,xs=np.where(q[...,3]>40);cv2.imwrite('../../assets/people/mukeshbhai_dangi_khedut_aagevan_cutout.png',q[ys.min():ys.max()+1,xs.min():xs.max()+1])
