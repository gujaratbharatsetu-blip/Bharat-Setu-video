# Vijpadi (Savarkundla) PI message during reconstruction, part 2, long 16:9: python3 k.py 169 [preview seconds]
import sys,os,subprocess;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]]
import logo0;logo0.mk(.8)
import jb,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
from gfx import *
import gfx,repcard
V=False;T=Theme(V,"વીજપડી, જિ. અમરેલી");W,H=T.W,T.H;C=T.card
AL,IN=12.95,4.3;B0,B1=57.15,71.25
PC=[("voice",13.25,59.05,.3),("bite",B0,B1,.3),("voice",59.25,118.3,.1),("voice2",0,8.25,.1)]
OF=[];_x=0
for p in PC: OF.append(_x);_x+=p[2]-p[1]+p[3]
END=_x;TOT=AL+IN+END+5.3
v=lambda x:x-13.25 if x<59.15 else OF[2]+x-59.25
b_=lambda x:OF[1]+x-B0
w_=lambda x:OF[3]+x
class Clip:
    def __init__(s,p): s.p,s.i,s.c=p,-1,None
    def at(s,t):
        n=max(0,int(t*30+.01))
        if s.c is None or n<s.i or n>s.i+90: s.c=cv2.VideoCapture(s.p);s.c.set(cv2.CAP_PROP_POS_FRAMES,n);s.i=n-1
        while s.i<n:
            ok,f=s.c.read();s.i+=1
            if ok:s.f=f
        return s.f
CL=Clip("v.mp4")
def mutef(q): return cv2.addWeighted(q,.72,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
bgr=lambda im:np.array(im.convert("RGB"))[...,::-1].copy()
def foot(f,y0,u,D,z=1.0):
    """vertical phone footage in a 16:9 frame: sharp centre panel, blurred sides"""
    h=int(405/z);w=int(360/z);y=int(np.clip(y0+14*u/max(D,.1),0,640-h));x=(360-w)//2;p=cv2.resize(f[y:y+h,x:x+w],(960,1080),interpolation=cv2.INTER_CUBIC);p=cv2.addWeighted(p,1.4,cv2.GaussianBlur(p,(0,0),2.5),-.4,0)
    b=cv2.resize(f[y:y+h],(192,108),interpolation=cv2.INTER_AREA);b=cv2.resize(cv2.GaussianBlur(b,(0,0),3),(W,H),interpolation=cv2.INTER_CUBIC);b=cv2.convertScaleAbs(b,alpha=.6);b[:,480:1440]=p;b[:,474:480]=255;b[:,1440:1446]=255;return b
def head():
    a,b="વીજપડી","તા. સાવરકુંડલા, જિ. અમરેલી";f,g=F(100),F(38,0);w=int(max(tl(a,f),tl(b,g)))+70;h=160;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head();HX,HY=6,0
# ---- panels: title bar and rows that appear one by one
def panel(title,rows,w=1640,rh=138,ts=62,fs=66):
    out=[];hh=104;h=hh+len(rows)*rh+26
    for k in range(len(rows)+1):
        im=shadowed(w,h,30);d=ImageDraw.Draw(im);p=30;d.rounded_rectangle((p,p,p+w,p+h),22,fill="white");d.rounded_rectangle((p,p,p+w,p+hh+20),22,fill=RED);d.rectangle((p,p+hh,p+w,p+hh+20),fill="white")
        f=F(ts)
        while tl(title,f)>w-80: f=F(f.size-2)
        d.text((p+w/2,p+hh/2+3),title,font=f,fill="white",anchor="mm")
        for i,(em,t,hot) in enumerate(rows[:k]):
            y=p+hh+14+i*rh;last=(i==k-1)
            if hot: d.rounded_rectangle((p+18,y+6,p+w-18,y+rh-6),16,fill=RED)
            elif i%2==0: d.rounded_rectangle((p+18,y+6,p+w-18,y+rh-6),16,fill=(244,244,247))
            e=emoji(em,78);im.alpha_composite(e,(p+44,int(y+rh/2-e.height/2)));f=F(fs)
            while tl(t,f)>w-220: f=F(f.size-2)
            d.text((p+150,y+rh/2+3),t,font=f,fill="white" if hot else (RED if last else DK),anchor="lm")
        out.append(np.array(im))
    return out
PN={
"FACT":panel("21 ડિસેમ્બર: વીજપડીની ઘટના",[("👩","શિલ્પાબેન સોલંકી, ઉંમર 20 વર્ષ",0),("🌾","ભમર રોડ પર ખેતરમાં કામ કરતાં હતાં",0),("👁️","ભાઈ-બહેનની નજર સામે હુમલો",0),("🕯️","ગળે છરીના ઘા, ઘટનાસ્થળે જ મોત",1)]),
"FIR":panel("પોલીસ ફરિયાદ મુજબ",[("📝","ફરિયાદી: પિતા બીજલભાઈ સોલંકી",0),("1️⃣","આરોપ: અવેજ ઉર્ફે જેડી સુમરા",0),("2️⃣","આરોપ: એઝાઝ ઉર્ફે અજ્જુ",0),("💔","કારણ: બીજે લગ્નની વાતનું મનદુઃખ",1)]),
"KAH":panel("કહેવત અને હકીકત",[("✅","વાત સો ટકા સાચી, સાહેબ!",0),("📖","કહેવત: ન્યાયમાં દેર છે, અંધેર નથી",0),("⏱️","અહીં: પોલીસને દેર પોસાતી નથી!",0),("🛣️","ચુકાદો સીધો રસ્તા પર!",1)]),
"DGP":panel("પોલીસનો પોતાનો ચોપડો",[("📌","તારીખ: 12 મે 2026",0),("👮","રાજ્યના પોલીસ વડા ડૉ. કે.એલ.એન. રાવ",0),("📜","આખા રાજ્યની પોલીસ માટે પરિપત્ર",1)]),
"BAN":panel("DGPનો પરિપત્ર: આટલું કરવાનું નહીં",[("❌","આરોપીને જાહેરમાં ફેરવવા નહીં",0),("❌","જાહેરમાં બેસાડવા નહીં",0),("❌","માફી મંગાવવી નહીં",0),("❌","જાહેરમાં માર મારવો નહીં",0),("⚠️","ભંગ કરે તો: કડક ખાતાકીય પગલાં",1)],rh=126),
"LAW":panel("હત્યાની સજા: BNS કલમ 103(1)",[("⚖️","ફાંસી અથવા આજીવન કેદ, અને દંડ",0),("🏛️","સજા અદાલત આપે, પુરાવાના આધારે",0),("👏","રસ્તા પર: તાળીઓ મળે, સજા નહીં",1)]),
"JUS":panel("શિલ્પાને સાચો ન્યાય ક્યારે?",[("📂","જ્યારે ચાર્જશીટ મજબૂત હશે",0),("🏛️","જ્યારે કેસ કોર્ટમાં ટકશે",1)]),
"ASK":panel("સવાલ: ગૃહ વિભાગ અને અમરેલી પોલીસને",[("1️⃣","વીડિયોમાં જે દેખાય છે, એ પરિપત્રનો ભંગ છે?",0),("🔍","એની તપાસ થશે?",0),("2️⃣","કેસ ઝડપથી કોર્ટમાં ચાલશે?",0),("💬","તમારો જવાબ કોમેન્ટમાં લખજો",1)],rh=126,fs=60)}
def dark(im,a=.45,bl=5):
    q=cv2.resize(im,(192,108),interpolation=cv2.INTER_AREA);return cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(q,(0,0),bl),(W,H),interpolation=cv2.INTER_CUBIC),alpha=a)
PS=cv2.imread("ps.jpg");SW=cv2.imread("sw.jpg")
BGF=dark(T.fit(cv2.resize(cv2.imread("f46.png"),None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC),.5,.5));BGP=dark(T.fit(PS,.5,.5),.5,3);BGS=dark(T.fit(SW,.5,.5),.5,3)
PBG=dict(FACT=BGF,FIR=BGF,KAH=BGF,DGP=BGP,BAN=BGP,LAW=BGF,JUS=BGF,ASK=BGS)
def pan(k,u,q):
    fr=PBG[k].copy();ims=PN[k];n=sum(1 for x in q if u>=x);im=ims[n];X=(W-im.shape[1])//2;Y=(H-T.bh-im.shape[0])//2+8;i=ease(u/.3)
    if n:
        d=u-q[n-1]
        if d<.2: T.blit(fr,ims[n-1],X,Y);T.blit(fr,im,X,Y,d/.2);return fr
    T.blit(fr,im,X,Y+(1-i)*40,i);return fr
gfx.MapScene.PIN=(733,823);ms=MapScene(T)
LA=[(0,2.95,C("દોરડાં, માથાં નીચાં!",[("સામે ",0),("આખું ગામ",1)])),(3.25,8.25,C("રસ્તા પર 'પાઠ'!",[("હત્યાકેસના આરોપીઓને ",0),("પોલીસનો પાઠ",1)])),(8.5,11.9,C("વડાનો હુકમ શું?",[("પોલીસના પોતાના ",0),("વડાનો હુકમ",1)])),(12.05,AL+1,C("જવાબ અંદર છે!",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
# (kind, source second, speed, start, end, y0 or times)
SA=[("c",24.2,.8,0,3.1,150),("c",1.5,.8,3.1,5.8,40),("c",28.5,.8,5.8,8.4,150),("c",44.5,.7,8.4,AL,170)]
L=[]
def KV(a,b,*x,f=v): L.append((f(a),f(b),C(*x)))
KV(13.3,16.6,"વીજપડી",[("તા. સાવરકુંડલા, ",0),("જિ. અમરેલી",1)])
KV(37.1,40.9,"કલાકોમાં ઝડપાયા!",[("સાવરકુંડલા ",0),("રૂરલ પોલીસ",1)]);KV(41.1,43.4,"પૂરા માર્ક!",[("આ કામ માટે ",0),("પોલીસને શાબાશી",1)])
KV(43.7,46.1,"રી-કન્સ્ટ્રક્શન",[("ઘટનાસ્થળે ",0),("પંચનામું",1)]);KV(46.3,49.5,"પંચનામું કે પ્રવચન?",[("વીડિયો ",0),("વાયરલ",1)])
KV(51.1,52.7,"દોરડે બાંધેલા",[("વીડિયોમાં ",0),("દેખાય છે",1)]);KV(52.8,55.3,"હાથ જોડેલા, માથાં નીચાં",[("ચારે બાજુ ",0),("ભીડ",1)]);KV(55.8,58.95,"ખુલ્લો સંદેશો",[("પી.આઈ. ",0),("જયેશ ચૌધરી",1)])
L.append((b_(B0)+.2,b_(B0)+6.2,C("પી.આઈ. જયેશ ચૌધરી",[("સાવરકુંડલા ",0),("રૂરલ પોલીસ",1)],"બાઈટ")));L.append((b_(B0)+6.4,b_(B1),C("\"છાવરવામાં નહીં આવે\"",[("ગુનેગારોને ",0),("પી.આઈ.નો સંદેશો",1)],"બાઈટ")))
KV(86.9,89.3,"પરિપત્ર પહોંચ્યો નથી?",[("સાવરકુંડલા ",0),("સુધી",1)]);KV(89.6,92.2,"કે વીડિયો મોટો?",[("વાયરલ વીડિયો સામે ",0),("પરિપત્ર",1)])
g=lambda k,a,b,*x:(k,0,1,v(a),v(b),[v(t) for t in x])
c=lambda s0,sp,a,b,y0,f=v:("c",s0,sp,f(a),f(b),y0)
SC=[("MAP",0,1,v(13.25),v(16.66),None),g("FACT",16.66,24.79,16.7,18.9,20.9,22.5),g("FIR",24.79,37.0,24.85,27.9,30.3,31.75),
("ps",0,1,v(37.0),v(43.45),(1.0,.5,.5)),c(0.3,.85,43.45,49.55,40),c(24.0,.85,49.55,55.6,150),c(45.5,.8,55.6,59.15,170),
("c",B0,1,b_(B0)-.1,b_(B1)+.2,170),
g("KAH",59.2,68.9,59.35,61.3,65.0,67.2),g("DGP",68.9,76.64,71.5,73.2,75.9),g("BAN",76.64,86.88,76.7,78.98,80.6,82.0,83.4),
c(36.5,.8,86.88,89.5,170),c(40.0,.8,89.5,92.3,170),g("LAW",92.3,103.4,93.2,96.9,100.0),g("JUS",103.4,109.1,105.5,107.5),
("ASK",0,1,v(109.1),w_(5.23),[v(112.6),v(117.4),w_(0.05),w_(4.2)]),("c",74.5,.8,w_(5.23),w_(8.25)+.12,190)]
RT=w_(5.26);RP=np.array(repcard.rep())
def raw(s,t):
    k=s[0];u=max(0,t-s[3]);D=s[4]-s[3]
    if k=="MAP": return ms.frame(t,s[3],s[4])
    if k=="ps": z,cx,cy=s[5];return T.fit(PS,cx,cy,z*(1+.07*u/D),0)
    if k=="c": q=foot(CL.at(s[1]+u*s[2]),s[5],u,D);return mutef(q) if s in SA else q
    return pan(k,u,[x-s[3] for x in s[5]])
def wmark(fr,g):
    k=g%5;x,y=[(40,520),(1500,520),(40,640),(1500,640)][int(g//5)%4];T.blit(fr,T.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
def over(fr,part,t,s):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if s[0]=="c": wmark(fr,G)
    if part=="A": T.blit(fr,HD,HX,HY)
    T.cards(fr,LA if part=="A" else L,t)
    if part=="C" and t>=RT: i=ease((t-RT)/.35);T.blit(fr,RP,20-600*(1-i),30,i)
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
        part,t=("A",x) if x<AL else ("C",x-AL-IN);S=SA if part=="A" else SC
        if part=="C" and t>=END: o.append(endcard());continue
        s=[s for s in S if s[3]<=t<s[4]][0];fr=raw(s,t);over(fr,part,t,s);o.append(fr)
    n=4;r=[cv2.resize(x,(640,360),interpolation=cv2.INTER_AREA) for x in o]
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st_{MODE}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));print(AL+IN,END,TOT,OF);sys.exit()
S=sfx();M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");v2=load("voice2.wav");bi=load("src.mp4",B0,B1,BITE_AF);r_=lambda x:np.sqrt((x**2).mean());bi=bi*min(1.6,.8*r_(vo)/r_(bi))
bg=lambda T_:fade(bed(T_,.05),.2,.6)
O=AL+IN;IR=jb.R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"
put(fade(vo[:int(12.92*SR)]),0);put(bg(AL),0);put(S["stamp"],0,.9)
for x,_,_ in LA[1:]: put(S["whoosh"],x);put(S["ding"],x+.2,.8)
put(load(IR),AL)
for p,o in zip(PC,OF):
    src={"voice":vo,"voice2":v2}.get(p[0]);put(fade(bi,.15,.25) if src is None else fade(src[int(p[1]*SR):int(p[2]*SR)]),O+o)
put(bg(TOT-O),O);put(load(jb.R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
for a,_,_ in L: put(S["whoosh"],O+a,.7);put(S["ding"],O+a+.25,.6)
for s in SC:
    if s[0] in PN:
        put(S["whoosh"],O+s[3],.8)
        for i,x in enumerate(s[5]): put(S["stamp" if PN[s[0]] and i==len(s[5])-1 else "ding"],O+x,.9)
put(S["whoosh"],O+RT,.8)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix_169.wav"],input=M.tobytes())
if os.environ.get("AUDIO"): sys.exit()
out="1_YouTube_Long_Vijpadi_PI_Sandesh_16x9.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","5M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
