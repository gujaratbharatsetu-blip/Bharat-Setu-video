# Gir Gadhada ration short-weight complaint (29 Dec 2026), long 16:9: python3 k.py [preview seconds...]
import sys,os;ST=[float(x) for x in sys.argv[1:]]
import logo0;logo0.mk(.8)
import jb,numpy as np,cv2,subprocess
from PIL import Image,ImageDraw,ImageFilter
from gfx import *
import gfx,gs
V=False;T=Theme(V,"ગીર ગઢડા, જિ. ગીર સોમનાથ");W,H=T.W,T.H;C=T.card
AL,IN=8.0,4.3;B0,B1,B2,B3=11.25,33.35,33.55,122.16;BT=9.0;BI=7.0  # voice pieces, bite length and bite start in man.mp4
BS=B1-B0+.3;P2=BS+BT+.3;END=P2+B3-B2;TOT=AL+IN+END+5.3
def v(x): return x-B0 if x<B1+.05 else x-B2+P2
A_=jb.R+"assets/";GS_=A_+"places/gir_somnath/"
SRC={"SHOP":"shop.mp4","MAN":"man.mp4","CB":GS_+"girgadhada_nyaymandir_court.jpg","BD":GS_+"girgadhada_court_board.jpg","JS":GS_+"jilla_seva_sadan_gir_somnath.jpg","TS":GS_+"taluka_seva_sadan_girgadhada.jpg","C2":A_+"stock/manthan_bhakti/court2_Michael_D_Beckwith.jpg","C8":A_+"stock/manthan_bhakti/court8_Dragon_White_Munthe.jpg","GV":A_+"stock/unsplash/gavel.jpg"}
class Clip:
    def __init__(s,p):
        s.p,s.i,s.c=p,-1,None;s.st=None if p.endswith("mp4") else cv2.imread(p)
        if s.st is not None and s.st.shape[1]<1900: k=1920/s.st.shape[1];s.st=cv2.resize(s.st,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4)
    def at(s,t):
        if s.st is not None: return s.st
        n=max(0,int(t*30+.01))
        if s.c is None or n<s.i or n>s.i+90: s.c=cv2.VideoCapture(s.p);s.c.set(cv2.CAP_PROP_POS_FRAMES,n);s.i=n-1
        while s.i<n:
            ok,f=s.c.read();s.i+=1
            if ok:s.f=f
        return s.f
def mutef(q): return cv2.addWeighted(q,.72,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
def pfit(f,z=1.0):
    """portrait clip on a 16:9 frame: blurred fill behind, the whole clip upright in the middle"""
    bg=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(f,(96,54)),(0,0),5),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.55)
    h=int((H-T.bh)*z);w=int(f.shape[1]*h/f.shape[0]);q=cv2.resize(f,(w,h),interpolation=cv2.INTER_CUBIC);q=cv2.addWeighted(q,1.4,cv2.GaussianBlur(q,(0,0),3),-.4,0)
    y0=(h-(H-T.bh))//2;q=q[y0:y0+H-T.bh];x=150;bg[0:H-T.bh,x-6:x+w+6]=255;bg[0:H-T.bh,x:x+w]=q;return bg
def lab(t):
    f=F(32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LG_=lab("ગ્રાફિક્સ (પ્રતીકાત્મક)");LF=lab("પ્રતીકાત્મક તસવીર");LV=lab("ગ્રાહકની ફરિયાદ: સત્તાવાર તપાસ બાકી")
def pill(a,b):
    f=F(46);g=F(40,0);w1=int(tl(a,f))+50;w=w1+int(tl(b,g))+50;im=shadowed(w,84,20,14);d=ImageDraw.Draw(im);d.rounded_rectangle((20,20,20+w,104),14,fill="white");d.rounded_rectangle((20,20,20+w1,104),14,fill=RED);d.rectangle((20+w1-14,20,20+w1,104),fill=RED);d.text((20+w1/2,64),a,font=f,fill="white",anchor="mm");d.text((20+w1+(w-w1)/2,64),b,font=g,fill=DK,anchor="mm");return np.array(im)
BP=pill("સાંભળો","ગ્રાહકની ફરિયાદ: સ્થાનિક નાગરિક, ગીર ગઢડા")
def head():
    a,b="ગીર ગઢડા","જિ. ગીર સોમનાથ";f,g=F(100),F(38,0);w=int(max(tl(a,f),tl(b,g)))+70;h=160;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
def desk(z=1.0):
    N,P="રજાક નાયા","જિલ્લા પત્રકાર, ગીર સોમનાથ";f=F(50*z,0);g=F(50*z);k=F(38*z,0);a=int(tl("અહેવાલ",f)+56*z);w=a+int(max(tl(N,g),tl(P,k))+64*z);h=int(150*z);p=30
    im=shadowed(w,h,p,16);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+a,p+h),16,fill=RED);d.rectangle((p+a-18,p,p+a,p+h),fill=RED)
    x=p+a+(w-a)/2;d.text((p+a/2,p+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");d.text((x,p+h*.36),N,font=g,fill=DK,anchor="mm");d.text((x,p+h*.76),P,font=k,fill=RED,anchor="mm");return np.array(im)
HD=head();RP=desk();CL={n:Clip(p) for n,p in SRC.items()}
# hook
LA=[(0,2.1,C("અનાજ પણ ઓનલાઈન?",[("ડિજિટલ ",0),("ઇન્ડિયા",1)])),(2.3,4.9,C("SMSમાં 25, થેલામાં 20!",[("ગીર ગઢડાની ",0),("ફરિયાદ",1)])),(5.05,6.9,C("બાકીનું સર્વરમાં?",[("5 કિલો ",0),("અનાજ",1)])),(7.0,AL+1,C("જુઓ પૂરો અહેવાલ",[("ભારત સેતુ ",0),("ન્યૂઝ",1)]))]
SA=[("SHOP",0,1,0,2.3,(1.0,.5,.5)),("MAN",8.0,1,2.3,5.05,(1.0,.5,.5)),("SHOP",6.0,.6,5.05,AL,(1.0,.5,.5))]
L=[]
def KV(a,b,*x,**k): L.append((v(a),v(b),C(*x,**k)))
KV(11.4,13.2,"ગીર ગઢડા",[("જિલ્લો ",0),("ગીર સોમનાથ",1)]);KV(13.5,17.2,"સસ્તા અનાજની દુકાન",[("મજૂરની ",0),("વૃદ્ધ માતા અનાજ લેવા ગયાં",1)])
KV(30.4,B1,"જાગૃત નાગરિકની નજર પડી",[("ને વાત ",0),("બહાર આવી",1)])
KV(49.6,53.3,"અજાણ, કે આંખ આડા કાન?",[("પુરવઠા વિભાગના ",0),("સાહેબો",1)])
KV(53.7,56.7,"હવે કાયદો સાંભળો",[("ગરીબના ",0),("હકની વાત",1)]);KV(56.95,60.2,"વ્યક્તિ દીઠ 5 કિલો: હક",[("અન્ન સુરક્ષા કાયદો, ",0),("કલમ 3",1)])
KV(60.49,63.3,"આક્ષેપ સાચો ઠરે તો?",[("તોલમાપ કાયદો, ",0),("કલમ 30",1)]);KV(63.5,68.1,"₹10,000 સુધી દંડ",[("કલમ 30: ",0),("પહેલી વાર",1)]);KV(68.31,69.95,"₹20,000 સુધી દંડ",[("કલમ 30: ",0),("બીજી વાર",1)])
KV(70.06,72.6,"1 વર્ષ સુધી જેલ",[("કલમ 30: ",0),("ત્રીજી વાર",1)]);KV(72.81,75.1,"પુરવઠાના હુકમનો ભંગ?",[("આવશ્યક ચીજવસ્તુ ધારો, ",0),("કલમ 7",1)]);KV(75.26,80.8,"3 મહિનાથી 7 વર્ષ કેદ",[("કલમ 7: ",0),("સાબિત થાય તો",1)])
KV(81.09,84.6,"કાયદો કડક, વાપરશે કોણ?",[("સવાલ ",0),("તંત્રને",1)])
KV(97.95,101.4,"સત્તાવાર તપાસ બાકી",[("આ ",0),("ગ્રાહકની ફરિયાદ છે",1)]);KV(101.64,104.4,"દુકાનદારનો પક્ષ પણ બતાવીશું",[("પક્ષ ",0),("મળશે તો",1)])
gfx.MapScene.PIN=(607,912);ms=MapScene(T)
G={"SMS":gs.sms(),"JING":gs.jing(),"PROV":gs.prov(),"SYS":gs.sysm(),"CHK":gs.check(),"HELP":gs.helpl(),"MIN":gs.minister(),"COM":gs.comment()}
def g(k,a,b,*x): return (k,0,1,v(a),v(b),x)
def c_(k,s0,sp,a,b,z=(1.0,.5,.5)): return (k,s0,sp,v(a),v(b),z)
SC=[g("MAP",B0,13.3),c_("SHOP",6.0,.6,13.3,17.4),g("SMS",17.4,25.0,17.4,19.49,22.87,23.9),g("JING",25.0,30.2,25.0,25.15,26.72,27.93,29.11),c_("SHOP",0,.6,30.2,B1+.04),
("MAN",BI,1,BS,BS+BT+.3,(1.0,.5,.5)),
g("PROV",B2,41.6,B2,37.21,39.6),g("SYS",41.6,49.4,41.6,41.81,44.11,46.65,48.3),c_("JS",0,1,49.4,53.5,(1.0,.5,.45)),
c_("CB",0,1,53.5,56.8,(1.0,.5,.3)),c_("C2",0,1,56.8,60.3),c_("GV",0,1,60.3,63.4),c_("C8",0,1,63.4,70.0,(1.0,.5,.55)),c_("BD",0,1,70.0,72.7),c_("CB",0,1,72.7,75.2,(1.08,.5,.3)),c_("C2",0,1,75.2,80.9,(1.1,.4,.5)),
c_("TS",0,1,80.9,84.7,(1.0,.5,.4)),g("CHK",84.7,93.0,84.7,87.69,89.30,90.49,91.6),g("HELP",93.0,97.7,93.0,94.69,96.0),c_("SHOP",0,.35,97.7,104.5),
g("MIN",104.5,115.0,104.5,107.04,109.3,110.83,112.01),g("COM",115.0,118.4,115.0,116.26),c_("MAN",40.0,1,118.4,B3+.05)]
def raw(s,t):
    k=s[0];u=max(0,t-s[3]);D=s[4]-s[3]
    if k=="MAP": return ms.frame(t,s[3],s[4])
    if k in G:
        q=[v(x)-s[3] if x>=B0 else 0 for x in s[5]];q=[max(0,x) for x in q];i=max(j for j,x in enumerate(q) if u>=x-1e-6);a=G[k][STATE0.get(id(s),0)+i];w=u-q[i]
        return cv2.addWeighted(a,w/.2,G[k][STATE0.get(id(s),0)+i-1],1-w/.2,0) if i and w<.2 else a.copy()
    f=CL[k].at(s[1]+u*s[2])
    z,cx,cy=s[5];q=T.fit(f,cx,cy,z*(1+.06*u/D),0)
    return mutef(q) if s in SA else q
STATE0={}
RT=v(118.5)
def wmark(fr,g,R=0):
    k=g%5;x,y=[(40+R,300),(40+R,420)][int(g//5)%2];T.blit(fr,T.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
def over(fr,part,t,s):
    G_=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G_)
    if s[0] in G: T.blit(fr,LG_,20,20)
    elif s[0]!="MAP":
        wmark(fr,G_,1400 if s[0]=="MAN" else 0)
        if s[0] in("C2","C8","GV"): T.blit(fr,LF,20,H-T.bh-80)
        if s[0]=="SHOP" and part=="C" and t<v(97): T.blit(fr,LV,20,H-T.bh-80)
    if part=="C" and BS<=t<BS+BT+.3: T.blit(fr,BP,10,H-T.bh-128,ease((t-BS)/.3))
    if part=="A": T.blit(fr,HD,6,0)
    T.cards(fr,LA if part=="A" else L,t)
    if part=="C" and RT<=t: i=ease((t-RT)/.35);T.blit(fr,RP,20-600*(1-i),30,i)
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
    f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm");y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=68;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
if ST:
    o=[]
    for x in ST:
        part,t=("A",x) if x<AL else ("C",x-AL-IN);S=SA if part=="A" else SC
        if part=="C" and t>=END: o.append(endcard());continue
        s=[s for s in S if s[3]<=t<s[4]][0];fr=raw(s,t);over(fr,part,t,s);o.append(fr)
    n=4;r=[cv2.resize(x,(640,360),interpolation=cv2.INTER_AREA) for x in o]
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite("st.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]),[cv2.IMWRITE_JPEG_QUALITY,82]);print(AL+IN,END,TOT);sys.exit()
S=sfx();t_=np.arange(int(1.1*SR))/SR;S["boom"]=st2(np.sin(2*np.pi*(48*t_+14*np.exp(-t_*9)))*np.exp(-t_*4)*.42)
t_=np.arange(int(.7*SR))/SR;S["boing"]=st2(np.sin(2*np.pi*(170*t_+(9*np.sin(2*np.pi*7*t_)*np.exp(-t_*4))))*np.exp(-t_*5)*.22)
M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);r=lambda x:np.sqrt((x**2).mean())
bg=lambda d:fade(bed(d,.05),.2,.6);O=AL+IN;IR=jb.R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"
put(vs(0,7.95),0);put(bg(AL),0);put(S["boom"],0)
for x,_,_ in LA[1:]: put(S["whoosh"],x);put(S["ding"],x+.2,.8)
put(load(IR),AL);put(vs(B0,B1),O);put(vs(B2,B3),O+P2)
bt=fade(load("man.mp4",BI,BI+BT,jb.BITE_AF),.05,.25);put(bt,O+BS,min(1.3,r(vo)/max(r(bt),1e-4)))
put(bg(v(25.0)),O);put(bg(TOT-O-v(30.2)),O+v(30.2))
du=fade(load(jb.R+"assets/music/lokdayro_instrumental_90s.mp3",4,4+5.6,"loudnorm=I=-16:TP=-1.5"),.3,.6);put(du,O+v(24.8),.24*r(vo)/max(r(du),1e-4))
put(load(jb.R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
for a,_,_ in L: put(S["whoosh"],O+a,.7);put(S["ding"],O+a+.25,.6)
for x,n in [(17.4,"whoosh"),(19.49,"ding"),(22.87,"ding"),(23.9,"stamp"),(23.95,"boing"),(25.0,"whoosh"),(29.11,"boing"),(B2,"whoosh"),(37.21,"stamp"),(39.6,"boing"),(41.6,"whoosh"),(41.81,"ding"),(44.11,"ding"),(46.65,"boom"),(48.3,"stamp"),(63.5,"stamp"),(68.31,"stamp"),(70.06,"boom"),(75.26,"boom"),(84.7,"whoosh"),(87.69,"ding"),(89.30,"ding"),(90.49,"ding"),(91.6,"ding"),(93.0,"whoosh"),(94.69,"ding"),(96.0,"stamp"),(104.5,"whoosh"),(107.04,"ding"),(109.3,"ding"),(110.83,"ding"),(112.01,"stamp"),(113.75,"boom"),(115.0,"whoosh"),(116.26,"ding")]: put(S[n],O+v(x),.9)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix_169.wav"],input=M.tobytes())
if os.environ.get("AUDIO"): sys.exit()
out="1_YouTube_Long_GirGadhada_Anaj_16x9.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix_169.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","5M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
