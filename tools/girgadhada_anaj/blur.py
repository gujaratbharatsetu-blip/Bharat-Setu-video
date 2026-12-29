# blur the shop board (name, licence no.) and the man in the doorway in the shop clip
import cv2,numpy as np,sys,subprocess
def boxes(f):
    hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV);H,S,V=cv2.split(hsv);hh,ww=f.shape[:2]
    red=(((H<8)|(H>170))&(S>110)&(V>110)).astype(np.uint8)
    white=((S<50)&(V>150)).astype(np.uint8);wn=cv2.dilate(white,np.ones((25,25),np.uint8))
    m=cv2.morphologyEx(red&wn,cv2.MORPH_OPEN,np.ones((3,3),np.uint8));m[int(hh*.7):]=0;ys,xs=np.nonzero(m);b=None
    if len(xs)>350: x0,x1=np.percentile(xs,[1,99]);y0,y1=np.percentile(ys,[1,99]);b=(x0-90,y0-60,x1+200,y1+60)
    dk=(V<55).astype(np.uint8);dk=cv2.morphologyEx(dk,cv2.MORPH_OPEN,np.ones((15,15),np.uint8));dk[:int(hh*.25)]=0;n,l,st,_=cv2.connectedComponentsWithStats(dk);p=None
    if n>1:
        i=1+np.argmax(st[1:,4])
        if st[i,4]>12000: x,y,w,h=st[i,:4];p=(x-110,y-10,x+w+20,y+min(h,330))
    return b,p
def sm(a,b,k=.6):
    if b is None: return a
    if a is None: return b
    return tuple(k*x+(1-k)*y for x,y in zip(a,b))
def apply(f,b,s=28):
    if b is None: return
    x0,y0,x1,y1=[int(v) for v in b];x0,y0=max(0,x0),max(0,y0);x1,y1=min(f.shape[1],x1),min(f.shape[0],y1)
    if x1-x0<8 or y1-y0<8: return
    f[y0:y1,x0:x1]=cv2.GaussianBlur(f[y0:y1,x0:x1],(0,0),s)
if __name__=="__main__":
    c=cv2.VideoCapture("../raw/clip_short.mp4");w,h=1280,720
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{w}x{h}","-r","30","-i","-","-c:v","libx264","-crf","15","-pix_fmt","yuv420p","shop.mp4"],stdin=subprocess.PIPE);B=P=None;i=0;keep=[]
    while 1:
        ok,f=c.read()
        if not ok: break
        b,p=boxes(f);B=sm(B,b) if b else B;P=sm(P,p) if p else P;apply(f,B);apply(f,P,22)
        if 36<=i<=200: apply(f,(0,0,1280,330),30)
        if i%10==0 and 30<=i<180: keep.append(cv2.resize(f,(640,360)))
        e.stdin.write(f.tobytes());i+=1
    e.stdin.close();e.wait();cv2.imwrite("blur_prev.jpg",np.vstack([np.hstack(keep[0:5]),np.hstack(keep[5:10]),np.hstack(keep[9:14])]));print(i)
