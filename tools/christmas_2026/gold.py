import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
exec(open('strip.py').read().split("f=ImageFont")[0])
d.rectangle([(140,975),(176,1025)],fill=w)
S=4;f=ImageFont.truetype('/home/claude/bharat-setu-video/tools/fonts/NotoGuj900.ttf',112*S,layout_engine=ImageFont.Layout.RAQM)
M=Image.new('L',(1100*S,200*S));ImageDraw.Draw(M).text((550*S,100*S),'મેરી ક્રિસમસ',font=f,fill=255,anchor='mm')
M=M.transform(M.size,Image.AFFINE,(1,.17,-17*S,0,1,0),Image.BICUBIC);m=np.array(M);ys,xs=np.where(m>128);y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max()
h,w=m.shape;yy=np.clip((np.arange(h)-y0)/(y1-y0),0,1)
st=[0,.22,.42,.50,.56,.78,1];cs=np.array([(226,150,20),(255,205,66),(246,184,40),(176,108,8),(232,160,24),(255,222,104),(190,118,10)],'f4')
col=np.stack([np.interp(yy,st,cs[:,i]) for i in range(3)],1)[:,None,:].repeat(w,1)
d1=cv2.distanceTransform((m>128).astype('u1'),2,5);H=np.clip(d1/(5*S),0,1);H=cv2.GaussianBlur(H,(0,0),1.2*S)
gx=cv2.Sobel(H,cv2.CV_32F,1,0,ksize=5);gy=cv2.Sobel(H,cv2.CV_32F,0,1,ksize=5);l=(gx*.6+gy*.8);l/=np.abs(l).max()+1e-6
col+=np.clip(l,0,1)[:,:,None]*np.array([80,80,70])-np.clip(-l,0,1)[:,:,None]*np.array([110,100,40])
X=np.arange(w)[None]+np.arange(h)[:,None]*.55
for c,s,a in((x0+.30*(x1-x0),20*S,80),(x0+.36*(x1-x0),6*S,90),(x0+.80*(x1-x0),15*S,105)):col+=(np.exp(-((X-c)/s)**2)*a)[:,:,None]
col=np.clip(col,0,255)
ol=cv2.dilate(m,cv2.getStructuringElement(2,(2*int(3.4*S)+1,)*2));sh=cv2.GaussianBlur(np.roll(ol,3*S,0),(0,0),3*S)*.45
def rgba(c,a):return Image.fromarray(np.dstack([np.broadcast_to(c,(h,w,3)),a]).astype('u1'))
T=rgba(np.array([70,35,0]),sh);T.alpha_composite(rgba(np.array([92,44,0]),ol));T.alpha_composite(rgba(col,m))
T=T.resize((1100,200),Image.LANCZOS);cx,cy=704,997;L.alpha_composite(T,(cx-550,cy-int((y0+y1)/2/S)))
hw=(x1-x0)//2//S
for a,b in((cx-hw-225,cx-hw-38),(cx+hw+38,cx+hw+225)):
    for i in range(12):
        c=np.array([(255,236,150),(232,165,30),(150,90,5)][min(2,i//4)]);d.line([(a,991+i),(b,991+i)],fill=(*map(int,c),255))
def star(x,y,r):
    n=int(r*2.4)*2+1;q=np.mgrid[0:n,0:n]-n//2;Y,Z=np.abs(q[0])/r,np.abs(q[1])/r
    g=np.clip(np.exp(-Y*3)*np.exp(-Z*26)+np.exp(-Z*3)*np.exp(-Y*26)+1.1*np.exp(-(Y**2+Z**2)*34),0,1)
    halo=np.clip(np.exp(-(Y**2+Z**2)*9)*.55,0,1);u=np.dstack([np.full((n,n),255),np.full((n,n),214),np.full((n,n),90),halo*255]).astype('u1')
    L.alpha_composite(Image.fromarray(u),(x-n//2,y-n//2));u[:,:,1]=255;u[:,:,2]=240;u[:,:,3]=(g*255).astype('u1');L.alpha_composite(Image.fromarray(u),(x-n//2,y-n//2))
X0=cx-550;Yt=cy-int((y1-y0)/2/S)
star(X0+x0//S+int(.27*2*hw),Yt+22,40);star(X0+x0//S+int(.98*2*hw),Yt+34,34);star(X0+x0//S+int(.62*2*hw),Yt+84,24)
L.save('BharatSetu_Logo_MerryChristmas_NoBackground.png')
