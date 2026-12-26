import sys,os,re,json,math,cairocffi as C
from jb import *
V=sys.argv[1]=="v";MODE=sys.argv[2]
T=Theme(V,"પત્રકાર જોઈએ છે!" if V else "પત્રકાર જોઈએ છે | WhatsApp 93263 58974");W,H=T.W,T.H;C_=T.card
AL,IN,V0,VE=5.72,4.3,5.86,57.05;B=lambda v:v-V0;END=B(VE);TOT=AL+IN+END+5.3
def base(w,h,p=30):
    im=shadowed(w,h,p);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),22,fill="white");return im,d,p
NAVY=(22,42,92);WH=(255,255,255)
def rd(p): return cv2.imread(p)
def pick(*a):
    for x in a:
        if os.path.exists(x): return rd(x)
    raise SystemExit("missing "+a[0])
S_=R+"assets/stock/"
P={"chair":pick("chair.png"),"otlo":pick("otlo.png"),"rep":pick("rep.png"),"duo":pick("duo.png"),"swag":pick("swag.png"),"khado":rd(S_+"liliya_khado_warn.jpg"),"pull":rd(S_+"liliya_khado_pull.jpg"),
"tap":rd(S_+"shiyalbet_pani/Suko_Nal_Luis_Tosta.jpg"),"pots":rd(S_+"shiyalbet_pani/Pani_Lai_Jata_Loko_Nesamani_Sundararaj.jpg"),"beda":rd(S_+"shiyalbet_pani/Beda_Mahilao_1_Simone_Wenth.jpg"),"files":rd(R+"assets/generated/2026-12-15-junagadh/govt_office_files_cash_symbolic.jpg"),"plastic":rd(S_+"unsplash/plastic_bottles.jpg"),"farmer":rd(S_+"unsplash/farmer_back_manish_patel.jpg")}
def crop(im,z,cx,cy):
    h,w=im.shape[:2];s=max(W/w,H/h)*z;cw,ch=W/s,H/s;x=np.clip(cx*w-cw/2,0,w-cw);y=np.clip(cy*h-ch/2,0,h-ch)
    q=cv2.warpAffine(im,np.float32([[s,0,-x*s],[0,s,-y*s]]),(W,H),flags=cv2.INTER_LINEAR if s>.7 else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    return cv2.addWeighted(q,1.3,cv2.GaussianBlur(q,(0,0),2),-.3,0) if s>1.2 else q
def tag(t):
    f=F(36 if V else 28,0);w=int(tl(t,f))+44;h=62 if V else 50;im=Image.new("RGBA",(w,h));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,h-1),10,fill=(30,30,36,200));d.text((w/2,h/2+3),t,font=f,fill="white",anchor="mm");return np.array(im)
SY=tag("પ્રતીકાત્મક તસવીર");TX,TY=(36,232) if V else (36,36)
# ---- district map
MP=[(a,float(b),float(c),d) for a,b,c,d in re.findall(r'\["([^"]+)",\s*([\d.]+),\s*([\d.]+),\s*"([^"]+)"',open(R+"website/map.js").read())]
_n=[float(v) for x in MP for v in re.findall(r'-?[\d.]+',x[3])];X0,X1,Y0,Y1=min(_n[::2]),max(_n[::2]),min(_n[1::2]),max(_n[1::2])
HAVE={"અમરેલી","રાજકોટ","ગીર સોમનાથ","સુરત"};BH="ભાવનગર"
EMPTY=sorted([m for m in MP if m[0] not in HAVE and m[0]!=BH],key=lambda m:m[1]*.8+m[2]*.6);assert len(EMPTY)==29,len(EMPTY)
K=2.4;MWd,MHt=int((X1-X0)*K)+120,int((Y1-Y0)*K)+120
def trace(c,d):
    for op,x,y in re.findall(r'([MLZ])(?:(-?[\d.]+) (-?[\d.]+))?',d):
        if op=="Z": c.close_path()
        else: (c.move_to if op=="M" else c.line_to)(float(x),float(y))
def surf(fmt,fn):
    s=C.ImageSurface(fmt,MWd,MHt);c=C.Context(s);c.translate(60,60);c.scale(K,K);c.translate(-X0,-Y0);fn(c);s.flush();return np.frombuffer(bytes(s.get_data()),np.uint8).reshape(MHt,s.get_stride()//(4 if fmt==0 else 1),-1)
IDX=np.zeros((MHt,MWd),np.uint8);ORD={m[0]:i+1 for i,m in enumerate(EMPTY)};ORD[BH]=30
for i,n in enumerate(sorted(HAVE)): ORD[n]=31+i
for m in MP:
    a=surf(0,lambda c:(c.set_antialias(C.ANTIALIAS_NONE),trace(c,m[3]),c.set_source_rgb(1,1,1),c.fill()))
    IDX[a[...,3]>127]=ORD[m[0]]
def br(c):
    for m in MP: trace(c,m[3])
    c.set_source_rgb(1,1,1);c.set_line_width(1.5);c.set_line_join(1);c.stroke()
BR=surf(0,br)[...,3].astype(np.uint8)
SHD=cv2.GaussianBlur((IDX>0).astype(np.uint8)*255,(0,0),16)
LB=Image.new("L",(MWd,MHt));_d2=ImageDraw.Draw(LB)
for n,x,y,_ in MP:
    parts=n.split(" ") if " " in n else [n];f=F(30 if len(n)>8 else 34,0)
    for j,q in enumerate(parts): _d2.text(((x-X0)*K+60,(y-Y0)*K+60+(j-(len(parts)-1)/2)*36),q,font=f,fill=255,anchor="mm")
LB=np.array(LB)
def gmap(n,flash,bh,cx,cy,sc,ax,ay):
    L=np.full((256,3),(226,222,220),np.uint8);L[0]=(250,249,248)
    for i in range(1,30):
        if i<=n: L[i]=(28,14,190)
    if 1<=n<=29 and flash>0: L[n]=np.uint8(np.array((28,14,190))*(1-flash)+np.array((60,200,255))*flash)
    L[30]=np.uint8(np.array((196,190,186))*(1-bh)+np.array((28,14,205))*bh)
    for i in range(31,35): L[i]=NAVY[::-1]
    bg=L[IDX]
    M=np.float32([[sc,0,ax-cx*sc],[0,sc,ay-cy*sc]]);fl=cv2.INTER_AREA if sc<.6 else cv2.INTER_LINEAR
    wa=lambda a,bv=0:cv2.warpAffine(a,M,(W,H),flags=fl,borderMode=cv2.BORDER_CONSTANT,borderValue=bv)
    M2=M.copy();M2[1,2]+=12;sh=cv2.warpAffine(SHD,M2,(W,H),flags=fl);base_=np.full((H,W,3),(250,249,248),np.uint8);base_=cv2.subtract(base_,cv2.merge([cv2.convertScaleAbs(sh,alpha=.28)]*3))
    im=wa(bg,(250,249,248));mk=wa(((IDX>0)*255).astype(np.uint8));np.copyto(base_,im,where=(mk>127)[...,None])
    for lay in(BR,LB if sc>.38 else None):
        if lay is None: continue
        a=wa(lay).astype(np.float32)[...,None]/255;base_=(base_*(1-a)+255*a).astype(np.uint8)
    return base_
CNT={}
_yy,_xx=np.mgrid[0:H:4,0:W:4];_gx,_gy=W-170,(318 if V else 130);GLW=cv2.resize(np.clip(1.25*np.exp(-(((_xx-_gx)/230.)**2+((_yy-_gy)/190.)**2)**1.6),0,1).astype(np.float32),(W,H))[...,None]
def counter(n,name):
    if (n,name) in CNT: return CNT[n,name]
    w,h=(960,300) if V else (560,470);im,d,p=base(w,h);d.rounded_rectangle((p,p,p+20,p+h),9,fill=RED)
    if V:
        d.text((p+210,p+h/2+10),str(n),font=F(230),fill=RED,anchor="mm");x=p+400;d.text((x,p+95),"જિલ્લામાં જગ્યા ખાલી",font=F(58),fill=DK,anchor="lm");d.text((x,p+200),name,font=F(72 if tl(name,F(72))<540 else 58),fill=RED,anchor="lm")
    else:
        d.text((p+w/2,p+165),str(n),font=F(250),fill=RED,anchor="mm");d.text((p+w/2,p+320),"જિલ્લામાં જગ્યા ખાલી",font=F(46),fill=DK,anchor="mm");d.text((p+w/2,p+410),name,font=F(56),fill=RED,anchor="mm")
    CNT[n,name]=np.array(im);return CNT[n,name]
FITS=min((W-60)/MWd,(1100 if V else 980)/MHt);FIT=FITS
MC=(MWd/2,MHt/2);BHc=[((m[1]-X0)*K+60,(m[2]-Y0)*K+60) for m in MP if m[0]==BH][0]
MA=(W/2,820) if V else (1130,520)
CT0,CT1=B(17.3),B(19.9)
def mapscene(t):
    if t<B(21.75):
        k=min(1,max(0,(t-CT0)/(CT1-CT0)));n=int(round(k*29));fl=max(0,1-((k*29+.5)%1)*1.2) if n<29 else 0
        fr=gmap(n,fl,0,*MC,FIT*(1+.02*(t-CT0)),*MA)
        if n: c=counter(n,EMPTY[n-1][0] if n<29 else "તમારો જિલ્લો પણ?")
        else: c=counter(0,"")
        i=ease((t-CT0+.1)/.3);T.blit(fr,c,(W/2-c.shape[1]/2) if V else 40-(1-i)*600,1450-c.shape[0]/2+(1-i)*300 if V else 270)
        if n==29 and t-CT1<.3: fr=cv2.addWeighted(fr,1-.5*(1-(t-CT1)/.3),np.full_like(fr,255),.5*(1-(t-CT1)/.3),0)
        return fr
    u=t-B(21.75);p=ease(u/.8);s=FIT*(1+.07)*(1+1.5*p);cx=MC[0]+(BHc[0]-MC[0])*p;cy=MC[1]+(BHc[1]-MC[1])*p
    ax=MA[0]+((W/2)-MA[0])*p;ay=MA[1]+((760 if V else 400)-MA[1])*p
    fr=gmap(29,0,min(1,max(0,.5+.5*math.sin(u*7))) if u<1.6 else 1,cx,cy,s,ax,ay);return (fr*(1-GLW*p)+np.array((250,249,248))*GLW*p).astype(np.uint8)
# ---- team wall
TEAM=[("rasid","રસીદ સુમરા","જિલ્લાના મુખ્ય પત્રકાર","અમરેલી"),(None,"નયન રાવરાણી","જિલ્લાના મુખ્ય પત્રકાર","રાજકોટ"),("rajak","રજાક નાયા","જિલ્લાના મુખ્ય પત્રકાર","ગીર સોમનાથ"),("indrajit","ઇન્દ્રજીત સાયરીયા","સહયોગી પત્રકાર","રાજકોટ"),("chirag","ચિરાગ સોલંકી","જેતપુર તાલુકાના પત્રકાર","રાજકોટ"),("abbas","અબ્બાસ રવજાણી","મહુવા તાલુકાના પત્રકાર","ભાવનગર")]
def sil(w,h,c=(170,176,190)):
    im=Image.new("RGB",(w*2,h*2),(228,231,238));d=ImageDraw.Draw(im);r=w*.42;d.ellipse((w-r,h*.42,w+r,h*.42+2*r*1.1),fill=c);d.ellipse((w-w*.82,h*1.38,w+w*.82,h*2.8),fill=c);return im.resize((w,h),Image.LANCZOS)
def tile(ph,n,t,ds,w,h):
    im,d,p=base(w,h,18);pw=int(h*.75) if V else int(w*.40);pw=min(pw,int(w*.42));q=Image.open(R+f"website/team/{ph}.webp").convert("RGB") if ph else sil(pw,h-24)
    k=max(pw/q.width,(h-24)/q.height);q=q.resize((int(q.width*k)+1,int(q.height*k)+1),Image.LANCZOS);x=(q.width-pw)//2;q=q.crop((x,0,x+pw,h-24));m=Image.new("L",q.size);ImageDraw.Draw(m).rounded_rectangle((0,0,pw-1,h-25),14,fill=255);im.paste(q,(p+12,p+12),m)
    tx=p+pw+28;mw=w-pw-42
    def fit_(s,f0,b):
        f=F(f0,b)
        while tl(s,f)>mw: f=F(f.size-1,b)
        return f
    a,b_=n.split(" ");y=p+h*.24
    for s in(a,b_): d.text((tx,y),s,font=fit_(s,50 if V else 46,1),fill=RED,anchor="lm");y+=(58 if V else 54)
    words=t.split(" ");L=[words[0]," ".join(words[1:])] if len(words)>1 else [t]
    y+=8
    for s in L: d.text((tx,y),s,font=fit_(s,34 if V else 30,0),fill=GR,anchor="lm");y+=40 if V else 36
    d.text((tx,y+12),ds,font=fit_(ds,38 if V else 34,1),fill=NAVY,anchor="lm");return np.array(im)
TW,THt=(500,318) if V else (445,340);NC=2 if V else 4;GX=(W-NC*TW-(NC-1)*18)/2;GY=452 if V else 262
TL=[tile(*x,TW,THt) for x in TEAM]
def you():
    w=TW*2+18;im=shadowed(w,THt,18);d=ImageDraw.Draw(im);p=18;d.rounded_rectangle((p,p,p+w,p+THt),22,fill=RED);d.text((p+w/2,p+THt*.42),"હવે તમે?",font=F(150),fill="white",anchor="mm");d.text((p+w/2,p+THt*.82),"આ ખાનું તમારા માટે ખાલી છે",font=F(46,0),fill="white",anchor="mm");return np.array(im)
YOU=you()
def hd(t):
    f=F(76 if V else 74);w=int(tl(t,f))+20;im=Image.new("RGBA",(w,130));ImageDraw.Draw(im).text((w/2,62),t,font=f,fill=DK,anchor="mm");return np.array(im)
HD=hd("ભારત સેતુની ટીમ")
TT=[12.05+.42*i for i in range(6)];TY_=15.1
def teamscene(t):
    fr=np.full((H,W,3),(246,243,241),np.uint8);T.blit(fr,HD,40,270 if V else 90)
    for i,im in enumerate(TL+[YOU]):
        t0=B(TT[i] if i<6 else TY_);u=t-t0
        if u<0: continue
        c,r=i%NC,i//NC
        k=ease(u/.28);z=1.25-.25*k
        if i==6 and u>.5: z=1+.018*math.sin((u-.5)*9)
        q=im if abs(z-1)<.002 else cv2.resize(im,None,fx=z,fy=z);w0=TW if i<6 else TW*2+18
        x=GX+c*(TW+18)+w0/2;y=GY+r*(THt+16)+THt/2;T.blit(fr,q,x-q.shape[1]/2,y-q.shape[0]/2,k)
    return fr
# ---- wall of our own stories
def wall():
    N=["dhoraji_khada","jafrabad_pani","bagdana_rasta","jetpur_ladi_road","dhoraji_kachro_bhag2","rajula_rcc_road","shiyalbet_pani","jetpur_panchvati","liliya_khado","babarkot_sinh"]
    sfx_=("_cover_9x16.jpg","_cover.jpg") if V else ("_thumbnail_16x9.jpg","_thumb.jpg");w,h=(420,746) if V else (720,405);cols,rows=4,3 if V else 5
    can=np.full((rows*(h+24),cols*(w+24),3),(38,30,28),np.uint8)
    for i in range(cols*rows):
        n=N[i%len(N)];a=[n+s for s in sfx_ if os.path.exists(n+s)][0];q=cv2.resize(rd(a),(w,h),interpolation=cv2.INTER_AREA);r,c=divmod(i,cols);can[r*(h+24)+12:r*(h+24)+12+h,c*(w+24)+12:c*(w+24)+12+w]=q
    return can
WL=wall()
def wallscene(u,D):
    h,w=WL.shape[:2];z=(1.02+.05*u/D);M=cv2.getRotationMatrix2D((w/2,h/2),-6,z);M[0,2]+=W/2-w/2+60-60*u;M[1,2]+=H/2-h/2-(120*u-100);return cv2.warpAffine(WL,M,(W,H),flags=cv2.INTER_LINEAR,borderValue=(38,30,28))
# ---- press card
def idcard():
    w,h=620,900;im=shadowed(w,h,40,34,170,18);d=ImageDraw.Draw(im);p=40;d.rounded_rectangle((p,p,p+w,p+h),34,fill="white");d.rounded_rectangle((p,p,p+w,p+110),34,fill=RED);d.rectangle((p,p+70,p+w,p+110),fill=RED);d.rounded_rectangle((p+w/2-60,p+22,p+w/2+60,p+42),10,fill=(90,5,12));d.text((p+w/2,p+78),"પ્રેસ | PRESS",font=F(44,0),fill="white",anchor="mm")
    L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((300,170),Image.LANCZOS);im.alpha_composite(L,(int(p+w/2-L.width/2),p+124));s=sil(230,270);im.paste(s,(int(p+w/2-115),p+318));d.rectangle((p+w/2-115,p+318,p+w/2+115,p+588),outline=RED,width=5)
    d.text((p+w/2,p+650),"તમારું નામ",font=F(70),fill=RED,anchor="mm");d.text((p+w/2,p+732),"તમારો જિલ્લો",font=F(50),fill=NAVY,anchor="mm");d.text((p+w/2,p+794),"પત્રકાર",font=F(42,0),fill=GR,anchor="mm")
    d.rounded_rectangle((p,p+h-70,p+w,p+h),34,fill=NAVY);d.rectangle((p,p+h-70,p+w,p+h-36),fill=NAVY);d.text((p+w/2,p+h-34),"ભારત સેતુ ન્યૂઝ",font=F(38,0),fill="white",anchor="mm")
    q=Image.new("RGBA",(im.width,im.height+500));e=ImageDraw.Draw(q);e.polygon([(im.width/2-150,0),(im.width/2-112,0),(im.width/2+14,540),(im.width/2-14,540)],fill=RED);e.polygon([(im.width/2+150,0),(im.width/2+112,0),(im.width/2-14,540),(im.width/2+14,540)],fill=(150,10,22));q.alpha_composite(im,(0,500));return q
IDC=np.array(idcard().resize((int(700*(1 if V else .82)),int(1480*(1 if V else .82))),Image.LANCZOS))
def idscene(t,u,D):
    fr=cv2.GaussianBlur(cv2.convertScaleAbs(crop(P["duo"],1.1,.5,.4),alpha=.8),(0,0),18);h,w=IDC.shape[:2];a=9*math.exp(-u*1.1)*math.cos(u*5);M=cv2.getRotationMatrix2D((w/2,0),a,1);M[0,2]+=60;q=cv2.warpAffine(IDC,M,(w+120,h));T.blit(fr,q,W/2-w/2-60,(-150 if V else -440)-(1-ease(u/.4))*900);return fr
# ---- WhatsApp panel
def wap(k,nd):
    w,h=(980,1180) if V else (1240,740);im,d,p=base(w,h);G=(18,140,86);hh=170 if V else 130;d.rounded_rectangle((p,p,p+w,p+hh),22,fill=G);d.rectangle((p,p+hh-30,p+w,p+hh),fill=G);d.text((p+w/2,p+hh/2+4),"અત્યારે જ WhatsApp કરો",font=F(74 if V else 66),fill="white",anchor="mm")
    R_=["તમારું નામ","તમારો જિલ્લો","તમારો તાલુકો"]
    for i,s in enumerate(R_):
        if V: x,y,bw,bh=p+60,p+230+i*170,w-120,140
        else: bw=(w-120-40)/3;x,y,bh=p+60+i*(bw+20),p+190,170
        on=i<k;d.rounded_rectangle((x,y,x+bw,y+bh),20,fill=(232,247,238) if on else (243,244,246),outline=G if on else (215,218,224),width=4);c=(DK if on else (178,182,190))
        if V:
            d.ellipse((x+34,y+36,x+102,y+104),fill=G if on else (215,218,224));d.line([(x+52,y+71),(x+64,y+84),(x+86,y+57)],fill="white",width=9,joint="curve");d.text((x+140,y+bh/2+4),s,font=F(66),fill=c,anchor="lm")
        else: d.ellipse((x+bw/2-28,y+18,x+bw/2+28,y+74),fill=G if on else (215,218,224));d.line([(x+bw/2-14,y+47),(x+bw/2-4,y+58),(x+bw/2+15,y+35)],fill="white",width=8,joint="curve");d.text((x+bw/2,y+120),s,font=F(50),fill=c,anchor="mm")
    N="9326358974";y=p+(780 if V else 400);bh=310 if V else 280;d.rounded_rectangle((p+40,y,p+w-40,y+bh),26,fill=RED);f=F(128 if V else 178);cw=(78 if V else 104);x=p+w/2-(10*cw+36)/2+cw/2
    for i,c in enumerate(N):
        if i==5: x+=36
        if i<nd: d.text((x,y+bh/2+6),c,font=f,fill="white",anchor="mm")
        else: d.rounded_rectangle((x-cw*.32,y+bh/2+52,x+cw*.32,y+bh/2+62),4,fill=(228,120,128))
        x+=cw
    return np.array(im)
KT=[46.0,46.5,47.2];DT=[49.28,49.6,49.95,50.17,50.4,50.88,51.28,51.68,51.93,52.17];WC={}
def wascene(t):
    v=t+V0;k=sum(v>=x for x in KT);n=sum(v>=x for x in DT)
    if (k,n) not in WC: WC[k,n]=wap(k,n)
    fr=cv2.GaussianBlur(cv2.convertScaleAbs(crop(P["rep"],1.1,.5,.5),alpha=.6),(0,0),16);im=WC[k,n];i=ease((t-B(45.72))/.35);z=1+(.02*math.sin((v-52)*12)*math.exp(-(v-52)*3) if v>52 else 0)
    T.blit(fr,im,W/2-im.shape[1]/2+(1-i)*W*.6,(1090 if V else 580)-im.shape[0]/2);return fr
def stamp():
    f=F(118 if V else 120);L=["આ જગ્યા તમારા","માટે નથી!"];w=int(max(tl(x,f) for x in L))+100;h=350;im=Image.new("RGBA",(w+20,h+20));d=ImageDraw.Draw(im);d.rounded_rectangle((10,10,w+10,h+10),24,fill=(255,255,255,238),outline=RED,width=14)
    for i,x in enumerate(L): d.text((w/2+10,105+i*155),x,font=f,fill=RED,anchor="mm")
    return np.array(im.rotate(7,Image.BICUBIC,expand=True))
ST=stamp();STT=39.38
# ---- timeline: name, v0, v1, z0, z1, cx, cy, symbolic
SA=[("chair",0,3.45,1.5,1.12,.5,.62,1),("files",3.45,4.88,1.08,1.18,.55,.55,1),("chair",4.88,AL,1.35,1.75,.5,.66,1)]
SC=[("otlo",5.86,8.75,1.02,1.14,.5,.42,1),("khado",8.75,9.2,1.05,1.12,.5,.5,0),("tap",9.2,9.65,1.05,1.12,.62,.45,1),("plastic",9.65,10.12,1.05,1.12,.5,.5,1),("rep",10.12,11.85,1.02,1.16,.5,.45,1),("TEAM",11.85,16.95),("MAP",16.95,25.15),
("duoM",25.15,26.68,1.28,1.38,.36,.33,1),("duoW",26.68,28.62,1.28,1.38,.64,.35,1),("duo",28.62,29.62,1.0,1.08,.5,.4,1),("WALL",29.62,32.1),("ID",32.1,35.08),("swag",35.08,41.0,1.02,1.25,.5,.42,1),("chair",41.0,43.35,1.05,1.2,.5,.6,1),("chair",43.35,45.72,1.5,2.0,.5,.66,1),("WA",45.72,52.56),("pots",52.56,53.7,1.02,1.08,.5,.5,1),("beda",53.7,55.0,1.05,1.15,.5,.4,1),("farmer",55.0,56.0,1.05,1.1,.75,.5,1),("rep",56.0,57.05,1.2,1.35,.5,.42,1)]
FC=json.load(open("focus.json")) if os.path.exists("focus.json") else {}
LA=[(0,3.35,C_("29 ખુરશી ખાલી!",[("સવાલ પૂછનાર ",0),("કોઈ નથી",1)])),(3.6,4.8,C_("નેતાઓ ખુશ છે!",[("પૂછવાવાળું ",0),("કોઈ નથી",1)])),(5.0,AL+1,C_("તમે?",[("તમે પણ ",0),("ખુશ છો?",1)]))]
LC=[(a-V0,b-V0,c) for a,b,c in [(5.95,8.65,C_("ઓટલે બળાપો!",[("એનાથી ",0),("રોડ નથી બનતો",1)])),(8.85,10.05,C_("સવાલ પૂછો!",[("રોડ, પાણી, કચરો: ",0),("જવાબ કોણ આપશે?",1)])),(10.25,11.75,C_("કેમેરા સામે પૂછો!",[("જવાબ ",0),("આપવો જ પડશે",1)])),
(22.0,25.05,C_("ભાવનગર પણ ખાલી!",[("જિલ્લાના ",0),("મુખ્ય પત્રકારની જગ્યા",1)])),(25.3,26.6,C_("અનુભવ છે? આવો!",[("ભારત સેતુમાં ",0),("જોડાઓ",1)])),(26.85,29.5,C_("હિંમત છે? આવો!",[("નવા છો, ",0),("તો પણ આવો",1)])),
(29.8,32.0,C_("તમારો રિપોર્ટ",[("તમારા ",0),("નામ સાથે",1)])),(32.35,34.98,C_("તમારી ઓળખ",[("ભારત સેતુના ",0),("કાર્ડ સાથે",1)])),(35.4,39.3,C_("કાર્ડનો રોફ?",[("અહીં ",0),("નહીં ચાલે",1)])),(41.2,43.25,C_("મુખ્ય પત્રકાર એક જ!",[("જિલ્લા દીઠ ",0),("એક જ ખુરશી",1)])),(43.5,45.62,C_("મોડા પડ્યા?",[("તો ખુરશી ",0),("બીજાની!",1)])),
(52.75,53.62,C_("છેલ્લો સવાલ",[("જવાબ ",0),("તમારે આપવાનો છે",1)])),(53.85,VE,C_("બોલશે કોણ?",[("તમારા ગામનું સત્ય ",0),("તમે નહીં બોલો તો",1)]))]]
def raw(s,t,part):
    off=0 if part=="A" else V0;t0,t1=s[1]-off,s[2]-off;u=t-t0;D=t1-t0;n=s[0]
    if n=="MAP": return mapscene(t)
    if n=="TEAM": return teamscene(t)
    if n=="WALL": return wallscene(u,D)
    if n=="ID": return idscene(t,u,D)
    if n=="WA": return wascene(t)
    q=u/D;q=q if part!="A" or s[1] else ease(u/1.2)*.7+.3*q;cx,cy=FC.get(n,{}).get("v" if V else "h",(s[5],s[6]));z0,z1=s[3],s[4]
    if n=="swag" and t>=B(STT): q=1
    fr=crop(P[n if n[:3]!="duo" else "duo"],z0+(z1-z0)*q,cx,cy)
    if u<.1 and part=="C" and n in("khado","tap","plastic","rep"): fr=cv2.addWeighted(fr,.45+.55*u/.1,np.full_like(fr,255),.55-.55*u/.1,0)
    if part=="A": fr=cv2.addWeighted(fr,.72,cv2.cvtColor(cv2.cvtColor(fr,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
    if n=="swag" and t>=B(STT):
        w=t-B(STT);g=cv2.cvtColor(cv2.cvtColor(fr,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);k=min(1,w/.2);fr=cv2.addWeighted(fr,1-.8*k,g,.8*k,0);z=1+1.6*(1-ease(w/.16));q=ST if z<1.01 else cv2.resize(ST,None,fx=z,fy=z);sx=10*math.exp(-w*9)*math.sin(w*70);T.blit(fr,q,W/2-q.shape[1]/2+sx,(1000 if V else 480)-q.shape[0]/2,min(1,w/.08))
    if s[7]: T.blit(fr,SY,TX,TY)
    return fr
def draw(fr,part,t):
    T.blit(fr,T.ov,0,0);n=at(SA if part=="A" else SC,t,0 if part=="A" else V0)[0]
    if n not in("TEAM","MAP","WA","ID"): T.watermark(fr,t if part=="A" else AL+IN+t)
    T.cards(fr,LA if part=="A" else LC,t)
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((760,580) if V else (540,400),Image.LANCZOS);k=1.12 if V else 1
    y=330 if V else 50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+(110 if V else 50)
    for q in(["તમારા વિસ્તારના","સ્થાનિક સમાચાર માટે"] if V else ["તમારા વિસ્તારના સ્થાનિક સમાચાર માટે"]): d.text((W/2,y),q,font=F(66 if V else 52,0),fill=GR,anchor="mm");y+=84 if V else 105
    y+=50 if V else 0;f=F(66 if V else 58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-66,W/2+w,y+66),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=190 if V else 125;d.text((W/2,y),"પત્રકાર બનવા WhatsApp કરો",font=F(58 if V else 46,0),fill=GR,anchor="mm");y+=100 if V else 74;d.text((W/2,y),"93263 58974",font=F(110 if V else 76,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def at(S,t,off): return [s for s in S if s[1]-off<=t<s[2]-off][0]
if MODE=="st":
    o=[]
    for x in map(float,sys.argv[3:]):
        # x is voice time; >=VE is the end card
        if x>=VE: o.append(EC);continue
        part,t=("A",x) if x<AL else ("C",x-V0);fr=raw(at(SA if part=="A" else SC,t,0 if part=="A" else V0),t,part).copy();draw(fr,part,t);o.append(fr)
    sz=(300,533) if V else (640,360);n=6 if V else 3;r=[cv2.resize(x,sz,interpolation=cv2.INTER_AREA) for x in o]
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st_{sys.argv[1]}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));sys.exit()
# ---- sound
M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx();O=AL+IN
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
rg=np.random.default_rng(3);_t=np.arange(int(.16*SR))/SR;ck=rg.standard_normal(len(_t))*(np.exp(-_t*90)+.8*np.exp(-np.maximum(0,_t-.07)*110)*(_t>.07))*.16;S["click"]=st2(ck)
_t=np.arange(int(.05*SR))/SR;S["tick"]=st2(np.sin(2*np.pi*1900*_t)*np.exp(-_t*90)*.13);_t=np.arange(int(.9*SR))/SR;S["boom"]=st2((np.sin(2*np.pi*(52+40*np.exp(-_t*18))*_t)*np.exp(-_t*5)*.55))
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);put(vs(0,AL-.02),0);put(load(R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4"),AL);put(vs(V0,VE),O)
put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);mu=load("music.mp3");ML=.15
put(fade(mu[:int(AL*SR)],.01,.25),0,ML);cm=fade(mu[int(7.5*SR):int((7.5+TOT-O)*SR)],.15,.8).copy();_x=np.arange(len(cm))/SR+V0;env=np.interp(_x,[0,35.9,36.2,39.3,39.4,200],[1,1,.45,.45,1,1])[:,None];put(cm*env,O,ML)
put(S["boom"],0,.9);put(S["stamp"],3.6);put(S["whoosh"],4.85);put(S["boom"],5.02,.8)
for a,b,_ in LC: put(S["whoosh"],O+a,.9);put(S["ding"],O+a+.28,.8)
for x in(8.75,9.2,9.65,10.12): put(S["click"],O+B(x))
for x in TT: put(S["stamp"],O+B(x),.8);put(S["click"],O+B(x),.5)
put(S["boom"],O+B(TY_),.8);put(S["ding"],O+B(TY_)+.1)
for i in range(1,30): put(S["tick"],O+CT0+(i-.5)/29*(CT1-CT0),.9)
put(S["boom"],O+CT1);put(S["ding"],O+CT1);put(S["whoosh"],O+B(21.75));put(S["whoosh"],O+B(29.62));put(S["whoosh"],O+B(32.1));put(S["boom"],O+B(STT),1.1);put(S["stamp"],O+B(STT));put(S["whoosh"],O+B(45.72))
for x in KT: put(S["ding"],O+B(x),.8)
for x in DT: put(S["tick"],O+B(x),1.2)
put(S["ding"],O+B(52.3));put(S["boom"],O+B(56.1),.7);put(S["ding"],O+END+1.2,.6)
M=M[:int(TOT*SR)];mx=f"mix_{sys.argv[1]}.wav";subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",mx],input=M.tobytes())
out="2_Shorts_Instagram_Patrakar_Joie_Chhe_9x16.mp4" if V else "1_YouTube_Patrakar_Joie_Chhe_16x9.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",mx,"-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","8M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
def play(SS,part,dur,off):
    prev=last=None;cs=None;j=0
    for i in range(int(round(dur*FPS))):
        t=i/FPS;s=at(SS,min(t,dur-1e-4),off)
        if s is not cs: prev,cs,j=last,s,0
        fr=raw(s,t,part)
        if prev is not None and j<4: fr=cv2.addWeighted(fr,(j+1)/5,prev,1-(j+1)/5,0)
        last=fr.copy();draw(fr,part,t);w(fr);j+=1
play(SA,"A",AL,0)
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
play(SC,"C",END,V0)
for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
