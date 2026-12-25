# BHARAT SETU: Aji Dam police station, viral settlement allegation, 25 Dec 2026. python3 build.py [st t..|go]
import sys,os,math
from gfx import *
import gfx
from repcard import rep
V=globals().get("VV",False);T=Theme(V,"આજી ડેમ, રાજકોટ" if V else "આજી ડેમ પોલીસ સ્ટેશન, રાજકોટ");W,H=T.W,T.H;C=T.card
AL,IN,V0=7.95,4.3,7.97;C1,C2=26.03,35.96;b1=(26.45,34.85);b2=(85.05,96.4);G=.14;VE=102.88
J1=C1-V0+G;K1=J1+b1[1]-b1[0]+G;J2=K1+C2-C1+G;K2=J2+b2[1]-b2[0]+G
def B(v): return v-V0 if v<=C1 else (K1+v-C1 if v<=C2 else K2+v-C2)
X=lambda s:J1+s-b1[0]
Y=lambda s:J2+s-b2[0]
END=B(VE)+.15;TOT=AL+IN+END+5.3;O=AL+IN
def layer(fn):
    im=Image.new("RGBA",(W,H));fn(im,ImageDraw.Draw(im));return np.array(im)
def fitf(s,z,mw,b=1):
    while tl(s,F(z,b))>mw: z-=2
    return F(z,b)
def box(im,x,y,w,h,red=1):
    im.alpha_composite(shadowed(w,h,30,22),(int(x-30),int(y-30)));d=ImageDraw.Draw(im);d.rounded_rectangle((x,y,x+w,y+h),22,fill="white")
    if red: d.rounded_rectangle((x,y,x+18,y+h),9,fill=RED)
    return d
def name(im,x,y,w,a,b,k="સીધો સવાલ"):
    d=box(im,x,y,w,190);d.rounded_rectangle((x+36,y-34,x+36+tl(k,F(36,0))+44,y+30),12,fill=RED);d.text((x+58,y),k,font=F(36,0),fill="white",anchor="lm");d.text((x+w/2+9,y+82),a,font=fitf(a,72,w-80),fill=DK,anchor="mm");d.text((x+w/2+9,y+152),b,font=fitf(b,44,w-80,0),fill=RED,anchor="mm")
class Build:
    def __init__(s,bg,L):
        s.bg=bg;s.L=[]
        for t,a,m in L:
            ys,xs=np.where(a[...,3]>0);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;s.L.append((t,a[y0:y1,x0:x1],x0,y0,m))
    def frame(s,t,base=None):
        fr=(s.bg if base is None else base).copy()
        for a,im,x,y,m in s.L:
            if t<a: continue
            u=ease((t-a)/.38)
            if u>=1: T.blit(fr,im,x,y);continue
            if m=="pop":
                z=1.5-.5*u;q=cv2.resize(im,None,fx=z,fy=z);T.blit(fr,q,x+im.shape[1]/2-q.shape[1]/2,y+im.shape[0]/2-q.shape[0]/2,u)
            else: T.blit(fr,im,x+{"L":-1,"R":1}.get(m,0)*(1-u)*400,y+(m=="U")*(1-u)*90,u)
        return fr
def cover(im,w,h,cx=.5,cy=.5):
    r=max(w/im.shape[1],h/im.shape[0]);q=cv2.resize(im,(math.ceil(im.shape[1]*r),math.ceil(im.shape[0]*r)),interpolation=cv2.INTER_AREA if r<1 else cv2.INTER_CUBIC);x=int((q.shape[1]-w)*cx);y=int((q.shape[0]-h)*cy);q=q[y:y+h,x:x+w].copy()
    return cv2.addWeighted(q,1.4,cv2.GaussianBlur(q,(0,0),2.2),-.4,0) if r>1.2 else q
def soft(im,al,be): 
    s=cv2.resize(cv2.GaussianBlur(cover(im,W//8,H//8),(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC);return cv2.addWeighted(s,al,np.full_like(s,be),1-al,0)
def chip(t):
    f=F(32,0);w=int(tl(t,f))+44;im=Image.new("RGBA",(w,54));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,53),13,fill=(20,20,26,205));d.text((w/2,29),t,font=f,fill="white",anchor="mm");return np.array(im)
CH=chip("વાયરલ વિડિયો, ભારત સેતુ પુષ્ટિ કરતું નથી");KG=chip("કટાક્ષ ગ્રાફિક")
SIGN,CHO=cv2.imread("sign.jpg"),cv2.imread("chowki.jpg")
def tick(d,x,z,s=1.): d.line([(x-48*s,z),(x-14*s,z+36*s),(x+50*s,z-40*s)],fill=(24,140,70),width=int(22*s),joint="curve")
def cross(d,x,z,r=54): d.ellipse((x-r,z-r,x+r,z+r),fill=RED);k=r*.45;d.line((x-k,z-k,x+k,z+k),fill="white",width=int(r*.3));d.line((x+k,z-k,x-k,z+k),fill="white",width=int(r*.3))
def em(im,c,s,cx,cy): e=emoji(c,s);im.alpha_composite(e,(int(cx-e.width/2),int(cy-e.height/2)))
if not V:
    WB=soft(SIGN,.16,255);DB=soft(SIGN,.35,20)
    # split screen: viral video panel left, cards right
    PW,PH,PX,PY=690,960,70,28
    def panel(f,z=1.):
        h,w=f.shape[:2];ch=w*PH/PW/z;cw=w/z;x=(w-cw)/2;y=max(0,(1-1/z)*40);M=np.float32([[PW/cw,0,-x*PW/cw],[0,PH/ch,-y*PH/ch]]);q=cv2.warpAffine(f,M,(PW,PH),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);return cv2.addWeighted(q,1.45,cv2.GaussianBlur(q,(0,0),2.4),-.45,0)
    _m=np.array(Image.fromarray((lambda i:(ImageDraw.Draw(i).rounded_rectangle((0,0,PW-1,PH-1),20,fill=255),np.array(i))[1])(Image.new("L",(PW,PH)))))[...,None].astype(np.float32)/255
    SB=WB.copy();T.blit(SB,np.array((lambda i:(ImageDraw.Draw(i).rounded_rectangle((30,30,30+PW+20,30+PH+20),26,fill="white"),i)[1])(shadowed(PW+20,PH+20,30,26))),PX-40,PY-40)
    def split(f,z): 
        fr=SB.copy();q=panel(f,z);t=fr[PY:PY+PH,PX:PX+PW];t[:]=(t*(1-_m)+q*_m).astype(np.uint8);return fr
    CX=1300
    def rc(y,h,l1,l2,z1=96,z2=50,c=RED,w=1010):
        def f(im,d):
            x=CX-w/2;d=box(im,x,y,w,h);d.text((CX+8,y+h*.40),l1,font=fitf(l1,z1,w-90),fill=c,anchor="mm");d.text((CX+8,y+h*.78),l2,font=fitf(l2,z2,w-90,0),fill=GR,anchor="mm")
        return layer(f)
    def ri(y,e,a,b,w=1010,h=190,c=DK,ok=None):
        def f(im,d):
            x=CX-w/2;d=box(im,x,y,w,h);em(im,e,120,x+110,y+h/2);mw=w-(340 if ok is not None else 230);d.text((x+200,y+h*.36),a,font=fitf(a,70,mw),fill=c,anchor="lm");d.text((x+200,y+h*.76),b,font=fitf(b,44,mw,0),fill=GR,anchor="lm")
            if ok==0: cross(d,x+w-90,y+h/2)
            if ok==1: tick(d,x+w-90,y+h/2)
        return layer(f)
    # hook
    HK=Build(None,[(2.46,ri(300,"💰","રૂપિયા પણ ગયા!","યુવકનો દાવો",ok=0),"R"),(4.55,ri(520,"🚗","ગાડી પણ ગઈ!","યુવકનો દાવો",ok=0),"R"),(5.5,ri(740,"❓","ત્રીજું શું ગયું?","જવાબ પૂરા અહેવાલમાં",c=RED),"pop")])
    # satire shop
    def shop(im,d):
        x,y,w=360,170,1200;d.rectangle((x+40,y+190,x+w-40,980),fill=(247,240,226));d.rounded_rectangle((x,y,x+w,y+150),20,fill=RED,outline="white",width=8);s="સેટલમેન્ટ સ્ટોર";d.text((x+w/2,y+80),s,font=F(104),fill="white",anchor="mm")
        n=12;sw=w/n
        for i in range(n): c=RED if i%2==0 else (255,255,255);d.rectangle((x+i*sw,y+150,x+(i+1)*sw,y+236),fill=c);d.pieslice((x+i*sw,y+185,x+(i+1)*sw,y+185+sw*.75),0,180,fill=c)
        d.rectangle((x+40,930,x+w-40,1000),fill=(150,96,52));d.rectangle((x+20,912,x+w-20,940),fill=(180,120,70))
    def srow(i,e,a,b):
        def f(im,d):
            y=455+i*150;d.rounded_rectangle((440,y,1480,y+132),16,fill="white",outline=(222,212,192),width=4);em(im,e,86,510,y+66);d.text((590,y+68),a,font=F(62),fill=DK,anchor="lm");d.text((1450,y+68),b,font=F(58),fill=RED,anchor="rm")
        return layer(f)
    SHP=Build(soft(SIGN,.4,40),[(B(12.05),layer(shop),"pop"),(B(12.9),srow(0,"📁","કેસ ન કરવો","ભાવ પૂછો"),"L"),(B(13.9),srow(1,"🧾","રસીદ","માંગવી નહીં"),"R"),(B(14.5),srow(2,"🤝","ભાવતાલ","ચાલુ છે!"),"L")])
    S1=Build(None,[(B(15.7),rc(290,220,"વિડિયો વાયરલ!","સોશિયલ મીડિયામાં યુવકનો આક્ષેપ"),"R"),(B(18.6),ri(550,"🚓","ડી સ્ટાફ લઈ ગયો","યુવક અને તેના મિત્રોને"),"R"),(B(21.1),ri(780,"🏢","પોલીસ મથકે","યુવકનો દાવો"),"R")])
    def ppl(k):
        def f(im,d):
            x=CX-505;y=540
            if k==0: d=box(im,x,y,1010,400);d.text((CX+8,y+58),"યુવકનો દાવો",font=F(48,0),fill=GR,anchor="mm")
            if k==1:
                for i in range(5): cx=x+125+i*192;d.ellipse((cx-28,y+105,cx+28,y+161),fill=DK);d.pieslice((cx-52,y+168,cx+52,y+272),180,360,fill=DK)
                d.text((CX+8,y+262),"5 જણ × ₹25,000",font=F(68),fill=DK,anchor="mm")
            if k==2: d.text((CX+8,y+345),"₹1,25,000 માંગ્યા!",font=F(84),fill=RED,anchor="mm")
        return layer(f)
    BT1=Build(None,[(X(26.6),rc(290,200,"સાંભળો યુવકને","વાયરલ વિડિયોમાંથી",84,46),"R"),(X(28.2),ppl(0),"R"),(X(29.5),ppl(1),""),(X(31.0),ppl(2),"pop")])
    BT2=Build(None,[(Y(85.2),rc(290,200,"સાંભળો યુવકને","વાયરલ વિડિયોમાંથી",84,46),"R"),(Y(89.7),ri(525,"📁","“કેસ નહીં થાય”","આવો વાયદો થયાનો દાવો"),"R"),(Y(92.3),ri(750,"🚗","ગાડી અને iPhone X","લઈ લેવાયાનો દાવો",c=RED),"R")])
    def nb(im,d): d.text((W/2,240),"સેટલમેન્ટની રકમ?",font=F(90),fill="white",anchor="mm");d.text((W/2,820),"યુવકનો આક્ષેપ, હજી સાબિત નથી",font=F(52,0),fill=(205,205,212),anchor="mm")
    NMB=Build(DB,[(B(26.03),layer(nb),"U")]);_n={}
    def num(t):
        fr=NMB.frame(t);a,b=B(26.5),B(27.7);p=min(1,max(0,(t-a)/(b-a)))
        if t<a: return fr
        n=int(70*(1-(1-p)**2))*1000;s=f"₹{n:,}"
        if s not in _n:
            _n.clear();f=F(300);w=int(tl(s,f))+80;im=Image.new("RGBA",(w,440));ImageDraw.Draw(im).text((w/2,220),s,font=f,fill=(255,214,60),anchor="mm",stroke_width=8,stroke_fill=(120,8,18));_n[s]=np.array(im)
        q=_n[s];z=1+.22*(1-ease((t-b)/.3)) if t>b else 1
        if z>1.005: q=cv2.resize(q,None,fx=z,fy=z)
        T.blit(fr,q,W/2-q.shape[1]/2,530-q.shape[0]/2);return fr
    def lost(i,e,a,b):
        def f(im,d):
            x=130+i*570;y=330;d=box(im,x,y,520,520,0);em(im,e,200,x+260,y+165);d.text((x+260,y+335),a,font=fitf(a,82,470),fill=RED,anchor="mm");d.text((x+260,y+440),b,font=fitf(b,46,470,0),fill=GR,anchor="mm")
        return layer(f)
    LST=Build(WB,[(B(31.2),layer(lambda im,d:d.text((800,190),"યુવકના દાવા મુજબ શું ગયું?",font=F(88),fill=DK,anchor="mm")),"U"),(B(32.2),lost(0,"💰","₹70,000","સેટલમેન્ટ"),"U"),(B(33.6),lost(1,"🚗","ગાડી","એ પણ ગઈ!"),"U"),(B(34.65),lost(2,"📱","iPhone X","એ પણ!"),"pop")])
    def rcp(im,d):
        x,y,w,h=560,120,800,850;im.alpha_composite(shadowed(w,h,30,4),(x-30,y-30));d=ImageDraw.Draw(im);d.rectangle((x,y,x+w,y+h),fill="white")
        for i in range(20): d.polygon([(x+i*40,y+h),(x+i*40+20,y+h+22),(x+i*40+40,y+h)],fill="white")
        d.text((x+w/2,y+85),"રસીદ",font=F(110),fill=DK,anchor="mm")
        for q in(160,): 
            for i in range(26): d.line((x+40+i*28,y+q,x+56+i*28,y+q),fill=(170,170,176),width=4)
    def rrow(i,a,ok):
        def f(im,d): y=375+i*165;d.text((620,y),a,font=F(78),fill=DK if not ok else RED,anchor="lm");(tick if ok else cross)(d,1270,y)
        return layer(f)
    RCP=Build(DB,[(B(35.98),layer(rcp),"U"),(B(36.6),rrow(0,"કેસ",0),"L"),(B(37.3),rrow(1,"રસીદ",0),"L"),(B(38.1),rrow(2,"સેટલમેન્ટ",1),"pop"),(B(38.5),layer(lambda im,d:d.text((960,900),"કટાક્ષ ગ્રાફિક",font=F(36,0),fill=GR,anchor="mm")),"")])
    def tcard(i,dt,am,a,b,src):
        def f(im,d):
            x=110+i*870;y=270;d=box(im,x,y,830,620,0);d.rounded_rectangle((x,y,x+830,y+110),22,fill=(20,40,120) if i==0 else RED);d.rectangle((x,y+80,x+830,y+110),fill=(20,40,120) if i==0 else RED);d.text((x+415,y+56),dt,font=F(62),fill="white",anchor="mm")
            d.text((x+415,y+235),am,font=F(150),fill=RED,anchor="mm");d.text((x+415,y+385),a,font=fitf(a,64,770),fill=DK,anchor="mm");d.text((x+415,y+475),b,font=fitf(b,48,770,0),fill=GR,anchor="mm");d.text((x+415,y+568),src,font=fitf(src,32,770,0),fill=GR,anchor="mm")
        return layer(f)
    TML=Build(WB,[(B(44.1),layer(lambda im,d:d.text((800,140),"આજી ડેમ પોલીસ સ્ટેશન, ACBના ચોપડે",font=fitf("આજી ડેમ પોલીસ સ્ટેશન, ACBના ચોપડે",80,1420),fill=DK,anchor="mm")),"U"),(B(45.3),tcard(0,"20 સપ્ટેમ્બર","₹10,000","ASI અને GRD જવાન ઝડપાયા","આજી ડેમ પોલીસ ચોકી","સ્ત્રોત: ACB, દેશગુજરાત"),"L"),(B(49.1),tcard(1,"23 ડિસેમ્બર","₹5,00,000","વચેટિયો ઝડપાયો","પોલીસકર્મી વતી લેવાનો આરોપ","સ્ત્રોત: ACB, દેશગુજરાત"),"R")])
    # balance: 500 vs 70,000
    HSB=Build(WB,[(B(56.5),layer(lambda im,d:name(im,330,70,1000,"હર્ષ સંઘવી","નાયબ મુખ્યમંત્રી, ગુજરાત")),"L"),(B(58.5),layer(lambda im,d:d.text((830,300),"9 ડિસેમ્બર 2026, કરાઈ પોલીસ એકેડેમી",font=F(44,0),fill=GR,anchor="mm")),"U"),(B(63.0),layer(lambda im,d:(d.text((960,975),"એ ગંભીર, તો આ કેટલું ગંભીર?",font=F(72),fill=RED,anchor="mm"))),"U")])
    def pan(a,b,z,c):
        im=shadowed(430,190,30,22);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,460,220),22,fill="white",outline=c,width=6);d.text((245,100),a,font=F(z),fill=c,anchor="mm");d.text((245,182),b,font=F(38,0),fill=GR,anchor="mm");return np.array(im)
    PA,PB_=pan("₹500","લાંચ પણ ગંભીર",92,(20,40,120)),pan("₹70,000","આક્ષેપની રકમ",92,RED)
    def scale(t):
        fr=HSB.frame(t);t1,t2=B(60.4),B(63.4)
        if t<t1: 
            return fr
        a=0
        a-=.10*ease((t-t1)/.5)
        if t>t2: q=t-t2;a+=.34*(1-math.exp(-5*q)*math.cos(9*q))
        px,py,L=960,480,520;cv2.rectangle(fr,(px-12,py),(px+12,900),(70,64,60),-1);cv2.ellipse(fr,(px,905),(170,26),0,180,360,(70,64,60),-1,cv2.LINE_AA)
        P=[(px-L*math.cos(a),py-L*math.sin(a)),(px+L*math.cos(a),py+L*math.sin(a))]
        cv2.line(fr,tuple(map(int,P[0])),tuple(map(int,P[1])),(70,64,60),18,cv2.LINE_AA);cv2.circle(fr,(px,py),26,(28,14,190),-1,cv2.LINE_AA)
        for (x,y),im,tt in((P[0],PA,t1),(P[1],PB_,t2)):
            if t<tt: continue
            u=ease((t-tt)/.3)
            for s in(-150,150): cv2.line(fr,(int(x),int(y)),(int(x+s),int(y+130)),(120,114,110),4,cv2.LINE_AA)
            T.blit(fr,im,x-245,y+95-(1-u)*160,u)
        return fr
    A_=R+"assets/people/";cm=Image.open(A_+"bhupendra_patel_cm_remote_cutout.png").convert("RGBA");cm=cm.resize((int(cm.width*745/cm.height),745),Image.LANCZOS)
    def cmn(im,d): name(im,90,120,900,"ભૂપેન્દ્ર પટેલ","મુખ્યમંત્રી, ગુજરાત")
    def cmr(im,d):
        d=box(im,90,400,900,470,0);d.text((540,465),"“ઝીરો ટોલરન્સ” એક્સપ્રેસ",font=fitf("“ઝીરો ટોલરન્સ” એક્સપ્રેસ",62,840),fill=RED,anchor="mm");d.line((150,690,930,690),fill=(75,75,82),width=46)
        for x in range(160,920,70): d.line((x,690,x+36,690),fill="white",width=5)
        d.text((140,770),"ભાષણ",font=F(48),fill=DK,anchor="lm");d.text((940,770),"આજી ડેમ",font=F(48),fill=DK,anchor="rm");em(im,"🎤",84,185,600);em(im,"🏢",96,890,592);d.text((540,835),"કટાક્ષ ગ્રાફિક",font=F(30,0),fill=GR,anchor="mm")
    def cms(im,d): s="હજી રસ્તામાં છે!";f=F(50);w=tl(s,f)+50;d.rounded_rectangle((540-w/2,725,540+w/2,803),14,fill=RED);d.text((540,766),s,font=f,fill="white",anchor="mm")
    CMB=Build(WB,[(B(66.05),layer(lambda im,d:im.alpha_composite(cm,(1905-cm.width,H-T.bh-745))),"R"),(B(66.3),layer(cmn),"L"),(B(67.9),layer(cmr),"U"),(B(70.9),layer(cms),"pop")]);BUS=np.array(emoji("🚌",104))[:,::-1]
    def cmf(t):
        fr=CMB.frame(t);a=B(68.4)
        if t>a: p=1-math.exp(-1.1*(t-a));T.blit(fr,BUS,230+270*p,592+3*math.sin(t*20)*(p<.9),ease((t-a)/.3))
        return fr
    c_=Image.open(A_+"brajesh_kumar_jha_rajkot_cp_cutout.png").convert("RGBA").crop((60,0,1126,1010));a_=np.array(c_);al=np.clip((a_[...,3].astype(np.float32)-110)/110,0,1);yy,xx=np.mgrid[:al.shape[0],:al.shape[1]];al[(xx<130)&(yy<700)]*=0;a_[...,3]=(al*255).astype(np.uint8);cp=Image.fromarray(a_);cpS=cp.resize((int(1066*.92),int(1010*.92)),Image.LANCZOS)
    def crow(i,e,a,ok):
        def f(im,d): y=500+i*122;d=box(im,980,y,880,108,0);em(im,e,72,1040,y+54);d.text((1100,y+56),a,font=fitf(a,58,600),fill=DK if ok else RED,anchor="lm");tick(d,1790,y+54,.72) if ok else cross(d,1790,y+54,40)
        return layer(f)
    CPB=Build(WB,[(B(72.0),layer(lambda im,d:im.alpha_composite(cpS,(0,H-T.bh-cpS.height+8))),"L"),(B(72.4),layer(lambda im,d:name(im,980,285,880,"બ્રજેશકુમાર ઝા","પોલીસ કમિશનર, રાજકોટ શહેર","સીધી માંગ")),"R"),(B(74.35),crow(0,"📹","CCTV તપાસો",1),"R"),(B(75.5),crow(1,"🔍","નિષ્પક્ષ તપાસ",1),"R"),(B(78.3),crow(2,"⚖️","કડકમાં કડક પગલાં",1),"R"),(B(79.75),crow(3,"📦","ખાલી બદલી",0),"pop")])
    def nrow(y,e,a,b,ok):
        def f(im,d):
            d=box(im,230,y,1460,215);em(im,e,140,350,y+107);d.text((490,y+70),a,font=F(54,0),fill=GR,anchor="lm");d.text((490,y+150),b,font=fitf(b,78,960),fill=DK if ok else RED,anchor="lm");tick(d,1580,y+107) if ok else d.text((1580,y+110),"?",font=F(180),fill=RED,anchor="mm")
        return layer(f)
    NTB=Build(WB,[(B(81.05),layer(lambda im,d:name(im,330,110,1100,"ધારાસભ્યો અને સાંસદ, રાજકોટ","સત્તાપક્ષ હોય કે વિપક્ષ")),"L"),(B(84.8),nrow(390,"🗳️","મત માંગવા","ઘરે ઘરે આવો છો!",1),"L"),(B(86.5),nrow(645,"⚖️","ન્યાય માંગતા યુવકના ઘરનું","સરનામું જોઈએ છે?",0),"R")])
    S2=Build(None,[(B(89.5),rc(290,240,"રક્ષક સામે જ આક્ષેપ!","તો સામાન્ય માણસ...",90,54),"R"),(B(91.6),ri(570,"📝","ફરિયાદ ક્યાં કરવી?","જાય તો જાય ક્યાં?",c=RED),"R"),(B(93.55),ri(790,"💬","કોમેન્ટમાં લખજો","તમને શું લાગે છે?"),"pop")])
    def dsc(im,d):
        d=box(im,260,300,1400,430);em(im,"⚠️",120,960,375);d.text((968,500),"આક્ષેપની પુષ્ટિ થઈ નથી",font=F(100),fill=RED,anchor="mm");d.text((968,630),"ભારત સેતુ આ વિડિયો કે આક્ષેપની પુષ્ટિ કરતું નથી",font=fitf("ભારત સેતુ આ વિડિયો કે આક્ષેપની પુષ્ટિ કરતું નથી",54,1300,0),fill=DK,anchor="mm")
    DSC=Build(WB,[(B(94.6),layer(dsc),"U")])
    gfx.MapScene.PIN=(584,601);ms=MapScene(T)
    # full photos with slow push
    def photo(im):
        r=im.shape[1]/im.shape[0]
        if r>1.6: return cover(im,2112,1188)
        b=cv2.resize(cv2.GaussianBlur(cover(im,264,148),(0,0),5),(2112,1188),interpolation=cv2.INTER_CUBIC);b=(b*.6).astype(np.uint8);h=1010;q=cover(im,int(h*r),h);x=(2112-q.shape[1])//2;y=70;cv2.rectangle(b,(x-10,y-10),(x+q.shape[1]+10,y+h+10),(255,255,255),-1);b[y:y+h,x:x+q.shape[1]]=q;return b
    PHO={"SIGN":photo(SIGN),"CHO":photo(CHO[:300])}
    def ph(n,t,t0,t1,rev=0):
        u=min(1,max(0,(t-t0)/(t1-t0)));u=1-u if rev else u;z=.911+.03*u;M=np.float32([[z,0,960-1056*z],[0,z,540-594*z]]);return cv2.warpAffine(PHO[n],M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    G_={"SHP":SHP,"LST":LST,"RCP":RCP,"TML":TML,"CPB":CPB,"NTB":NTB,"DSC":DSC};SP={"HK":HK,"S1":S1,"BT1":BT1,"BT2":BT2,"S2":S2}
    SA=[("SIGN",0,2.43),("HK",2.43,6.6,46.0),("CHO",6.6,AL)]
    SC=[("MAP",0,B(10.1)),("SIGN",B(10.1),B(12.05)),("SHP",B(12.05),B(15.6)),("S1",B(15.6),B(22.55),4.0),("CHO",B(22.55),J1),("BT1",J1,K1-G,b1[0]),("NUM",K1-G,B(28.25)),("SIGN",B(28.25),B(31.05)),("LST",B(31.05),J2),("BT2",J2,K2-G,b2[0]),("RCP",K2-G,B(39.45)),("SIGN",B(39.45),B(41.4)),("CHO",B(41.4),B(44.05)),("TML",B(44.05),B(56.45)),("SCL",B(56.45),B(66.0)),("CMB",B(66.0),B(71.98)),("CPB",B(71.98),B(80.98)),("NTB",B(80.98),B(89.45)),("S2",B(89.45),B(94.55),121.0),("DSC",B(94.55),B(97.9)),("CHO",B(97.9),B(100.35)),("SIGN",B(100.35),END)]
D=lambda a,b,*r:(B(a),B(b),C(*r))
LA=[(0,1.2,C("પોલીસ સ્ટેશન?",[("આજી ડેમ, ",1),("રાજકોટ",0)])),(1.25,2.43,C("સેટલમેન્ટની દુકાન?",[("યુવકના ",0),("આક્ષેપથી સવાલ",1)])),(6.65,AL+1,C("પૂરો અહેવાલ",[("જવાબ માટે ",0),("જુઓ",1)]))]
LC=[] if V else [D(8.5,10.05,"આજી ડેમ",[("જિલ્લો ",0),("રાજકોટ",1)]),D(10.2,12.0,"બોર્ડ પર તો પોલીસ!",[("પણ ",0),("અંદર શું?",1)]),(B(22.8),B(24.0),C("કેસ નહીં કરવાનો?",[("તો ",0),("બદલામાં શું?",1)])),(B(24.05),J1-.05,C("વાત સેટલમેન્ટ પર!",[("યુવકનો ",0),("આક્ષેપ",1)])),D(28.4,31.0,"ભાવેશ ગઢવી સામે આક્ષેપ",[("નામ યુવકે લીધું, ",0),("સાબિત થયું નથી",1)]),D(39.55,41.35,"આક્ષેપ સાબિત નથી",[("તપાસ ",0),("થવી જરૂરી",1)]),D(41.5,44.0,"નામ પહેલી વાર નથી!",[("આ જ પોલીસ સ્ટેશન, ",0),("ફરી ચર્ચામાં",1)]),D(98.0,100.3,"પોલીસનો પક્ષ?",[("મળશે તો ",0),("એ પણ બતાવીશું",1)])]
RP=np.array(rep(1.0));RT=B(100.4)
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/BharatSetu_Logo_MerryChristmas_SantaHat.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((600,480),Image.LANCZOS)
    y=34;e.paste(L,((W-L.width)//2,y),L);y+=L.height+45;d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=105
    f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=120;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=68;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm")
    d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
def raw(s,f,t,i=0):
    n,t0,t1=s[:3]
    if n=="MAP": return ms.frame(t,t0,t1)
    if n in PHO: return ph(n,t,t0,t1,i%2)
    if n=="NUM": return num(t)
    if n=="SCL": return scale(t)
    if n=="CMB": return cmf(t)
    if n in G_: return G_[n].frame(t)
    return SP[n].frame(t,split(f,1.02+.08*min(1,(t-t0)/(t1-t0))))
def draw(fr,part,t,s):
    g=t if part=="A" else O+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,g)
    if s[0] in SP: T.blit(fr,CH,790,170)
    elif s[0] in PHO: T.watermark(fr,g)
    if s[0]=="SHP": T.blit(fr,KG,30,26)
    T.cards(fr,LA if part=="A" else LC,t)
    if part=="C" and t>=RT: i=ease((t-RT)/.35);T.blit(fr,RP,(W-RP.shape[1])//2-(1-i)*900,H-T.bh-RP.shape[0]-22,i)
def play(S,part,sink,f0=0,f1=10**9):
    i=0;prev=None
    for k,s in enumerate(S):
        n=int(round(s[2]*FPS))-i
        if i+n<=f0-1 or i>=f1: i+=n;prev=None;continue
        if prev is None and k: q=S[k-1];tq=(i-1)/FPS;prev=raw(q,list(frames("src.mp4",q[3]+tq-q[1],1))[-1] if q[0] in SP else None,tq,k-1);draw(prev,part,tq,q)
        it=frames("src.mp4",s[3],n) if s[0] in SP else (None for _ in range(n))
        for j,f in enumerate(it):
            t=i/FPS
            if f0<=i<f1 or j==n-1:
                fr=raw(s,f,t,k);draw(fr,part,t,s)
                if j==n-1: last=fr.copy()
                if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
                if f0<=i<f1: sink(fr)
            i+=1
        prev=last
def mixer(TOT):
    M=np.zeros((int(TOT*SR)+SR,2),np.float32)
    def put(x,t,g=1): i=int(max(0,t)*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    return M,put
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
def wavout(M,TOT,p): subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",p],input=M[:int(TOT*SR)].tobytes())
def venc(p): return subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","12M","-pix_fmt","yuv420p","-video_track_timescale","15360",p],stdin=subprocess.PIPE)
BAF="highpass=f=100,afftdn=nr=8:nf=-38,equalizer=f=3000:t=q:w=1.0:g=2,acompressor=threshold=-22dB:ratio=3:attack=8:release=150:makeup=2,loudnorm=I=-16:TP=-1.5"
if __name__=="__main__" and not V:
    a=sys.argv[1]
    if a=="st":
        o=[]
        for x in map(float,sys.argv[2:]):
            part,t=("A",x) if x<AL else ("C",x-O)
            if part=="C" and t>=END: o.append(cv2.resize(endcard(),(640,360)));continue
            S=SA if part=="A" else SC;k,s=[(k,s) for k,s in enumerate(S) if s[1]<=t<s[2]][0];f=list(frames("src.mp4",s[3]+t-s[1],1))[-1] if s[0] in SP else None;fr=raw(s,f,t,k);draw(fr,part,t,s);o.append(cv2.resize(fr,(640,360),interpolation=cv2.INTER_AREA))
        while len(o)%4: o.append(o[0]*0)
        cv2.imwrite("st.jpg",np.vstack([np.hstack(o[i:i+4]) for i in range(0,len(o),4)]))
    if a=="t": print("AL",AL,"O",O,"J1",O+J1,"K1",O+K1,"J2",O+J2,"K2",O+K2,"END",O+END,"TOT",TOT);[print(s[0],round(O+s[1],2)) for s in SC]
    if a=="snd":
        M,put=mixer(TOT);S=sfx();vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
        put(vs(0,7.93),0);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL)
        put(vs(V0,C1),O);put(fade(load("src.mp4",*b1,BAF),.03,.06),O+J1);put(vs(C1,C2),O+K1);put(fade(load("src.mp4",*b2,BAF),.03,.06),O+J2);put(vs(C2,VE),O+K2)
        put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
        put(fade(bed(AL,.05),.3,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O);put(S["stamp"],0,.9)
        for q,_,_ in LA[1:]: put(S["whoosh"],q);put(S["ding"],q+.28)
        for i,(q,_,_) in enumerate(LC): put(S["whoosh"],O+q);put(S["ding"],O+q+.28,.8)
        for o_,L in [(0,HK.L)]+[(O,b.L) for b in(SHP,S1,BT1,NMB,LST,BT2,RCP,TML,HSB,CMB,CPB,NTB,S2,DSC)]:
            for q,_,_,_,m in L:
                if m: g=.45 if L in(BT1.L,BT2.L) else 1;put(S["whoosh"],o_+q,.8*g);put(S["stamp" if m in("pop","R") else "ding"],o_+q+.2,.9*g)
        for n in range(8): put(S["ding"],O+B(26.5)+n*.14,.3)
        put(S["stamp"],O+B(27.7),1.3);put(S["stamp"],O+B(63.45),1.2);put(S["whoosh"],O+RT);put(S["ding"],O+RT+.3);wavout(M,TOT,"mix.wav")
    if a in("p1","p2","p3"):
        e=venc(a+".mp4");w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());mid=int(round(SC[9][1]*FPS))
        if a=="p1":
            play(SA,"A",w);nA=int(round(AL*FPS));nI=int(round(O*FPS))-nA
            e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop=30","-frames:v",str(nI),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w,0,mid)
        if a=="p2":
            play(SC,"C",w,mid);EC=endcard()
            for _ in range(int(5.3*FPS)): w(EC)
        e.stdin.close();e.wait()
