# Govind Guru Limdi ration dealers: recharge sums, scales proverb, song, talks failed, demands list
from rs import *
import rs
def _rc(d,k,im):
    RR(d,k,2,2,428,738,46,fill=(30,31,38));RR(d,k,20,20,410,720,32,fill="white");RR(d,k,20,20,410,110,32,fill=(16,66,140));d.rectangle((20*k,70*k,410*k,112*k),fill=(16,66,140));d.text((215*k,68*k),"ડિજિટલ રૂપિયો",font=F(46*k),fill="white",anchor="mm")
    EL(d,k,215,330,130,fill=(236,176,40),outline=(190,130,20),width=10*k);EL(d,k,215,330,104,outline=(255,224,130),width=6*k);d.text((215*k,336*k),"₹",font=F(150*k),fill=(120,76,10),anchor="mm")
    d.text((215*k,545*k),"CBDC",font=F(92*k),fill=RED,anchor="mm");d.text((215*k,640*k),"દબાણ બંધ!",font=F(56*k),fill=DK,anchor="mm")
def _rp(d,k,im,t="₹350"):
    RR(d,k,2,2,428,738,46,fill=(30,31,38));RR(d,k,20,20,410,720,32,fill="white");RR(d,k,20,20,410,110,32,fill=RED);d.rectangle((20*k,70*k,410*k,112*k),fill=RED);d.text((215*k,68*k),"રિચાર્જ",font=F(56*k),fill="white",anchor="mm")
    for i in range(5): RR(d,k,95+i*52,330-i*38,135+i*52,370,8,fill=(20,140,70))
    d.text((215*k,470*k),t,font=F(120*k),fill=DK,anchor="mm");d.text((215*k,590*k),"દર મહિને",font=F(62*k,0),fill=GR,anchor="mm")
RC,RP_=big(430,740,_rc),big(430,740,_rp);RQ=big(430,740,lambda d,k,im:_rp(d,k,im,"₹ ?"));S10=rs.sack(400,470,"")
_i=Image.fromarray(S10);_d=ImageDraw.Draw(_i);_d.text((200,250),"10",font=F(170),fill=(96,62,28),anchor="mm");_d.text((200,380),"કિલો",font=F(84),fill=(96,62,28),anchor="mm");S10=np.array(_i)
def pan(em,t,hot=0,w=640,h=470):
    im=shadowed(w,h,30,26);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),26,fill=RED if hot else "white");e=emoji(em,230);im.alpha_composite(e,(int(30+w/2-e.width/2),70));f=F(92)
    while tl(t,f)>w-50: f=F(f.size-2)
    d.text((30+w/2,30+h-92),t,font=f,fill="white" if hot else DK,anchor="mm");return np.array(im)
def beam():
    im=Image.new("RGBA",(1000,1000));d=ImageDraw.Draw(im);d.rounded_rectangle((60,488,940,512),12,fill=(70,72,84));d.ellipse((470,470,530,530),fill=RED);return np.array(im)
def tray(t,em,w=430):
    im=Image.new("RGBA",(w,470));d=ImageDraw.Draw(im);c=w//2;d.line((c,4,30,330),fill=(120,122,132),width=6);d.line((c,4,w-30,330),fill=(120,122,132),width=6);e=emoji(em,190);im.alpha_composite(e,(c-e.width//2,322-e.height));d.pieslice((10,230,w-10,430),0,180,fill=(70,72,84));f=F(58)
    while tl(t,f)>w-70: f=F(f.size-2)
    d.text((c,376),t,font=f,fill="white",anchor="mm");return np.array(im)
def dlist(items):
    out=[];w,rh,hh=1130,104,120;h=hh+rh*len(items)+20
    for k in range(len(items)+1):
        im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,30+w,30+hh),22,fill=RED);d.rectangle((30,90,30+w,30+hh),fill=RED);d.text((30+w/2,30+hh/2+3),"દુકાનદારોની માંગણીઓ",font=F(66),fill="white",anchor="mm")
        for i,t in enumerate(items):
            y=30+hh+12+i*rh+rh/2;hot=i==k-1
            if i<k: d.ellipse((60,y-32,124,y+32),fill=RED if hot else (120,122,130));d.text((92,y+3),str(i+1),font=F(44),fill="white",anchor="mm");d.text((156,y+4),t,font=F(60,0),fill=RED if hot else DK,anchor="lm")
            else: d.ellipse((60,y-32,124,y+32),outline=(210,211,216),width=4)
        out.append(np.array(im))
    return out
class Show3(Show):
    def __init__(s,T):
        super().__init__(T);s.dl=dlist(["ક્વિન્ટલે ₹300 કમિશન","મહિને ઓછામાં ઓછા ₹30,000","97 ટકાની શરત હટાવો","વૃદ્ધ, બીમારને સહાયક રાખવા દો","વજનમાં પડતી ઘટ મંજૂર કરો"]);s.de=[E_(c,330) for c in("💰","👛","📋","👴","⚖️")]
        s.c31=cal("ડિસેમ્બર","31","છેલ્લી તારીખ");s.c1=cal("જાન્યુઆરી","1","અસહકાર!")
        s.k35=lab("₹35",330,RED);s.kk=lab("એક કિલોએ, ખાલી રિચાર્જના!",96,DK);s.dv=lab("₹350 ÷ 10 કિલો",120,DK);s.ph=lab("ફોનનો ખર્ચ તો હજી બાકી!",92,RED);s.src2=lab("હિસાબ: દુકાનદારે આપેલા આંકડા પરથી",38,GR,0,3)
        s.vs=lab("સામે",80,GR);s.bm=beam();s.tr=[tray("સોનું","💍"),tray("ઘડામણ","🔨"),tray("અનાજ","🌾"),tray("રિચાર્જ","📱")]
        s.sp=[pan("📱","પહેલાં રિચાર્જ",1),pan("🌾","પછી અનાજ"),pan("🍽️","થાળી ખાલી"),pan("📶","ટાવર ફુલ",1)];s.nt=[E_(c,110) for c in "🎵🎶"]
        s.ly=[lab(t,104,RED,1,9) for t in("પહેલાં કરાવો રિચાર્જ રે,","પછી મળશે અનાજ રે!","થાળી ખાલી, ટાવર ફુલ રે,","વાહ રે ડિજિટલ, તારાં મૂલ રે!")]
        s.d11=pill("11 ડિસેમ્બર 2026: મુખ્યમંત્રીને આવેદન",52);s.hs=E_("🤝",430);s.nx=lab("સહમતિ ન થઈ!",150,RED);s.ch0=lab("સરકારે ચર્ચા માટે બોલાવ્યા",84,DK);s.src=lab("સંદર્ભ: સંદેશ",38,GR,0,3)
        s.n17=[lab(f"{n:,}",300,RED) for n in range(0,17001,1000)];s.nt17=lab("દુકાનદારો રાહ જુએ છે",100,DK);s.sh=E_("🏪",120);s.r=pill("રમણભાઈ સોલંકી",62);s.r2=pill("અન્ન અને નાગરિક પુરવઠા મંત્રી",46);s.sq=lab("સીધો સવાલ!",140,RED);s.qm=lab("?",420,RED)
        s.pw=pan("🌾","અનાજ?",0,700,520);s.po=pan("🔢","કે OTP?",1,700,520);s.hq=lab("પહેલી તારીખે ગરીબની થાળીમાં શું?",80,DK)
    def get(s,u,ts):
        """hook: sack locked behind phone and recharge"""
        fr=s.bg.copy();V=s.T.V;P=[(540,650),(320,1150),(780,1150)] if V else [(360,560),(900,590),(1400,590)]
        s.c(fr,S10,*P[0],(.85 if V else .9)*ease(u/.25));
        for t,im,p in((ts[0],PHONE0,P[1]),(ts[1],RQ,P[2])):
            k=ease((u-t)/.22)
            if u>t: s.c(fr,im,p[0],p[1],(.72 if V else .82)*(1.5-.5*k),k)
        return fr
    def dem(s,u,ts):
        fr=s.bg.copy();k=sum(u>=t for t in ts);s.c(fr,s.dl[k],1070,570,1,ease(u/.3))
        if k: v=u-ts[k-1];s.c(fr,s.de[k-1],260,560,ease(v/.25)*(1+.04*np.sin(v*6)))
        return fr
    def d31(s,u,t2):
        fr=s.bg.copy();s.c(fr,s.c31,520,480,ease(u/.3))
        if u>t2-.15: s.c(fr,s.arr,960,480,1,ease((u-t2+.15)/.2))
        if u>t2: k=ease((u-t2)/.25);s.c(fr,s.c1,1400,480,1.5-.5*k,k)
        return fr
    def coin(s,u):
        fr=s.bg.copy();s.c(fr,RC,560,500,1.05*ease(u/.3));s.c(fr,s.arr,980,500,1,ease((u-.9)/.3))
        for i in range(3): s.c(fr,SK[i],1210+i*225,500,1.02*ease((u-1.1-i*.12)/.3))
        return fr
    def math(s,u,t):
        fr=s.bg.copy()
        if u<t[1]:
            s.c(fr,S10,520,500,1.2*ease(u/.25));s.c(fr,s.vs,960,480,1,ease((u-t[0]+.2)/.2));k=ease((u-t[0])/.25)
            if u>t[0]: s.c(fr,RP_,1400,500,1.5-.5*k,k)
        else:
            v=u-t[1];s.c(fr,s.dv,960,190,1,ease(v/.25));k=ease((u-t[2])/.22)
            if u>t[2]: s.c(fr,s.k35,960,480,(1.8-.8*k)*(1+.02*np.sin(u*7)),k)
            s.c(fr,s.kk,960,725,1,ease((u-t[2]-.35)/.25));s.c(fr,s.ph,960,880,1,ease((u-t[3])/.25))
            s.c(fr,s.src2,1560,975,1,ease(v/.3))
        return fr
    def scale(s,u,t2,ta,tb):
        fr=s.bg.copy();ph=u>=t2;v=u-(t2 if ph else 0);tt=(tb if ph else ta);p=min(1,max(0,(u-tt)/.6));a=14*(p*p*(3-2*p))+(2*np.exp(-(u-tt-.6)*3)*np.sin((u-tt-.6)*9) if u>tt+.6 else 0)
        cv2.rectangle(fr,(948,190),(972,960),(84,72,70),-1);cv2.ellipse(fr,(960,975),(230,34),0,180,360,(84,72,70),-1,cv2.LINE_AA)
        M=cv2.getRotationMatrix2D((500,500),-a,1);b=cv2.warpAffine(s.bm,M,(1000,1000),flags=cv2.INTER_LINEAR);r=np.deg2rad(a);dx,dy=430*np.cos(r),430*np.sin(r)
        for i,sg in((0,-1),(1,1)): s.c(fr,s.tr[i+2*ph],960+sg*dx,210+sg*dy+235,1,ease(v/.25))
        s.c(fr,b,960,210);return fr
    def song(s,u,ts):
        fr=s.bg.copy();b=1+.03*abs(np.sin(u*np.pi/.6175))
        for j in range(6): ph=(u*.4+j*.17)%1;s.c(fr,s.nt[j%2],150+j*325+30*np.sin(u*3+j),900-ph*860,1,np.sin(ph*np.pi)*.8)
        i=sum(u>=t for t in ts)-1;i=max(i,0);g=2 if i>=2 else 0;t0=ts[g]
        s.c(fr,s.sp[g],520,450+10*np.sin(u*5),ease((u-t0)/.3)*b);tb=ts[1] if g==0 else ts[2]+1.0
        s.c(fr,s.sp[g+1],1300,450-10*np.sin(u*5),ease((u-tb)/.3)*b);k=ease((u-ts[i])/.25);s.c(fr,s.ly[i],960,860,(1.25-.25*k),k);return fr
    def cm_(s,u,dur):
        T=s.T;fr=T.fit(SW,.5,.42,1.02+.05*u/dur);s.c(fr,CM,360-460*(1-ease(u/.45)),660,1.);x=(u-.5)/1.4
        if x>0: x=min(1,x);x=x*x*(3-2*x);s.c(fr,ENV,1650-1080*x,420+260*x-170*np.sin(np.pi*x),1.1-.45*x)
        s.c(fr,s.d11,1150,930,1,ease((u-.2)/.3));return fr
    def talk(s,u,t2):
        fr=s.bg.copy();s.c(fr,s.ch0,960,200,1,ease(u/.3));s.c(fr,s.hs,960,510,ease((u-.2)/.3)*(1+.02*np.sin(u*6)))
        if u>t2: k=ease((u-t2)/.2);cv2.line(fr,(720,330),(int(720+480*k),int(330+360*k)),(28,14,178),30,cv2.LINE_AA);s.c(fr,s.nx,960,830,1.6-.6*k,k)
        s.c(fr,s.src,1700,975,1,ease(u/.3));return fr
    def k17(s,u,dur):
        fr=s.bg.copy();n=min(17,int(u/.9*17));s.c(fr,s.n17[n],960,360,1+(.02*np.sin(u*7) if n==17 else 0))
        for i in range(17): s.c(fr,s.sh,200+i*95,640,ease((u-i*.05)/.2)*.8)
        s.c(fr,s.nt17,960,830,1,ease((u-.9)/.3));return fr
    def min_(s,u,t2):
        fr=s.bg.copy();s.c(fr,MN,540-660*(1-ease(u/.45)),560);s.c(fr,s.r,540,850,1,ease((u-.5)/.3));s.c(fr,s.r2,540,950,1,ease((u-.7)/.3));s.c(fr,s.qm,1340,400,ease((u-.6)/.4)*(1+.03*np.sin(u*5)))
        if u>t2: k=ease((u-t2)/.2);s.c(fr,s.sq,1340,770,1.6-.6*k,k)
        return fr
    def otp(s,u,ta,tb):
        fr=s.bg.copy();s.c(fr,s.hq,960,160,1,ease(u/.3));s.c(fr,s.pw,540,570,ease((u-ta)/.3)*(1+.02*np.sin(u*6)))
        if u>tb: k=ease((u-tb)/.22);s.c(fr,s.po,1380,570,1.5-.5*k,k)
        return fr
def _p0(d,k,im):
    RR(d,k,2,2,428,738,46,fill=(30,31,38));RR(d,k,20,20,410,720,32,fill="white");RR(d,k,20,20,410,110,32,fill=(16,66,140));d.rectangle((20*k,70*k,410*k,112*k),fill=(16,66,140));d.text((215*k,68*k),"સ્માર્ટફોન",font=F(54*k),fill="white",anchor="mm");d.text((215*k,380*k),"?",font=F(300*k),fill=(16,66,140),anchor="mm");d.text((215*k,620*k),"પહેલાં આ લાવો",font=F(48*k,0),fill=DK,anchor="mm")
PHONE0=big(430,740,_p0)
