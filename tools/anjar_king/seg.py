import cv2,numpy as np
src=open('/home/claude/repo/tools/fatepura_road/seg.py').read().split("c=cv2.VideoCapture")[0];exec(src)
r=[]
for t in(7.8,8.3,49.5,50.5):
    c=cv2.VideoCapture('sa.mp4');c.set(0,t*1000);_,f=c.read();cv2.imwrite(f'f{t}.png',f)
    q=cut(cv2.resize(f,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4));cv2.imwrite(f'c{t}.png',q)
    A=q[...,3:]/255.;g=(q[...,:3]*A+np.array([80,200,80])*(1-A)).astype(np.uint8);r+=[cv2.resize(f,(360,640)),cv2.resize(g,(360,640))]
cv2.imwrite('seg.jpg',np.vstack([np.hstack(r[:4]),np.hstack(r[4:])]))
