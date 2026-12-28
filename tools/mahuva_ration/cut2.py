import cv2,numpy as np
q=cv2.imread('c_L.png',-1);h,w=q.shape[:2];a=q[...,3]
e=cv2.erode((a>90).astype('u1'),np.ones((15,15)));k,l,s,c=cv2.connectedComponentsWithStats(e);j=1+s[1:,4].argmax();m=cv2.dilate((l==j).astype('u1'),np.ones((19,19)));q[...,3]=a*m;q=q[:int(h*.84)]
q[...,:3]=cv2.convertScaleAbs(q[...,:3],alpha=1.1,beta=6)
ys,xs=np.where(q[...,3]>40);cv2.imwrite('../../assets/people/mahuva_ration_aagevan_cutout.png',q[ys.min():ys.max()+1,xs.min():xs.max()+1])
cv2.imwrite('../../assets/people/nimuben_bambhaniya_mos_cutout.png',cv2.imread('c_n2.png',-1));cv2.imwrite('../../assets/people/nimuben_bambhaniya_namaste_cutout.png',cv2.imread('c_n1.png',-1))
p='../../assets/people/mahuva_ration_aagevan_cutout.png';q=cv2.imread(p,-1);h,w=q.shape[:2];print(w,h)
P=lambda L:np.int32([[int(x*w),int(y*h)] for x,y in L])
m=np.zeros((h,w),np.uint8)
for L in([(330,-5),(462,-5),(462,68),(440,62),(405,57),(370,62),(330,80)],[(753,400),(753,458),(768,492),(800,548),(832,602),(930,602),(930,400)],[(-5,800),(12,803),(22,850),(50,892),(66,918),(-5,918)]): cv2.fillPoly(m,[P([(x/923,y/1086) for x,y in L])],255)
q[...,3]=np.minimum(q[...,3],255-cv2.GaussianBlur(m,(0,0),1.2));q=q[int(h*56/1086):];cv2.imwrite(p,q)
