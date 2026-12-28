# Sanjeli (Dahod) liquor truck: 16:9 long video. python3 k.py [preview seconds]
# Needs voice.wav (bash voice.sh), a.mp4 and team_photo.jpg from assets/photos/sanjeli_daru
import sys,os,math,json
from PIL import Image,ImageDraw,ImageFilter,ImageOps
import numpy as np
import jb
def lg(w):
    L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L=L.resize((w,int(L.height*w/L.width)),Image.LANCZOS)
    im=Image.new("RGBA",(L.width+24,L.height+24));s=Image.new("RGBA",im.size);s.paste((0,0,0,130),(12,15),L.getchannel("A"));im=Image.alpha_composite(s.filter(ImageFilter.GaussianBlur(5)),im);im.alpha_composite(L,(12,12));return [np.array(im)]
R=jb.R;jb.santa=lg
from gfx import *
STILL=[float(x) for x in sys.argv[1:]];T=Theme(False,"સંજેલી, જિ. દાહોદ");W,H=T.W,T.H;PH=H-T.bh;C_=T.card
AL,IN,V0,VE=9.9,4.3,10.13,128.98;B=lambda v:v-V0;END=B(VE);TOT=AL+IN+END+5.3
WB=np.dstack([np.repeat(np.linspace(255,226,H)[:,None],W,1).astype(np.uint8)]*3)
sharp=lambda q,a=.4:cv2.addWeighted(q,1+a,cv2.GaussianBlur(q,(0,0),2.5),-a,0)
def win(f,w,h,cx,cy,z):
    fh,fw=f.shape[:2];cw=fw/z;ch=cw*h/w
    if ch>fh: ch=fh;cw=ch*w/h
    x=np.clip(cx-cw/2,0,fw-cw);y=np.clip(cy-ch/2,0,fh-ch);k=w/cw;return sharp(cv2.warpAffine(f,np.float32([[k,0,-x*k],[0,k,-y*k]]),(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),.5),(x,y,k)
def txt(d,x,y,s,z,c=DK,b=1,an="mm",mw=None):
    f=F(z,b)
    while mw and d.textlength(s,f)>mw: f=F(f.size-2,b)
    d.text((x,y),s,font=f,fill=c,anchor=an)
def layer(fn): im=Image.new("RGBA",(W,H));fn(im,ImageDraw.Draw(im));return np.array(im)
def pop(fr,a,cx,cy,u):
    if u<=0:return
    z=ease(u/.3)*(1+.12*math.sin(min(1,u/.3)*math.pi));q=cv2.resize(a,None,fx=max(.05,z),fy=max(.05,z),interpolation=cv2.INTER_AREA) if u<.32 else a;T.blit(fr,q,cx-q.shape[1]/2,cy-q.shape[0]/2,min(1,u/.15))
def box(w,h,fn,hot=0):
    im,d,p=base(w,h)
    if hot: d.rounded_rectangle((p,p,p+w,p+h),22,fill=RED)
    fn(im,d,p);return np.array(im)
def pan(e,a_,b_,hot=0,w=720,h=600): return box(w,h,lambda im,d,p:(im.alpha_composite(emoji(e,220),(int(p+w/2-110),p+45)),txt(d,p+w/2,p+375,a_,88,"white" if hot else DK,mw=w-50),txt(d,p+w/2,p+500,b_,72,"white" if hot else GR,0,mw=w-50)),hot)
hd=lambda s,c=DK:layer(lambda im,d:txt(d,800,110,s,110,c,mw=1400))
def tag(t):
    f=F(30,0);w=int(tl(t,f))+36;im=Image.new("RGBA",(w,50));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,49),9,fill=(25,25,30,205));d.text((w/2,27),t,font=f,fill="white",anchor="mm");return np.array(im)
def multi(head,its,note=None):
    n=len(its);X=[540,1380] if n==2 else [340,960,1580]
    def f(t,a,b):
        fr=WB.copy();T.blit(fr,head,0,0,min(1,(t-a)/.25))
        for x,(q,s) in zip(X,its): pop(fr,q,x,565,t-s)
        if note is not None: T.blit(fr,note,(W-note.shape[1])//2,935,ease((t-a-.3)/.3))
        return fr
    return f
rd=lambda p:cv2.imread(R+p)
def lframe(img,box_,w,h,name,role):
    p=Image.open(R+img).convert("RGB")
    if box_: p=p.crop(box_)
    p=p.resize((w,h),Image.LANCZOS);p=Image.fromarray(sharp(np.array(p),.3));b=16;sh=150;w_,h_=w+2*b,h+2*b+sh;im=shadowed(w_,h_);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w_,30+h_),20,fill="white");im.paste(p,(30+b,30+b));y=30+b+h
    d.rounded_rectangle((30,y+8,30+w_,30+h_),20,fill=RED);d.rectangle((30,y+8,30+w_,y+40),fill=RED);txt(d,30+w_/2,y+58,name,62,"white",mw=w_-40);txt(d,30+w_/2,y+122,role,38,"white",0,mw=w_-40);return np.array(im)



def bgr(p,box_=None):
    p=ImageOps.exif_transpose(Image.open(p)).convert("RGB");return np.array(p.crop(box_) if box_ else p)[...,::-1].copy()
TM=bgr("team_photo.jpg",(0,330,1960,1560));PG=lambda n:R+"assets/people/"+n
def wash(a,al=.80):
    q=cv2.GaussianBlur(cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA),(0,0),14);return cv2.addWeighted(q,1-al,np.full_like(q,255),al,0)
BXB=wash(TM[430:1100,0:480+300]);WT=lambda:BXB.copy()
MapScene.PIN=(1256,404);MS=MapScene(T);GT=tag("ગ્રાફિક્સ")
KL=box(560,190,lambda im,d,p:(txt(d,p+280,p+72,"સંજેલી",120,RED),txt(d,p+280,p+155,"જિલ્લો દાહોદ",46,GR,0)))
def MAP(t,a,b): fr=MS.frame(t,a-.4,b);pop(fr,KL,W/2-430,H*.46-20,t-a-.3);return fr
# ---------- truck (own drawing), three layers: body, cargo inside, side panel
K3=3
def _new(w,h): im=Image.new("RGBA",(w*K3,h*K3));return im,ImageDraw.Draw(im)
def _r(d,a,c,rad=0,o=None,w=0): d.rounded_rectangle([q*K3 for q in a],rad*K3,fill=c,outline=o,width=w*K3)
TW,TH_=1240,520
def tbody():
    im,d=_new(TW,TH_);_r(d,(20,396,1200,430),(48,50,58),6)
    _r(d,(20,40,900,400),(120,88,50),12)                       # cargo frame
    _r(d,(930,120,1200,410),(196,40,34),26);d.polygon([(q*K3,w*K3) for q,w in((930,170),(930,90),(1130,90),(1180,210),(1180,260),(930,260))],fill=(196,40,34))
    d.polygon([(q*K3,w*K3) for q,w in((985,118),(1116,118),(1154,214),(985,214))],fill=(188,222,240));_r(d,(950,118,972,300),(240,190,60),4)
    _r(d,(1172,300,1206,340),(255,238,160),8);_r(d,(1150,366,1216,412),(60,62,70),8);_r(d,(990,236,1040,250),(110,20,20),5);_r(d,(900,340,934,400),(60,62,70))
    d.ellipse([q*K3 for q in(1040,140,1092,192)],fill=(120,84,60));_r(d,(1030,184,1106,214),(70,80,110),12)
    for x in(150,290,1070):
        for r,c in((66,(28,28,32)),(38,(176,178,186)),(14,(70,72,80))): d.ellipse([q*K3 for q in(x-r,430-r,x+r,430+r)],fill=c)
    return im.resize((TW,TH_),Image.LANCZOS)
def tpanel():
    w,h=864,344;im,d=_new(w,h);_r(d,(0,0,w-1,h-1),(214,128,44),8)
    for x in range(0,w,72): _r(d,(x+4,8,x+16,h-8),(176,98,28),3)
    for y in(14,h-34): _r(d,(0,y,w,y+20),(238,196,92))
    for i in range(12): x=36+i*72;d.polygon([(q*K3,z*K3) for q,z in((x-14,h/2),(x,h/2-20),(x+14,h/2),(x,h/2+20))],fill=(250,226,150))
    return im.resize((w,h),Image.LANCZOS)
def cargo(n,tot=96):
    w,h=864,344;im,d=_new(w,h);_r(d,(0,0,w-1,h-1),(46,36,30),8);c,r=16,6;bw,bh=w/c,h/r
    for i in range(n):
        x=(i%c)*bw;y=h-(i//c+1)*bh;_r(d,(x+2,y+2,x+bw-2,y+bh-2),(224,186,132) if (i*7)%3 else (250,246,234),3,(150,112,66),1);_r(d,(x+12,y+20,x+bw-12,y+36),(38,42,58) if (i*7)%3 else (196,164,52),2)
    return np.array(im.resize((w,h),Image.LANCZOS))
BODY,PAN_=np.array(tbody()),np.array(tpanel());CARG={n:cargo(n) for n in range(0,97,4)}
def comp(n,lift):
    """truck RGBA with n boxes visible and the side panel lifted by lift (0..1)"""
    o=BODY.copy();cx,cy=28,48;c=CARG[int(n)//4*4]
    o[cy:cy+344,cx:cx+864]=c;k=int(344*(1-lift))
    if k>0: q=PAN_[-k:] if lift else PAN_;a=q[...,3:]/255.;o[cy:cy+k,cx:cx+864]=(o[cy:cy+k,cx:cx+864]*(1-a)+q*a).astype(np.uint8);o[cy:cy+k,cx:cx+864,3]=255
    return o
CLOSED=comp(0,0);sm=lambda a,k:cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
CL_S,CL_M,CL_T=sm(CLOSED,.62),sm(CLOSED,.85),sm(comp(96,1),.48)
em=lambda c,s:np.array(emoji(c,s))
# ---------- night road
def night():
    g=np.zeros((H,W,3),np.float32);y=np.linspace(0,1,H)[:,None];g[:]=(np.array((92,48,26))*(1-y)+np.array((150,104,74))*y)[:,None,:];g=g.astype(np.uint8)
    r=np.random.default_rng(5)
    for _ in range(90): cv2.circle(g,(int(r.integers(0,W)),int(r.integers(0,420))),int(r.integers(1,4)),(235,235,235),-1,cv2.LINE_AA)
    cv2.circle(g,(300,170),62,(214,240,250),-1,cv2.LINE_AA);cv2.circle(g,(328,156),54,(98,54,31),-1,cv2.LINE_AA)
    p=np.array([[0,640]]+[[x,int(560-60*math.sin(x/260.)-34*math.sin(x/97.))] for x in range(0,W+40,40)]+[[W,640]],np.int32);cv2.fillPoly(g,[p],(66,52,34),cv2.LINE_AA)
    g[640:]=(74,68,66);g[640:654]=(120,150,150);
    for x in range(-60,W,260): cv2.rectangle(g,(x,850),(x+140,862),(225,235,240),-1)
    return g
NG=night()
_bub={}
def bubble(e,s,hot=0):
    if (e,s) not in _bub:
        f=F(64);w=int(tl(s,f))+190;im=shadowed(w,130,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,160),65,fill=RED if hot else "white");q=emoji(e,84);im.alpha_composite(q,(60,95-q.height//2));txt(d,30+w/2+48,98,s,64,"white" if hot else DK);_bub[e,s]=np.array(im)
    return _bub[e,s]
def stamp(s,w=760,z=130):
    k=Image.new("RGBA",(w,230));d=ImageDraw.Draw(k);d.rounded_rectangle((10,10,w-10,220),24,fill="white",outline=RED,width=14);txt(d,w/2,120,s,z,RED,mw=w-70);return np.array(k.rotate(6,Image.BICUBIC,expand=True))
STP=stamp("ઝડપાઈ!");COP,HAND=em("👮‍♂️",210),em("✋",130)
def WATCH(t,a,b):
    fr=NG.copy();u=np.clip((t-a)/(B(15.1)-a),0,1);u=1-(1-u)**2;x=-820+1000*u;mv=u<1
    ov=fr.copy();X=int(x+750);cv2.fillPoly(ov,[np.array([[X,735],[X+620,640],[X+620,850]],np.int32)],(190,240,255),cv2.LINE_AA);fr=cv2.addWeighted(ov,.35,fr,.65,0)
    T.blit(fr,CL_S,x,535+(3*math.sin(t*38) if mv else 0))
    cv2.rectangle(fr,(1260,770),(1700,800),(255,255,255),-1)
    for i in range(0,6,2): cv2.rectangle(fr,(1260+i*74,770),(1334+i*74,800),(28,14,178),-1)
    for q in(1290,1660): cv2.rectangle(fr,(q,770),(q+14,860),(50,46,46),-1)
    pop(fr,COP,1420,665,t-a-.5);pop(fr,COP,1610,665,t-a-.7);pop(fr,HAND,1290,650,t-B(14.4))
    pop(fr,bubble("📞","બાતમી મળી"),620,300,t-B(12.45));pop(fr,bubble("👀","વોચ ગોઠવાઈ"),1080,440,t-B(13.2));pop(fr,STP,620,470,t-B(15.25));T.blit(fr,GT,30,PH-60);return fr
_nc={}
def numi(s,z,c):
    if (s,z,c) not in _nc:
        w=int(tl(s,F(z)))+60;im=Image.new("RGBA",(w,int(z*1.5)));txt(ImageDraw.Draw(im),w/2,z*.75,s,z,c);_nc[s,z,c]=np.array(im)
    return _nc[s,z,c]
def inr(n):
    x=str(int(n));return x if len(x)<4 else x[:-3]+","+x[-3:] if len(x)<6 else x[:-5]+","+x[-5:-3]+","+x[-3:]
def roll(t,a,b,n): u=float(np.clip((t-a)/(b-a),0,1));return inr(round(n*(1-(1-u)**3)))
NB=box(720,230,lambda im,d,p:d.rounded_rectangle((p,p,p+20,p+230),9,fill=RED));NBR=box(720,230,lambda im,d,p:None,1)
def nbox(fr,cx,cy,n,lab,u,hot=0):
    if u<=0:return
    i=ease(u/.3);T.blit(fr,NBR if hot else NB,cx-390,cy-145+(1-i)*60,i);c="white" if hot else RED;a=numi(n,118,c);T.blit(fr,a,cx-a.shape[1]//2,cy-122+(1-i)*60,i);l=numi(lab,54,"white" if hot else DK);T.blit(fr,l,cx-l.shape[1]//2,cy+30+(1-i)*60,i)
SEC=stamp("ચોરખાનું!",820,140)
def HIDE(t,a,b):
    fr=WT();L_=ease((t-B(18.05))/.7);n=int(np.clip((t-B(18.2))/2.6,0,1)*96)
    fr2=sm(comp(n,L_),1.0) if t>B(18) else CLOSED
    T.blit(fr,fr2,340,300,min(1,(t-a)/.2));
    if t<B(18.1): pop(fr,SEC,790,250,t-B(17.2))
    nbox(fr,440,165,roll(t,B(18.7),B(19.9),393),"પેટી",t-B(18.7));nbox(fr,1200,165,roll(t,B(20.9),B(22.3),18864),"બોટલ!",t-B(20.85),1);T.blit(fr,GT,30,PH-60);return fr
MUS=[em(c,110) for c in("🎵","🎶","🥁")];DH=hd("આવી રે આવી, ટ્રક આવી!",RED)
def DANCE(t,a,b):
    fr=WT();u=t-a;T.blit(fr,DH,0,0,min(1,u/.2));q=cv2.warpAffine(CL_M,cv2.getRotationMatrix2D((CL_M.shape[1]/2,CL_M.shape[0]),5*math.sin(u*9),1),(CL_M.shape[1],CL_M.shape[0]+0),flags=cv2.INTER_LINEAR)
    T.blit(fr,q,433+40*math.sin(u*4.5),390-46*abs(math.sin(u*9)))
    for i in range(6): ph=(u*.7+i*.17)%1;T.blit(fr,MUS[i%3],(120+60*math.sin(u*3+i) if i%2 else 1650+60*math.sin(u*3+i)),850-ph*640,math.sin(ph*math.pi))
    return fr
def mrow(e,l,r,hot): return box(1240,150,lambda im,d,p:(im.alpha_composite(emoji(e,96),(p+40,p+27)),txt(d,p+170,p+80,l,74,"white" if hot else DK,an="lm"),txt(d,p+1200,p+80,r,92,"white" if hot else RED,an="rm")),hot)
MR=[(mrow("🍾","દારૂ","₹20,45,520",0),29.0),(mrow("🚚","ટ્રક","₹20,00,000",0),31.8),(mrow("📱","મોબાઇલ","₹5,000",0),32.6),(mrow("🧾","કુલ મુદ્દામાલ","₹40,50,520",1),33.7)];MH=hd("કબજે શું શું થયું?")
def MONEY(t,a,b):
    fr=WT();T.blit(fr,MH,0,0,min(1,(t-a)/.25))
    for i,(m,s) in enumerate(MR): pop(fr,m,W//2,285+i*180,t-B(s))
    return fr
# ---------- leaders
HS=lframe("assets/people/harsh_sanghavi_dycm_portrait.jpg",(130,40,830,840),525,600,"હર્ષભાઈ સંઘવી","નાયબ મુખ્યમંત્રી, ગૃહ વિભાગ")
CM_=lframe("assets/people/bhupendra_patel_cm_portrait.jpg",(35,0,520,554),525,600,"ભૂપેન્દ્રભાઈ પટેલ","મુખ્યમંત્રી, ગુજરાત")
SPF=lframe("assets/people/ravirajsinh_jadeja_sp_dahod_office.jpg",(760,690,1480,1530),514,600,"રવિરાજસિંહ જાડેજા","એસ.પી., દાહોદ")
row=lambda e,s,hot=0,w=1040,h=200,z=96:box(w,h,lambda im,d,p:(im.alpha_composite(emoji(e,120),(p+36,p+h//2-60)),txt(d,p+(w+130)/2,p+h/2+6,s,z,"white" if hot else DK,mw=w-230)),hot)
def lead(ph,its,note=None):
    ys={1:[500],2:[400,690],3:[350,580,810]}[len(its)]
    def f(t,a,b):
        fr=WT();i=ease((t-a)/.35);T.blit(fr,ph,70-(1-i)*500,85,i)
        for (q,s),y in zip(its,ys): pop(fr,q,1250,y,t-B(s))
        if note is not None: T.blit(fr,note,730,PH-62,ease((t-a-.4)/.3))
        return fr
    return f
HS1=lead(HS,[(row("📜","દારૂબંધીનો કાયદો તમારો"),44.6),(row("👮","પોલીસ તમારી"),46.75),(row("🚚","ચોરખાનાં કોનાં?",1,z=120),47.85)])
B1=hd("થોડા દિવસ પહેલાં, આ જ જિલ્લામાં");BS=multi(B1,[(pan("🍪","બિસ્કિટની આડમાં","દારૂ!"),B(51.8)),(pan("🍾","14,202","બોટલ પકડાઈ",1),B(52.9))],tag("સ્ત્રોત: સંદેશ, 22 ડિસેમ્બર 2026 (સ્ટેટ મોનિટરિંગ સેલ)"))
TWH=hd("બે ટ્રક, એક જિલ્લો!",RED)
def TWO(t,a,b):
    fr=WT();T.blit(fr,TWH,0,0,min(1,(t-a)/.2))
    for x,n,s in((170,"14,202",0),(1160,"18,864",.25)):
        i=ease((t-a-s)/.45);T.blit(fr,CL_T,x-(1-i)*700*(1 if x<900 else -1),235,i);q=numi(n,110,DK);T.blit(fr,q,x+298-q.shape[1]//2,480,i)
    pop(fr,SUM,W//2,790,t-B(56.25));return fr
SUM=box(1200,240,lambda im,d,p:txt(d,p+600,p+126,"કુલ 33,066 બોટલ!",150,"white",mw=1120),1)
SLOG=multi(hd("વાહ રે દારૂબંધી!",RED),[(pan("📄","કાગળ ઉપર","કોરી"),B(59.65)),(pan("🚚","ટ્રકમાં","ભરેલી!",1),B(60.95))])
VS=box(1000,150,lambda im,d,p:(im.alpha_composite(emoji("🏛️",96),(p+36,p+27)),txt(d,p+565,p+80,"વિધાનસભામાં તમારો જ જવાબ",66,DK,mw=820)));ASN=tag("બે વર્ષ, 25 જાન્યુઆરી 2026 સુધી, સરહદની ચેકપોસ્ટો | સ્ત્રોત: મિલેનિયમ પોસ્ટ")
def ASM(t,a,b):
    fr=WT();i=ease((t-a)/.35);T.blit(fr,HS,70-(1-i)*500,85,i);pop(fr,VS,1250,320,t-B(63.1));nbox(fr,1250,560,roll(t,B(67.9),B(69.6),1049855),"દારૂની બોટલ પકડાઈ",t-B(67.85));nbox(fr,1250,825,roll(t,B(70.6),B(71.5),141),"આરોપી ફરાર!",t-B(70.55),1);T.blit(fr,ASN,730,PH-62,ease((t-B(65.4))/.3));return fr
CNQ=multi(hd("હિસાબ અધૂરો છે!"),[(pan("🧮","પકડાઈ એ","ગણી લીધી"),B(73.0)),(pan("❓","નીકળી ગઈ એ","કોણ ગણશે?",1),B(74.3))])
CMS=lead(CM_,[(row("📍","દાહોદ પ્રવાસ"),77.9),(row("🌳","નવેમ્બર 2026",1),78.4)],tag("સ્ત્રોત: ગુજરાત ફર્સ્ટ, 19 નવેમ્બર 2026"))
# binoculars: forest, then the highway
def scape():
    w=3400;g=np.zeros((H,w,3),np.uint8);y=np.linspace(0,1,H)[:,None];g[:]=(np.array((236,206,150))*(1-y)+np.array((244,238,226))*y)[:,None,:]
    for c,am,ba in(((168,150,110),70,470),((120,130,74),50,560)): cv2.fillPoly(g,[np.array([[0,H]]+[[x,int(ba-am*math.sin(x/310.+ba)-am*.5*math.sin(x/120.))] for x in range(0,w+30,30)]+[[w,H]],np.int32)],c,cv2.LINE_AA)
    r=np.random.default_rng(2)
    g[640:]=(84,140,96)
    for _ in range(150): x,yy=int(r.integers(0,1750)),int(r.integers(560,860));s=int(26+(yy-560)*.14);cv2.rectangle(g,(x-5,yy),(x+5,yy+s),(40,70,100),-1);cv2.circle(g,(x,yy-s//3),s,(58,int(r.integers(96,132)),52),-1,cv2.LINE_AA);cv2.circle(g,(x-s//4,yy-s//2),s//2,(80,150,76),-1,cv2.LINE_AA)
    g[610:800,1900:]=(80,74,72);g[618:626,1900:]=(230,235,235);g[784:792,1900:]=(230,235,235)
    for x in range(1900,w,150): g[700:708,x:x+80]=(235,240,240)
    return g
SCP=scape()
def lens():
    m=np.zeros((H,W),np.uint8);[cv2.circle(m,(x,500),430,255,-1,cv2.LINE_AA) for x in(620,1300)];m=cv2.GaussianBlur(m,(0,0),5).astype(np.float32)/255;return m[...,None]
LN=lens();CB1,CB2=bubble("🌳","જંગલ જોયું"),bubble("🛣️","જરા હાઈવે બાજુ!",1)
def BINO(t,a,b):
    p=np.clip((t-B(83.7))/.8,0,1);p=p*p*(3-2*p);x=60+90*min(1,(t-a)/3)+p*1240;x=int(x);fr=SCP[:,x:x+W].copy()
    if t>B(83.7): T.blit(fr,CL_T,2050-x+(t-B(83.7))*110,520)
    fr=(fr*LN+np.array((24,20,20))*(1-LN)).astype(np.uint8);cv2.line(fr,(960,470),(960,530),(30,26,26),3)
    if t<B(83.5): pop(fr,CB1,W//2,840,t-B(81.6))
    else: pop(fr,CB2,W//2,840,t-B(84.1))
    T.blit(fr,GT,30,PH-60);return fr
KH1=multi(hd("કહેવત હતી..."),[(pan("🦹","ચોર ચોરીથી","જાય"),B(86.8)),(pan("🔄","હેરાફેરીથી","ન જાય!"),B(88.3))])
KH2=multi(hd("હવે નવી કહેવત!",RED),[(pan("🦹","ચોર ચોરીથી","જાય"),B(91.15)),(pan("🚚","ચોરખાનેથી","ન જાય!",1),B(92.6))])
LH=hd("પ્રેસનોટનો હિસાબ");CP=em("👮",120);TH1=em("👤",330)
L1,L2=box(1010,720,lambda im,d,p:(d.rounded_rectangle((p,p,p+1010,p+110),22,fill=(24,44,92)),txt(d,p+505,p+60,"સારી કામગીરી કરનાર",66,"white"))),box(620,720,lambda im,d,p:(d.rounded_rectangle((p,p,p+620,p+110),22,fill=RED),txt(d,p+310,p+60,"આરોપી",66,"white")))
def LIST(t,a,b):
    fr=WT();T.blit(fr,LH,0,0,min(1,(t-a)/.2));i=ease((t-a)/.3);T.blit(fr,L1,60,190,i);n=int(np.clip((t-B(97.3))/1.7,0,1)*11)
    for k in range(n): pop(fr,CP,190+(k%6)*150,410+(k//6)*150,1)
    if t>B(97.3): q=numi(str(n),190,DK);T.blit(fr,q,595-q.shape[1]//2,650)
    T.blit(fr,L2,1160,190,ease((t-B(99.6))/.3));pop(fr,TH1,1500,500,t-B(100.0));q=numi("1",190,RED);pop(fr,q,1500,800,t-B(100.75));return fr
def photo_card(p,w,h,b=14):
    q=Image.open(p).convert("RGB").resize((w,h),Image.LANCZOS);im=shadowed(w+2*b,h+2*b);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w+2*b,30+h+2*b),16,fill="white");im.paste(q,(30+b,30+b));return np.array(im)
BD=photo_card(R+"assets/places/dahod/sp_office_dahod_board.jpg",620,392)
def SP(t,a,b):
    fr=WT();i=ease((t-a)/.35);T.blit(fr,SPF,70-(1-i)*500,85,i);pop(fr,BD,1250,250,t-a-.35);pop(fr,SR1,1250,585,t-B(103.9));pop(fr,SR2,1250,815,t-B(105.55));return fr
SR1,SR2=row("🚚","ડ્રાઇવરથી આગળ વધો!",0,1040,180),row("❓","મંગાવનાર સુધી ક્યારે?",1,1040,190)
def face():
    f=next(frames("a.mp4",3.0,1));q=f[335:605,480:750];return Image.fromarray(cv2.resize(q,(300,300),interpolation=cv2.INTER_CUBIC)[...,::-1])
def node(img,s,hot):
    w,h=500,560;im,d,p=base(w,h)
    if hot: d.rounded_rectangle((p,p,p+w,p+h),22,fill=RED)
    if img: m=Image.new("L",(900,900));ImageDraw.Draw(m).ellipse((0,0,899,899),fill=255);im.paste(img,(p+100,p+50),m.resize((300,300),Image.LANCZOS))
    else: d.ellipse((p+100,p+50,p+400,p+350),fill="white");txt(d,p+250,p+205,"?",280,RED)
    txt(d,p+250,p+425,s,72,"white" if hot else DK,mw=450);txt(d,p+250,p+505,"નામ ગાયબ!" if hot else "પકડાયો",58,"white" if hot else GR,0);return np.array(im)
N1,N2,N3=node(None,"દારૂ ભરાવનાર",1),node(face(),"ડ્રાઇવર",0),node(None,"દારૂ મંગાવનાર",1);CHH=hd("ગાયબ નામ કોનું?",RED)
def CHAIN(t,a,b):
    fr=WT();T.blit(fr,CHH,0,0,min(1,(t-a)/.2))
    for x,s in((620,109.1),(1230,110.4)):
        if t>B(s): cv2.arrowedLine(fr,(x,560),(x+75,560),(28,14,178),16,cv2.LINE_AA,tipLength=.45)
    pop(fr,N2,960,565,t-a-.1);pop(fr,N1,340,565,t-B(109.1));pop(fr,N3,1580,565,t-B(110.4));return fr
QHS=lead(HS,[(row("🎤","હર્ષભાઈ, સીધો સવાલ",0),115.5),(row("🚚","ડ્રાઇવર તો પકડાયો",0),116.7+.4),(row("❓","મોટો માણસ ક્યારે?",1,z=120),119.0)])
GNR=multi(hd("જવાબ ક્યાં છે?"),[(pan("🏛️","ગાંધીનગર","આપશે?"),B(121.4)),(pan("🔒","કે એ પણ","ચોરખાનામાં?",1),B(122.95))])
# hook scenes (part A clock)
HR1,HR2=row("🚫","દારૂબંધી ક્યાં છે?",1,1040,240,120),row("🚚","સંજેલીમાં ટ્રક ઝડપાઈ",0,1040,190)
def HK1(t,a,b): fr=WT();T.blit(fr,HS,60,176);pop(fr,HR1,1250,470,t+1);pop(fr,HR2,1250,740,t-1.05);return fr
def HK2(t,a,b):
    fr=WT();fr=cv2.convertScaleAbs(fr,alpha=.93);T.blit(fr,CLOSED,340+26*math.sin(t*2),215);q=QM;z=1+.05*math.sin(t*9);q=cv2.resize(q,None,fx=z*.85,fy=z*.85);T.blit(fr,q,800-q.shape[1]/2,400-q.shape[0]/2);T.blit(fr,GT,30,H-T.bh-60);return fr
def qmark(z):
    im=Image.new("RGBA",(int(z*1.1),int(z*1.4)));ImageDraw.Draw(im).text((im.width/2,im.height/2),"?",font=F(z),fill=RED+(255,),anchor="mm",stroke_width=int(z*.05),stroke_fill="white");return np.array(im)
QM=qmark(420);_g=next(frames("a.mp4",21,1));GB_=cv2.convertScaleAbs(cv2.GaussianBlur(cv2.resize(_g,(W,H)),(0,0),20),alpha=.6)
def HK3(t,a,b): fr=GB_.copy();q=QM;z=1.05+.1*(t-a)/(b-a);q=cv2.resize(q,None,fx=z,fy=z);T.blit(fr,q,W/2-q.shape[1]/2,390-q.shape[0]/2+10*math.sin(t*6),ease((t-a)/.25));return fr
def STN(t,a,b): u=(t-a)/(b-a);return np.vstack([win(TM,W,PH,1440,300,2.0-.15*u)[0],np.full((H-PH,W,3),255,np.uint8)])
def BXP(t,a,b): u=(t-a)/(b-a);return np.vstack([win(TM,W,PH,300+260*u,830,2.1)[0],np.full((H-PH,W,3),255,np.uint8)])
fn=dict(MAP=MAP,WATCH=WATCH,HIDE=HIDE,DANCE=DANCE,MONEY=MONEY,HS1=HS1,BS=BS,TWO=TWO,SLOG=SLOG,ASM=ASM,CNQ=CNQ,CMS=CMS,BINO=BINO,KH1=KH1,KH2=KH2,LIST=LIST,SP=SP,CHAIN=CHAIN,QHS=QHS,GNR=GNR,HK1=HK1,HK2=HK2,HK3=HK3,STN=STN,BXP=BXP)
g=lambda n,a,b:(n,None,B(a),B(b))
f_=lambda s,v,z0,z1,cx,cy,a,b:("t",("a",s,v,z0,z1,cx,cy,0),a,b)
F2=lambda s,v,z0,z1,cx,cy,a,b:f_(s,v,z0,z1,cx,cy,B(a),B(b))
SA=[("HK1",None,0,2.35),("HK2",None,2.35,4.42),f_(2.9,.8,1.25,1.4,600,470,4.42,6.45),("HK3",None,6.45,8.75),f_(13.0,.8,1.0,1.08,640,360,8.75,AL)]
SB=[g("MAP",10.13,11.8),g("WATCH",11.8,16.05),g("HIDE",16.05,23.2),g("DANCE",23.2,25.65),g("BXP",25.65,28.0),g("MONEY",28.0,36.7),F2(2.7,.62,1.2,1.4,600,470,36.7,40.55),g("STN",40.55,42.95),g("HS1",42.95,49.1),g("BS",49.1,55.2),g("TWO",55.2,58.0),g("SLOG",58.0,62.0),g("ASM",62.0,72.8),g("CNQ",72.8,76.6),g("CMS",76.6,80.1),g("BINO",80.1,85.95),
g("KH1",85.95,89.85),g("KH2",89.85,94.0),F2(10.6,.4,1.0,1.04,640,360,94.0,96.45),g("LIST",96.45,101.4),g("SP",101.4,107.5),g("CHAIN",107.5,111.4),F2(3.2,.6,1.5,1.25,600,470,111.4,115.1),g("QHS",115.1,121.15),g("GNR",121.15,124.6),g("BXP",124.6,125.8),F2(9.0,.4,1.0,1.0,640,360,125.8,128.98)]
LA=[(0,0,C_("દારૂબંધી ક્યાં છે?",[("સંજેલીમાં ",0),("ટ્રક ઝડપાઈ",1)])),(2.6,4.4,C_("ટ્રકમાં ચોરખાનું!",[("અંદર ",0),("શું હતું?",1)])),(4.55,6.4,C_("ડ્રાઇવર પકડાયો!",[("દારૂ પણ ",0),("પકડાયો",1)])),(6.6,8.7,C_("એક નામ ગાયબ છે!",[("એ નામ ",0),("કોનું?",1)])),(8.85,AL+1,C_("જુઓ પૂરો અહેવાલ",[("જવાબ ",0),("અંદર છે",1)]))]
K=lambda a,b,x,*s:(B(a),B(b),C_(x,list(s)))
LB=[K(25.75,27.95,"શું શું લાવી!",("પેટી ઉપર ",0),("પેટી",1)),K(37.0,40.45,"હેમારામ ચૌધરી",("આરોપી ડ્રાઇવર, ",0),("બાડમેર, રાજસ્થાન",1)),K(40.7,42.85,"ગુનો નોંધાયો",("સંજેલી ",0),("પોલીસ સ્ટેશન",1)),K(94.2,96.4,"LCBને શાબાશી!",("ટ્રક પકડી ",0),("એ બદલ",1)),K(111.6,115.0,"એકલો પીવાનો હતો?",("18,864 બોટલ, ",0),("ડ્રાઇવર એક!",1)),K(124.65,125.75,"કોમેન્ટમાં લખજો",("તમારો ",0),("જવાબ શું છે?",1)),K(125.95,130,"કિશોર ડબગર",("અહેવાલ: ",0),("દાહોદ જિલ્લા પત્રકાર",1))]
RIGHT=();HITS=(12.45,13.2,15.25,17.2,18.1,20.9,29.0,31.8,32.6,33.7,44.6,46.75,47.85,51.8,52.9,56.25,59.65,60.95,67.9,70.6,73.0,74.3,77.9,81.6,84.1,86.8,88.3,91.15,92.6,99.6,103.9,105.55,109.1,110.4,115.5,117.1,119.0,121.4,122.95)
def head():
    a,b="સંજેલી","તા. સંજેલી, જિ. દાહોદ";f,g_=F(108),F(38,0);w=int(max(tl(a,f),tl(b,g_)))+70;h=168;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g_,fill=DK,anchor="mm");return np.array(im)
HD=head()
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((640,470),Image.LANCZOS);y=50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+60
    d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=110;f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=72;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()


def foot(f,p,u,d):
    c,st,sp,z0,z1,cx,cy,m=p;r=min(1,u/d);z=z0+(z1-z0)*r
    o=np.zeros((H,W,3),np.uint8);o[:PH]=win(f,W,PH,cx,cy,z)[0]
    return o
def raw(sc,fs,t,mute):
    n,p,a,b=sc;u=t-a
    if n=="t": q=foot(fs[0],p,u,b-a)
    elif n=="s":
        q=np.full((H,W,3),255,np.uint8);q[:PH,:955]=win(fs[0],955,PH,560,290,1.0)[0];q[:PH,965:]=win(fs[1],955,PH,440,240,1.0)[0]
    else: q=fn[n](t,a,b)
    return q
def draw(fr,part,t,n):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if n in("t","STN","BXP"): T.watermark(fr,G)
    if part=="A": T.blit(fr,HD,6,0)
    if n in RIGHT:
        for a,b,im in LB:
            if a<=t<b: i=ease((t-a)/.35);T.blit(fr,im,CARDX-im.shape[1]//2+(1-i)*500,H-T.bh-im.shape[0]-60,i)
    else: T.cards(fr,LA if part=="A" else LB,t)
def its(sc,off,n):
    k,p=sc[:2]
    if k=="t": r=[frames(p[0]+".mp4",p[1]+off*p[2],n,p[2])]
    elif k=="s": r=[frames("a.mp4",3.2+off*.9,n,.9),frames("c.mp4",4+off*.9,n,.9)]
    else: return (None for _ in range(n))
    return zip(*r)
def play(S,part,sink):
    prev=None;i=0
    for sc in S:
        n=int(round(sc[3]*FPS))-i
        for j,fs in enumerate(its(sc,0,n)):
            t=i/FPS;fr=raw(sc,fs,max(t,sc[2]),part=="A")
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j==n-1: last=fr.copy()
            draw(fr,part,t,sc[0]);sink(fr);i+=1
        prev=last
def still(x):
    part,t=("A",x) if x<AL else ("C",x-AL-IN)
    if part=="C" and t>=END: return EC.copy()
    sc=[q for q in(SA if part=="A" else SB) if q[2]<=t<q[3]][0];fs=next(iter(its(sc,t-sc[2],1)));fr=raw(sc,fs,t,part=="A");draw(fr,part,t,sc[0]);return fr
if __name__=="__main__":
    if STILL:
        r=[cv2.resize(still(x),(640,360),interpolation=cv2.INTER_AREA) for x in STILL]
        while len(r)%3: r.append(np.zeros_like(r[0]))
        cv2.imwrite("st.jpg",np.vstack([np.hstack(r[i:i+3]) for i in range(0,len(r),3)]));print(TOT);sys.exit()
    M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
    def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    def fade(x,a=.01,b=.04):
        x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
    vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL+IN
    put(vs(0,9.8),0);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL);put(vs(V0,VE),O);put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    b=bed(AL);put(fade(b,.2,.3),0);put(fade(bed(TOT-O),.4,.6),O);put(S["stamp"],.1,.9);[put(S["ding"],O+B(23.2)+i*.35,.5) for i in range(7)]
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
    for a,_,_ in LB: put(S["whoosh"],O+a,.9);put(S["ding"],O+a+.28,.8)
    for v in HITS: put(S["whoosh"],O+B(v)-.1,.6);put(S["stamp"],O+B(v)+.1,.8)
    M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
    out="1_YouTube_Long_Sanjeli_Daru_16x9.mp4"
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
    w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w)
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v",str(int(round(IN*30))),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
    play(SB,"C",w)
    for _ in range(int(5.3*FPS)): w(EC)
    e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
