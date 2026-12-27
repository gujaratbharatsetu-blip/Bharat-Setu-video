"""Savaj ane Kago: puppet animation of still cartoon pictures (jaw, blink, arm, head) with a moving camera."""
import cv2,numpy as np,sys,math,subprocess
sys.path[:0]=['/home/claude/week/toon','/home/claude/pub/tv']
from PIL import Image,ImageDraw
from toon import big,LG,f
from long import bubble as BB
cv2.setNumThreads(1);S,C=math.sin,math.cos;FPS=25;W,H=1920,1080
NV=(22,42,96);RED=(196,18,34);GN=(18,128,62)
def load(n):
    im=cv2.imread(n+'.png').astype('f4')
    if n!='yard':
        a,b=im[:,954].copy(),im[:,966].copy();ok=(np.abs(a-b).max(1)<16);ok=cv2.erode(ok.astype('u1')[:,None],np.ones((9,1),'u1'))[:,0]>0
        for i,x in enumerate(range(955,966)):q=(i+1)/12;im[ok,x]=(a*(1-q)+b*q)[ok]
    return np.clip(im,0,255).astype('u1')
P={n:load(n) for n in('duo','cot','yard','board','kago')}
def warp(im,cx,cy,sx,sy,fn):
    """move a soft round area: fn(X,Y) gives how far each point travels"""
    x0,x1,y0,y1=max(0,int(cx-3*sx)),min(W,int(cx+3*sx)),max(0,int(cy-3*sy)),min(H,int(cy+3*sy))
    X,Y=np.meshgrid(np.arange(x0,x1,dtype='f4'),np.arange(y0,y1,dtype='f4'));r=((X-cx)/sx)**2+((Y-cy)/sy)**2;w=np.exp(-r/2);w=np.where(r>4.5,w*np.clip((9-r)/4.5,0,1),w).astype('f4');dx,dy=fn(X,Y)
    im[y0:y1,x0:x1]=cv2.remap(im,X-w*dx,Y-w*dy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def mv(im,cx,cy,sx,sy,dx,dy):
    if abs(dx)+abs(dy)>.15:warp(im,cx,cy,sx,sy,lambda X,Y:(np.float32(dx),np.float32(dy)))
def rot(im,cx,cy,sx,sy,px,py,deg):
    if abs(deg)<.05:return
    a=math.radians(deg);c,s=C(a)-1,S(a);warp(im,cx,cy,sx,sy,lambda X,Y:(((X-px)*c-(Y-py)*s).astype('f4'),((X-px)*s+(Y-py)*c).astype('f4')))
def lid(im,x,y,rx,ry,col,a=0,k=1.):
    """close an eye: k=1 fully shut"""
    if k<=0:return
    r=int(max(rx,ry)+8);s=4;p=im[y-r:y+r,x-r:x+r];q=cv2.resize(p,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC);c=(r*s,r*s);m=np.zeros(q.shape[:2],'u1');cv2.ellipse(m,c,(int((rx+2)*s),int((ry+2)*s)),a,0,360,255,-1)
    yy=int(r*s-(ry+3)*s+2*(ry+3)*s*(.62 if k>=1 else k*.5));cut=np.zeros_like(m);cut[:yy if k<1 else None]=255;q[(m&cut)>0]=col
    if k>=1:cv2.ellipse(q,(r*s,r*s-int(ry*.1*s)),(int(rx*.95*s),int(ry*.55*s)),a,12,168,(28,20,18),int(3.4*s),cv2.LINE_AA)
    else:cv2.line(q,(int((r-rx)*s),yy),(int((r+rx)*s),yy),(28,20,18),int(3*s),cv2.LINE_AA)
    im[y-r:y+r,x-r:x+r]=cv2.resize(q,(2*r,2*r),interpolation=cv2.INTER_AREA)
def bl(t,o=0,per=3.1):
    q=(t+o)%per;return 1. if q<.13 else 0
def tk(t,on):   # how open the mouth is while speaking, 0..1
    if not on:return 0.
    v=.55*abs(S(t*11.3))+.35*abs(S(t*7.1+1))+.2*S(t*17);return min(1,max(0,v))
YEL,BLU=(38,172,248),(74,44,26);SK=(92,152,226);SKW=(110,166,236)
# ---- pictures as puppets: every part takes time and who is speaking
def cot(t,lion=0,crow=0,sleep=0):
    im=P['cot'].copy();o=tk(t,lion);b=1. if sleep else bl(t,1.2)
    lid(im,505,604,25,27,YEL,-10,b);lid(im,578,557,19,20,YEL,-10,b)
    if lion:
        s=4;x0,y0=540,610;p=cv2.resize(im[y0:y0+110,x0:x0+110],None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC);h=4+15*o
        cv2.ellipse(p,(int(52*s),int((50+h*.55)*s)),(int(25*s),int(h*s)),-36,0,360,(30,20,24),-1,cv2.LINE_AA);cv2.ellipse(p,(int(54*s),int((52+h*1.0)*s)),(int(14*s),int(max(1,h*.45)*s)),-36,0,360,(92,92,226),-1,cv2.LINE_AA)
        im[y0:y0+110,x0:x0+110]=cv2.resize(p,(110,110),interpolation=cv2.INTER_AREA);mv(im,584,705,48,30,2,9*o)
    mv(im,1275,300,42,40,8*(1-o*0),-44*(1-tk(t,crow)) if crow else -44)
    lid(im,1290,164,23,28,BLU,0,bl(t,.4)*(1 if crow else 0)+0);lid(im,1219,162,14,21,BLU,0,bl(t,.4) if crow else 0)
    fl=S(t*9.5) if crow else S(t*3)*.35
    rot(im,1560,110,120,120,1420,235,-9*fl);rot(im,1060,95,75,75,1190,180,9*fl);mv(im,1380,220,260,210,3*S(t*3.1),9*S(t*4.7) if crow else 5*S(t*2))
    rot(im,1270,830,45,60,1235,900,9*S(t*2.4));br=S(t*(1.5 if sleep else 2.1));mv(im,760,760,210,130,0,-5*br);rot(im,540,600,170,150,470,760,1.6*S(t*1.1)+(2.2*S(t*5.3) if lion else 0));return im
def yard(t,lion=0,ram=0,wife=0,crow=0,bare=0):
    im=P['yard'].copy();o=tk(t,lion)
    if not bare:
        mv(im,497,352,46,34,0,-17*(1-o));lid(im,436,232,24,26,YEL,-6,bl(t,.7));lid(im,521,223,17,20,YEL,-6,bl(t,.7))
        r=tk(t,ram);mv(im,872,440,38,26,0,-7+17*r);lid(im,868,327,13,18,SK,8,bl(t,2.0,2.7));lid(im,921,350,19,20,SK,12,bl(t,2.0,2.7))
    w=tk(t,wife);
    if wife:
        s=4;p=cv2.resize(im[360:410,1230:1295],None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC);h=2+8*w;cv2.ellipse(p,(int(31*s),int((23+h*.6)*s)),(int((14-2*w)*s),int(h*s)),4,0,360,(46,30,110),-1,cv2.LINE_AA);cv2.ellipse(p,(int(31*s),int((23+h*1.0)*s)),(int(8*s),int(max(1,h*.4)*s)),4,0,360,(110,110,232),-1,cv2.LINE_AA);im[360:410,1230:1295]=cv2.resize(p,(65,50),interpolation=cv2.INTER_AREA)
        mv(im,1255,420,40,22,0,7*w)
    lid(im,1237,321,15,20,SKW,-6,bl(t,1.5,3.6));lid(im,1303,336,20,19,SKW,-6,bl(t,1.5,3.6))
    mv(im,1645,440,34,28,-6,-24*(1-tk(t,crow)));lid(im,1617,338,15,19,BLU,0,bl(t,.2,2.4));lid(im,1667,359,23,25,BLU,0,bl(t,.2,2.4))
    if not bare:
        a=(5*S(t*7.5)) if lion else 1.2*S(t*2);rot(im,650,450,95,85,565,500,a)
        rot(im,480,240,170,170,460,410,(2.2*S(t*4.9) if lion else 1.*S(t*1.6)));rot(im,900,330,95,110,900,470,(2.6*S(t*5.2) if ram else 1.2*S(t*1.3+1)))
    rot(im,1270,320,105,120,1290,460,(4*S(t*4.4) if wife else 2*S(t*1.2)));mv(im,1330,470,120,75,5*S(t*2.1),-7*abs(S(t*2.1)))
    rot(im,1640,360,105,110,1700,520,(4*S(t*6.2) if crow else 2*S(t*1.9)));rot(im,1390,480,50,48,1400,560,1.6*S(t*1.7));0 if bare else rot(im,100,690,50,60,150,750,9*S(t*2.2))
    mv(im,1500,110,260,70,6*S(t*1.4),3*S(t*2.1));mv(im,450,520,110,80,0,-3*S(t*2));return im
def board(t,lion=1,crow=0):
    im=P['board'].copy();mv(im,548,450,46,32,0,-17*(1-tk(t,lion)));lid(im,484,342,20,23,YEL,-6,bl(t,.5));lid(im,560,321,15,18,YEL,-6,bl(t,.5))
    mv(im,277,392,26,20,-4,-12*(1-tk(t,crow)));lid(im,250,342,18,20,BLU,0,bl(t,1.4,2.6));lid(im,290,311,12,16,BLU,0,bl(t,1.4,2.6))
    rot(im,510,330,165,150,520,500,1.7*S(t*4.3) if lion else .8*S(t*1.5));rot(im,250,380,85,110,290,540,4*S(t*2.9));rot(im,150,480,38,42,190,500,16*S(t*5.3));rot(im,205,670,60,60,330,620,8*S(t*3.7) if lion else 2*S(t*1.7));rot(im,215,770,40,50,300,820,10*S(t*2.3));return im
def kago(t,crow=1):
    im=P['kago'].copy();mv(im,1480,480,95,62,-6,-62*(1-tk(t*.9,crow))*(1 if crow else 1));mv(im,1500,760,300,200,0,7*S(t*11));rot(im,1520,300,240,220,1560,560,2.4*S(t*5.7));mv(im,300,180,240,120,6*S(t*1.3),4*S(t*1.9));return im
def duop(t,lion=0,crow=0,im=None):
    im=P['duo'].copy() if im is None else im.copy();lid=globals()['lid'] if im.ndim==3 else (lambda *a:None);mv(im,772,350,46,32,0,-17*(1-tk(t,lion)) if lion else 0);lid(im,706,221,24,26,YEL,-6,bl(t,.9));lid(im,797,202,17,20,YEL,-6,bl(t,.9))
    mv(im,1262,524,40,26,-4,-16*(1-tk(t,crow)) if crow else 0);lid(im,1222,419,25,28,BLU,0,bl(t,.1,2.5));lid(im,1292,392,16,21,BLU,0,bl(t,.1,2.5))
    rot(im,1530,460,120,120,1410,600,9*S(t*7.5) if crow else 5*S(t*3));rot(im,740,200,190,190,740,400,2.3*S(t*4.6) if lion else 1.1*S(t*1.7));rot(im,1250,430,130,130,1240,590,3.4*S(t*5.6) if crow else 1.6*S(t*2));rot(im,420,700,55,60,500,760,10*S(t*2.2));return im
def cut():   # the pair without its paper background
    im=P['duo'];d=np.abs(im.astype('i2')-np.array(im[30,30],'i2')).max(2);m=(d<22).astype('u1');ff=np.zeros((H+2,W+2),'u1');g=np.where(m>0,0,255).astype('u1')
    for p in((5,5),(W-5,5),(5,H-5),(W-5,H-5),(950,120),(985,900),(560,520),(1180,700),(965,800),(690,985),(1160,660),(1230,920),(1150,690),(958,900)):
        if g[p[1],p[0]]==0:cv2.floodFill(g,ff,p,128)
    a=np.where(g==128,0,255).astype('u1');sh=(im.astype('i2').max(2)-im.astype('i2').min(2)<75)&(im.min(2)>120);a[996:][sh[996:]]=0
    n,l,st,_=cv2.connectedComponentsWithStats(a);
    for i in range(1,n):
        if st[i,4]<4000:a[l==i]=0
    a=cv2.erode(a,np.ones((3,3)));return cv2.GaussianBlur(a,(0,0),.9)
AL=cut()
def cam(im,z,cx,cy):
    w,h=W/z,H/z;x=min(max(0,cx-w/2),W-w);y=min(max(0,cy-h/2),H-h);o=cv2.warpAffine(im,np.float32([[z,0,-x*z],[0,z,-y*z]]),(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
    if z>1.25:o=cv2.addWeighted(o,1.45,cv2.GaussianBlur(o,(0,0),1.6),-.45,0)
    return o
