import re
src=open('cut.py').read().split("im=cv2.imread")[0];exec(src)
h=cv2.imread('hs_isn.png',-1)[:800];h[...,3]=np.clip((h[...,3].astype(float)-70)/150*255,0,255);cv2.imwrite('hira.png',h)
im=cv2.imread('b60.png')[80:720,500:1140];im=cv2.resize(im,None,fx=1.5,fy=1.5,interpolation=cv2.INTER_LANCZOS4);im=cv2.convertScaleAbs(im,alpha=1.12,beta=10)
m=seg('/tmp/isnet.onnx',im,1024,(.5,)*3,(1,)*3);m=np.clip((m-.3)/.55,0,1)
n,l,s,_=cv2.connectedComponentsWithStats((m>.4).astype(np.uint8));k=1+np.argmax(s[1:,4]);m*=cv2.dilate((l==k).astype(np.uint8),np.ones((9,9)))
cv2.imwrite('bharat.png',np.dstack([im,(m*255).astype(np.uint8)]))
