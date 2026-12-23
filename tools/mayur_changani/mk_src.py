# real-photo sources of Mayur (user's photos), text overlays cropped out
import cv2,numpy as np
def up(im,k):
    im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4);im=cv2.bilateralFilter(im,7,14,5);return cv2.addWeighted(im,1.35,cv2.GaussianBlur(im,(0,0),3),-.35,0)
a=cv2.imread('raw/my1.jpg')[88:530,40:330];b=cv2.imread('raw/my2.jpg')[148:739]
cv2.imwrite('raw/M1V.jpg',up(a,3.9));cv2.imwrite('raw/M2V.jpg',up(b,3.4))
def wide(im,cx,name):
    W,H=2300,1294;k=W/im.shape[1];bg=cv2.resize(im,None,fx=k,fy=k);y=max(0,int((bg.shape[0]-H)*.35));bg=cv2.GaussianBlur(bg[y:y+H],(0,0),38);bg=cv2.addWeighted(bg,.72,np.zeros_like(bg),0,0)
    q=up(im,H/im.shape[0]);q=cv2.resize(q,(int(im.shape[1]*H/im.shape[0]),H));x=int(cx*W-q.shape[1]/2);cv2.rectangle(bg,(x-10,0),(x+q.shape[1]+10,H),(255,255,255),-1);bg[:,x:x+q.shape[1]]=q;cv2.imwrite(name,bg)
wide(a,.5,'raw/M1L.jpg');wide(b,.5,'raw/M2L.jpg')
c=cv2.imread('my3_cut.png',-1)
def poster(W,H,w,cx,y,name):
    g=cv2.cvtColor(cv2.imread('raw/T4.jpg'),cv2.COLOR_BGR2GRAY);g=cv2.cvtColor(g,cv2.COLOR_GRAY2BGR);k=max(W/g.shape[1],H/g.shape[0]);g=cv2.resize(g,None,fx=k,fy=k);o=int((g.shape[0]-H)*.12);x=(g.shape[1]-W)//2;g=g[o:o+H,x:x+W];g=cv2.addWeighted(g,.42,np.full_like(g,255),.58,0)
    m=cv2.resize(c,(w,int(c.shape[0]*w/c.shape[1])),interpolation=cv2.INTER_CUBIC);m=m[:H-y];x=int(cx*W-w/2);x0=max(0,-x);x1=min(w,W-x);al=m[:,x0:x1,3:]/255.;s=np.zeros((H,W),np.uint8);s[y:y+m.shape[0],x+x0:x+x1]=m[:,x0:x1,3];s=cv2.GaussianBlur(s,(0,0),26)[...,None]/255.*.5;g=(g*(1-s)+80*s).astype(np.uint8)
    r=g[y:y+m.shape[0],x+x0:x+x1];r[:]=(r*(1-al)+m[:,x0:x1,:3]*al).astype(np.uint8);
    if H>W: f=np.clip((np.arange(H)-(y+m.shape[0]-330))/300.,0,1)[:,None,None];g=(g*(1-f)+250*f).astype(np.uint8)
    cv2.imwrite(name,g)
poster(1500,2667,1600,.47,540,'raw/M3V.jpg');poster(2300,1294,1380,.5,60,'raw/M3L.jpg')
