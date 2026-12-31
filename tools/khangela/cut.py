from PIL import Image,ImageDraw
import numpy as np,cv2
im=Image.open('/home/claude/repo/assets/people/ravirajsinh_jadeja_sp_dahod_office.jpg').convert('RGB');a=np.array(im)[..., ::-1].copy()
k=1.03/2;s=cv2.resize(a,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
P=lambda L:np.int32([[x*k,y*k] for x,y in L])
m=np.full(s.shape[:2],cv2.GC_BGD,np.uint8)
body=[(960,760),(1000,705),(1090,688),(1180,705),(1215,765),(1215,830),(1195,850),(1205,890),(1190,940),(1165,1000),(1190,1035),(1340,1075),(1370,1110),(1395,1230),(1400,1370),(1420,1400),(1385,1530),(1310,1575),(1310,1650),(850,1650),(850,1580),(770,1560),(735,1420),(760,1260),(820,1100),(850,1070),(990,1040),(1010,1005),(985,940),(970,890),(975,850),(970,830)]
cv2.fillPoly(m,[P(body)],int(cv2.GC_PR_FGD))
e=cv2.erode((m==cv2.GC_PR_FGD).astype(np.uint8),np.ones((15,15),np.uint8));m[e>0]=cv2.GC_FGD
d=cv2.dilate((m!=cv2.GC_BGD).astype(np.uint8),np.ones((13,13),np.uint8));m[(d>0)&(m==cv2.GC_BGD)]=cv2.GC_PR_BGD
b,f=np.zeros((1,65)),np.zeros((1,65));cv2.grabCut(s,m,None,b,f,6,cv2.GC_INIT_WITH_MASK)
al=np.isin(m,(1,3)).astype(np.uint8)*255;n,l,st,_=cv2.connectedComponentsWithStats(al);al=(l==1+st[1:,4].argmax()).astype(np.uint8)*255
al=cv2.GaussianBlur(cv2.morphologyEx(al,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)),(0,0),1)
o=Image.fromarray(s[..., ::-1]).convert('RGBA');o.putalpha(Image.fromarray(al));o=o.crop(o.getbbox());o.save('sp.png')
bg=Image.new('RGB',o.size,(20,120,60));bg.paste(o,(0,0),o);bg.save('sp_check.jpg')
