import cv2,numpy as np
U='/mnt/user-data/uploads/'
L=cv2.imread(U+'07946154-image.jpg');D=cv2.imread(U+'3353eb5f-image.jpg')
def blur(im,x0,y0,x1,y1,s): im[y0:y1,x0:x1]=cv2.GaussianBlur(im[y0:y1,x0:x1],(0,0),s)
blur(L,840,236,1110,290,16)                       # mobile number
blur(L,800,890,1090,970,16) # signature
Q=L.copy();blur(Q,30,60,1200,330,28);Q[45:345]=np.clip(cv2.cvtColor(cv2.cvtColor(Q[45:345],cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR)*np.array([.97,1,1.0]),0,255).astype(np.uint8);blur(Q,800,890,1090,970,18)
H=L.copy();m=np.full_like(H,255);cv2.line(m,(268,884),(770,838),(90,240,255),46);m=cv2.GaussianBlur(m,(0,0),3);H=(H.astype(np.float32)*m/255).astype(np.uint8)
bg=cv2.imread('src/scrub.jpg')
def scene(p,crop,h,ang,out):
    x0,y0,x1,y1=crop;q=p[y0:y1,x0:x1];k=h/q.shape[0];q=cv2.resize(q,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC)
    b=cv2.resize(bg,(1920,1440))[200:1280];b=cv2.GaussianBlur(b,(0,0),16);b=cv2.convertScaleAbs(b,alpha=.62)
    hh,ww=q.shape[:2];M=cv2.getRotationMatrix2D((ww/2,hh/2),ang,1);M[:,2]+=[960-ww/2,540-hh/2-40]
    a=np.full((hh,ww),255,np.uint8);A=cv2.warpAffine(a,M,(1920,1080),flags=cv2.INTER_AREA);W=cv2.warpAffine(q,M,(1920,1080),flags=cv2.INTER_CUBIC)
    s=cv2.GaussianBlur(np.roll(A,(16,8),(0,1)),(0,0),18)[...,None]/255*.55;b=b*(1-s);A=A[...,None]/255.;cv2.imwrite(out,(b*(1-A)+W*A).astype(np.uint8))
scene(Q,(20,45,1180,985),940,1.5,'src/letq.png');scene(L,(20,45,1180,985),940,-1.2,'src/let.png');scene(H,(60,540,1180,985),700,-1,'src/leth.png');scene(D,(80,70,1130,830),900,-1.2,'src/doc.png')
cv2.imwrite('src/p854.png',cv2.imread(U+'b231a6dd-image.jpg'));cv2.imwrite('src/p857.png',cv2.imread(U+'82e4a1fb-image.jpg'))
