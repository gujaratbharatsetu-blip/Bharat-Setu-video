# Limkheda ration dealers, long 16:9: python3 k.py 169 [preview seconds]
import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]]
import logo0;logo0.mk(.8)
import jb,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
from gfx import *
import gfx
from sc import *
import repcard
V=False;T=Theme(V,"લીમખેડા, જિ. દાહોદ");W,H=T.W,T.H;C=T.card
AL,IN=11.95,4.3
# body audio pieces: (file, from, to, gap after)
PC=[("voice",12.15,79.62,.12),("b1",23.55,48.72,.12),("voice",79.62,89.08,.12),("b2",59.88,74.62,.12),("voice",89.08,121.42,.1),("tail",0,25.98,0)]
OF=[];_x=0
for p in PC: OF.append(_x);_x+=p[2]-p[1]+p[3]
END=_x;TOT=AL+IN+END+5.3
def v(x):
    for p,o in zip(PC,OF):
        if p[0]=="voice" and p[1]<=x<=p[2]: return o+x-p[1]
    raise ValueError(x)
tt=lambda x:OF[5]+x
b1=lambda x:OF[1]+x-PC[1][1]
b2=lambda x:OF[3]+x-PC[3][1]
class Clip:
    def __init__(s,n): s.p,s.i,s.c=f"v{n}.mp4",-1,None
    def at(s,t):
        n=max(0,int(t*30+.01))
        if s.c is None or n<s.i or n>s.i+90: s.c=cv2.VideoCapture(s.p);s.c.set(cv2.CAP_PROP_POS_FRAMES,n);s.i=n-1
        while s.i<n:
            ok,f=s.c.read();s.i+=1
            if ok:s.f=f
        return s.f
CL={n:Clip(n) for n in(690,692,709,710,711,712,713,714,715,716,726,733,739,860,872)}
SH=Show(T)
def mutef(q): return cv2.addWeighted(q,.72,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
bgr=lambda im:np.array(im.convert("RGB"))[...,::-1].copy()
def lab(t):
    f=F(38 if V else 32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LG_=lab("ગ્રાફિક્સ")
def head():
    a,b="લીમખેડા","તાલુકો લીમખેડા, જિ. દાહોદ";f,g=F(100),F(38,0);w=int(max(tl(a,f),tl(b,g)))+70;h=160;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head();HX,HY=6,0
LA=[(0,3.75,C("દુકાને તાળું લાગશે?",[("1 જાન્યુઆરીથી તમારી ",0),("રેશનની",1)])),(4.0,5.85,C("ઘઉં તૈયાર!",[("ગ્રાહક પણ ",0),("તૈયાર",1)])),(6.0,7.6,C("સરકાર તૈયાર નથી?",[("બાકી બધું ",0),("તૈયાર",1)])),(7.75,10.35,C("સરકારે શું કહ્યું હતું?",[("13 મહિના ",0),("પહેલાં",1)])),(10.5,AL+1,C("જવાબ અંદર છે!",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
F_=(1.0,.5,.5)
SA=[("SHOP",0,1,0,4.0,(1.0,1)),(692,1.0,1,4.0,6.0,F_),(713,.5,1,6.0,7.7,F_),("SW",0,1,7.7,10.45,None),(710,1.0,1,10.45,AL,F_)]
L=[]
def K(a,b,*x): L.append((a,b,C(*x)))
def KV(a,b,*x): K(v(a),v(b),*x)
def two(l,le,r,re):
    w,h=1300,290;out=[]
    for k in(1,2):
        im,d,p=base(w,h);m=p+w/2;f=F(60)
        while max(tl(l,f),tl(r,f))>w/2-60: f=F(f.size-2)
        if k==2: d.rounded_rectangle((m,p,p+w,p+h),22,fill=RED);d.rectangle((m,p,m+30,p+h),fill=RED)
        else: d.line((m,p+40,m,p+h-40),fill=(214,215,220),width=4)
        e=emoji(le,130);im.alpha_composite(e,(int(p+w/4-e.width/2),p+26));d.text((p+w/4,p+h-62),l,font=f,fill=DK,anchor="mm")
        if k==2: e=emoji(re,130);im.alpha_composite(e,(int(p+w*3/4-e.width/2),p+26));d.text((p+w*3/4,p+h-62),r,font=f,fill="white",anchor="mm")
        else: d.text((p+w*3/4,p+h/2),"?",font=F(120),fill=(214,215,220),anchor="mm")
        out.append(im)
    return out
gfx.MapScene.PIN=(1258,465);ms=MapScene(T)
def ticks(items):
    w,rh,hh=1160,72,92;h=hh+rh*len(items)+16;out=[]
    for k in range(len(items)+1):
        im,d,p=base(w,h);d.rounded_rectangle((p,p,p+w,p+hh),22,fill=RED);d.rectangle((p,p+50,p+w,p+hh),fill=RED);d.text((p+w/2,p+hh/2+3),"દુકાનદારોની માંગણીઓ",font=F(52),fill="white",anchor="mm")
        for i,t in enumerate(items):
            y=p+hh+8+i*rh+rh/2;hot=i==k-1
            if i<k: d.ellipse((p+30,y-22,p+74,y+22),fill=RED if hot else (120,122,130));d.text((p+52,y+2),str(i+1),font=F(30),fill="white",anchor="mm");d.text((p+100,y+3),t,font=F(46,0),fill=RED if hot else DK,anchor="lm")
            else: d.ellipse((p+30,y-22,p+74,y+22),outline=(205,206,212),width=4)
        out.append(im)
    return out
KV(12.4,13.85,"લીમખેડા",[("જિલ્લો ",0),("દાહોદ",1)]);KV(14.2,16.0,"દુકાનદારો ભેગા થયા",[("રેશનિંગના ",0),("દુકાનદાર",1)]);KV(16.2,17.35,"સૂત્રોચ્ચાર!",[("હાથ ઊંચા, ",0),("અવાજ ઊંચો",1)]);KV(17.6,19.6,"મામલતદાર કચેરી",[("પહોંચ્યા ",0),("સીધા",1)])
KV(20.0,23.4,"આશિષ શાહ",[("પ્રમુખ, તાલુકા ",0),("ફેર પ્રાઈઝ શોપ એસોસિએશન",1)]);KV(23.6,26.0,"આવેદનપત્રની નકલ",[("મામલતદારને ",0),("સોંપી",1)])
KV(27.7,30.6,"11 ડિસેમ્બર",[("મુખ્યમંત્રીને ",0),("રૂબરૂ રજૂઆત",1)]);KV(31.3,32.95,"કાગળ પહોંચી ગયો!",[("લીમખેડાથી ",0),("ગાંધીનગર",1)]);KV(33.2,36.75,"જવાબ ક્યારે?",[("ગાંધીનગરથી ",0),("નીકળશે ત્યારે!",1)])
KV(53.3,56.0,"CBDC",[("એટલે કે ",0),("ડિજિટલ રૂપિયો",1)]);KV(56.45,59.2,"પારદર્શિતા આવશે",[("સરકાર ",0),("કહે છે",1)]);KV(61.4,66.0,"કૂપન માટે અડધો કલાક?",[("રાજ્યના એસોસિએશનનો દાવો: ",0),("ક્યારેક",1)])
KV(66.9,69.5,"સર્વર ગોળ ગોળ ફરે!",[("લાઈન લાંબી ",0),("થતી જાય",1)]);KV(69.8,73.3,"કૂપન ક્યારે આવશે?",[("ઘઉં કહે: ",0),("હું તૈયાર છું!",1)]);KV(75.4,76.6,"દબાણ બંધ કરો",[("માંગ ",0),("સીધી છે",1)]);KV(76.8,79.4,"અંગૂઠો કે OTP",[("અનાજ આપવા દો, ",0),("બસ!",1)])
K(b1(23.8),b1(30.5),"આશિષ શાહ",[("પ્રમુખ, ફેર પ્રાઈઝ શોપ એસોસિએશન, ",0),("લીમખેડા",1)]);K(b1(37.7),b1(40.3),"પોતાનો સ્ટાફ મૂકો!",[("સરકારને ",0),("સીધો ઉકેલ",1)]);K(b1(42.4),b1(45.0),"સર્વર પ્રોબ્લેમ",[("અને બીજા ",0),("અનેક પ્રોબ્લેમ",1)]);K(b1(47.3),b1(48.7),"OTP આવતો નથી",[("દુકાનદારની ",0),("ફરિયાદ",1)])
KV(79.9,82.2,"31 ડિસેમ્બર",[("છેલ્લી ",0),("તારીખ",1)]);KV(83.8,88.95,"1 જાન્યુઆરીથી?",[("રાજ્યભરમાં અસહકાર આંદોલનની ",0),("ચીમકી",1)])
K(b2(60.3),b2(63.2),"આશિષ શાહ",[("પ્રમુખ, ફેર પ્રાઈઝ શોપ એસોસિએશન, ",0),("લીમખેડા",1)]);K(b2(63.5),b2(66.2),"31 ડિસેમ્બર સુધી",[("ઉકેલ ",0),("લાવો",1)]);K(b2(66.6),b2(74.5),"પહેલી તારીખથી હડતાળ",[("નહીં તો ",0),("રાજ્યવ્યાપી",1)])
KV(89.3,92.3,"17,000+ દુકાનો",[("રેશનની, ",0),("આખા રાજ્યમાં",1)]);KV(92.7,97.5,"72 લાખ+ કાર્ડધારકો",[("એસોસિએશનનો ",0),("આંકડો",1)]);KV(100.2,101.75,"થાળી કોની ખાલી?",[("ઝઘડો ",0),("બે જણનો",1)]);KV(101.95,102.8,"ગરીબની!",[("થાળી ",0),("ખાલી રહેશે",1)])
KV(103.0,105.0,"એ જૂની વાત...",[("હવે ",0),("ધ્યાનથી સાંભળો",1)]);KV(105.35,108.0,"નવેમ્બર 2025",[("ત્યારે પણ ",0),("હડતાળ પડી હતી",1)]);KV(118.15,121.2,"નાણાં વિભાગને મોકલો",[("દરખાસ્ત ",0),("15 દિવસમાં",1)])
K(tt(.15),tt(1.25),"13 મહિના!",[("વીતી ",0),("ગયા",1)]);K(tt(1.5),tt(4.75),"એ જ ₹300, ફરી!",[("આવેદનપત્રમાં ",0),("આજે પણ",1)]);K(tt(5.1),tt(7.5),"ઉતાવળે આંબા ન પાકે",[("કહેવત ",0),("જૂની",1)]);K(tt(7.75),tt(10.2),"સરકારી 15 દિવસ!",[("સાહેબ, ",0),("જરા ગણજો",1)]);K(tt(10.4),tt(13.2),"છોડ ઊગી ગયો હોત!",[("ગોટલો વાવ્યો ",0),("હોત, તોય",1)])
K(tt(13.5),tt(14.95),"સીધો સવાલ",[("સરકારને ",0),("હવે જવાબ આપો",1)]);K(tt(15.2),tt(17.1),"દરખાસ્ત ક્યાં છે?",[("₹3 કમિશનની ",0),("એ ફાઈલ",1)]);K(tt(22.0),tt(26.2),"કોમેન્ટમાં લખજો!",[("તમારો જવાબ ",0),("શું છે?",1)])
S_=[States(T,ticks(["ક્વિન્ટલે ₹300 કમિશન","ઓછામાં ઓછું ₹30,000 મહિને","97% વિતરણની શરત રદ કરો","વૃદ્ધ, બીમાર દુકાનદારને સહાયક","અનાજમાં વજન ઘટ મંજૂર કરો"]),[v(x) for x in(37.0,38.4,40.7,43.1,45.6,48.6)],v(51.6)),States(T,two("સરકાર","🏛️","દુકાનદાર","🏪"),[v(97.9),v(99.0)],v(100.0)),States(T,two("અનાજ?","🌾","તાળું?","🔒"),[tt(17.4),tt(21.0)],tt(21.85))]
BZ=(1.8,.5,.48)
SC=[("MAP",0,1,0,v(14.0),None),(690,.3,1,v(14.0),v(16.05),F_),(692,1.2,1,v(16.05),v(17.4),F_),(711,0,2.2,v(17.4),v(19.75),F_),
(860,3.0,1,v(19.75),v(23.5),(2.3,.5,.46)),(710,1.0,1,v(23.5),v(26.15),F_),("LET",0,1,v(26.15),v(36.8),None),(726,0,.8,v(36.8),v(43.0),F_),(716,4.6,.5,v(43.0),v(51.65),F_),(733,1.0,1,v(51.65),v(56.15),F_),("SW",0,1,v(56.15),v(59.3),None),("SRV",0,1,v(59.3),v(66.15),0),("SRV",0,1,v(66.15),v(73.45),1),(739,1.0,1,v(73.45),b1(23.55),F_),
(860,23.55,1,b1(23.55),v(79.65),BZ),(715,.3,1,v(79.65),v(82.4),F_),("SHOP",0,1,v(82.4),b2(59.88),(2.0,0)),(860,59.88,1,b2(59.88),v(89.1),BZ),
(872,.3,1,v(89.1),v(92.45),F_),(739,6.5,1,v(92.45),v(97.8),F_),(714,1.0,1,v(97.8),v(100.05),F_),("PLATE",0,1,v(100.05),v(102.85),None),(713,.5,1,v(102.85),v(105.2),F_),(692,.3,1,v(105.2),v(108.15),F_),("RATE",0,1,v(108.15),v(117.9),None),("DAYS",0,1,v(117.9),tt(4.85),None),("MANGO",0,1,tt(4.85),tt(13.3),None),("ASK",0,1,tt(13.3),tt(17.25),None),(690,1.0,.8,tt(17.25),tt(21.95),F_),(739,8.5,1,tt(21.95),END+.03,F_)]
def raw(s,t):
    k=s[0];u=max(0,t-s[3]);D=s[4]-s[3]
    if isinstance(k,str):
        return dict(MAP=lambda:ms.frame(t,s[3],s[4]),SHOP=lambda:SH.shop(u,*s[5]),SW=lambda:T.fit(SW,.5,.42,1.02+.06*u/D),LET=lambda:SH.letter(u,D),SRV=lambda:SH.server(u,s[5]),PLATE=lambda:SH.plate(u,0),RATE=lambda:SH.rate(u,v(112.5)-s[3],v(116.5)-s[3]),DAYS=lambda:SH.days(u,tt(0)-s[3]),MANGO=lambda:SH.mango(u,tt(10.4)-s[3],tt(11.9)-s[3]),ASK=lambda:SH.ask(u,D))[k]()
    f=CL[k].at(s[1]+u*s[2]);z,cx,cy=s[5];q=T.fit(f,cx,cy,z*(1+.05*u/D),0);return mutef(q) if s in SA else q
RP=np.array(repcard.rep());GF={"SHOP","SRV","RATE","DAYS","MANGO","PLATE"}
def over(fr,part,t,s):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if s[0] in GF: T.blit(fr,LG_,20,20 if part=="C" else 250)
    elif s[0]!="MAP": T.watermark(fr,G)
    if part=="A": T.blit(fr,HD,HX,HY)
    T.cards(fr,LA if part=="A" else L,t)
    if part=="C":
        for q in S_: q.draw(fr,t)
        if t>=tt(23.0): i=ease((t-tt(23.0))/.35);T.blit(fr,RP,20-600*(1-i),30,i)
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        n=int(round(s[4]*FPS))-i
        for j in range(n):
            t=i/FPS;fr=raw(s,max(t,s[3]))
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j>=n-1: last=fr.copy()
            over(fr,part,t,s);sink(fr);i+=1
        prev=last
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);l=Image.open(jb.R+"assets/brand/bharat_setu_logo.png").convert("RGBA");l=l.crop(l.getbbox());l.thumbnail((560,420),Image.LANCZOS);y=60;e.paste(l,((W-l.width)//2,y),l);y+=l.height+60;d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=105
    f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm");y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=68;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return bgr(e)
if ST:
    o=[]
    for x in ST:
        if V and x>=QE: o.append(endf(x-QE));continue
        part,t=("A",x) if x<AL else ("C",x-AL-IN);S=SA if part=="A" else SC
        if part=="C" and t>=END: o.append(endcard());continue
        s=[s for s in S if s[3]<=t<s[4]][0];fr=raw(s,t);over(fr,part,t,s);o.append(fr)
    n=5 if V else 4;r=[cv2.resize(x,(390,693) if V else (640,360),interpolation=cv2.INTER_AREA) for x in o]
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st_{MODE}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));print(AL+IN,END,TOT);sys.exit()
S=sfx();t_=np.arange(int(1.1*SR))/SR;S["boom"]=st2(np.sin(2*np.pi*(48*t_+14*np.exp(-t_*9)))*np.exp(-t_*4)*.42)
t_=np.arange(int(.7*SR))/SR;S["boing"]=st2(np.sin(2*np.pi*(170*t_+(9*np.sin(2*np.pi*7*t_)*np.exp(-t_*4))))*np.exp(-t_*5)*.22);t_=np.arange(int(.16*SR))/SR;S["kick"]=st2(np.sin(2*np.pi*(50*t_+3*np.exp(-t_*40)))*np.exp(-t_*20)*.32)
M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
mu=load(jb.R+"assets/music/josh_dhol_beat_75s.mp3");mu=np.concatenate([mu[:int(74*SR)]]*4);mu*=.032/np.sqrt((mu**2).mean())
bg=lambda T:fade(mu[:int(T*SR)],.2,.6)
O=AL+IN;IR=jb.R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"
put(vs(0,11.6),0);put(bg(AL),0);put(S["boom"],0)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.2,.8)
put(S["whoosh"],1.0);put(S["stamp"],1.72,1.5)
put(load(IR),AL);src=dict(voice=vo,tail=load("tail.wav"))
bsrc="/mnt/user-data/uploads/ee7bf7f8-1000313860.mp4"
rms=lambda x:np.sqrt((x[np.abs(x).max(1)>.02]**2).mean());rv=rms(vo)
for p,o in zip(PC,OF):
    if p[0][0]=="b": x=load(bsrc,p[1],p[2],jb.BITE_AF);x=x*min(3,rv/rms(x))
    else: x=src[p[0]][int(p[1]*SR):int(p[2]*SR)]
    put(fade(x,.02,.05),O+o)
q=bg(TOT-O);t_=np.arange(len(q))/SR;g=np.ones(len(q),np.float32)
for i in(1,3): g*=1-.85*np.clip((t_-OF[i]+.3)/.3,0,1)*np.clip((OF[i+1]+.3-t_)/.3,0,1)
put(q*g[:,None],O);put(load(jb.R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
for a,_,_ in L: put(S["whoosh"],O+a,.7);put(S["ding"],O+a+.25,.6)
for w_ in S_:
    for x in w_.times: put(S["whoosh"],O+x,.7);put(S["ding"],O+x+.1,.45)
z=O+v(82.4);put(S["whoosh"],z+2.0);put(S["stamp"],z+2.72,1.5)
for x,n in((v(31.0),"whoosh"),(v(112.7),"boom"),(v(116.5),"stamp"),(tt(1.0),"stamp"),(tt(10.45),"boing"),(tt(11.9),"boing"),(v(66.2),"boing"),(v(101.95),"boom"),(tt(13.35),"boom"),(tt(21.0),"stamp")): put(S[n],O+x,.9)
for i in range(12): put(S["ding"],O+tt(0)+i*.083,.16)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix_169.wav"],input=M.tobytes())
out="1_YouTube_Long_Limkheda_Ration_Dukandar_16x9.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","3.6M" if not V else "8M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
