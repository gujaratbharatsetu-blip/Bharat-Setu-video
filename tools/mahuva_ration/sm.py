# Mahuva ration story scenes, on top of the shared ration scenes (sc.py)
from sc import *
import sc
def chana(es=230):
    def f(d,k,im):
        for x,y,r in((72,80,54),(160,74,56),(112,160,60)): d.polygon([((x-14)*k,(y-r+8)*k),((x+4)*k,(y-r-16)*k),((x+18)*k,(y-r+8)*k)],fill=(196,142,70));EL(d,k,x,y,r,fill=(224,176,104),outline=(170,118,52),width=5*k);d.arc(((x-r*.55)*k,(y-r*.7)*k,(x+r*.55)*k,(y+r*.6)*k),200,300,fill=(170,118,52),width=5*k)
    return Image.fromarray(big(es,es,f))
def pan(w,h,em,t,mark=None,es=230):
    im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),26,fill="white",outline=(222,223,228),width=3);e=chana() if em=="🫘" else emoji(em,es);im.alpha_composite(e,(int(30+w/2-e.width/2),70));f=F(76)
    while tl(t,f)>w-40: f=F(f.size-2)
    d.text((30+w/2,30+h-100),t,font=f,fill=DK,anchor="mm");return np.array(im)
def tick(ok,r=75):
    def f(d,k,im):
        d.ellipse((4*k,4*k,(2*r+4)*k,(2*r+4)*k),fill=(20,140,70) if ok else RED,outline="white",width=7*k);c=r+4
        if ok: d.line([((c-.45*r)*k,c*k),((c-.1*r)*k,(c+.38*r)*k),((c+.5*r)*k,(c-.38*r)*k)],fill="white",width=20*k,joint="curve")
        else: o=.38*r;d.line(((c-o)*k,(c-o)*k,(c+o)*k,(c+o)*k),fill="white",width=20*k);d.line(((c-o)*k,(c+o)*k,(c+o)*k,(c-o)*k),fill="white",width=20*k)
    return big(2*r+8,2*r+8,f)
def _rc(d,k,im):
    RR(d,k,2,2,428,738,46,fill=(30,31,38));RR(d,k,20,20,410,720,32,fill="white");RR(d,k,20,20,410,110,32,fill=(16,66,140));d.rectangle((20*k,70*k,410*k,112*k),fill=(16,66,140));d.text((215*k,68*k),"ડિજિટલ રૂપિયો",font=F(46)*1 if 0 else F(46*k),fill="white",anchor="mm")
    EL(d,k,215,330,130,fill=(236,176,40),outline=(190,130,20),width=10*k);EL(d,k,215,330,104,outline=(255,224,130),width=6*k);d.text((215*k,336*k),"₹",font=F(150*k),fill=(120,76,10),anchor="mm")
    d.text((215*k,545*k),"CBDC",font=F(92*k),fill=RED,anchor="mm");d.text((215*k,640*k),"ફરજિયાત?",font=F(56*k),fill=DK,anchor="mm")
RC=big(430,740,_rc);OK,NO=tick(1),tick(0);NB=rgba(R+"assets/people/nimuben_bambhaniya_mos_cutout.png",730);PAR=E_("🏛️",330);FP=E_("👆",250);WH=E_("🌾",250);MSG=E_("💬",250)
class Show2(Show):
    def __init__(s,T):
        super().__init__(T);s.days3=[cal("ડિસેમ્બર",x,"2026") for x in("29","30","31")];s.tr=[pan(480,500,"🦷","દાંત"),pan(480,500,"🫘","ચણા"),pan(480,500,"📱","રિચાર્જ")]
        s.c31=cal("ડિસેમ્બર","31","છેલ્લી તારીખ");s.c1=cal("જાન્યુઆરી","1","આંદોલન?");s.a3,s.b3=lab("₹300",250,RED),lab("₹30,000",200,RED);s.a4,s.b4=lab("1 ક્વિન્ટલે",74,DK),lab("ઓછામાં ઓછું કમિશન",74,DK);s.p75=lab("75%",300,DK);s.p7=lab("વિતરણની શરત",80,DK);s.rd=lab("રદ કરો!",130,RED)
        s.q2=lab("પહેલાં આ, પછી અનાજ?",70,DK);s.n0=lab("દિલ્હી",190,RED);s.n0b=lab("અન્ન પુરવઠા ખાતાનાં રાજ્યમંત્રી કોણ?",74,DK);s.n1=lab("નીમુબેન બાંભણિયા",98,RED);s.n2=pill("કેન્દ્રીય રાજ્યમંત્રી, અન્ન પુરવઠા",54);s.n3=pill("સાંસદ, ભાવનગર",64);s.g1,s.g2=pill("ખાતું ઘરનું",70),pill("જિલ્લો ઘરનો",70)
    def cal3(s,u):
        fr=s.bg.copy();V=s.T.V
        for i,c in enumerate(s.days3): q=ease((u-i*.13)/.22);s.c(fr,c,(200+i*340) if V else (570+i*420),900 if V else 500,(.58 if V else .7)*(1.5-.5*q),q if i else 1)
        return fr
    def coin(s,u):
        fr=s.bg.copy();s.c(fr,RC,430,430,.98*ease(u/.3));s.c(fr,s.arr,830,400,1,ease((u-1.)/.3))
        for i in range(3): s.c(fr,SK[i],1110+i*230,430,1.05*ease((u-1.2-i*.12)/.3))
        s.c(fr,s.q2,1230,190,1,ease((u-1.7)/.3));return fr
    def thumb(s,u,t2):
        fr=s.bg.copy();s.c(fr,FP,620,360,1.25*ease(u/.3)*(1+.04*np.sin(u*9)));s.c(fr,s.q if 0 else s.arr,960,370,1,ease((u-t2+.2)/.3));s.c(fr,SK[0],1320,370,1.45*ease((u-t2)/.3));return fr
    def tri(s,u,ts):
        fr=s.bg.copy()
        for i in range(3):
            s.c(fr,s.tr[i],330+i*510,340,ease((u-i*.12)/.3));v=u-ts[i]
            if v>0: k=ease(v/.18);s.c(fr,OK if i<2 else NO,330+i*510+190,150,(1.9-.9*k)*(1.0 if i<2 else 1.35),k)
        return fr
    def comm(s,u,t1,t2,t3,t4):
        fr=s.bg.copy()
        if u<t3:
            a=ease((u-t1)/.25);s.c(fr,s.a3,480,370,1.5-.5*a,a);s.c(fr,s.a4,480,570,1,a);b=ease((u-t2)/.25);s.c(fr,s.b3,1320,380,1.5-.5*b,b);s.c(fr,s.b4,1320,570,1,b)
        else:
            v=u-t3;s.c(fr,s.p75,960,320,ease(v/.3));s.c(fr,s.p7,960,540,1,ease(v/.3));w=(u-t4)/.25
            if w>0: w=min(1,w);cv2.line(fr,(620,430),(int(620+680*w),int(430-230*w)),(28,14,178),26,cv2.LINE_AA);k=ease((u-t4-.15)/.2);s.c(fr,s.rd,1500,230,1.7-.7*k,k)
        return fr
    def nimu(s,u,t):
        fr=s.bg.copy();s.c(fr,PAR,1690,300,1,.28)
        if u<t[0]: s.c(fr,PAR,960,250,1.05*ease(u/.3));s.c(fr,s.n0,960,520,1,ease((u-.1)/.3));s.c(fr,s.n0b,960,720,1,ease((u-.9)/.3))
        else:
            v=u-t[0];s.c(fr,NB,430-560*(1-ease(v/.45)),650,1.);s.c(fr,s.n1,1130,190,1,ease(v/.3));s.c(fr,s.n2,1130,340,1,ease((v-.3)/.3))
            k=ease((u-t[1])/.22);s.c(fr,s.n3,1130,480,1.6-.6*k,k)
            for i,(g,y) in enumerate(((s.g1,640),(s.g2,770))): k=ease((u-t[2+i])/.22);s.c(fr,g,1090,y,1,k);s.c(fr,OK,1390,y,.62*(1.7-.7*k),k)
        return fr
    def d31(s,u,t2):
        fr=s.bg.copy();s.c(fr,s.c31,520,400,ease(u/.3))
        if u>t2-.15: s.c(fr,s.arr,960,400,1,ease((u-t2+.15)/.2))
        if u>t2: k=ease((u-t2)/.25);s.c(fr,s.c1,1400,400,1.5-.5*k,k)
        return fr
    def ask2(s,u,t2,dur):
        T=s.T;fr=T.fit(SW,.5,.42,1.07-.05*u/dur);s.c(fr,CM,350-460*(1-ease(u/.45)),705,.95);s.c(fr,MN,1450+600*(1-ease((u-t2)/.45)),760,.98);s.c(fr,s.nm,350,930,1,ease((u-.3)/.3));s.c(fr,s.nn,1450,930,1,ease((u-t2-.3)/.3));return fr
