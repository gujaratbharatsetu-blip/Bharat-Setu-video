# Mayur Changani / Hansot powerline story, 23 Dec 2026. Usage: m.py 916|169|yt|ig [still times]
import sys
from gfx import *
MODE=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=MODE!="169";SH=MODE in("yt","ig")
T=Theme(V,"ભરૂચ અને મહુવા");W,H=T.W,T.H;C=T.card;A=np.array
AL,IN,B0=10.36,4.3,0.;HB=5.4
v1=lambda x:round(x-6.88+5.0,3);n2=lambda x:round(x-5.12+v1(48.2)+.02,3);BT=round(n2(19.62)+.05,3);BL=6.45;v2=lambda x:round(x-60.05+BT+BL+.08,3);END=v2(72.78);TOT=AL+IN+END+5.3;h=lambda x:round(x-1.92+HB,3);b=lambda x:x
def rd(n):
    im=cv2.imread(f"raw/{n}.jpg");w=2300 if n!="HV" else 1500;return cv2.resize(im,(w,int(im.shape[0]*w/im.shape[1])),interpolation=cv2.INTER_AREA) if im.shape[1]>w else im
SRC={n:rd(n) for n in("F1","F2","T1","T2","T3","T4","C1","gavel","PB","PJ","CR")};SRC.update({k:cv2.imread("raw/"+k+("V" if V else "L")+".jpg") for k in("M1","M2","M3")})
def crop(src,cx,cy,z,mute):
    h,w=src.shape[:2];ar=W/H;ch=min(h,w/ar)/z;cw=ch*ar;x=np.clip(cx*w-cw/2,0,w-cw);y=np.clip(cy*h-ch/2,0,h-ch)
    q=cv2.warpAffine(src,np.float32([[W/cw,0,-x*W/cw],[0,H/ch,-y*H/ch]]),(W,H),flags=cv2.INTER_LINEAR if W/cw<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    if mute:q=cv2.addWeighted(q,.68,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.32,-4)
    return q
VW={"m1":("M1",(.5,.5,1.0),(.52,.36,1.18),(.5,.5,1.0),(.5,.38,1.16)),"m1b":("M1",(.55,.3,1.35),(.52,.4,1.05),(.5,.30,1.35),(.5,.42,1.08)),
"m2":("M2",(.5,.5,1.0),(.5,.36,1.22),(.5,.5,1.0),(.5,.34,1.18)),"m2b":("M2",(.5,.25,1.6),(.5,.3,1.3),(.5,.22,1.7),(.5,.28,1.35)),
"m3":("M3",(.5,.5,1.0),(.5,.46,1.13),(.5,.5,1.0),(.5,.46,1.12)),"m3b":("M3",(.58,.53,1.75),(.56,.52,1.4),(.56,.60,1.8),(.54,.57,1.4)),
"pb":("PB",(.5,.5,1.0),(.52,.42,1.2),(.5,.32,1.0),(.5,.36,1.2)),"pj":("PJ",(.62,.5,1.0),(.60,.5,1.22),(.5,.5,1.0),(.58,.5,1.25)),"cr":("CR",(.55,.42,1.0),(.58,.36,1.25),(.5,.35,1.0),(.55,.32,1.2)),
"tilt":("T4",(.5,.75,1.25),(.5,.25,1.25),(.5,.72,1.0),(.5,.24,1.0)),"T4b":("T4",(.5,.3,1.15),(.5,.28,1.45),(.5,.26,1.0),(.5,.24,1.25)),
"T1a":("T1",(.66,.7,1.3),(.745,.76,1.75),(.45,.5,1.0),(.6,.55,1.35)),"T1b":("T1",(.2,.5,1.0),(.42,.5,1.0),(.4,.5,1.15),(.55,.5,1.15)),
"T2a":("T2",(.35,.5,1.0),(.45,.55,1.3),(.45,.6,1.05),(.42,.68,1.4)),"T2b":("T2",(.75,.5,1.0),(.45,.5,1.05),(.6,.42,1.2),(.4,.42,1.2)),
"F1a":("F1",(.5,.5,1.0),(.5,.42,1.2),(.52,.75,1.15),(.52,.72,1.4)),"F2a":("F2",(.7,.5,1.0),(.77,.55,1.25),(.5,.5,1.0),(.62,.55,1.35)),
"gav":("gavel",(.55,.4,1.0),(.58,.38,1.35),(.45,.45,1.0),(.52,.4,1.35)),"gav2":("gavel",(.62,.4,1.5),(.56,.4,1.1),(.55,.4,1.6),(.5,.42,1.15)),
"C1a":("C1",(.5,.6,1.0),(.5,.5,1.3),(.5,.62,1.0),(.5,.5,1.25)),"T3a":("T3",(.4,.45,1.0),(.42,.4,1.25),(.5,.42,1.0),(.45,.38,1.2)),
}
SP=("spA","spB","spC")
def lawcrop(q): return q[74:458,16:704]
def split(fr0):
    """landscape: the speaker on the left, the lawyer's clip on the right"""
    o=np.zeros((H,W,3),np.uint8);l=lawcrop(fr0);lw=1130;k=H/l.shape[0];l2=cv2.resize(l,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC);x=int(l2.shape[1]*.47-lw/2);x=max(0,min(x,l2.shape[1]-lw));o[:,W-lw:]=l2[:,x:x+lw]
    rw=W-lw-10;ch=740;cw=int(ch*rw/H);cx=372;p=fr0[468:468+ch,cx-cw//2:cx-cw//2+cw];o[:,:rw]=cv2.resize(p,(rw,H),interpolation=cv2.INTER_CUBIC);o[:,rw:rw+10]=255;return o
def spk(n,u):
    i=int(u*30)+1;c={"spA":"a","spB":"b","spC":"c"}[n];mx={"a":165,"b":198,"c":210}[c];q=cv2.imread(f"sf/{c}{min(i,mx):04d}.jpg")
    if n=="spC":
        l=lawcrop(q)
        if not V: r=cv2.resize(l[0:384,3:685],(W,H),interpolation=cv2.INTER_CUBIC)
        else:
            k=H/l.shape[0];bgr=cv2.resize(l,(W//4,H//4));bgr=cv2.resize(cv2.GaussianBlur(cv2.resize(l,None,fx=k/8,fy=k/8)[:, :],(0,0),6),None,fx=8,fy=8);x=(bgr.shape[1]-W)//2;r=cv2.resize(bgr[:,x:x+W],(W,H));r=cv2.addWeighted(r,.6,r,0,0);z=l[:,95:640];hh=int(W*z.shape[0]/z.shape[1]);r[470:470+hh]=cv2.resize(z,(W,hh),interpolation=cv2.INTER_CUBIC);r[462:470]=255;r[470+hh:478+hh]=255
    else: r=cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC) if V else split(q)
    return cv2.addWeighted(r,1.25,cv2.GaussianBlur(r,(0,0),2),-.25,0)
def view(n,p,mute):
    s,a,c,d,e=VW[n];a,c=(a,c) if V else (d,e);p=1-(1-p)**1.6;return crop(SRC[s],*[x+(y-x)*p for x,y in zip(a,c)],mute)
g=np.linspace(0,1,H)[:,None,None];xx=np.abs(np.linspace(-1,1,W))[None,:,None]
WB=np.clip(A((252,251,250))-14*g-10*xx**2,0,255).astype(np.uint8)*np.ones((H,W,3),np.uint8);WB=Image.fromarray(WB[...,::-1]);_x=ImageDraw.Draw(WB)
for k in range(-H,W,90): _x.line((k,H,k+H,0),fill=(240,239,241),width=3)
WB=A(WB)[...,::-1].copy()
def scl(a,k): return cv2.resize(a,(max(2,int(a.shape[1]*k)),max(2,int(a.shape[0]*k))),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_LINEAR)
def pop(fr,a,cx,cy,u,kind="pop"):
    if u<0:return
    if kind=="pop": k=1 if u>.4 else max(.05,1-(1-ease(u/.4))*.6+.09*np.sin(min(1,u/.4)*np.pi));o=min(1,u/.12)
    elif kind=="stamp": k=1 if u>.16 else 2.1-1.1*(u/.16);o=min(1,u/.1)
    else: k=1;o=min(1,u/.15);cx+=(1-ease(u/.4))*(W*.5 if kind=="right" else -W*.5)
    s=a if k==1 else scl(a,k);T.blit(fr,s,cx-s.shape[1]/2,cy-s.shape[0]/2,o)
def box(w,h,fill="white",r=26):
    im=shadowed(w,h,36,r,120,14);d=ImageDraw.Draw(im);d.rounded_rectangle((36,36,36+w,36+h),r,fill=fill);return im,d
def fitf(s,z,mw,b_=1):
    while tl(s,F(z,b_))>mw:z-=2
    return F(z,b_)
def chip(s,z=30,fill=(25,25,32,215)):
    f=F(z,0);w=int(tl(s,f))+36;h=int(z*1.75);im=Image.new("RGBA",(w,h));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,h-1),10,fill=fill);d.text((w/2,h/2+2),s,font=f,fill="white",anchor="mm");return A(im)
z_=36 if V else 30;FF=chip("પ્રતીકાત્મક ફોટો",z_);VD=chip("સોશિયલ મીડિયા વિડિયો",z_);SY=chip("પ્રતીકાત્મક ગ્રાફિક",z_)
def stamp(s,z):
    f=F(z);w=int(tl(s,f))+90;h=int(z*1.65);im=Image.new("RGBA",(w+20,h+20));d=ImageDraw.Draw(im);d.rounded_rectangle((8,8,w+10,h+10),20,fill=(255,255,255,225),outline=RED,width=12);d.text((w/2+10,h/2+13),s,font=f,fill=RED,anchor="mm");return A(im.rotate(9,Image.BICUBIC,expand=True))
# who gets what
def row(e,l,r,hot):
    w,h=(960,270) if V else (520,470);im,d=box(w,h,RED if hot else "white");c1,c2=("white","white") if hot else (GR,RED);m=emoji(e,150 if V else 160)
    if V: im.alpha_composite(m,(80,36+(h-m.height)//2));d.text((290,36+h*.31),l,font=F(62,0),fill=c1,anchor="lm");d.text((290,36+h*.68),r,font=fitf(r,92,670),fill=c2,anchor="lm")
    else: im.alpha_composite(m,(36+(w-m.width)//2,66));d.text((36+w/2,300),l,font=F(54,0),fill=c1,anchor="mm");d.text((36+w/2,400),r,font=fitf(r,84,w-50),fill=c2,anchor="mm")
    return A(im)
RW=[row("🌾","ખેતર","ખેડૂતનું",0),row("⚡","લાઇન","પાવરગ્રીડની",0),row("⚖️","રિમાન્ડ","ખેડૂત આગેવાનના!",1)]
def g_share(fr,u):
    for i,(a,t) in enumerate(zip(RW,(0.02,1.1,2.5))):
        if V: pop(fr,a,W/2,610+i*330,u-t,"right" if i%2 else "left")
        else: pop(fr,a,W/2+(i-1)*570,560,u-t)
PO=A(emoji("👮",250 if V else 270))
def g_police(fr,u):
    for i in range(3): pop(fr,PO,W/2+(i-1)*(310 if V else 400),800 if V else 430,u-.05-.25*i)
def name():
    w,h=(960,560) if V else (1200,470);im,d=box(w,h);x=36+w/2;d.rounded_rectangle((36,36,36+w,60),12,fill=RED);m=emoji("🌾",130);im.alpha_composite(m,(int(x-m.width/2),80))
    d.text((x,300 if V else 285),"મયુર ચાંગણી",font=fitf("મયુર ચાંગણી",150,w-80),fill=RED,anchor="mm");d.text((x,450 if V else 410),"ખેડૂતપુત્ર તરીકે જાણીતા",font=fitf("ખેડૂતપુત્ર તરીકે જાણીતા",66,w-80,0),fill=DK,anchor="mm");return A(im)
NM=name();ST=stamp("ધરપકડ",120 if V else 100)
def g_name(fr,u): y=960 if V else 520;pop(fr,NM,W/2,y,u);pop(fr,ST,W/2+(250 if V else 360),y-(330 if V else 250),u-.75,"stamp")
def law(k):
    w,h=(960,800) if V else (1240,650);im,d=box(w,h);hh=150 if V else 120;d.rounded_rectangle((36,36,36+w,36+hh),26,fill=RED);d.rectangle((36,90,36+w,36+hh),fill=RED);d.text((36+w/2,36+hh/2+3),"FIR માં કઈ કલમો?",font=F(80 if V else 66),fill="white",anchor="mm");rh=165 if V else 135
    for i,s in enumerate(("સરકારી કામમાં રુકાવટ","હુમલો","એટ્રોસિટી એક્ટ")):
        y=36+hh+20+rh*(i+.5)
        if i<k: d.ellipse((76,y-38,152,y+38),fill=RED);d.text((114,y+3),str(i+1),font=F(48),fill="white",anchor="mm");d.text((185,y+4),s,font=fitf(s,80 if V else 76,w-200),fill=DK,anchor="lm")
        if i<2: d.line((70,y+rh/2,w,y+rh/2),fill=(224,224,228),width=3)
    d.text((36+w/2,36+h-52),"આરોપ છે, હજી સાબિત થયા નથી",font=F(46 if V else 40,0),fill=GR,anchor="mm");return A(im)
LW=[law(k) for k in range(4)]
def g_law(fr,u):
    t=[0,.95,2.45,3.15];k=max(i for i,x in enumerate(t) if u>=x or i==0);pop(fr,LW[k],W/2,950 if V else 540,u if k==0 else 1)
def say():
    w,h=(960,640) if V else (1300,480);im,d=box(w,h);x=36+w/2;d.rounded_rectangle((36,36,60,36+h),12,fill=RED);z=1 if V else .85
    d.text((x,36+h*.17),"મયુર ચાંગણીનો આક્ષેપ",font=fitf("મયુર ચાંગણીનો આક્ષેપ",68*z,w-100,0),fill=GR,anchor="mm")
    for i,(s,c) in enumerate((("ખેડૂતના દીકરાને",DK),("ફસાવવા ખોટી",RED),("ફરિયાદ!",RED))) if V else enumerate((("ખેડૂતના દીકરાને ફસાવવા",DK),("ખોટી ફરિયાદ!",RED))): d.text((x,36+h*(.40+i*(.22 if V else .30))),s,font=fitf(s,112,w-110),fill=c,anchor="mm")
    return A(im)
SQ=say()
def g_say(fr,u): pop(fr,SQ,W/2,930 if V else 530,u,"left");pop(fr,ML,W/2,480 if V else 200,u-.3)
ML=A(emoji("🗣️",200 if V else 170))
def phone():
    k=.98 if V else .82;w,h=int(560*k),int(900*k);im=shadowed(w,h,36,60,150,16);d=ImageDraw.Draw(im);d.rounded_rectangle((36,36,36+w,36+h),54,fill=(22,22,28));x0,y0,x1,y1=56,96,16+w,36+h-60;d.rounded_rectangle((x0,y0,x1,y1),12,fill="white")
    d.ellipse((x0+24,y0+24,x0+94,y0+94),fill=(205,206,212));d.rounded_rectangle((x0+115,y0+36,x0+330,y0+54),8,fill=(205,206,212));d.rounded_rectangle((x0+115,y0+68,x0+250,y0+82),7,fill=(225,226,230))
    d.rounded_rectangle((x0+20,y0+120,x1-20,y1-130),16,fill=(243,236,236));cx=(x0+x1)/2;cy=(y0+120+y1-130)/2;d.text((cx,cy-75),"દબાણનો",font=F(96*k),fill=DK,anchor="mm");d.text((cx,cy+60),"દાવો?",font=F(120*k),fill=RED,anchor="mm")
    for i in range(3): d.rounded_rectangle((x0+30+i*150*k,y1-95,x0+140*k+i*150*k,y1-50),18,fill=(232,232,236))
    return A(im)
PH=phone();NT=[A(emoji(e,110 if V else 92)) for e in("💬","🔁","👁️","❓","💬")]
def g_phone(fr,u):
    cx,cy=W/2,(900 if V else 505);pop(fr,PH,cx+4*np.sin(u*40)*max(0,1-abs(u-.7)*4),cy,u)
    for i,e in enumerate(NT):
        q=u-.3-.28*i
        if q>0: x=cx+(1 if i%2 else -1)*(410 if V else 430);p=(q*190)%620;T.blit(fr,e,x-50+25*np.sin(q*3),cy+280-p,min(1,q/.2)*min(1,(620-p)/150))
# the question itself behind bars
def jail():
    w,h=(760,860) if V else (640,720);im,d=box(w,h,(247,246,248));d.text((36+w/2,36+h/2),"?",font=F(620 if V else 520),fill=RED,anchor="mm");return A(im)
def bars():
    w,h=(760,860) if V else (640,720);im=Image.new("RGBA",(w+72,h+72));d=ImageDraw.Draw(im)
    for i in range(6): x=36+w*(i+.5)/6;d.rectangle((x-15,36,x+15,36+h),fill=(58,60,70));d.rectangle((x-9,36,x-3,36+h),fill=(120,122,134))
    for y in(36,36+h-34): d.rounded_rectangle((36,y,36+w,y+34),10,fill=(45,46,56))
    return A(im)
JL,BR=jail(),bars();SR_=stamp("રિમાન્ડ!",130 if V else 110)
def g_jail(fr,u):
    y=880 if V else 520;pop(fr,JL,W/2,y,u);q=u-.45
    if q>0: T.blit(fr,BR,W/2-BR.shape[1]/2,y-BR.shape[0]/2-(1-ease(q/.35))*900,1)
    pop(fr,SR_,W/2+20,y+(120 if V else 90),u-1.,"stamp")
def disc():
    w,h=(960,560) if V else (1200,420);im,d=box(w,h);x=36+w/2;d.rounded_rectangle((36,36,36+w,60),12,fill=RED)
    for i,(s,z,c) in enumerate((("ભારત સેતુ",74,GR),("આ દાવાની પુષ્ટિ",116,DK),("કરતું નથી",116,RED))): d.text((x,36+h*(.22+.29*i)),s,font=fitf(s,z if V else z*.85,w-80,i>0),fill=c,anchor="mm")
    return A(im)
DC=disc()
def g_disc(fr,u): pop(fr,DC,W/2,900 if V else 530,u)
def fir(k):
    w,h=(860,980) if V else (900,760);im,d=box(w,h,(253,250,240),14);x=36+w/2;d.rectangle((36,58,36+w,64),fill=RED);d.text((x,150),"ફરિયાદ",font=F(110 if V else 96),fill=DK,anchor="mm");n=5 if V else 3
    for i in range(n): y=250+i*50;d.rounded_rectangle((90,y,36+w-54-(i%3)*90,y+14),6,fill=(214,210,200))
    y=36+h-(320 if V else 270);d.text((x,y),"ફરિયાદી:",font=F(72 if V else 64,0),fill=GR,anchor="mm")
    if k==0: d.text((x,y+165),"?",font=F(230 if V else 190),fill=RED,anchor="mm")
    else: d.rounded_rectangle((70,y+70,2+w,y+250),18,fill=RED);d.text((x,y+163),"હાંસોટ પોલીસ!",font=fitf("હાંસોટ પોલીસ!",130,w-110),fill="white",anchor="mm")
    return A(im)
F0,F1_=fir(0),fir(1)
def g_q(fr,u): pop(fr,F0,W/2,880 if V else 520,u)
def g_fir(fr,u,t=2.85):
    y=880 if V else 520
    if u<t: pop(fr,F0 if u<.4 or True else 0,W/2+(5*np.sin(u*45) if u>t-.35 else 0),y,u)
    else: k=1+.12*max(0,1-(u-t)/.2);a=F1_ if k==1 else scl(F1_,k);T.blit(fr,a,W/2-a.shape[1]/2,y-a.shape[0]/2)
def side(e,s1,s2,c):
    w,h=(480,600) if V else (640,480);im,d=box(w,h,c);m=emoji(e,190);im.alpha_composite(m,(int(36+w/2-m.width/2),80));d.text((36+w/2,36+h*.63),s1,font=fitf(s1,96,w-60),fill="white",anchor="mm");d.text((36+w/2,36+h*.84),s2,font=fitf(s2,96,w-60),fill="white",anchor="mm");return A(im)
S1,S2=side("⚖️","કાયદાનું","કામ?",(28,62,120)),side("🤐","અવાજ દબાવવાનો","પ્રયાસ?",RED)
def g_ask(fr,u): y=900 if V else 540;d=263 if V else 360;pop(fr,S1,W/2-d,y,u,"left");pop(fr,S2,W/2+d,y,u-1.05,"right")
def dim(n):
    q=view(n,.5,0);q=cv2.resize(cv2.GaussianBlur(cv2.resize(q,(W//4,H//4)),(0,0),5),(W,H));return cv2.addWeighted(q,.5,q,0,0)
STG={"law":(g_law,None),"fir":(g_fir,None)};BGS={"law":dim("pj"),"fir":dim("pb")}
MapScene.PIN=(1020,745);ms=MapScene(T);MapScene.PIN=(798,850);ms2=MapScene(T)
SA=[("spA",0,HB),("m3b",HB,h(3.14)),("tilt",h(3.14),h(4.25)),("m2b",h(4.25),h(5.28)),("m3",h(5.28),AL)]
SC=[("m3",0,3.5),("m2",3.5,5.0)]+[(n,v1(x),v1(y)) for n,x,y in[("C1a",6.88,7.95),("T4b",7.95,9.36),("m1",9.36,11.28),("T1b",11.28,13.26),("MAP",13.26,16.47),("tilt",16.47,18.0),("T3a",18.0,19.68),("pb",19.68,21.7),("cr",21.7,24.5),
("m2",24.5,26.7),("m3b",26.7,28.6),("law",28.6,32.7),("gav",32.7,35.6),("F1a",35.6,37.84),("m1b",37.84,41.13),("m2b",41.13,43.6),("m3",43.6,45.74),("gav2",45.74,48.2)]]+[("m1",n2(5.12),n2(7.0)),("MP2",n2(7.0),n2(8.5)),("gav",n2(8.5),n2(11.05)),("m2",n2(11.05),n2(13.2)),("pj",n2(13.2),n2(15.3)),("spC",n2(15.3),n2(17.75)),("spB",n2(17.75),v2(60.05))]+[
(n,v2(x),v2(y)) for n,x,y in[("fir",60.05,64.35),("pj",64.35,65.87),("F2a",65.87,68.05),("m2",68.05,69.13),("pb",69.13,70.12),("m3b",70.12,71.84),("m1",71.84,72.78)]]
LA=[(0,HB,C("વકીલને સલામ!",[("મયુરભાઈના વકીલ: ",0),("તોસેફ ખાન પઠાણ",1)])),(HB+.05,h(3.1),C("પણ ફરિયાદી કોણ?",[("ખેડૂતપુત્ર ",1),("મયુરનો કેસ",0)])),(h(3.2),h(5.25),C("નામ સાંભળશો...",[("તો ",0),("ચોંકી જશો!",1)])),(h(5.32),AL+1,C("ફરિયાદી કોણ?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
def cc(f,L): return [(f(x),f(y),im) for x,y,im in L]
LC=[(.1,3.4,C("ખેડૂતપુત્રને જામીન!",[("મયુર ચાંગણીને ",1),("મળ્યાના અહેવાલ",0)])),(3.6,4.95,C("આખી વાત શું?",[("જુઓ ",0),("શરૂઆતથી",1)]))]+cc(v1,[(6.95,7.9,C("ખેતર ખેડૂતનું",[("વહેંચણી: ",0),("પહેલો ભાગ",1)])),(8.0,9.32,C("લાઇન પાવરગ્રીડની",[("વહેંચણી: ",0),("બીજો ભાગ",1)])),(9.45,11.25,C("રિમાન્ડ આગેવાનના!",[("વહેંચણી: ",0),("ત્રીજો ભાગ",1)])),(11.4,13.2,C("વાહ, શું વહેંચણી!",[("ખેડૂતના ભાગે ",0),("રિમાન્ડ",1)])),
(14.4,16.4,C("વાલનેર ગામ",[("હાંસોટ તાલુકો, ",1),("ભરૂચ",0)])),(16.7,19.62,C("પાવરગ્રીડની લાઇન",[("કામ કરવા પહોંચ્યા ",0),("અધિકારીઓ",1)])),(20.0,21.65,C("પોલીસ બંદોબસ્ત!",[("લાઇનની ",0),("સાથે સાથે",1)])),(21.85,24.45,C("ખેડૂતોનો વિરોધ",[("મામલો ",0),("ગરમાયો",1)])),
(24.7,28.5,C("મયુર ચાંગણી",[("ખેડૂતપુત્રની ",0),("ધરપકડ",1)])),(32.95,35.55,C("1 દિવસના રિમાન્ડ",[("અંકલેશ્વર ",1),("સેશન્સ કોર્ટ",0)])),(35.85,37.8,C("જગતનો તાત!",[("ખેડૂતને ",0),("કહેવાય",1)])),(38.0,41.08,C("તાત સવાલ પૂછે?",[("તો વાત ",0),("રિમાન્ડ સુધી!",1)])),
(41.4,45.65,C("ખોટી ફરિયાદ?",[("ખેડૂતપુત્રને ફસાવવા, ",0),("મયુરનો આક્ષેપ",1)])),(45.95,48.15,C("સાચું કોણ?",[("નક્કી કરશે ",0),("કોર્ટ",1)]))])+cc(n2,[(5.3,6.95,C("કેસ એક નહીં, બે!",[("ભરૂચ અને ",0),("મહુવા",1)])),(7.6,8.48,C("મહુવા",[("ભાવનગર ",1),("જિલ્લો",0)])),(8.7,11.0,C("મહુવા કોર્ટના જામીન",[("મળ્યાના ",0),("અહેવાલ",1)])),(11.3,15.25,C("જેલમાંથી બહાર?",[("વાત ",0),("દરેક જગ્યાએ જુદી",1)])),(15.5,17.7,C("તોસેફ ખાન પઠાણ",[("મયુરભાઈના ",0),("વકીલ",1)])),(17.85,19.6,C("સાંભળો આ ભાઈને!",[("શું ",0),("કહે છે?",1)]))])+[(BT+.1,v2(60.0),C("ફ્રીમાં લડે છે કેસ!",[("વકીલ વિશે ",0),("આ ભાઈનો દાવો",1)]))]+cc(v2,[
(64.5,65.82,C("કાયદામાં થઈ શકે",[("પોલીસ પણ ",0),("ફરિયાદી બની શકે",1)])),(66.05,68.0,C("ખેડૂતનું કોણ સાંભળશે?",[("એમની ",0),("ફરિયાદનું શું?",1)])),(68.15,69.1,C("તમે શું માનો છો?",[("તમારો ",0),("મત શું?",1)])),(69.2,70.1,C("કાયદાનું કામ?",[("કે ",0),("બીજું કંઈ?",1)])),(70.2,71.8,C("અવાજ દબાવ્યો?",[("ખેડૂતનો ",0),("અવાજ",1)])),(71.95,80,C("કોમેન્ટમાં લખો",[("કાયદો કે ",0),("દબાણ?",1)]))])
def srcbox():
    a,n="સ્ત્રોત","ETV Bharat, અકિલા, YouTube";fa,fb=F(38 if V else 32,0),F(48 if V else 42,0);w=int(max(tl(n,fb),tl(a,fa)))+75;hh=150 if V else 130;p=24
    im=shadowed(w,hh,p,16,140,10);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+hh),16,fill="white");d.rounded_rectangle((p,p,p+16,p+hh),8,fill=RED);d.text((p+42,p+hh*.29),a,font=fa,fill=RED,anchor="lm");d.text((p+42,p+hh*.68),n,font=fb,fill=DK,anchor="lm");return A(im)
RP=srcbox();RT=(1e9,v2(64.4))
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((760,580) if V else (560,425),Image.LANCZOS)
    y=360 if V else 50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+(90 if V else 45);d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(56 if V else 52,0),fill=GR,anchor="mm");y+=130 if V else 105
    f=F(64 if V else 58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=170 if V else 125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(46 if V else 42,0),fill=GR,anchor="mm");y+=80 if V else 68;d.text((W/2,y),"9326358974",font=F(76 if V else 64,0),fill=RED,anchor="mm")
    d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return A(e)[...,::-1].copy()
EL=3.1;qE=round(h(5.28),3)
def shape(w,h_,fn):
    k=3;im=Image.new("RGBA",(w*k,h_*k));fn(ImageDraw.Draw(im),k);return A(im.resize((w,h_),Image.LANCZOS))
if SH:
    def mk():
        im=Image.new("RGBA",(W,H));d=ImageDraw.Draw(im);d.text((W/2,530),"પૂરો વીડિયો જુઓ",font=F(128),fill=RED,anchor="mm",stroke_width=12,stroke_fill="white")
        w,h_=960,540;x,y=60,640;im.alpha_composite(shadowed(w+16,h_+16,40,24,170,18),(x-48,y-48));d=ImageDraw.Draw(im);d.rounded_rectangle((x-8,y-8,x+w+8,y+h_+8),24,fill="white")
        t=Image.open("t2_16.jpg").convert("RGB").resize((w,h_),Image.LANCZOS);m=Image.new("L",(w,h_));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h_-1),18,fill=255);im.paste(t,(x,y),m);return A(im)
    EN=mk();f_=F(62,0);t_="નીચે આપેલી લિંક પર ક્લિક કરો" if MODE=="yt" else "YouTube પર, લિંક બાયોમાં છે";w_=int(tl(t_,f_))+100;im=shadowed(w_,124,30,62,130,12);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w_,154),62,fill=RED);d.text((30+w_/2,94),t_,font=f_,fill="white",anchor="mm");PL=A(im)
    pb=lambda r:shape(2*r+8,2*r+8,lambda d,k:(d.ellipse((0,0,(2*r+8)*k-1,(2*r+8)*k-1),fill="white"),d.ellipse((6*k,6*k,(2*r+2)*k,(2*r+2)*k),fill=RED),d.polygon([((r+4-r*.28)*k,(r+4-r*.48)*k),((r+4-r*.28)*k,(r+4+r*.48)*k),((r+4+r*.52)*k,(r+4)*k)],fill="white")))
    PB=[pb(r) for r in range(60,73)];AR=shape(150,80,lambda d,k:(d.line([(14*k,14*k),(75*k,62*k),(136*k,14*k)],fill="white",width=30*k,joint="curve"),d.line([(18*k,16*k),(75*k,60*k),(132*k,16*k)],fill=RED,width=17*k,joint="curve")))
    k_=cv2.resize(view("m3",1,0),(135,240),interpolation=cv2.INTER_AREA);BG=cv2.addWeighted(cv2.resize(cv2.GaussianBlur(k_,(0,0),5),(W,H),interpolation=cv2.INTER_CUBIC),.3,np.full((H,W,3),255,np.uint8),.7,0)
def endf(t):
    fr=BG.copy();T.blit(fr,T.ov,0,0);i=ease(t/.3);T.blit(fr,EN,0,(1-i)*160,i);r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,540-r.shape[1]//2,1040-r.shape[0]//2,ease((t-.25)/.25))
    j=ease((t-.3)/.3);T.blit(fr,PL,(W-PL.shape[1])//2,1235+(1-j)*60,j)
    if t>.6:
        for n in(0,1): T.blit(fr,AR,(W-150)//2,1400+n*58+14*np.sin(t*2*np.pi*1.4),ease((t-.6)/.2)*(.55+.45*np.sin(t*2*np.pi*1.4-n*1.1)))
    return fr
def frame(part,S,t):
    i=max(k for k,s in enumerate(S) if t>=s[1]-1e-6);n,t0,t1=S[i];mute=False;u=t-t0;A_=part=="A"
    def base(n,u,d,t0,t1):
        if n=="MAP": return ms.frame(t0+u,t0,t1)
        if n=="MP2": return ms2.frame(t0+u*1.3+.3,t0,t1)
        if n in SP: return spk(n,u+(0 if n!="spB" else 0) if n!="spB" else max(0,t0+u-BT))
        if n in STG: fr=BGS[n].copy();STG[n][0](fr,u);return fr
        return view(n,min(1,u/d),mute)
    fr=base(n,u,t1-t0,t0,t1)
    if i and u<.17 and n not in STG and n not in("MAP","MP2"):
        p=S[i-1];k=u/.17;q=base(p[0],p[2]-p[1]-.03,p[2]-p[1],p[1],p[2]);x=int(W*(1-(1-k)**2));o=np.empty_like(fr);o[:,:W-x]=q[:,x:];o[:,W-x:]=fr[:,:x];fr=cv2.blur(o,(1+int(60*(1-k)),1))
    T.blit(fr,T.ov,0,0);G=t if A_ else AL+IN+t
    if n not in STG and n not in("MAP","MP2"): T.watermark(fr,G)
    rt=RT[part=="C"];cp=VD if n in SP else FF if n not in("MAP","MP2") and n not in STG and VW[n][0] not in("M1","M2","M3") else None
    if cp is not None: T.blit(fr,cp,40,(225 if V else 40)+((200 if V else 165) if t>=rt else 0))
    L=LA if A_ else LC
    if V and n in("spA","spB"):
        q=fr.copy();T.cards(q,L,t);d=195;z=np.abs(q.astype(np.int16)-fr).max(2)
        for a,c,im in L:
            if a<=t<c: i_=1 if a==0 else ease((t-a)/.35);o_=ease((t-c+.25)/.25) if t>c-.25 else 0;T.blit(fr,im,(W-im.shape[1])//2+(1-i_)*W*.5-o_*W*.4,1530-im.shape[0]+d+75,min(i_,1-o_))
    else: T.cards(fr,L,t)
    if t>=rt: j=ease((t-rt)/.4);T.blit(fr,RP,16-(1-j)*560,200 if V else 24,j)
    return fr
EC=endcard()
if STILL:
    o=[]
    for x in STILL:
        if SH and x>=qE:o.append(endf(x-qE));continue
        if x<AL:o.append(frame("A",SA,x));continue
        t=x-AL-IN;o.append(frame("C",SC,t) if t<END else EC)
    r=[cv2.resize(x,(W//3,H//3),interpolation=cv2.INTER_AREA) for x in o];n=7 if V else 4
    while len(r)%n:r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st{MODE}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));sys.exit()
if SH:TOT=qE+EL
M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx();t_=np.arange(int(1.1*SR))/SR;S["boom"]=st2(np.sin(2*np.pi*(48*t_+14*np.exp(-t_*9)))*np.exp(-t_*4)*.42)
c_=np.arange(int(.12*SR))/SR;S["clap"]=st2(np.random.default_rng(3).standard_normal(len(c_))*np.exp(-c_*55)*.35)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,c:fade(vo[int(a*SR):int(c*SR)]);O=AL+IN
v3=load("v2.wav");ns=lambda a,c:fade(v3[int(a*SR):int(c*SR)])
def bite(a,c):
    x=load("/mnt/user-data/uploads/1000306716.mp4",a,c,BITE_AF.replace("I=-16","I=-15.5"));return fade(x,.02,.06)
def hookfx():
    put(S["boom"],0,1);put(S["whoosh"],HB-.05,1);put(S["stamp"],HB+.2,.8)
    for a,_,_ in LA[2:]:put(S["whoosh"],a);put(S["boom"],a+.15,.8)
if SH:
    put(bite(82.16,87.52),0);put(vs(1.95,5.28),h(1.95));put(vs(5.28,6.7),qE+.3);put(fade(bed(TOT,.05),.1,.3),0);hookfx();put(S["whoosh"],qE);put(S["stamp"],qE+.25,.7);put(S["ding"],qE+1.7,.9)
else:
    put(bite(82.16,87.52),0);put(vs(1.95,6.8),h(1.95));put(load(R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4"),AL)
    put(ns(.05,5.0),O+.05);put(vs(6.88,48.2),O+v1(6.88));put(ns(5.12,19.6),O+n2(5.12));put(bite(67.5,73.96),O+BT);put(vs(60.05,72.78),O+v2(60.05))
    put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6);put(fade(bed(AL,.05),.3,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O);hookfx();B=lambda n,x,g=.8:put(S[n],O+x,g)
    for i,(a,_,_) in enumerate(LC):put(S["whoosh"],O+a,.75);put(S["boom" if i in(0,4,9,11,17,20) else "ding"],O+a+.28,.75)
    B("stamp",v1(25.3),1.4);B("whoosh",v1(28.6))
    for x in(29.55,31.05,31.75):B("ding",v1(x),.45)
    B("whoosh",v2(60.05));B("boom",v2(62.92),1.4);B("stamp",v2(62.92),1.2)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix{MODE}.wav"],input=M.tobytes())
out="BharatSetu_Mayur_Changani_Jamin_"+{"916":"9x16","169":"16x9","yt":"10sec_YouTube","ig":"10sec_Instagram"}[MODE]+".mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","4M","-bufsize","8M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(fr.tobytes())
if SH:
    for i in range(int(round(qE*30))):w(frame("A",SA,i/30))
    for i in range(int(EL*30)):w(endf(i/30))
else:
    for i in range(int(round(AL*30))):w(frame("A",SA,i/30))
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE).stdout)
    for i in range(int(round(END*30))):w(frame("C",SC,i/30))
    for _ in range(int(5.3*30)):w(EC)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
