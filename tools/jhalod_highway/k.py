# Jhalod (Dahod) NH-113(56) land hearing, long 16:9: python3 k.py 169 [preview seconds]
import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]]
import logo0;logo0.mk(.8)
import jb,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
from gfx import *
import gfx
from sj import *
import repcard
V=False;T=Theme(V,"ઝાલોદ, જિ. દાહોદ");W,H=T.W,T.H;C=T.card

AL,IN=11.2,4.3;B=42.0  # part 2 of the voice starts at 42.0 in voice.wav
PC=[("voice",11.42,41.66,.1),("b1",60.95,67.9,.12),("voice",42.0,B+37.27,.08),("b3",88.62,102.62,.12),("voice",B+37.33,B+58.95,.08),("b2",110.6,122.38,.12),("voice",B+59.24,B+79.1,.1)]
OF=[];_x=0
for p in PC: OF.append(_x);_x+=p[2]-p[1]+p[3]
END=_x;TOT=AL+IN+END+5.3
def v(x):
    for p,o in zip(PC,OF):
        if p[0]=="voice" and p[1]<=x<=p[2]: return o+x-p[1]
    raise ValueError(x)
b1=lambda x:OF[1]+x-PC[1][1]
b2=lambda x:OF[5]+x-PC[5][1];b3=lambda x:OF[3]+x-PC[3][1]
w_=lambda x:v(B+x)
rp=lambda x:w_(76.2)+x
class Clip:
    def __init__(s,n): s.p,s.i,s.c=f"v{n}.mp4",-1,None
    def at(s,t):
        n=max(0,int(t*30+.01))
        if s.c is None or n<s.i or n>s.i+90: s.c=cv2.VideoCapture(s.p);s.c.set(cv2.CAP_PROP_POS_FRAMES,n);s.i=n-1
        while s.i<n:
            ok,f=s.c.read();s.i+=1
            if ok:s.f=f
        return s.f
def mutef(q): return cv2.addWeighted(q,.72,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
bgr=lambda im:np.array(im.convert("RGB"))[...,::-1].copy()
def lab(t):
    f=F(38 if V else 32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LG_=lab("ગ્રાફિક્સ")
def head():
    a,b="ઝાલોદ","તા. ઝાલોદ, જિ. દાહોદ";f,g=F(100),F(38,0);w=int(max(tl(a,f),tl(b,g)))+70;h=160;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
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
def ticks(items):
    w,rh,hh=1160,72,92;h=hh+rh*len(items)+16;out=[]
    for k in range(len(items)+1):
        im,d,p=base(w,h);d.rounded_rectangle((p,p,p+w,p+hh),22,fill=RED);d.rectangle((p,p+50,p+w,p+hh),fill=RED);d.text((p+w/2,p+hh/2+3),"સરકારને સીધો સવાલ",font=F(52),fill="white",anchor="mm")
        for i,t in enumerate(items):
            y=p+hh+8+i*rh+rh/2;hot=i==k-1
            if i<k: d.ellipse((p+30,y-22,p+74,y+22),fill=RED if hot else (120,122,130));d.text((p+52,y+2),str(i+1),font=F(30),fill="white",anchor="mm");d.text((p+100,y+3),t,font=F(46,0),fill=RED if hot else DK,anchor="lm")
            else: d.ellipse((p+30,y-22,p+74,y+22),outline=(205,206,212),width=4)
        out.append(im)
    return out

HD=head();HX,HY=6,0
CL={n:Clip(n) for n in(258,262,264,267,268,269,270,271,272)}
IM={"ph":cv2.resize(cv2.imread(jb.R+"assets/places/dahod/jhalod_highway_khedut_bethak.jpg"),(2400,1360),interpolation=cv2.INTER_AREA)}
SH=SJ(T)
LA=[(0,3.05,C("જમીન કોની?",[("ખેડૂતની કે ",0),("સરકારની",1)])),(3.2,5.1,C("ખેડૂતોનો આક્ષેપ!",[("ઝાલોદ, ",0),("જિ. દાહોદ",1)])),(5.25,7.95,C("માહિતી નથી!",[("સ્પષ્ટ જવાબ ",0),("કોણ આપશે?",1)])),(8.05,9.7,C("હવે શું કરશે?",[("ખેડૂતોનો ",0),("મોટો નિર્ણય",1)])),(9.84,AL+1,C("જવાબ અંદર છે!",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
F_=(1.0,.5,.5)
SA=[("LANDA",0,1,0,3.12,None),(258,20.0,1,3.12,5.15,(1.06,.5,.5)),(269,1.0,1,5.15,8.0,F_),("ph",0,1,8.0,9.8,(1.25,.5,.55)),(262,35.0,1,9.8,AL,(1.05,.5,.5))]
L=[]
def K(a,b,*x): L.append((a,b,C(*x)))
def KV(a,b,*x): K(v(a),v(b),*x)
gfx.MapScene.PIN=(1293,403);ms=MapScene(T)
W_=lambda a,b,*x:K(w_(a),w_(b),*x)
KV(11.6,13.1,"ઝાલોદ",[("જિલ્લો ",0),("દાહોદ",1)]);KV(15.3,18.1,"જમીન સંપાદન",[("મામલો ",0),("ગરમ છે",1)]);KV(18.35,20.3,"સુનાવણી",[("પ્રાંત કચેરી, ",0),("ઝાલોદ",1)]);KV(20.6,25.4,"6 ગામ",[("વાંધા લઈને ",0),("કચેરીએ પહોંચ્યાં",1)]);KV(25.6,28.5,"ખેડૂતો પહોંચ્યા",[("પોતાના ",0),("વાંધા લઈને",1)]);KV(28.7,30.4,"શું છે આક્ષેપ?",[("ધ્યાનથી ",0),("સાંભળો",1)]);KV(37.6,41.6,"વાહ સરકાર!",[("ખેડૂત પાક બદલે, તમે ",0),("જમીનનો પ્રકાર?",1)])
K(b1(61.1),b1(67.85),"મુકેશભાઈ ડાંગી",[("ખેડૂત આગેવાન, ",0),("ઝાલોદ",1)])
W_(.1,2.85,"સાહેબનો જવાબ",[("પ્રાંત અધિકારી ",0),("શું કહે છે?",1)]);W_(3.0,5.5,"કામગીરી કરી છે",[("પ્રાથમિક અહેવાલના ",0),("આધારે",1)]);W_(27.4,29.1,"રોડનો વિરોધ નથી",[("ખેડૂત આગેવાનની ",0),("ચોખ્ખી વાત",1)])
W_(20.4,26.7,"રોડ આવશે, રોડ આવશે!",[("પણ ખેતર ",0),("કોનું જાશે?",1)]);W_(41.1,44.6,"બધા બેસશે",[("હાઈવે ઓથોરિટી, અધિકારીઓ, ",0),("આગેવાનો",1)]);W_(44.75,47.2,"સ્પષ્ટતાની ખાતરી",[("બેઠકમાં ",0),("વિગતવાર માહિતી",1)]);W_(47.5,50.1,"ખેડૂતોની તારીખ!",[("એમણે પણ ",0),("આપી દીધી",1)])
K(b2(110.8),b2(115.6),"4 જાન્યુઆરીએ આવેદન",[("મુકેશભાઈ ડાંગી, ",0),("ખેડૂત આગેવાન",1)]);K(b2(115.8),b2(122.3),"આમરણ ઉપવાસ!",[("18 ગામના ખેડૂતો, ",0),("પ્રાંત કચેરીમાં",1)])
K(b3(88.8),b3(94.6),"મુકેશભાઈ ડાંગી",[("ખેડૂત આગેવાન, ",0),("સુનાવણીમાં રજૂઆત",1)]);K(b3(94.8),b3(98.65),"₹5 ચોરસ ફૂટ!",[("આગેવાનનો દાવો: ",0),("2014-15નો ભાવ",1)]);K(b3(98.85),b3(102.55),"ચાર ગણા, તોય ₹20!",[("આગેવાનનો દાવો: ",0),("નજીવું વળતર",1)])
W_(72.1,75.0,"તમે શું કરો?",[("તમારી જમીન સાથે ",0),("આવું થાય તો",1)]);W_(75.1,76.15,"કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ",1)])
S_=[States(T,two("કામગીરી: થઈ ગઈ","✅","માહિતી: બાકી","❓"),[w_(9.5),w_(10.85)],w_(11.95)),States(T,ticks(["જમીનનો પ્રકાર કોણે બદલ્યો?","કયા હુકમથી બદલ્યો?","ખેડૂતને પૂછ્યું હતું ખરું?"]),[w_(65.85),w_(67.0),w_(68.75),w_(70.1)],w_(71.8))]
BZ=(1.04,.5,.5)
SC=[("MAP",0,1,0,v(13.4),None),("ROAD",0,1,v(13.4),v(18.28),None),(264,1.0,1,v(18.28),v(20.36),F_),("VILL",0,1,v(20.36),v(25.47),None),(271,1.0,1,v(25.47),v(28.6),F_),("ph",0,1,v(28.6),v(30.45),(1.05,.5,.5)),("LAND",0,1,v(30.45),v(36.4),None),("CROP",0,1,v(36.4),b1(60.95),None),
(258,60.95,1,b1(60.95),w_(0),BZ),(269,4.5,1,w_(0),w_(2.95),F_),(272,2.0,1,w_(2.95),w_(5.65),F_),("INFO",0,1,w_(5.65),w_(9.4),None),(270,1.0,1,w_(9.4),w_(11.92),F_),("WED",0,1,w_(11.92),w_(14.0),None),("PROV",0,1,w_(14.0),w_(20.1),None),("SONG",0,1,w_(20.1),w_(27.05),None),("ph",0,1,w_(27.05),w_(29.1),(1.3,.55,.55)),("CORR",0,1,w_(29.1),b3(88.62),None),(262,88.62,1,b3(88.62),w_(37.34),(1.06,.5,.5)),("CAL2",0,1,w_(37.34),w_(40.95),None),
(267,.5,1,w_(40.95),w_(44.6),F_),(268,1.0,1,w_(44.6),w_(47.35),F_),(262,12.5,1,w_(47.35),w_(50.2),(1.05,.5,.5)),("CAL4",0,1,w_(50.2),w_(52.85),None),("FAST",0,1,w_(52.85),b2(110.6),None),(258,110.6,1,b2(110.6),w_(59.24),BZ),("ASK",0,1,w_(59.24),w_(65.6),None),(271,5.0,.75,w_(65.6),w_(71.9),F_),("ph",0,1,w_(71.9),rp(-.02),(1.5,.45,.6)),(262,42,1,rp(-.02),END+.03,(1.05,.5,.5))]
def raw(s,t):
    k=s[0];u=max(0,t-s[3]);D=s[4]-s[3]
    if k in IM: z,cx,cy=s[5];return mutef(T.fit(IM[k],cx,cy,z*(1+.09*u/D),0)) if s in SA else T.fit(IM[k],cx,cy,z*(1+.09*u/D),0)
    if isinstance(k,str):
        r=lambda x:v(x)-s[3];q=lambda x:w_(x)-s[3]
        return dict(LANDA=lambda:SH.land(u,1.35,2.15,0),MAP=lambda:ms.frame(t,s[3],s[4]),ROAD=lambda:SH.road(u),VILL=lambda:SH.vill(u,[r(x) for x in(20.4,21.2,22.0,22.96,23.68,24.64)]),LAND=lambda:SH.land(u,r(32.7),r(34.75)),CROP=lambda:SH.crops(u,[r(37.55),r(38.3),r(38.95)],r(39.55)),INFO=lambda:SH.info(u,q(8.0)),WED=lambda:SH.two(u,0,1,0,q(12.95)),PROV=lambda:SH.two(u,2,3,q(14.02),q(18.0),450),SONG=lambda:SH.road(u,1,D),CORR=lambda:SH.corr(u,q(30.2),q(33.1),q(35.5)),CAL2=lambda:SH.cal2(u),CAL4=lambda:SH.cal4(u,q(51.5)),FAST=lambda:SH.fast(u,q(53.4),q(57.1)),ASK=lambda:SH.ask(u,q(62.05),D))[k]()
    f=CL[k].at(s[1]+u*s[2]);z,cx,cy=s[5];q=T.fit(f,cx,cy,z*(1+.05*u/D),0);return mutef(q) if s in SA else q
RP=np.array(repcard.rep());GF={"LANDA","ROAD","VILL","LAND","CROP","INFO","WED","PROV","SONG","CORR","CAL2","CAL4","FAST"}
def wmark(fr,g,b=0):
    P=[(660,24),(1080,96),(660,96),(1080,24)];P=[(60,700)]*4 if b else P;k=g%5;x,y=P[int(g//5)%4];T.blit(fr,T.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
def over(fr,part,t,s):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if s[0] in GF: T.blit(fr,LG_,20,(150 if s[0] in("LAND","CROP") else 20 if s[0]!="FAST" else 930) if part=="C" else 250)
    elif s[0] not in("MAP","ASK","ph"): wmark(fr,G,s[0]==258)
    if part=="A": T.blit(fr,HD,HX,HY)
    T.cards(fr,LA if part=="A" else L,t)
    if part=="C":
        for q in S_: q.draw(fr,t)
        if t>=rp(-.1): i=ease((t-rp(-.1))/.35);T.blit(fr,RP,20-600*(1-i),30,i)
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
bg=lambda T:fade(bed(T,.05),.2,.6)  # the usual news bed; the owner disliked the dhol beat here
O=AL+IN;IR=jb.R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"
put(vs(0,11.12),0);put(bg(AL),0);put(S["boom"],0)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.2,.8)
put(S["stamp"],1.35,1.4);put(S["whoosh"],2.1)
put(load(IR),AL);src=dict(voice=vo)
bsrc="/mnt/user-data/uploads/98e65275-1000314258.mp4"
rms=lambda x:np.sqrt((x[np.abs(x).max(1)>.02]**2).mean());rv=rms(vo)
for p,o in zip(PC,OF):
    if p[0][0]=="b": x=load(bsrc if p[0]!="b3" else "/mnt/user-data/uploads/1000314428.mp4",p[1],p[2],jb.BITE_AF);x=x*min(3,rv/rms(x))
    else: x=src[p[0]][int(p[1]*SR):int(p[2]*SR)]
    put(fade(x,.02,.05),O+o)
q=bg(TOT-O);t_=np.arange(len(q))/SR;g=np.ones(len(q),np.float32)
for i in(1,3,5): g*=1-.85*np.clip((t_-OF[i]+.3)/.3,0,1)*np.clip((OF[i+1]+.3-t_)/.3,0,1)
put(q*g[:,None],O);put(load(jb.R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
for a,_,_ in L: put(S["whoosh"],O+a,.7);put(S["ding"],O+a+.25,.6)
for z_ in S_:
    for x in z_.times: put(S["whoosh"],O+x,.7);put(S["ding"],O+x+.1,.45)
for x,n in [(v(x),"ding") for x in(20.4,21.2,22.0,22.96,23.68,24.64,37.55,38.3,38.95)]+[(v(13.4),"whoosh"),(v(32.7),"stamp"),(v(34.75),"whoosh"),(v(39.55),"whoosh"),(v(40.55),"stamp"),(w_(8.0),"stamp"),(w_(12.0),"ding"),(w_(12.95),"boing"),(w_(14.05),"whoosh"),(w_(18.0),"boing"),(w_(30.2),"whoosh"),(w_(33.1),"whoosh"),(w_(33.8),"ding"),(w_(35.5),"stamp"),(w_(37.35),"stamp"),(w_(50.25),"boom"),(w_(51.5),"whoosh"),(w_(53.4),"whoosh"),(w_(57.1),"boom"),(w_(59.3),"whoosh"),(w_(62.05),"whoosh"),(rp(0),"whoosh")]+[(w_(20.25+.62*i),"kick") for i in range(11)]: put(S[n],O+x,.9)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix_169.wav"],input=M.tobytes())
import os
if os.environ.get("AUDIO"): sys.exit()
out="1_YouTube_Long_Jhalod_Highway_Khedut_16x9.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","5M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
