# Timbi (Jafrabad, Amreli) 31st December checking, long 16:9: python3 k.py 169 [preview seconds]
# Clips: b_*.mp4 from blur.py (citizens' faces and number plates hidden). No bite (clips have no sound).
import sys,os,subprocess;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]]
import logo0;logo0.mk(.8)
import jb,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
from gfx import *
import gfx,repcard
repcard.POST="રિપોર્ટર, જાફરાબાદ"
V=False;T=Theme(V,"ટીંબી, જિ. અમરેલી");W,H=T.W,T.H;C=T.card
AL,IN=6.95,4.3;V0=7.25;VE=91.38
END=VE-V0+.12;TOT=AL+IN+END+5.3
v=lambda x:x-V0
class Clip:
    def __init__(s,p): s.p,s.i,s.c=p,-1,None
    def at(s,t):
        n=max(0,int(t*30+.01))
        if s.c is None or n<s.i or n>s.i+90: s.c=cv2.VideoCapture(s.p);s.c.set(cv2.CAP_PROP_POS_FRAMES,n);s.i=n-1
        while s.i<n:
            ok,f=s.c.read();s.i+=1
            if ok:s.f=f
        return s.f
CL={k:Clip(f"b_{k}.mp4") for k in("bag","venue","boot","breath","wide","road","plate")}
def mutef(q): return cv2.addWeighted(q,.72,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
bgr=lambda im:np.array(im.convert("RGB"))[...,::-1].copy()
def head():
    a,b="ટીંબી","તા. જાફરાબાદ, જિ. અમરેલી";f,g=F(100),F(38,0);w=int(max(tl(a,f),tl(b,g)))+70;h=160;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head();HX,HY=6,0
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
"LAST":panel("ગયા વર્ષની 31મી: ETV ભારતના અહેવાલ મુજબ",[("🚧","અમરેલી જિલ્લામાં 31 ચેકપોસ્ટ",0),("📋","કુલ કેસ: 131",0),("🍺","એમાંથી 100: પીને ગાડી ચલાવનારા",0),("❓","પીનારો પકડાયો, પીવડાવનારો ક્યાં?",1)]),
"SEA1":panel("જાન્યુઆરી 2026: ધારાબંદર જેટી",[("🌊","દારૂ દરિયામાં બોટથી આવ્યો",0),("🍾","3,259 બોટલ મળી",0),("🏃","આરોપી? ભાગી ગયા!",1)]),
"SEA2":panel("મે 2026: જાફરાબાદનો દરિયાકાંઠો",[("🍾","6,859 બોટલ ઊતરી",0),("🚔","પકડી કોણે? ગાંધીનગરની SMCએ!",0),("⛓️","4 પકડાયા",0),("🌑","11 અંધારામાં ગાયબ",1)]),
"KAH":panel("કહેવત અને હકીકત",[("📖","કહેવત: પાણી પહેલાં પાળ બાંધો",0),("🚧","અહીં પાળ: રસ્તા પર",0),("🌊","અને પાણી: દરિયેથી આવે છે!",1)]),
"LAW":panel("ગુજરાત નશાબંધી ધારો: કલમ 65",[("⚖️","દારૂની હેરફેર: 10 વર્ષ સુધીની જેલ",0),("💰","₹5 લાખ સુધીનો દંડ",1)]),
"ASK":panel("સીધો સવાલ: હર્ષ સંઘવી સાહેબને",[("1️⃣","17 પોઇન્ટ પરથી કેટલો દારૂ પકડાયો?",0),("📅","આંકડો 1 જાન્યુઆરીએ જાહેર કરશો?",0),("2️⃣","ભાગેલા આરોપી ક્યારે પકડાશે?",1)])}
def dark(im,a=.45,bl=5):
    q=cv2.resize(im,(192,108),interpolation=cv2.INTER_AREA);return cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(q,(0,0),bl),(W,H),interpolation=cv2.INTER_CUBIC),alpha=a)
PS=cv2.imread("ps.jpg")
BGR_=dark(T.fit(CL["road"].at(6).copy(),.5,.5),.6);BGW=dark(T.fit(CL["wide"].at(2).copy(),.5,.5),.6);BGB=dark(T.fit(CL["plate"].at(1).copy(),.5,.5),.55);BGP=dark(T.fit(PS,.5,.5),.5,3)
PBG=dict(LAST=BGW,SEA1=BGR_,SEA2=BGR_,KAH=BGB,LAW=BGP,ASK=BGP)
def pan(k,u,q):
    fr=PBG[k].copy();ims=PN[k];n=sum(1 for x in q if u>=x);im=ims[n];X=(W-im.shape[1])//2;Y=(H-T.bh-im.shape[0])//2+8;i=ease(u/.3)
    if n:
        d=u-q[n-1]
        if d<.2: T.blit(fr,ims[n-1],X,Y);T.blit(fr,im,X,Y,d/.2);return fr
    T.blit(fr,im,X,Y+(1-i)*40,i);return fr
# Harsh Sanghavi card (saved cut-out), on the police station photo
def hs():
    p=Image.open(jb.R+"assets/people/harsh_sanghavi_dycm_cutout.png").convert("RGBA");p=p.crop(p.getbbox());k=760/p.height;p=p.resize((int(p.width*k),760),Image.LANCZOS)
    w,h=1500,330;im=Image.new("RGBA",(w+60,h+60+470));im.alpha_composite(shadowed(w,h,30),(0,470));d=ImageDraw.Draw(im);d.rounded_rectangle((30,500,30+w,500+h),22,fill="white");d.rounded_rectangle((30,500,50,500+h),9,fill=RED)
    im.alpha_composite(p,(70,30+470+h-760))
    x=70+p.width+50;d.text((x,500+78),"હર્ષ સંઘવી",font=F(104),fill=RED,anchor="lm");d.text((x,500+178),"નાયબ મુખ્યમંત્રી, ગુજરાત",font=F(52,0),fill=DK,anchor="lm");d.text((x,500+256),"ગૃહ વિભાગ સંભાળે છે",font=F(52,0),fill=GR,anchor="lm");return np.array(im)
HS=hs()
gfx.MapScene.PIN=(706,898);ms=MapScene(T)
LA=[(0,2.6,C("ડેકી, થેલા, ફૂંક!",[("થર્ટી ફર્સ્ટનું ",0),("ચેકિંગ",1)])),(2.7,5.65,C("દારૂ આવે છે ક્યાંથી?",[("રસ્તા પર ",0),("17 નાકા!",1)])),(5.8,AL+1,C("જવાબ અંદર છે!",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
# clip scene: ("c", clip name, source second, speed, start, end)
SA=[("c","boot",1.0,.9,0,.98),("c","bag",.3,.9,.98,1.82),("c","breath",4.0,.9,1.82,2.69),("c","wide",.5,.9,2.69,AL)]
L=[]
def KV(a,b,*x): L.append((v(a),v(b),C(*x)))
KV(7.3,10.3,"ટીંબી ચેકપોસ્ટ",[("તા. જાફરાબાદ, ",0),("જિ. અમરેલી",1)])
KV(10.6,13.8,"અમરેલી પોલીસ એલર્ટ!",[("31 ડિસેમ્બર ",0),("આવી",1)])
KV(14.1,16.4,"17 ચેકિંગ પોઇન્ટ",[("અમરેલી ",0),("જિલ્લામાં",1)])
KV(16.7,19.2,"દીવ તરફની ગાડીઓ",[("દરેક ગાડી ",0),("ઊભી!",1)])
KV(19.5,22.6,"ડેકી, થેલા, ફૂંક!",[("મશીનમાં ",0),("ફૂંક મારો",1)])
KV(23.1,24.6,"કામગીરી સારી છે!",[("શાબાશ, ",0),("સાહેબ",1)])
KV(24.9,26.3,"પણ સવાલ તો પૂછવા પડે",[("સવાલ ",0),("ભારત સેતુના",1)])
KV(84.9,88.4,"તમારા ગામમાં શું હાલત?",[("જવાબ ",0),("કોમેન્ટમાં લખજો",1)])
g=lambda k,a,b,*x:(k,0,1,0,v(a),v(b),[v(t) for t in x])
c=lambda nm,s0,sp,a,b:("c",nm,s0,sp,v(a),v(b))
SC=[("MAP",0,0,1,v(V0),v(10.45),None),c("road",.5,.9,10.45,14.0),c("wide",3.0,.9,14.0,16.55),c("plate",.3,.9,16.55,19.3),
c("boot",.6,.9,19.3,20.55),c("bag",.3,.9,20.55,21.45),c("breath",3.6,.9,21.45,23.0),c("venue",.5,.9,23.0,26.45),
g("LAST",26.45,38.72,29.25,31.05,32.95,37.4),g("SEA1",38.72,47.45,40.0,43.0,45.9),g("SEA2",47.45,58.9,49.8,53.7,56.05,57.1),
g("KAH",58.9,66.0,60.1,62.0,64.0),g("LAW",66.0,72.0,67.6,70.0),("HS",0,0,1,v(72.0),v(76.7),None),g("ASK",76.7,84.75,76.8,79.6,82.2),
c("breath",6.0,.9,84.75,88.55),c("road",5.0,.9,88.55,VE+.2)]
RT=v(88.6);RP=np.array(repcard.rep())
def raw(s,t):
    k=s[0];u=max(0,t-s[4]);D=s[5]-s[4]
    if k=="MAP": return ms.frame(t,s[4],s[5])
    if k=="HS":
        fr=T.fit(PS,.5,.5,1+.06*u/D,0);fr=cv2.convertScaleAbs(fr,alpha=.62);i=ease(u/.4);T.blit(fr,HS,(W-HS.shape[1])//2,H-T.bh-HS.shape[0]+10+(1-i)*60,i);return fr
    if k=="c": q=T.fit(CL[s[1]].at(s[2]+u*s[3]).copy(),.5,.5,1+.05*u/max(D,.1),0);return mutef(q) if s in SA else q
    return pan(k,u,[x-s[4] for x in s[6]])
def wmark(fr,g_):
    k=g_%5;x,y=[(40,560),(1500,560),(40,660),(1500,660)][int(g_//5)%4];T.blit(fr,T.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
def over(fr,part,t,s):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if s[0]=="c" and s[1] not in("breath","bag"): wmark(fr,G)
    if part=="A": T.blit(fr,HD,HX,HY)
    T.cards(fr,LA if part=="A" else L,t)
    if part=="C" and t>=RT: i=ease((t-RT)/.35);T.blit(fr,RP,20-600*(1-i),30,i)
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        n=int(round(s[5]*FPS))-i
        for j in range(n):
            t=i/FPS;fr=raw(s,max(t,s[4]))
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
        s=[s for s in S if s[4]<=t<s[5]][0];fr=raw(s,t);over(fr,part,t,s);o.append(fr)
    n=4;r=[cv2.resize(x,(640,360),interpolation=cv2.INTER_AREA) for x in o]
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st_{MODE}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));print(AL+IN,END,TOT);sys.exit()
S=sfx();M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g_=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g_
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");bg=lambda T_:fade(bed(T_,.05),.2,.6)
O=AL+IN;IR=jb.R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"
put(fade(vo[:int(6.85*SR)]),0);put(bg(AL),0);put(S["stamp"],0,.9)
for x,_,_ in LA[1:]: put(S["whoosh"],x);put(S["ding"],x+.2,.8)
put(load(IR),AL);put(fade(vo[int(V0*SR):]),O)
put(bg(TOT-O),O);put(load(jb.R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
for a,_,_ in L: put(S["whoosh"],O+a,.7);put(S["ding"],O+a+.25,.6)
for s in SC:
    if s[0] in PN:
        put(S["whoosh"],O+s[4],.8)
        for i,x in enumerate(s[6]): put(S["stamp" if i==len(s[6])-1 else "ding"],O+x,.9)
    if s[0]=="HS": put(S["whoosh"],O+s[4],.8);put(S["stamp"],O+s[4]+.35,.9)
put(S["whoosh"],O+RT,.8)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix_169.wav"],input=M.tobytes())
if os.environ.get("AUDIO"): sys.exit()
out="1_YouTube_Long_Timbi_Checking_16x9.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","5M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
