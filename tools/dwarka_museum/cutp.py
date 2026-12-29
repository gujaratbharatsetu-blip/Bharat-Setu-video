import re,cv2,numpy as np
src=open('cut.py').read();exec(src[:src.index('o=[]')])
o=[]
for n,t in(("a",31.0),("b",28.6),("c",33.0),("d",90.0),("e",8.0),("f",56.0)):
    c=cv2.VideoCapture('vpal.mp4');c.set(cv2.CAP_PROP_POS_FRAMES,int(t*30));_,f=c.read();f=f[20:335,165:495]
    f=cv2.resize(f,None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4);f=cv2.addWeighted(f,1.45,cv2.GaussianBlur(f,(0,0),3),-.45,4);q=cut(f);cv2.imwrite(f"c_{n}.png",q);a=q[...,3:]/255.;o.append(cv2.resize((q[...,:3]*a+np.array([80,200,80])*(1-a)).astype('u1'),(495,472)))
cv2.imwrite('tmp/cuts.jpg',np.vstack([np.hstack(o[:3]),np.hstack(o[3:])]))
