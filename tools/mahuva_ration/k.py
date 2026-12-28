# Mahuva ration dealers, long 16:9: python3 k.py 169 [preview seconds]
import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]]
import logo0;logo0.mk(.8)
import jb,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
from gfx import *
import gfx
from sm import *
import repcard
V=False;T=Theme(V,"મહુવા, જિ. ભાવનગર");W,H=T.W,T.H;C=T.card

AL,IN=7.7,4.3
PC=[("voice",7.88,35.72,.1),("b1",26.12,34.98,.1),("voice",35.98,79.33,.1),("b2",61.95,66.98,.1),("voice",79.36,90.98,.12),("rep",0,3.4,0)]
OF=[];_x=0
for p in PC: OF.append(_x);_x+=p[2]-p[1]+p[3]
END=_x;TOT=AL+IN+END+5.3
def v(x):
    for p,o in zip(PC,OF):
        if p[0]=="voice" and p[1]<=x<=p[2]: return o+x-p[1]
    raise ValueError(x)
b1=lambda x:OF[1]+x-PC[1][1]
b2=lambda x:OF[3]+x-PC[3][1]
rp=lambda x:OF[5]+x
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
    a,b="મહુવા","તાલુકો મહુવા, જિ. ભાવનગર";f,g=F(100),F(38,0);w=int(max(tl(a,f),tl(b,g)))+70;h=160;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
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
        im,d,p=base(w,h);d.rounded_rectangle((p,p,p+w,p+hh),22,fill=RED);d.rectangle((p,p+50,p+w,p+hh),fill=RED);d.text((p+w/2,p+hh/2+3),"દુકાનદારોની માંગણીઓ",font=F(52),fill="white",anchor="mm")
        for i,t in enumerate(items):
            y=p+hh+8+i*rh+rh/2;hot=i==k-1
            if i<k: d.ellipse((p+30,y-22,p+74,y+22),fill=RED if hot else (120,122,130));d.text((p+52,y+2),str(i+1),font=F(30),fill="white",anchor="mm");d.text((p+100,y+3),t,font=F(46,0),fill=RED if hot else DK,anchor="lm")
            else: d.ellipse((p+30,y-22,p+74,y+22),outline=(205,206,212),width=4)
        out.append(im)
    return out

HD=head();HX,HY=6,0
CL={n:Clip(n) for n in(108,109,119)}
IM={n:cv2.imread(n+".jpg") for n in("m1","m2","m3","m4")}
SH=Show2(T)
LA=[(0,.98,C("3 દિવસ!",[("31 ડિસેમ્બર ",0),("છેલ્લી તારીખ",1)])),(1.1,3.55,C("અનાજ કે તાળું?",[("તમારી રેશનની ",0),("દુકાને",1)])),(3.75,6.1,C("છેલ્લી ચેતવણી!",[("મહુવાથી ",0),("સરકારને",1)])),(6.25,AL+1,C("આખી વાત શું છે?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
F_=(1.0,.5,.5)
SA=[("CAL3",0,1,0,1.0,None),("SHOP",0,1,1.0,3.68,(1.45,1)),("m1",0,1,3.68,6.2,(1.12,.55,.42)),(109,1.0,1,6.2,AL,F_)]
L=[]
def K(a,b,*x): L.append((a,b,C(*x)))
def KV(a,b,*x): K(v(a),v(b),*x)
gfx.MapScene.PIN=(794,862);ms=MapScene(T)
KV(7.95,9.45,"મહુવા",[("જિલ્લો ",0),("ભાવનગર",1)]);KV(9.6,11.2,"મામલતદાર કચેરી",[("મહુવા, ",0),("જિ. ભાવનગર",1)]);KV(11.4,14.1,"આવેદનપત્ર",[("રેશનના દુકાનદારો ",0),("પહોંચ્યા",1)]);KV(14.6,18.5,"પોતાનો હિસાબ!",[("રોજ બીજાને તોળનારા, આજે ",0),("માગવા આવ્યા",1)])
KV(19.7,22.2,"CBDC",[("એટલે કે ",0),("ડિજિટલ રૂપિયો",1)]);KV(22.6,25.3,"દબાણ બંધ કરો",[("દુકાનદારોની ",0),("પહેલી માંગ",1)]);KV(25.5,28.0,"અંગૂઠો કે OTP",[("અનાજ આપવા દો, ",0),("બસ!",1)])
KV(28.5,31.4,"જૂની કહેવત",[("દાંત હોય ત્યારે ",0),("ચણા ન હોય",1)]);KV(34.1,35.7,"રિચાર્જ નથી!",[("મોબાઇલમાં ",0),("લોચો",1)])
K(b1(26.3),b1(29.4),"એસોસિએશનના આગેવાન",[("રેશનિંગ એસોસિએશન, ",0),("મહુવા",1)]);K(b1(29.6),b1(34.95),"5 કિલો અનાજ, ₹400?",[("ગરીબ માણસ ",0),("કેવી રીતે કરે?",1)])
KV(36.0,37.5,"હવે કમિશન",[("દુકાનદારોની ",0),("બીજી માંગ",1)])
KV(56.8,58.4,"મજાની વાત!",[("હવે ",0),("ધ્યાનથી સાંભળો",1)]);KV(68.1,69.95,"તોય આવેદન!",[("ખાતું ઘરનું, ",0),("જિલ્લો ઘરનો",1)])
KV(74.2,76.95,"અસહકાર આંદોલન",[("રાજ્યભરમાં ",0),("ચીમકી",1)]);KV(77.1,79.3,"વાત અટકતી નથી",[("હવે સાંભળો ",0),("આગેવાનને",1)])
K(b2(62.0),b2(64.3),"પ્રશ્ન હલ નહીં થાય તો?",[("એસોસિએશનના ",0),("આગેવાન",1)]);K(b2(64.5),b2(66.95),"રાજીનામાં આપીશું!",[("અમે ",0),("તૈયાર છીએ",1)])
KV(79.5,81.7,"રાજીનામાં સુધી!",[("વાત પહોંચી ગઈ, ",0),("સાહેબ!",1)])
S_=[States(T,ticks(["ક્વિન્ટલે ₹300 કમિશન","ઓછામાં ઓછું ₹30,000 કમિશન","75% વિતરણની શરત રદ કરો","સ્વાભાવિક વજન ઘટ મંજૂર કરો","વૃદ્ધ, બીમાર દુકાનદારને સહાયક"]),[v(45.4)]+[v(45.4)+.12*i for i in(1,2,3)]+[v(46.3),v(48.7)],v(51.5)),States(T,two("સાહેબ: સહાયક હાજર","👔","બીમાર: આવેદન આપો","🤒"),[v(51.75),v(53.3)],v(56.65)),States(T,two("અનાજ?","🌾","ફક્ત OTP?","📱"),[v(86.75),v(89.7)],v(90.95))]
S_[0].times=[v(45.35),v(45.35)+.1,v(45.35)+.2,v(45.35)+.3,v(46.3),v(48.75)]
BZ=(1.06,.5,.5)
SC=[("MAP",0,1,0,v(9.52),None),(108,5.0,1,v(9.52),v(11.35),F_),(109,2.0,1,v(11.35),v(14.3),F_),(108,8.6,1,v(14.3),v(18.75),F_),("COIN",0,1,v(18.75),v(22.35),None),("m3",0,1,v(22.35),v(25.42),(1.05,.5,.45)),("THM",0,1,v(25.42),v(28.2),None),("TRI",0,1,v(28.2),b1(26.12),None),
(119,26.12,1,b1(26.12),v(35.98),BZ),("m2",0,1,v(35.98),v(37.6),(1.05,.4,.42)),("COMM",0,1,v(37.6),v(45.4),None),("m4",0,1,v(45.4),v(51.7),(1.05,.5,.45)),(108,12.5,.6,v(51.7),v(56.7),F_),(109,8.0,1,v(56.7),v(58.5),F_),("NIMU",0,1,v(58.5),v(68.1),None),(109,11.0,1,v(68.1),v(70.1),F_),("D31",0,1,v(70.1),v(74.1),None),(119,3.0,1,v(74.1),v(76.98),F_),(119,40.0,1,v(76.98),b2(61.95),(1.12,.5,.5)),
(119,61.95,1,b2(61.95),v(79.36),BZ),("m2",0,1,v(79.36),v(81.82),(1.2,.4,.4)),("ASK",0,1,v(81.82),v(86.72),None),("m1",0,1,v(86.72),rp(-.02),(1.05,.5,.42)),(119,50,1,rp(-.02),END+.03,F_)]
def raw(s,t):
    k=s[0];u=max(0,t-s[3]);D=s[4]-s[3]
    if k in IM: z,cx,cy=s[5];return mutef(T.fit(IM[k],cx,cy,z*(1+.09*u/D),0)) if s in SA else T.fit(IM[k],cx,cy,z*(1+.09*u/D),0)
    if isinstance(k,str):
        r=lambda x:v(x)-s[3]
        return dict(CAL3=lambda:SH.cal3(u),MAP=lambda:ms.frame(t,s[3],s[4]),SHOP=lambda:SH.shop(u,*s[5]),COIN=lambda:SH.coin(u),THM=lambda:SH.thumb(u,r(26.9)),TRI=lambda:SH.tri(u,[r(32.0),r(33.1),r(34.8)]),COMM=lambda:SH.comm(u,r(38.0),r(40.3),r(42.3),r(44.7)),NIMU=lambda:SH.nimu(u,[r(61.95),r(64.85),r(65.75),r(67.05)]),D31=lambda:SH.d31(u,r(73.0)),ASK=lambda:SH.ask2(u,r(84.0),D))[k]()
    f=CL[k].at(s[1]+u*s[2]);z,cx,cy=s[5];q=T.fit(f,cx,cy,z*(1+.05*u/D),0);return mutef(q) if s in SA else q
RP=np.array(repcard.rep());GF={"SHOP","CAL3","COIN","THM","TRI","COMM","NIMU","D31"}
def wmark(fr,g,b=0):
    P=[(660,24),(1080,96),(660,96),(1080,24)];P=[(70,650),(1500,650)]*2 if b else P;k=g%5;x,y=P[int(g//5)%4];T.blit(fr,T.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
def over(fr,part,t,s):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if s[0] in GF: T.blit(fr,LG_,20,20 if part=="C" else 250)
    elif s[0]!="MAP": wmark(fr,G,s[0]==119)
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
put(vs(0,7.62),0);put(bg(AL),0);put(S["boom"],0)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.2,.8)
[put(S["stamp"],.13*i,.8) for i in range(3)];put(S["whoosh"],2.45);put(S["stamp"],3.17,1.5)
put(load(IR),AL);src=dict(voice=vo,rep=load("rep.wav"))
bsrc="/mnt/user-data/uploads/1000314119.mp4"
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
for x,n in((v(19.9),"ding"),(v(26.9),"whoosh"),(v(32.0),"ding"),(v(33.1),"ding"),(v(34.8),"boing"),(v(34.85),"stamp"),(v(38.0),"stamp"),(v(40.3),"stamp"),(v(42.3),"whoosh"),(v(44.75),"stamp"),(v(58.6),"boom"),(v(61.95),"whoosh"),(v(64.85),"stamp"),(v(65.75),"ding"),(v(67.05),"ding"),(v(68.15),"boing"),(v(70.2),"whoosh"),(v(73.0),"stamp"),(v(79.5),"boom"),(v(81.85),"whoosh"),(v(84.0),"whoosh"),(rp(0),"whoosh")): put(S[n],O+x,.9)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix_169.wav"],input=M.tobytes())
import os
if os.environ.get("AUDIO"): sys.exit()
out="1_YouTube_Long_Mahuva_Ration_Dukandar_16x9.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","5M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
