import cv2,numpy as np
q=cv2.imread('c_b.png',-1);m=np.zeros(q.shape[:2],np.uint8)
P=[(0,340),(80,340),(88,362),(98,391),(112,404),(128,418),(148,432),(190,450),(215,471),(240,491),(259,506),(262,531),(271,536),(277,578),(270,581),(270,650),(267,700),(261,740),(259,768),(281,790),(267,820),(281,839),(296,852),(296,1080),(0,1080)]
cv2.fillPoly(m,[np.int32(P)],255);q[...,3]=np.minimum(q[...,3],255-cv2.GaussianBlur(m,(0,0),1.2));q=q[:920]
n,l,st,_=cv2.connectedComponentsWithStats((q[...,3]>60).astype('u1'));j=1+st[1:,4].argmax();q[...,3]=q[...,3]*cv2.dilate((l==j).astype('u1'),np.ones((5,5)))
q[...,:3]=np.clip(q[...,:3].astype(np.float32)*1.15+8,0,255).astype('u1');cv2.imwrite('../../assets/people/amreli_congress_nara_karyakar_cutout.png',q)
