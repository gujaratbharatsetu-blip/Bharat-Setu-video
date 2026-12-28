# ration story graphics: shop shutter with padlock, slow server and queue, letter to Gandhinagar, 1.50 to 3, 15 days against 13 months, mango seed
from gfx import *
def big(w,h,fn,k=2):
    im=Image.new("RGBA",(w*k,h*k));fn(ImageDraw.Draw(im),k,im);return np.array(im.resize((w,h),Image.LANCZOS))
def RR(d,k,x0,y0,x1,y1,r,**a): d.rounded_rectangle((x0*k,y0*k,x1*k,y1*k),r*k,**a)
def EL(d,k,cx,cy,r,**a): d.ellipse(((cx-r)*k,(cy-r)*k,(cx+r)*k,(cy+r)*k),**a)
E_=lambda c,s:np.array(emoji(c,s))
def _shop(d,k,im):
    RR(d,k,10,150,890,760,8,fill=(236,214,176),outline=(150,120,84),width=6*k);RR(d,k,70,210,830,756,4,fill=(74,60,52))
    for y in(380,560): d.rectangle((90*k,y*k,810*k,(y+14)*k),fill=(150,108,66))
    RR(d,k,0,20,900,170,14,fill=(16,66,140));d.text((450*k,74*k),"સસ્તા અનાજની દુકાન",font=F(74*k),fill="white",anchor="mm");d.text((450*k,140*k),"ઘઉં, ચોખા, ખાંડ",font=F(34*k,0),fill=(255,224,110),anchor="mm")
def sack(w,h,t):
    def f(d,k,im):
        d.polygon([(w*.3*k,34*k),(w*.7*k,34*k),(w*.8*k,4*k),(w*.2*k,4*k)],fill=(196,154,96));RR(d,k,4,30,w-4,h-4,44,fill=(214,176,118),outline=(150,112,62),width=5*k);d.line((w*.27*k,38*k,w*.73*k,38*k),fill=(178,14,28),width=9*k);d.text((w/2*k,h*.58*k),t,font=F(int(w*.27)*k),fill=(96,62,28),anchor="mm")
    return big(w,h,f)
def _shut(d,k,im):
    d.rectangle((0,0,760*k,546*k),fill=(150,156,168))
    for y in range(0,546,26): d.rectangle((0,y*k,760*k,(y+5)*k),fill=(110,116,130));d.rectangle((0,(y+5)*k,760*k,(y+9)*k),fill=(188,194,204))
    d.rectangle((0,520*k,760*k,546*k),fill=(84,90,104))
def _phone(d,k,im): RR(d,k,2,2,428,738,46,fill=(30,31,38));RR(d,k,20,20,410,720,32,fill="white");RR(d,k,20,20,410,110,32,fill=(16,66,140));d.rectangle((20*k,70*k,410*k,112*k),fill=(16,66,140));d.text((215*k,68*k),"ડિજિટલ કૂપન",font=F(50*k),fill="white",anchor="mm");d.text((215*k,560*k),"રાહ જુઓ...",font=F(62*k),fill=DK,anchor="mm")
def lab(t,z,c,b=1,sw=6):
    f=F(z,b);im=Image.new("RGBA",(int(tl(t,f))+50,int(z*1.9)));ImageDraw.Draw(im).text((im.width/2,im.height/2),t,font=f,fill=c,anchor="mm",stroke_width=sw,stroke_fill="white");return np.array(im)
def pill(t,z=42):
    f=F(z,0);w=int(tl(t,f))+56;im=shadowed(w,74,14,12);d=ImageDraw.Draw(im);d.rounded_rectangle((14,14,14+w,88),12,fill="white");d.rounded_rectangle((14,14,26,88),6,fill=RED);d.text((20+w/2,53),t,font=f,fill=DK,anchor="mm");return np.array(im)
def cal(top,s,sub,w=520,h=480):
    im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),24,fill="white");d.rounded_rectangle((30,30,30+w,160),24,fill=RED);d.rectangle((30,130,30+w,160),fill=RED);d.text((30+w/2,98),top,font=F(66),fill="white",anchor="mm")
    for x in(130,w-70): d.rounded_rectangle((x-10,8,x+10,66),9,fill=DK)
    d.text((30+w/2,300),s,font=F(220),fill=DK,anchor="mm");d.text((30+w/2,452),sub,font=F(62,0),fill=RED,anchor="mm");return np.array(im)
SHOP,SHUT,PHONE=big(900,770,_shop),big(760,546,_shut),big(430,740,_phone);SK=[sack(210,250,"ઘઉં"),sack(210,250,"ચોખા"),sack(200,230,"ખાંડ")]
LOCK,ENV,THUMB,SEED,SPR,TREE=E_("🔒",250),E_("✉️",230),E_("👍",120),E_("🥭",240),E_("🌱",270),E_("🌳",520)
PP=[E_(c,190) for c in("🧍‍♂️","🧍‍♀️","🧍","🧍‍♂️","🧍‍♀️","🧍","🧍‍♂️","🧍‍♀️")]
PL_=E_("🍽️",560)
SW=cv2.imread("/home/claude/repo/assets/places/gandhinagar/swarnim_sankul_1.jpg")
def rgba(p,h):
    i=Image.open(p).convert("RGBA");i=i.crop(i.getchannel("A").point(lambda v:255*(v>40)).getbbox());i=i.resize((int(i.width*h/i.height),h),Image.LANCZOS);A=i.getchannel("A");q=Image.new("L",(i.width+40,i.height+40));q.paste(A,(20,20));g=np.array(q.filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.GaussianBlur(1.5)));o=Image.fromarray(np.dstack([np.full(g.shape+(3,),255,np.uint8),g]));o.alpha_composite(i,(20,20));return np.array(o)
CM=rgba("/home/claude/repo/assets/people/bhupendra_patel_cm_cutout.png",720);MN=rgba("/home/claude/repo/assets/people/ramanbhai_solanki_minister_cutout.png",700)
class Show:
    def __init__(s,T):
        s.T=T;y=np.linspace(252,222,T.H)[:,None,None];s.bg=np.broadcast_to(y,(T.H,T.W,3)).astype(np.uint8).copy()
        s.r1,s.r2=lab("₹1.50",230,DK),lab("₹3",330,RED);s.k1,s.k2=lab("ત્યારે, કિલોએ",64,GR),lab("સ્વીકારેલી વાત",64,RED);s.eq=lab("₹3 × 100 કિલો = ₹300 ક્વિન્ટલે",96,RED)
        s.q=lab("?",420,RED);a_=np.zeros((120,300,4),np.uint8);cv2.arrowedLine(a_,(12,60),(280,60),(28,14,178,255),22,cv2.LINE_AA,tipLength=.28);s.arr=a_[...,[2,1,0,3]];s.c15=cal("કહ્યું હતું","15","દિવસ");s.cm=[cal("વીતી ગયા",str(i),"મહિના") for i in range(1,14)]
        s.nm=pill("ભૂપેન્દ્ર પટેલ, મુખ્યમંત્રી");s.nn=pill("રમણભાઈ સોલંકી, પુરવઠા મંત્રી");s.w=lab("30 મિનિટ?",96,RED);s.d15=lab("15 દિવસ",84,DK);s.go=lab("ગોટલો",70,DK);s.ch=lab("છોડ!",90,RED)
    def c(s,fr,im,cx,cy,k=1.,op=1.):
        if k<=.02: return
        if abs(k-1)>.004: im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_LINEAR)
        s.T.blit(fr,im,cx-im.shape[1]/2,cy-im.shape[0]/2,op)
    def shop(s,u,close=.5,hook=0):
        """shutter comes down at `close`, padlock lands .75 s later"""
        T=s.T;V=T.V;fr=s.bg.copy();k=1.06 if V else (.86 if hook else .92);cx,cy=(540,880) if V else (1000 if hook else 960,(395 if hook else 425));S=int
        s.c(fr,SHOP,cx,cy,k)
        for i,(x,y) in enumerate(((-250,232),(-20,232),(215,240))): s.c(fr,SK[i],cx+x*k,cy+y*k,k)
        p=min(1,max(0,(u-close)/.6));p=p*p
        if p>.02:
            h=max(4,int(546*k*p));q=cv2.resize(SHUT,(int(760*k),int(546*k)),interpolation=cv2.INTER_AREA)[-h:];T.blit(fr,q,cx-380*k,cy-175*k)
        a=(u-close-.7)/.18
        if a>0: a=min(1,a);s.c(fr,LOCK,cx,cy+110*k,(1.9-.9*a)*k*(1.25),a)
        return fr
    def server(s,u,verse=0,ph=0):
        fr=s.bg.copy();s.c(fr,PHONE,430,430,.98);n=12
        for i in range(n):
            a=2*np.pi*i/n;f=((i/n-u*1.1)%1);g=int(225-190*f);cv2.line(fr,(int(430+62*np.cos(a)),int(400+62*np.sin(a))),(int(430+112*np.cos(a)),int(400+112*np.sin(a))),(g,g,g) if f<.75 else (28,14,178),16,cv2.LINE_AA)
        if not verse: s.c(fr,s.w,430,668,.72,ease((u-3.)/.3))
        m=min(8,2+int(u*1.7)) if not verse else 8
        for i in range(m):
            q=ease((u-(i-2)/1.7)/.3) if not verse and i>=2 else 1;b=(6*np.sin(u*6+i)) if verse else 0;s.c(fr,PP[i],800+i*112+80*(1-q),290+b+(0 if i%2 else 14),1.35,q)
        for i in range(3): s.c(fr,SK[i],960+i*330,(610 if verse else 615)+(14*abs(np.sin(u*5+i)) if verse else 0)*-1,.95)
        return fr
    def letter(s,u,dur):
        T=s.T;fr=T.fit(SW,.5,.42,1.02+.05*u/dur);h=T.H
        if u<4.6: s.c(fr,CM,330-420*(1-ease(u/.45)),560,1.);s.c(fr,s.nm,335,770,1,ease((u-.3)/.3))
        else: o=ease((u-4.6)/.3);s.c(fr,CM,330-1000*o,560,1.)
        x=(u-4.5)/1.5
        if 0<x<1.05: x=min(1,x);x=x*x*(3-2*x);s.c(fr,ENV,1480+(955-1480)*x,330+270*x-170*np.sin(np.pi*x),1.1-.75*x)
        return fr
    def ask(s,u,dur):
        T=s.T;fr=T.fit(SW,.5,.42,1.07-.05*u/dur);i=ease(u/.45);s.c(fr,CM,330-420*(1-i),470,.92);s.c(fr,MN,1470+600*(1-i),550,.95);s.c(fr,s.nm,335,770,1,ease((u-.3)/.3));s.c(fr,s.nn,1470,775,1,ease((u-.3)/.3));return fr
    def plate(s,u,t2):
        fr=s.bg.copy();s.c(fr,PL_,960,400+6*np.sin(u*4),ease(u/.3));return fr
    def rate(s,u,t2,t3):
        fr=s.bg.copy();s.c(fr,s.r1,480,330,ease(u/.3));s.c(fr,s.k1.copy(),480,520,ease(u/.3))
        if u<t2: s.c(fr,s.q,1450,330,ease((u-.9)/.3)*(1+.05*np.sin(u*7)));s.c(fr,s.arr,985,330,1,ease((u-.7)/.3))
        if u>t2:
            v=u-t2;p=ease(v/.4);cv2.arrowedLine(fr,(850,330),(int(850+260*p),330),(28,14,178),22,cv2.LINE_AA,tipLength=.28);k=ease((v-.2)/.25);s.c(fr,s.r2,1450,320,(1.6-.6*k)*(1+.02*np.sin(v*8)),k);s.c(fr,s.k2,1450,530,1,ease((v-.4)/.3))
        s.c(fr,s.eq,960,745,1,ease((u-t3)/.3));return fr
    def days(s,u,t2):
        fr=s.bg.copy();s.c(fr,s.c15,600,400,ease(u/.3))
        if u>t2: v=u-t2;n=min(12,int((v/1.0)*12));s.c(fr,s.cm[n],1320,400,ease(v/.25)*(1+(.05*np.exp(-(v-1)*6)*np.sin((v-1)*40) if v>1 else 0)))
        return fr
    def mango(s,u,t1,t2):
        fr=s.bg.copy();cv2.rectangle(fr,(0,700),(s.T.W,s.T.H),(60,96,140),-1);cv2.rectangle(fr,(0,700),(s.T.W,716),(70,150,90),-1)
        if u<t1: s.c(fr,TREE,960,440+4*np.sin(u*3),ease(u/.3))
        else:
            v=u-t1;p=ease(v/.45);s.c(fr,SEED,960,240+(560-0)*p,1-.45*p);s.c(fr,s.go,1230,240,1,ease(v/.2)*(1-ease((v-.9)/.3)))
            if u>t2: k=ease((u-t2)/.7);s.c(fr,SPR,960,700-125*k*1.4,1.4*k);s.c(fr,s.ch,1270,560,1,ease((u-t2-.4)/.3))
            s.c(fr,s.d15,420,300,1,ease(v/.3))
        return fr
if __name__=="__main__":
    T=Theme(False,"લીમખેડા, જિ. દાહોદ");S=Show(T);o=[S.shop(.7),S.shop(2),S.server(4),S.server(2,1),S.letter(2,10),S.letter(5.3,10),S.rate(3,1,2),S.days(2.5,1),S.mango(1,2,3),S.mango(5,2,3),S.shop(2,hook=1)]
    o=[cv2.resize(x,(640,360),interpolation=cv2.INTER_AREA) for x in o]+[np.zeros((360,640,3),np.uint8)];cv2.imwrite("scs.jpg",np.vstack([np.hstack(o[i:i+3]) for i in range(0,12,3)]))
    import jb;T=Theme(True,"લીમખેડા");
