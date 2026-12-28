import cv2,numpy as np
src=open('cut.py').read().split("r=[]")[0].replace('s=ort','S0=ort').replace('s.run','S0.run').replace('s.get','S0.get');exec(src)
def fr(p,t): c=cv2.VideoCapture(p);c.set(1,int(t*30));return c.read()[1]
o=[]
for n,p,t,b in(('w1','v733.mp4',5.5,(500,100,790,425)),('w2','v733.mp4',5.0,(480,100,790,425)),('w3','v860.mp4',36,(540,225,740,640)),('w4','v860.mp4',63.3,(530,225,740,640))):
    f=fr(p,t);x0,y0,x1,y1=b;f=cv2.resize(f[y0:y1,x0:x1],None,fx=4,fy=4,interpolation=cv2.INTER_LANCZOS4);q=cut(f);a=q[...,3]
    e=cv2.erode((a>60).astype('u1'),np.ones((9,9)));k,l,s,c=cv2.connectedComponentsWithStats(e);j=1+s[1:,4].argmax();m=cv2.dilate((l==j).astype('u1'),np.ones((13,13)));q[...,3]=a*m;cv2.imwrite(n+'.png',q)
    A=q[...,3:]/255.;g=(q[...,:3]*A+np.array([80,200,80])*(1-A)).astype('u1');o.append(cv2.resize(g,(int(g.shape[1]*700/g.shape[0]),700)))
cv2.imwrite('w.jpg',np.hstack(o))
