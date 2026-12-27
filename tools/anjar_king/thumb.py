import sys,cv2,numpy as np;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
c=cv2.imread('c50.5.png',-1)   # 1440x2560 cut frame, leader in the middle
c=c[:,1000-0:1420] if 0 else c
a=c[...,3];n,l,st,ce=cv2.connectedComponentsWithStats((a>90).astype(np.uint8))
i=max(range(1,n),key=lambda k:st[k,4] if 900<ce[k][0]<1150 or True and st[k,0]>700 else 0)
m=cv2.dilate((l==i).astype(np.uint8),np.ones((5,5)));c[...,3]=a*m
x,y,w,h=st[i,:4];print(st[i]);q=c[y:y+int(h*.50),x:x+w];cv2.imwrite('/home/claude/repo/assets/people/anjar_hindu_yuva_sangathan_member_cutout.png',q)
v=cv2.VideoCapture('sa.mp4');v.set(0,37200);_,f=v.read();cv2.imwrite('bgt.png',cv2.resize(f[500:1150],None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4))
from thumb import white
white('bgt.png','/home/claude/repo/assets/people/anjar_hindu_yuva_sangathan_member_cutout.png','અંજાર','જિ. કચ્છ',[("‘કિંગ’નો સીન","dark",150,425),("ગયો કે નહીં?","red",190,625),("સિનેમામાં માગ્યો હિસાબ!","dark",84,795)],'1_YouTube_Long_Anjar_King_Thumbnail.jpg',("એન. વિશ્વકર્મા","કચ્છ જિલ્લા પત્રકાર"),h=960,x=1010)
