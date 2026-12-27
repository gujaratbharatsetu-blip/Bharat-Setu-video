"""Savaj and Kago as jointed puppets: every limb is its own layer turning at its own joint."""
from sk import *
def pm(poly,soft=1.0):
    m=np.zeros((H*2,W*2),'u1');cv2.fillPoly(m,[np.array(poly,'i4')*2],255,cv2.LINE_AA);return cv2.GaussianBlur(cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA),(0,0),soft)
def lay(im,a):
    x,y,w,h=cv2.boundingRect((a>3).astype('u1'));x0,y0,x1,y1=max(0,x-3),max(0,y-3),min(W,x+w+3),min(H,y+h+3);al=a[y0:y1,x0:x1].astype('f4')/255;return np.dstack([im[y0:y1,x0:x1].astype('f4')*al[...,None],al*255]),(x0,y0)
MUL=lambda a,b:((a.astype('u2')*b.astype('u2'))//255).astype('u1')
def R(deg,px,py,s=1.,dx=0,dy=0):
    a=math.radians(deg);c,q=C(a)*s,S(a)*s;return np.array([[c,-q,px-c*px+q*py+dx],[q,c,py-q*px-c*py+dy],[0,0,1.]])
def put(cv,L,M):
    H,W=cv.shape[:2];im,(ox,oy)=L;M=M@np.array([[1,0,ox],[0,1,oy],[0,0,1.]]);h,w=im.shape[:2];p=M@np.array([[0,w,0,w],[0,0,h,h],[1,1,1,1.]]);x0,x1=max(0,int(p[0].min())-1),min(W,int(p[0].max())+2);y0,y1=max(0,int(p[1].min())-1),min(H,int(p[1].max())+2)
    if x1<=x0 or y1<=y0:return
    T=M[:2].copy();T[0,2]-=x0;T[1,2]-=y0;z=math.hypot(M[0,0],M[1,0]);src=im
    o=cv2.warpAffine(src,T.astype('f4'),(x1-x0,y1-y0),flags=cv2.INTER_LINEAR if z<1.01 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT);a=np.clip(o[...,3:]/255,0,1);cv[y0:y1,x0:x1]=np.clip(o[...,:cv.shape[2]]+cv[y0:y1,x0:x1]*(1-a),0,255).astype(cv.dtype)
D0=P['duo'];INK=(24,18,16)
def one(a,k=3):   # only the biggest piece, without hair-thin leftovers
    b=cv2.morphologyEx((a>90).astype('u1'),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)));n,l,st,_=cv2.connectedComponentsWithStats(b)
    if n<2:return a
    m=(l==1+np.argmax(st[1:,4])).astype('u1')*255;return MUL(a,cv2.dilate(m,np.ones((5,5))))
_f=D0.astype('i2');BAD=((_f[...,0]>_f[...,2]+12)&(_f[...,0]>60))|((_f[...,2]>120)&(_f[...,1]<55))|((_f.min(2)>150)&(_f.max(2)-_f.min(2)<70));BAD[:,:582]=0;BAD=cv2.dilate(BAD.astype('u1'),np.ones((3,3)));ORG=(1-BAD)*255;YL=((_f[...,2]>150)&(_f[...,1]>90)&(_f[...,0]<110)).astype('u1')
def disc(x,y,r):return cv2.circle(np.zeros((H,W),'u1'),(x,y),r,255,-1,cv2.LINE_AA)
# ---- polygons, measured on the picture
LlC=[(512,909),(545,925),(585,936),(624,937),(612,1050),(400,1050),(400,960)];LrC=[(800,940),(830,937),(872,934),(912,924),(960,1000),(960,1050),(790,1050)]
KlC=[(1180,866),(1196,862),(1218,866),(1236,858),(1236,1060),(1040,1060),(1040,930),(1160,930)];KrC=[(1250,858),(1272,862),(1296,860),(1312,852),(1440,980),(1440,1060),(1237,1060)]
Lfore=[(404,516),(422,494),(470,500),(512,506),(556,524),(570,548),(592,580),(594,612),(580,652),(555,670),(522,664),(498,636),(506,614),(524,606),(470,584),(424,560),(402,545)]
Lup=[(508,414),(545,428),(572,462),(584,498),(580,514),(556,526),(512,512),(478,540),(440,556),(408,548),(400,518),(424,482),(464,444)]
Lsl=[(500,410),(530,392),(570,392),(612,440),(622,505),(590,520),(577,512),(568,462),(544,434)]
Lstaff=[(896,470),(908,425),(926,452),(944,484),(962,470),(958,440),(980,420),(1003,426),(1000,256),(1048,256),(1036,428),(1056,436),(1066,490),(1052,540),(1026,554),(990,1034),(952,1034),(984,556),(950,584),(936,602),(908,596),(918,556),(912,520)]
Lhead=[(490,300),(508,330),(498,352),(510,384),(540,398),(600,402),(650,408),(700,412),(745,412),(768,420),(787,440),(802,418),(834,408),(862,388),(892,392),(910,330),(922,280),(902,232),(912,204),(862,196),(870,120),(800,44),(740,4),(600,14),(494,170),(494,262)]
Lll=[(500,880),(620,900),(612,940),(596,965),(566,1040),(424,1040),(424,984),(488,970),(524,932)];Lrl=[(788,905),(900,900),(884,930),(864,950),(900,970),(954,984),(956,1040),(810,1040),(792,970)]
Lta=[(380,660),(420,648),(485,648),(485,680),(462,700),(452,745),(470,770),(520,760),(545,700),(560,740),(520,800),(470,806),(420,790),(400,745),(376,720)]
Ker=[(1132,250),(1090,296),(1098,350),(1092,396),(1122,400),(1118,440),(1104,500),(1118,545),(1160,552),(1200,556),(1240,556),(1290,540),(1330,500),(1392,508),(1392,440),(1356,418),(1354,360),(1300,336),(1200,308),(1160,306)]
Kfw=[(1384,612),(1398,585),(1420,555),(1440,500),(1432,440),(1424,405),(1440,392),(1462,402),(1480,440),(1520,372),(1560,356),(1582,380),(1616,392),(1622,412),(1630,455),(1620,476),(1560,500),(1540,530),(1524,560),(1510,600),(1480,640),(1440,680),(1400,668),(1388,650)]
Kuw=[(1300,572),(1350,566),(1402,582),(1430,560),(1470,620),(1430,684),(1396,670),(1350,652),(1322,640)]
Kfh=[(1040,692),(1070,672),(1098,660),(1136,664),(1168,678),(1198,704),(1200,742),(1170,792),(1120,786),(1106,756),(1118,742),(1080,734),(1046,712)]
Kuh=[(1180,556),(1128,586),(1078,640),(1038,692),(1056,716),(1100,712),(1132,668),(1164,650),(1184,626),(1206,592)]
Kll=[(1186,840),(1234,840),(1222,880),(1192,984),(1222,998),(1220,1024),(1160,1048),(1060,1036),(1066,986),(1152,984)];Krl=[(1258,840),(1306,840),(1302,870),(1330,982),(1408,980),(1430,1022),(1370,1044),(1250,1024),(1250,996),(1298,984)]
Kta=[(1186,776),(1056,890),(1080,918),(1160,904),(1204,850)]
def fx(im,poly,col,edge):
    cv2.fillPoly(im,[np.array(poly,'i4')*8],col,cv2.LINE_AA,3);cv2.polylines(im,[np.array(edge,'i4')*8],False,INK,5,cv2.LINE_AA,3)
def build():
    G={};J=dict(Lfore=(452,532,40),Lup=(452,532,40),Kfw=(1412,612,40),Kuw=(1412,612,40),Kfh=(1072,694,30),Kuh=(1072,694,30));
    for n,p in dict(Lfore=Lfore,Lup=Lup,Lsl=Lsl,Lstaff=Lstaff,Lhead=Lhead,Lta=Lta,Khead=Ker,Kfw=Kfw,Kuw=Kuw,Kfh=Kfh,Kuh=Kuh,Kta=Kta).items():
        a=pm(p,.8)
        if n in J:a=np.maximum(a,disc(*J[n]))
        a=MUL(a,AL)
        if n in('Lfore','Lup'):a=MUL(a,cv2.GaussianBlur(ORG,(0,0),.6))
        G[n]=lay(D0,one(a,5))
        if n in('Lfore','Lup'):
            o=((_f[...,2]-_f[...,0]>70)&(_f[...,1]>105)).astype('u1')*255;o=cv2.morphologyEx(cv2.morphologyEx(o,cv2.MORPH_CLOSE,np.ones((9,9))),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13)));q=MUL(a,o);q=np.clip((cv2.GaussianBlur(one(q,5),(0,0),3.2).astype('f4')-118)*12,0,255).astype('u1');G[n+'B']=lay(D0,q)
    # legs reach up under the clothes so that no gap opens
    im=D0.copy();a=AL.copy()
    for p,q,col in((Lll,[(530,840),(606,840),(606,930),(530,915)],None),(Lrl,[(812,860),(866,860),(866,935),(812,935)],None),(Kll,[(1204,800),(1230,800),(1224,866),(1196,862)],(24,150,215)),(Krl,[(1266,800),(1292,800),(1300,862),(1270,862)],(24,150,215))):
        im2=im.copy();col=col or tuple(int(v) for v in np.median(D0[960:980,540:570].reshape(-1,3),0));m=pm(q,.6);cv2.fillPoly(im2,[np.array(q,'i4')],col);m2=np.maximum(MUL(pm(p,.8),AL),m);k={id(Lll):'Lll',id(Lrl):'Lrl',id(Kll):'Kll',id(Krl):'Krl'}[id(p)];body=pm([(490,860),(620,936),(620,860)] if k=='Lll' else [(780,850),(910,850),(880,928),(800,926)] if k=='Lrl' else [(0,0),(1,0),(1,1)],.6);im2[body>128]=col;G[k]=lay(im2,m2)
    # bodies without limbs; hidden edges are painted in again
    def body(parts,box,fixes,keep):
        im=D0.copy();a=AL.copy()
        for p in parts:a=MUL(a,255-pm(p,.6))
        a0=a.copy()
        for p in keep:a=np.maximum(a,MUL(pm(p,.6),AL))
        for poly,col,edge in fixes:fx(im,poly,col,edge);a=np.maximum(a,pm(poly,.6));e=np.zeros((H,W),'u1');cv2.polylines(e,[np.array(edge,'i4')*8],False,255,5,cv2.LINE_AA,3);a=np.maximum(a,e)
        hole=cv2.GaussianBlur(cv2.dilate(255-a0,np.ones((7,7))),(0,0),1.5)[...,None]/255.;im=(im*hole+D0*(1-hole)).astype('u1')
        m=np.zeros((H,W),'u1');m[:,box[0]:box[1]]=255;return lay(im,one(MUL(a,m),7))
    bl_=(150,62,12);rd=(30,28,205);nv=(66,42,28)
    G['Lbody']=body([Lfore,Lup,Lstaff,Lhead,LlC,LrC,[(370,640),(490,640),(500,700),(512,780),(470,812),(380,800)]],(380,1000),[([(566,520),(600,516),(604,592),(588,594),(570,556)],bl_,[(566,518),(568,552),(588,592)]),([(588,592),(606,592),(606,632),(588,628)],rd,[(588,592),(588,628)]),([(588,628),(606,632),(600,690),(538,694),(566,664)],bl_,[(588,628),(570,662),(536,696)])],[[(560,330),(870,330),(880,392),(800,440),(770,430),(640,408),(560,398)],Lsl])
    G['Kbody']=body([Kfw,Kuw,Kfh,Kuh,Ker,KlC,KrC,Kta,Lstaff],(1000,1660),[([(1178,570),(1210,570),(1212,860),(1180,850),(1170,790),(1174,690)],nv,[(1180,600),(1172,690),(1168,780),(1184,850)]),([(1300,575),(1336,590),(1340,650),(1310,650)],nv,[(1330,585),(1340,650)])],[[(1170,525),(1262,552),(1285,560),(1285,572),(1180,572)]])
    for k,(x,y,r_,col) in dict(Lj=(462,532,39,tuple(int(v) for v in np.median(D0[500:540,440:500].reshape(-1,3),0))),Kj=(1412,614,43,(62,38,26)),Kj2=(1074,692,31,(62,38,26))).items():
        for q,rr,cc in(('a',r_+4,INK),('b',r_,col)):im=np.full_like(D0,cc);G[k+q]=lay(im,disc(x,y,rr))
    return G
G=build()
I3=np.eye(3)
def place(s,x,y,cx,flip=0):   # put the puppet's foot point (cx,1030) at (x,y)
    A=np.array([[-s if flip else s,0,x+(s*cx if flip else -s*cx)],[0,s,y-s*1030],[0,0,1.]]);return A
def face(n,t,o,shut):
    """the head picture with the mouth opened by o and the eyes shut or not"""
    im=D0.copy()
    if n=='L':mv(im,772,350,46,32,0,-17*(1-o));lid(im,706,223,25,27,YEL,-6,shut);lid(im,796,200,19,22,YEL,-6,shut);return lay(im,HL)
    mv(im,1262,524,40,26,-4,-16*(1-o));lid(im,1221,423,28,33,BLU,0,shut);lid(im,1292,384,18,30,BLU,0,shut);return lay(im,HK)
HL=MUL(pm(Lhead,.8),AL);HK=MUL(pm(Ker,.8),AL);FC={}
def fc(n,t,o,shut):
    k=(n,round(o*6),shut)
    if k not in FC:FC[k]=face(n,t,k[1]/6,shut)
    return FC[k]
def shadow(cv,x,y,rx,ry,a=.32):
    x0,x1,y0,y1=max(0,int(x-rx*1.4)),min(W,int(x+rx*1.4)),max(0,int(y-ry*2)),min(H,int(y+ry*2))
    if x1>x0 and y1>y0:X,Y=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1));r=((X-x)/rx)**2+((Y-y)/ry)**2;m=(a*np.clip(1.5-r,0,1))[...,None];cv[y0:y1,x0:x1]=(cv[y0:y1,x0:x1]*(1-m)).astype('u1')
def jt(cv,U,a,j,F,up,fo,s=1.):   # upper arm and forearm as one shape with one ink line around it
    if abs(a)<4 and j=='Lj' and abs(math.degrees(math.atan2(U[1,0],U[0,0])))<4:put(cv,G[up],U);put(cv,G[fo],F);return
    q=[U@np.array([*G[up][1],1.])+0]+[M@np.array([G[k][1][0]+dx*G[k][0].shape[1],G[k][1][1]+dy*G[k][0].shape[0],1.]) for k,M in((up,U),(fo,F)) for dx in(0,1) for dy in(0,1)];q=np.array(q);x0,y0=np.floor(q[:,:2].min(0)).astype(int)-12;x1,y1=np.ceil(q[:,:2].max(0)).astype(int)+12;x0,y0,x1,y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
    if x1<=x0 or y1<=y0:return
    if j=='Lj':up+='B';fo+='B'
    b=np.zeros((y1-y0,x1-x0,4),'f4');T=np.array([[1,0,-x0],[0,1,-y0],[0,0,1.]]);put(b,G[up],T@U);put(b,G[fo],T@F)
    if j=='Lj':put(b,G['Ljb'],T@U)
    if j!='Lj':a=b[...,3:]/255;cv[y0:y1,x0:x1]=np.clip(b[...,:3]+cv[y0:y1,x0:x1]*(1-a),0,255).astype('u1');return
    z=abs(U[1,1])+abs(U[1,0]);k=max(3,int(round(9*min(1.4,math.hypot(U[0,0],U[1,0]))))|1);o=cv2.GaussianBlur(cv2.dilate(b[...,3],cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))),(0,0),.6)[...,None]/255;al=b[...,3:]/255;R_=cv[y0:y1,x0:x1];base=R_*(1-o)+np.array(INK,'f4')*o;cv[y0:y1,x0:x1]=np.clip(b[...,:3]+base*(1-al),0,255).astype('u1')
def lion(cv,A,t,talk=0,walk=None,up=0,fore=0,staff=0,lift=0,head=0,shut=None,flip=0,point=0,pa=0):
    """up / fore: shoulder and elbow angle of the free arm; staff / lift: the arm with the stick"""
    p=walk;w=p is not None;bob=-abs(S(p))*16 if w else 2.5*S(t*2.4);B=A@R(1.6*S(p) if w else .5*S(t*1.7),700,1000,1,0,bob);s=A[1,1]
    for k,px,q in(('Lll',565,0),('Lrl',838,math.pi)):
        if w:c=S(p+q);l=max(0,C(p+q));put(cv,G[k],A@R(20*c*-1,px,860,1,24*c,-44*l))
        else:put(cv,G[k],A)
    put(cv,G['Lta'],B@R(14*S(t*3.1),535,745));put(cv,G['Lpoint'] if point else G['Lstaff'],B@R(pa if point else staff+(5*S(p) if w else 0),905,500,1,0,0 if point else -lift));put(cv,G['Lbody'],B)
    U=B@R(up,548,440);jt(cv,U,fore,'Lj',U@R(fore,452,534),'Lup','Lfore');put(cv,G['Lsl'],B)
    put(cv,fc('L',t,tk(t,talk),bl(t,.9) if shut is None else shut),B@R(head+(2.2*S(p) if w else (3.4*S(t*5.1) if talk else 1.2*S(t*1.6))),720,400,1,0,0))
def crow(cv,A,t,talk=0,walk=None,ru=0,rf=0,lu=0,lf=0,head=0,shut=None,hop=0,legs=0):
    p=walk;w=p is not None;bob=-abs(S(p))*20-hop if w else -hop+2.5*S(t*3);B=A@R(3*S(p) if w else S(t*2),1240,980,1,0,bob)
    for k,px,q in(('Kll',1210,0),('Krl',1285,math.pi)):
        if w:c=S(p+q);l=max(0,C(p+q));put(cv,G[k],A@R(-26*c,px,830,1,0,-30*l-hop))
        else:put(cv,G[k],A@R(legs*(1 if px<1250 else -1),px,830,1,0,-hop))
    put(cv,G['Kta'],B@R(12*S(t*4.3),1190,830));put(cv,G['Kbody'],B)
    U=B@R(ru,1330,606);jt(cv,U,rf,'Kj',U@R(rf,1412,614),'Kuw','Kfw')
    V=B@R(lu,1186,590);jt(cv,V,lf,'Kj2',V@R(lf,1074,692),'Kuh','Kfh')
    put(cv,fc('K',t,tk(t,talk),bl(t,.1,2.5) if shut is None else shut),B@R(head+(3*S(p*2) if w else (4.5*S(t*6.1) if talk else 1.6*S(t*2.1))),1230,540))
if __name__=='__main__':
    o=[]
    for f_ in(lambda c:(lion(c,I3,1.),crow(c,I3,1.)),lambda c:(lion(c,I3,2.,1,fore=-120,staff=-8,lift=50),crow(c,I3,2.,1,ru=-20,rf=25,lf=-120,lu=10)),lambda c:(lion(c,I3,2.4,1,up=-55,fore=-30,staff=6),crow(c,I3,2.4,1,ru=25,rf=-25,lu=40,lf=-60,hop=60,legs=15)),lambda c:(lion(c,I3,3,walk=1.1),crow(c,I3,3,walk=.8)),lambda c:(lion(c,I3,3,walk=2.6,up=20,fore=-20),crow(c,I3,3,walk=2.4,ru=10,rf=20)),lambda c:(lion(c,I3,4,1,up=30,fore=-150),crow(c,I3,4,1,ru=-45,rf=0,lu=60,lf=-40))):
        c=np.full((H,W,3),(200,225,170),'u1');f_(c);o.append(cv2.resize(c[:,340:1680],(1005,810),interpolation=cv2.INTER_AREA))
    cv2.imwrite('p.jpg',np.vstack([np.hstack(o[i:i+2]) for i in(0,2,4)]))
