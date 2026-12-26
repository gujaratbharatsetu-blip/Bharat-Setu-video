# Ghodavadi Nes lion cubs, part 2 (court), 26 Dec 2026. Usage: k.py 169|yt|ig [still times]
import sys
from gfx import *
import gfx
MODE=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=MODE!="169";SH=V;YT=MODE=="yt"
T=Theme(V,"ગીર ગઢડા, ગીર સોમનાથ" if V else "ઘોડાવડી નેસ, તા. ગીર ગઢડા, જિ. ગીર સોમનાથ");W,H=T.W,T.H;C=T.card
AL,IN,B0,VC=11.62,4.3,15.34,117.72;TL=float(open("tail_len.txt").read());TB=VC-B0;END=TB+TL;b=lambda x:round(x-B0,3);TT=lambda x:TB+x
QE=7.22;VE=(10.53,14.05) if YT else (14.26,15.5);EL=3.9 if YT else 3.0
TOT=QE+EL if SH else AL+IN+END+5.3
src=open("old.py").read();exec(src[src.index("man=cv2.imread"):src.index("BUB=bubble()")])
exec(src[src.index("# clapper board"):src.index("# who is he: chairman")]);exec(src[src.index("def stamp("):src.index("STP=")]);exec(src[src.index("# love or harassment"):src.index("S1,S2=")])
for k,f in(("J1","bd31c3f7"),("J2","2be90c0f"),("J3","9a2dcff9")): SRC[k]=cv2.imread(f"raw/{f}.jpg")
VW.update({"facev":("M",(.55,.3,1.5),(.55,.3,1.75),(.55,.22,1.15),(.55,.2,1.5)),"J1":("J1",(.42,.5,1.0),(.42,.5,1.2),(.42,.5,1.0),(.38,.48,1.3)),"J2":("J2",(.30,.5,1.0),(.34,.5,1.2),(.35,.5,1.0),(.42,.47,1.3)),"J3":("J3",(.53,.5,1.0),(.53,.45,1.3),(.72,.46,1.5),(.68,.42,1.9))})
class Clip:
    def __init__(s,p): s.p=p;s.i=-1;s.c=None;s.f=None
    def at(s,t):
        n=max(0,int(t*30+.01))
        if s.c is None or n<s.i or n>s.i+90: s.c=cv2.VideoCapture(s.p);s.c.set(cv2.CAP_PROP_POS_FRAMES,n);s.i=n-1
        while s.i<n:
            ok,f=s.c.read();s.i+=1
            if ok:s.f=f
        return s.f
VD={"V1":Clip("raw/v1.mp4"),"V2":Clip("raw/v2.mp4")}
def vid(n,t,o,mute):
    f=VD[n].at(o[0]+t*(o[1] if len(o)>1 else 1));cy=o[2] if len(o)>2 else .36
    f=cv2.addWeighted(f,1.3,cv2.GaussianBlur(f,(0,0),2),-.3,0);return crop(f,.5,.5 if V else cy,1.0,mute)
A=np.array
CUT=cut(930 if V else 700)
# chairman card, states
def chair(k):
    w,h=1010,560;im,d=box(w,h);d.rounded_rectangle((36,36,36+w,146),26,fill=RED);d.rectangle((36,110,36+w,146),fill=RED);x=36+w/2
    d.text((x,94),"આરોપી: દાનાભાઈ દેવાભાઈ રાતડીયા",font=fitf("આરોપી: દાનાભાઈ દેવાભાઈ રાતડીયા",60,w-60),fill="white",anchor="mm")
    if k>0: d.text((x,205),"ભાજપના માલધારી આગેવાન",font=F(58,0),fill=DK,anchor="mm")
    if k>1: d.text((x,285),"ગીર ગઢડા તાલુકા પંચાયત",font=F(54,0),fill=GR,anchor="mm")
    if k>2: d.text((x,358),"સામાજિક ન્યાય સમિતિ",font=F(54,0),fill=GR,anchor="mm")
    if k>3: d.text((x,495),"ચેરમેન!",font=F(130),fill=RED,anchor="mm")
    return A(im)
CH=[] if V else [chair(k) for k in range(5)]
CT=(0,.12,2.0,3.1,4.45)
def g_chair(fr,u):
    pop(fr,CUT,400,640,u+.2,"left");k=max(i for i,x in enumerate(CT) if u>=x);a=CH[k]
    if k==4 and u-CT[4]<.2:a=scl(a,1.07-.07*(u-CT[4])/.2)
    pop(fr,a,1240,590,u if k==0 else 1,"right")
def g_two(fr,u): d=340;pop(fr,S1,W/2-d,560,u,"left");pop(fr,S2,W/2+d,560,u-1.3,"right")
if not V: S1,S2=side("⚖️","હોદ્દો: ન્યાય",(30,64,120)),side("🦁","કેસ: સિંહબાળ",RED);S3_,S4_=side("🪑","ચેરમેન",(30,64,120)),side("🧑‍🌾","સામાન્ય માણસ",(30,110,62))
def g_law(fr,u):
    pop(fr,S3_,W/2-425,500,u,"left");pop(fr,S4_,W/2+425,500,u-.75,"right");pop(fr,EQ,W/2,500,u-1.9,"stamp")
def eq():
    im=Image.new("RGBA",(230,230));d=ImageDraw.Draw(im);d.ellipse((5,5,225,225),fill="white",outline=RED,width=10);d.text((115,122),"= ?",font=F(96),fill=RED,anchor="mm");return A(im)
EQ=eq()
# case steps
def steps(k):
    it=["નોટિસ","ફરિયાદ","ધરપકડ","3 દિવસના રિમાન્ડ"];ic=["📄","✍️","🚔","⏳"];w=400;im=Image.new("RGBA",(W,560))
    for i in range(k):
        q,d=box(w,400);d.rounded_rectangle((36,36,36+w,56),9,fill=RED);e=emoji(ic[i],150);q.alpha_composite(e,(int(36+w/2-e.width/2),95));d=ImageDraw.Draw(q);d.text((36+w/2,350),it[i],font=fitf(it[i],78,w-50),fill=RED if i==k-1 else DK,anchor="mm");im.alpha_composite(q,(int(W/2-920+i*(w+48)-10),30))
        if i: d=ImageDraw.Draw(im);x=int(W/2-920+i*(w+48)+2);d.polygon([(x-14,240),(x+14,265),(x-14,290)],fill=RED)
    return A(im)
STE=[] if V else [steps(k) for k in range(5)]
def g_steps(fr,u):
    t=(0,1.0,1.6,2.45);k=sum(u>=x for x in t);
    if k: q=u-t[k-1];T.blit(fr,STE[k-1],0,300);T.blit(fr,STE[k],0,300,min(1,q/.18))
def cal():
    w,h=620,600;im,d=box(w,h);d.rounded_rectangle((36,36,36+w,196),26,fill=RED);d.rectangle((36,150,36+w,196),fill=RED);x=36+w/2;d.text((x,122),"ડિસેમ્બર 2026",font=F(70,0),fill="white",anchor="mm");d.text((x,370),"28",font=F(300),fill=DK,anchor="mm");d.text((x,565),"સોમવાર",font=F(96),fill=RED,anchor="mm")
    for i in(160,36+w-124): d.rounded_rectangle((i-14,8,i+14,84),12,fill=(70,70,78))
    return A(im)
CAL=cal();STB=stamp("જામીન?",120);STC=stamp("ભાગ 3",120)
def g_cal(fr,u): pop(fr,CAL,W/2-300,480,u);pop(fr,CUT,1440,650,u-.1,"right");pop(fr,STB,W/2-250,470,u-1.25,"stamp")
def g_cal3(fr,u): pop(fr,CAL,W/2,480,u);pop(fr,STC,W/2+60,470,u-1.5,"stamp")
# question and answer bubbles
def bub(who,t,c,z=64):
    f=F(z);w=int(max(tl(t,f),320))+90;im,d=box(w,190,c);fg="white" if c==RED else DK;d.text((80,80),who,font=F(38,0),fill="white" if c==RED else GR,anchor="lm");d.text((80,158),t,font=f,fill=fg,anchor="lm");return A(im)
QA=[bub("પત્રકાર રજાક નાયા","સિંહબાળ કેસ પર શું કહેશો?","white"),bub("RFO કે.સી. ચૌહાણ","કોઈ ટિપ્પણી નહીં",RED,76),bub("પત્રકાર રજાક નાયા","તપાસમાં શું નીકળ્યું?","white"),bub("RFO કે.સી. ચૌહાણ","હાલ આ સવાલ ન પૂછો",RED,76)]
QT=(.9,4.45,6.1,8.5)
def g_qa(fr,u):
    for i,(q,t) in enumerate(zip(QA,QT)):
        X=140+q.shape[1]/2 if i%2==0 else W-140-q.shape[1]/2;pop(fr,q,X,(150,360,570,780)[i]+40,u-t,"left" if i%2==0 else "right")
def g_rec(fr,u):
    g_phone(fr,u)
    if u>.5 and int(u*2)%2==0: T.blit(fr,REC,W/2-REC.shape[1]/2,115)
REC=(lambda im:A(im))(Image.new("RGBA",(150,58)));_r=Image.fromarray(REC);_d2=ImageDraw.Draw(_r);_d2.rounded_rectangle((0,0,149,57),12,fill=(20,20,26,220));_d2.ellipse((16,19,36,39),fill=(235,30,40));_d2.text((48,31),"REC",font=F(34,0),fill="white",anchor="lm");REC=A(_r)
QS=chip("વાતચીત: ગ્રાફિક્સ",z_);P1=chip("ભાગ 1નો વીડિયો",z_)
STG={"clap":(g_clap,SY),"phone":(g_phone,SY),"rec":(g_rec,SY),"chair":(g_chair,None),"two":(g_two,SY),"law":(g_law,SY),"steps":(g_steps,SY),"cal":(g_cal,SY),"cal3":(g_cal3,SY),"qa":(g_qa,QS)}
gfx.MapScene.PIN=(607,912);ms=None if V else MapScene(T)
if SH: SA=[("facev",0,1.6),("V1",1.6,3.38,(10.2,1.3)),("pan",3.38,5.2),("L6",5.2,6.2),("L3",6.2,QE)]
else: SA=[("wide",0,1.35),("V1",1.35,3.35,(.3,1)),("pan",3.35,5.6),("J3",5.6,6.75),("cub1",6.75,8.46),("L6",8.46,9.9),("L3",9.9,AL)]
SC=[] if SH else [(n,b(x),b(y),*o) for n,x,y,*o in[("MAP",B0,19.25),("V2",19.25,22.15,(0,1,.33)),("pan",22.15,24.85),("V1",24.85,26.8,(10.0,1,.42)),("face",26.8,29.1),("chair",29.1,34.5),("two",34.5,37.65),("cub1",37.65,40.2),("L5",40.2,42.55),("phone",42.55,44.1),("clap",44.1,48.1),
("L2",48.1,51.1),("wide",51.1,53.6),("V2",53.6,57.6,(3.2,1,.36)),("face",57.6,59.6),("wide",59.6,62.1),("pan",62.1,63.95),("V1",63.95,66.75,(7.5,.85)),("rec",66.75,70.8),("J2",70.8,73.55),("steps",73.55,77.45),("J1",77.45,78.95),("cal",78.95,82.3),
("V2",82.3,84.55,(11.6,1,.42)),("cub1",84.55,86.1),("cub2",86.1,87.2),("L4",87.2,88.85),("phone",88.85,91.85),("L5",91.85,93.1),("cub2",93.1,94.95),("L3",94.95,96.95),("qa",96.95,107.25),("L3",107.25,108.3),("V1",108.3,110.1,(3.6,1)),("L6",110.1,111.35),("L4",111.35,112.65),("V1",112.65,113.9,(0,1)),("law",113.9,VC)]]+[("wide",TB,TT(1.15)),("cal3",TT(1.15),TT(4.3)),("V2",TT(4.3),END+.05,(14.2,.9,.42))]
K=lambda x,y,*c:(b(x),b(y),C(*c))
if SH: LA=[(0,3.3,C("ચેરમેન આરોપી!",[("ખુરશી ",0),("ન્યાય સમિતિની!",1)])),(3.42,5.1,C("બચ્ચાં ક્યાં છે?",[("વન વિભાગ ",0),("ચૂપ!",1)])),(5.2,QE+.3,C("RFOનો જવાબ...",[("સાંભળીને ",0),("ચોંકી જશો!",1)]))]
else: LA=[(0,3.3,C("ચેરમેન આરોપી!",[("ખુરશી ",0),("ન્યાય સમિતિની!",1)])),(3.4,6.7,C("હીરો બનવા ગયા!",[("મળ્યા 3 દિવસના ",0),("રિમાન્ડ",1)])),(6.8,8.42,C("બચ્ચાં ક્યાં છે?",[("સૌથી મોટો ",0),("સવાલ",1)])),(8.52,AL+1,C("RFOનો જવાબ...",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
LC=[] if SH else [K(16.6,19.2,"ઘોડાવડી નેસ",[("તા. ગીર ગઢડા, ",1),("જિ. ગીર સોમનાથ",0)]),K(19.4,22.1,"ભાગ 2: કોર્ટમાં!",[("ગ્રાઉન્ડ પરથી ",0),("અહેવાલ",1)]),K(22.25,24.8,"યાદ છે આ વીડિયો?",[("ખોળામાં ",0),("બે સિંહબાળ",1)]),K(24.95,26.75,"કેસ કોર્ટમાં!",[("વીડિયોથી ",0),("કોર્ટ સુધી",1)]),K(26.9,29.05,"દાનાભાઈ રાતડીયા",[("કેસના ",0),("આરોપી",1)]),
K(37.8,40.15,"રમકડું નથી!",[("આ ",0),("સિંહબાળ છે",1)]),K(40.35,42.5,"માની હૂંફ ક્યાં?",[("નવજાત બચ્ચાંને ",0),("મા જોઈએ",1)]),K(42.65,44.05,"વીડિયો માટે નહીં!",[("લાઈક કરતાં ",0),("જીવ મોટો",1)]),K(45.3,48.05,"સિંહ સાથે નાતો?",[("ફિલ્મ અંબાનો ",0),("હવાલો",1)]),K(48.3,51.05,"તો મા પાસે રહેવા દો!",[("નાતો ",0),("સાચો હોય તો",1)]),K(51.25,53.55,"કેમેરા સામે કેમ?",[("હાથમાં ઊંચકીને ",0),("વીડિયો!",1)]),
K(53.75,57.5,"કાયદાની ખબર નહોતી?",[("સામાન્ય માણસ હોય તો ",0),("માનીએ",1)]),K(57.7,59.55,"તમે તો ચેરમેન છો!",[("હોદ્દો ",0),("ભૂલી ગયા?",1)]),K(59.75,63.9,"નિયમ યાદ ન આવ્યો?",[("લોકોને ",0),("સમજાવવાનું કામ તમારું",1)]),K(64.1,66.7,"ઘુઘાભાઈ રાતડીયા",[("કેસના ",0),("બીજા આરોપી",1)]),K(66.95,68.95,"વીડિયો ઉતાર્યો?",[("ઘુઘાભાઈ સામે ",0),("આરોપ",1)]),K(69.1,70.75,"રોકવાના બદલે...",[("કર્યું ",0),("રેકોર્ડિંગ!",1)]),K(70.95,73.5,"વાયરલ, અને મુશ્કેલી!",[("વીડિયો પડ્યો ",0),("ભારે",1)]),
K(77.55,78.9,"રિમાન્ડ પૂરા!",[("ફરી ",0),("કોર્ટમાં",1)]),K(82.45,84.5,"વન વિભાગ, જવાબ?",[("સવાલ ",0),("તમારી સામે પણ",1)]),K(84.7,87.15,"કોઈ ઊંચકી પણ જાય?",[("વીડિયો પણ ",0),("ઉતારી લે!",1)]),K(87.3,88.8,"રખેવાળો ક્યાં?",[("ત્યારે ",0),("કોણ જોતું હતું?",1)]),K(89.0,91.8,"વાયરલ ન થાત તો?",[("ખબર ",0),("પડત ખરી?",1)]),
K(91.95,93.05,"સિંહણ ક્યાં છે?",[("જવાબ ",0),("કોણ આપશે?",1)]),K(93.2,94.9,"બચ્ચાં સલામત?",[("હા કે ",0),("ના?",1)]),K(95.05,96.9,"ચોખ્ખો જવાબ નથી!",[("આજ ",0),("સુધી",1)]),K(107.35,108.25,"કેમ ન પૂછીએ?",[("સવાલ તો ",0),("પુછાશે!",1)]),K(108.4,110.05,"પગાર પ્રજાનો!",[("પૈસા ",0),("જનતાના",1)]),K(110.2,112.6,"તો જવાબ ખાનગી?",[("સિંહ ",0),("પ્રજાનું ગૌરવ",1)]),K(112.75,113.85,"હવે તમે કહો!",[("તમારો ",0),("મત?",1)]),K(115.95,VC,"કાયદો સરખો રહેશે?",[("ચેરમેન હોય કે ",0),("સામાન્ય માણસ",1)]),
(TT(0),TT(1.1),C("કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ",1)]))]
def plate():
    a,c=("ઘોડાવડી નેસ","તા. ગીર ગઢડા, જિ. ગીર સોમનાથ");f,g=(F(122),F(46,0)) if V else (F(88),F(36,0))
    w=int(max(tl(a,f),tl(c,g)))+64;h=215 if V else 155;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.82),c,font=g,fill=DK,anchor="mm");return A(im)
HD=plate();HX,HY=(-6,196) if V else (6,0)
from thumb import rj
_i=Image.new("RGBA",(1100,170));rj(ImageDraw.Draw(_i),6,6);RP=A(_i.crop(_i.getbbox()))
RT=[] if SH else [(b(20.35),b(24.7)),(TT(4.55),END+.1)]
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);l=Image.open(R+"assets/brand/BharatSetu_Logo_MerryChristmas_SantaHat.png").convert("RGBA");l=l.crop(l.getbbox());l.thumbnail((560,440),Image.LANCZOS);y=50;e.paste(l,((W-l.width)//2,y),l);y+=l.height+50;d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=105
    f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm");y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=68;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return A(e)[...,::-1].copy()
if SH:
    s_=open(R+"tools/dhoraji_kachro_bhag2/short.py").read();exec(s_[s_.index("def shape("):s_.index("if YT: QC=")])
    if YT: QC=boxc(1000,170,40,530,"RFOએ શું જવાબ આપ્યો?",96,RED,"white",24);PL=boxc(860,118,60,1212,"જવાબ અહીં છે, દબાવો!",66,"white",RED,59)
    else: QC=boxc(1000,170,40,530,"ઘોડાવડીનો પૂરો વિડિયો જુઓ",96,RED,"white",24);PL=boxc(960,124,60,1225,"YouTube પર: ભારત સેતુ ન્યૂઝ",66,"white",RED,59);BIO=boxc(760,96,160,1410,"લિંક અમારા બાયોમાં છે",54,DK,"white",20)
    exec(s_[s_.index("def tn():"):s_.index("LG=T.ov")].replace("1_YouTube_Long_Thumbnail_Dhoraji_Kachro.jpg","1_YouTube_Long_Ghodavadi_Bhag2_Thumbnail.jpg"))
    LG=T.ov.copy();LG[H-T.bh:]=0;BG=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(view("wide",.5,0),(135,240),interpolation=cv2.INTER_AREA),(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.42)
    def endf(t):
        fr=BG.copy();T.blit(fr,LG,0,0);T.logo(fr,QE+t);T.blit(fr,HD,HX,HY);T.blit(fr,QC,0,500)
        if MODE=="ig": T.blit(fr,BIO,0,1380,ease((t-.6)/.3))
        i=ease(t/.35);T.blit(fr,TN,0,680+(1-i)*140,i);r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,540-r.shape[1]//2,957-r.shape[0]//2,ease((t-.25)/.25));j=ease((t-.35)/.3);T.blit(fr,PL,0,(1182 if YT else 1195)+(1-j)*50,j)
        if YT and t>.65: arrow(fr,ease((t-.65)/.5),0 if t<1.15 else 13*np.sin((t-1.15)*2*np.pi*1.5))
        return fr
last=[None,None]
def frame(part,S,t):
    i=max(k for k,s in enumerate(S) if t>=s[1]-1e-6);s=S[i];n,t0,t1=s[:3];mute=part=="A";u=t-t0;hard=n in STG or n=="MAP"
    if n=="MAP": fr=ms.frame(t,t0,t1)
    elif n in STG: fr=WB.copy();STG[n][0](fr,u)
    elif n in VD: fr=vid(n,u,s[3],mute)
    else: fr=view(n,min(1,u/(t1-t0)),mute)
    if last[0]!=i: last[1]=last[2] if len(last)>2 else None;last[0]=i
    if u<.13 and i and not hard and last[1] is not None: fr=cv2.addWeighted(fr,.25+.75*u/.13,last[1],.75-.75*u/.13,0)
    if len(last)<3:last.append(None)
    last[2]=fr.copy() if t1-t<.05 else last[2]
    T.blit(fr,T.ov,0,0);G=t if mute else AL+IN+t;T.logo(fr,G)
    if not hard: T.watermark(fr,G)
    rp=[x for x in RT if part=="C" and x[0]<=t<x[1]];cp=FF if n[0]=="L" else STG[n][1] if n in STG else (P1 if part=="C" and n in("wide","pan","face","cub1","cub2") else None)
    if part=="A": T.blit(fr,HD,HX,HY)
    if cp is not None: T.blit(fr,cp,36,(465 if V else 212) if part=="A" else 205 if rp else 34)
    T.cards(fr,LA if mute else LC,t)
    if rp: j=ease((t-rp[0][0])/.4)*(1-ease((t-rp[0][1]+.3)/.3));T.blit(fr,RP,30-(1-j)*900,34,j)
    return fr
if STILL:
    o=[]
    for x in STILL:
        last[:]=[None,None]
        if SH and x>=QE:o.append(endf(x-QE));continue
        if x<AL:o.append(frame("A",SA,x));continue
        x=b(x);o.append(frame("C",SC,x) if x<END else endcard())
    r=[cv2.resize(x,(W//3,H//3),interpolation=cv2.INTER_AREA) for x in o];n=7 if V else 4
    while len(r)%n:r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st{MODE}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));sys.exit()
M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx();t_=np.arange(int(1.1*SR))/SR;S["boom"]=st2(np.sin(2*np.pi*(48*t_+14*np.exp(-t_*9)))*np.exp(-t_*4)*.42)
c_=np.arange(int(.12*SR))/SR;S["clap"]=st2(np.random.default_rng(3).standard_normal(len(c_))*np.exp(-c_*55)*.35)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");tv=load("tail.wav");g_=np.sqrt((vo**2).mean())/np.sqrt((tv**2).mean());print("tail gain",round(float(g_),2));tv=tv*float(np.clip(g_,.8,1.25));vs=lambda a,c:fade(vo[int(a*SR):int(c*SR)]);O=AL+IN
def hookfx():
    put(S["boom"],0,1)
    for a,_,_ in LA[1:]:put(S["whoosh"],a);put(S["boom"],a+.15,.8)
if SH:
    put(vs(0,3.38),0);put(vs(6.68,10.52),3.38);put(vs(*VE),QE+.12);put(fade(bed(TOT,.05),.1,.3),0);hookfx();put(S["whoosh"],QE,.8);put(S["whoosh"],QE+.65,.6);put(S["ding"],QE+1.15,.9)
else:
    IR=R+"assets/brand/BharatSetu_RedIntro_16x9.mp4";put(vs(0,10.52),0);put(vs(14.26,15.5),10.42);put(load(IR),AL);put(vs(B0,VC),O);put(fade(tv[:int(TL*SR)]),O+TB);put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    put(fade(bed(AL,.05),.1,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O);hookfx();B=lambda n,x,g=.8:put(S[n],O+b(x),g)
    for i,(a,_,_) in enumerate(LC):put(S["whoosh"],O+a,.8);put(S["boom" if i in(3,5,12,17,20,24) else "stamp" if i in(7,13,26) else "ding"],O+a+.28,.8)
    for x in(20.35,29.1,34.5,35.8,44.1,66.8,73.6,74.6,75.2,76.05,79.0,97.85,101.4,103.05,105.45,113.95,114.7):B("whoosh",x,.7)
    for x in(31.1,32.2):B("ding",x,.5)
    B("boom",33.55,1.3);B("ding",33.57,.7);B("clap",45.55);B("stamp",45.55)
    for x in(73.75,74.75,75.35):B("ding",x,.6)
    B("boom",76.1,1.2);B("stamp",80.2,1.4);B("boom",80.2,.9);B("boom",101.5,1.1);B("boom",105.55,1.3);B("stamp",115.8,1.2)
    for x in(42.9,43.2,43.5,89.2,89.5,89.8,90.1):B("ding",x,.35)
    put(S["whoosh"],O+TT(1.15));put(S["stamp"],O+TT(2.65),1.4);put(S["boom"],O+TT(2.65),.8);put(S["whoosh"],O+TT(4.55),.7)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix{MODE}.wav"],input=M.tobytes())
out={"169":"1_YouTube_Long_Ghodavadi_Bhag2_16x9.mp4","yt":"2_YouTube_Short_Ghodavadi_Bhag2_9x16.mp4","ig":"3_Instagram_Ghodavadi_Bhag2_9x16.mp4","x":"5_X_Ghodavadi_Bhag2_9x16.mp4"}[MODE]
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","8M" if V else "4.6M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
if SH:
    for i in range(int(round(QE*30))):w(frame("A",SA,i/30))
    for i in range(int(EL*30)):w(endf(i/30))
else:
    for i in range(int(AL*30)):w(frame("A",SA,i/30))
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);last[:]=[None,None]
    for i in range(int(round(END*30))):w(frame("C",SC,i/30))
    E_=endcard()
    for _ in range(int(5.3*30)):w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
