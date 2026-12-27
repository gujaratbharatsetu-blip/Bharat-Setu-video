"""The painted pictures with their moving things lifted off, and the empty places painted in."""
from pup import *
def hfill(im,m,only=None):   # fill row by row between the clean pixels left and right
    o=im.astype('f4').copy();sm=cv2.GaussianBlur(im,(0,0),1.2).astype('f4');rn=np.random.default_rng(1)
    for y in np.where(m.any(1))[0]:
        x=np.where(m[y]>0)[0]
        for r in np.split(x,np.where(np.diff(x)>1)[0]+1):
            a,b=r[0]-1,r[-1]+1;A=sm[y,max(0,a-8):a+1].mean(0) if a>=0 else None;B=sm[y,b:b+9].mean(0) if b<im.shape[1] else None;A=B if A is None else A;B=A if B is None else B
            if only:A,B=(B,B) if only(y)>0 else (A,A) if only(y)<0 else (A,B)
            q=((r-a)/(b-a))[:,None];o[y,r]=A*(1-q)+B*q
    return o
def fill(im,m,mode,only=None):
    m=(m>0).astype('u1');o=hfill(im,m,only) if mode=='h' else hfill(im.transpose(1,0,2),m.T).transpose(1,0,2) if mode=='v' else cv2.resize(cv2.inpaint(cv2.resize(im,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),cv2.dilate(cv2.resize(m,None,fx=.25,fy=.25,interpolation=cv2.INTER_NEAREST),np.ones((3,3))),5,cv2.INPAINT_TELEA),(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC).astype('f4')
    g=cv2.GaussianBlur(o,(0,0),2.5);n=np.random.default_rng(2).standard_normal(im.shape[:2]).astype('f4');n=cv2.GaussianBlur(n,(0,0),1.2)*7;w=cv2.GaussianBlur(m.astype('f4'),(0,0),2)[...,None];w=np.maximum(w,m[...,None]);return np.clip(im*(1-w)+(g+n[...,None])*w,0,255).astype('u1')
grow=lambda p,k:cv2.dilate((pm(p,.5)>10).astype('u1'),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)))
def tight(im,p,near=26):   # trim background pixels at the rim of a hand-measured outline
    m=(pm(p,.4)>128).astype('u1');g=np.where(m>0,cv2.GC_PR_FGD,cv2.GC_BGD).astype('u1');g[cv2.erode(m,np.ones((near,near)))>0]=cv2.GC_FGD;x,y,w,h=cv2.boundingRect(m);x0,y0,x1,y1=max(0,x-30),max(0,y-30),min(W,x+w+30),min(H,y+h+30);q=g[y0:y1,x0:x1].copy();cv2.grabCut(im[y0:y1,x0:x1],q,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK);r=np.zeros_like(m);r[y0:y1,x0:x1]=np.isin(q,(1,3));a=cv2.morphologyEx(r,cv2.MORPH_CLOSE,np.ones((5,5)))*255;return cv2.GaussianBlur(one(MUL(a,pm(p,.4)),5),(0,0),.8)
# ---- courtyard: the lion is taken away, the puppet plays there
Y=P['yard'];Yarm=[(548,440),(566,430),(590,462),(626,438),(640,404),(690,384),(745,364),(758,380),(748,392),(706,404),(726,424),(724,458),(692,482),(662,478),(640,522),(604,560),(586,568),(558,556),(552,510)]
Lpt=tight(Y,Yarm,14);im_,(ax,ay)=lay(Y,Lpt);z=1.02;G['Lpoint']=(cv2.resize(im_,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC),(int(ax*z+339),int(ay*z+2)))
Ylion=[(150,250),(190,170),(232,60),(300,30),(420,20),(520,35),(585,100),(592,190),(625,240),(625,330),(604,385),(606,420),(606,560),(590,600),(590,710),(580,860),(560,900),(585,960),(585,1035),(420,1030),(400,960),(300,960),(262,960),(240,1045),(80,1045),(80,960),(170,930),(185,880),(165,800),(180,770),(100,770),(85,720),(50,700),(50,640),(140,620),(180,610),(100,540),(100,470),(190,400),(220,370),(210,300)]
m=np.maximum(grow(Ylion,9),0);YB=fill(Y,grow(Yarm,17)*(np.arange(W)[None]>585),'v');YB=fill(YB,m,'h',lambda y:1 if 425<y<600 else -1 if y>=600 else 0)
RH=[(836,300),(846,262),(866,238),(900,213),(960,211),(1012,230),(1044,262),(1050,310),(1042,350),(1012,400),(997,440),(975,458),(940,466),(900,458),(862,450),(836,442),(832,402),(820,388),(830,372),(838,330)]
# ---- sunrise: flying crow in three pieces
Q=P['cot'];Wl=[(986,132),(1004,66),(1060,42),(1084,56),(1114,108),(1172,142),(1186,160),(1190,205),(1172,250),(1120,240),(1060,212),(1026,202),(998,176)];Wr=[(1392,240),(1392,204),(1428,150),(1442,88),(1494,20),(1512,0),(1664,0),(1660,90),(1614,172),(1562,218),(1502,244),(1436,260)]
Bd=[(1172,120),(1226,88),(1276,40),(1334,40),(1350,82),(1398,98),(1400,215),(1452,248),(1474,256),(1624,240),(1632,292),(1596,322),(1644,334),(1648,400),(1524,448),(1474,468),(1376,482),(1350,452),(1284,444),(1280,398),(1288,370),(1322,366),(1296,326),(1258,330),(1230,292),(1188,268),(1160,274),(1158,240),(1176,196)]
wl,wr,bd=tight(Q,Wl,16),tight(Q,Wr,30),tight(Q,Bd,24);G['Fl'],G['Fr'],G['Fb']=lay(Q,wl),lay(Q,wr),lay(Q,MUL(bd,255-MUL(cv2.erode(wl,np.ones((9,9))),pm([(900,0),(1176,0),(1176,400),(900,400)],1))))
m=cv2.dilate(np.maximum(np.maximum(wl,wr),bd),np.ones((13,13)))>20;xs=np.arange(W);u=np.abs(((xs-1660)%500)-250);src=np.clip(1665+u,0,W-1).astype(int);tile=Q[:,src];lo=fill(Q,m,'i');lf=cv2.GaussianBlur(np.clip((xs[None]-1040)/90,0,1)*np.clip((430-np.arange(H)[:,None])/70,0,1).astype('f4'),(0,0),9)[...,None];mm=cv2.GaussianBlur(m.astype('f4'),(0,0),3)[...,None];mm=np.maximum(mm,m[...,None]);QB=np.clip(Q*(1-mm)+(tile*lf+lo*(1-lf))*mm,0,255).astype('u1')
def flying(cv,A,t,talk=1,fast=1):
    a=S(t*2*math.pi*(2.6 if fast else 1.7));bob=-14*a;B=A@R(3*S(t*2.2),1350,250,1,0,bob);put(cv,G['Fl'],B@R(24*a-4,1190,192));put(cv,G['Fr'],B@R(-24*a+4,1412,222));o=round(tk(t,talk)*6)/6;k=('F',o)
    if k not in FC:im=Q.copy();mv(im,1275,300,42,40,8,-44*(1-o));FC[k]=lay(im,FBA)
    put(cv,FC[k],B)
FBA=MUL(bd,255-MUL(cv2.erode(wl,np.ones((9,9))),pm([(900,0),(1176,0),(1176,400),(900,400)],1)))
# ---- class room: the pointing arm
N=P['board'];Ba=[(690,470),(728,486),(772,466),(822,453),(846,434),(905,420),(926,434),(1078,262),(1096,260),(1108,280),(947,449),(940,472),(920,514),(880,528),(852,522),(734,650),(716,654),(709,632),(800,574),(760,592),(722,594),(676,590),(690,540)]
_n=N.astype('i2');gr_=((_n[...,1]>_n[...,2]+6)&(_n[...,1]>_n[...,0]+6)).astype('u1');G['Ba']=lay(N,one(MUL(pm(Ba,.6),cv2.GaussianBlur((1-cv2.morphologyEx(gr_,cv2.MORPH_OPEN,np.ones((3,3))))*255,(0,0),.7)),3));m=grow(Ba,15)|grow([(1098,275),(1118,300),(960,520),(905,575),(860,600),(850,540),(930,500)],15);m[:,:698]=0;NB=fill(N,m,'i')
def room(t,lion=1,crow=0,arm=0):
    o=P['board'];P['board']=NB;im=board(t,lion,crow);P['board']=o;put(im,G['Ba'],R(arm+1.2*S(t*5),700,532));return im
# ---- laughing crow: arm
K=P['kago'];Ka=[(850,386),(880,369),(1000,379),(1060,392),(1190,425),(1300,421),(1366,424),(1372,470),(1352,520),(1322,548),(1300,566),(1254,590),(1210,610),(1172,628),(1080,604),(1036,552),(1000,542),(958,534),(932,492),(932,432),(880,421)]
ka=tight(K,Ka,18);G['Ka']=lay(K,ka);m=(cv2.dilate(ka,np.ones((13,13)))>20).astype('u1');m[:,1300:]=0;KB=fill(K,m,'v')
def laugh(t):
    P['kago']=KB;im=kago(t);P['kago']=K;put(im,G['Ka'],R(8*S(t*9)+3*S(t*3),1345,490,1,0,7*S(t*11)*.6));return im
# ---- courtyard with people
_rh=tight(Y,RH,20);m=(cv2.dilate(_rh,np.ones((11,11)))>20).astype('u1');m[430:]=0;YR=fill(YB,m,'h')
def rhead(t,o,sh):
    k=('R',round(o*6),sh)
    if k not in FC:im=Y.copy();mv(im,872,440,38,26,0,-7+17*k[1]/6);lid(im,868,327,14,19,SK,8,sh);lid(im,921,350,20,21,SK,12,sh);FC[k]=lay(im,_rh)
    return FC[k]
def home(t,ram=0,wife=0,crow=0,nod=0):
    P['yard']=YR;im=yard(t,0,0,wife,crow,1);P['yard']=Y;mv(im,900,640,75,55,3*S(t*4),(11*S(t*6.5) if ram else 4*S(t*1.8)));put(im,rhead(t,tk(t,ram),bl(t,2.0,2.7)),R(nod+(7*S(t*5.4) if ram else 2.5*S(t*1.4)),935,455,1,0,(3*S(t*9) if ram else 0)));return im
if __name__=='__main__':
    a=[YB,YR,QB,NB,KB,home(1.3,ram=1)];c=QB.copy();flying(c,I3,.1);a.append(c);c=QB.copy();flying(c,I3,.3);a.append(c);a+=[room(1.,arm=0),room(1.,arm=22),laugh(.2),laugh(.55)]
    c=home(2.,ram=1);lion(c,place(1.,330,1040,700),2.,1,fore=-100,staff=0,point=1);a.append(c);c=home(2.,ram=1);lion(c,place(1.,330,1040,700),2.3,1,point=1,pa=-18);a.append(c)
    o=[cv2.resize(x,(960,540),interpolation=cv2.INTER_AREA) for x in a];cv2.imwrite('s.jpg',np.vstack([np.hstack(o[i:i+2]) for i in range(0,len(o),2)]))
