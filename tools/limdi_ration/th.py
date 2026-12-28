import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
import cv2
_s=open('cut.py').read().split("r=[]")[0].replace('s=ort','S0=ort').replace('s.run','S0.run').replace('s.get','S0.get');exec(_s)
def fr(p,t): c=cv2.VideoCapture(p);c.set(1,int(t*30));return c.read()[1]
f0=fr('vb1.mp4',57.0)
x0,x1=150,760;f=f0[90:720,x0:x1];f=cv2.resize(f,None,fx=2.4,fy=2.4,interpolation=cv2.INTER_LANCZOS4)
# grabcut keeps only the speaker, not the people behind him
g=cv2.resize(f,None,fx=.35,fy=.35,interpolation=cv2.INTER_AREA);cv2.imwrite('g0.png',g);print(g.shape)
