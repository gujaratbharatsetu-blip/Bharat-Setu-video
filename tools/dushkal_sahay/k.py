# Upleta KING film protest (29 Dec 2026): 16:9 long video. python3 k.py [preview seconds...]
import sys,os,math
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
import jb
def lg(w):
    L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L=L.resize((w,int(L.height*w/L.width)),Image.LANCZOS)
    im=Image.new("RGBA",(L.width+24,L.height+24));s=Image.new("RGBA",im.size);s.paste((0,0,0,130),(12,15),L.getchannel("A"));im=Image.alpha_composite(s.filter(ImageFilter.GaussianBlur(5)),im);im.alpha_composite(L,(12,12));return [np.array(im)]
R=jb.R;jb.santa=lg
from gfx import *
STILL=[float(x) for x in sys.argv[1:]];T=Theme(False,"દેવભૂમિ દ્વારકા • જામનગર • પોરબંદર • કચ્છ");W,H=T.W,T.H
def toli(w,h):
    q=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-c:v","libvpx-vp9","-i",R+"assets/brand/newyear_2027/logo_toli_both.webm","-vf",f"fps=30,scale={w}:{h}","-f","rawvideo","-pix_fmt","rgba","-"],capture_output=True).stdout,np.uint8).reshape(-1,h,w,4);return list(q)
T.sant=toli(490,296);T.SX,T.SY=1422,8
NAME="Dushkal_Sahay";REP="અસ્લમ ગાહા"
AL,IN,V0,VE=8.6,4.3,9.05,104.15;VB=55.0;BA,BZ=0,8.5;BG=.3+(BZ-BA)+.3
B=lambda v:v-V0+(BG if v>VB+.01 else 0);BS=B(VB)+.3;END=B(VE);TOT=AL+END+IN+5.3
def _wm(fr,G):
    w=T.wm.shape[1];P=[(50,830),(W-w-50,850),(50,880),(W-w-50,820)];k=G%5;x,y=P[int(G//5)%4];T.blit(fr,T.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
T.watermark=_wm
C_=T.card;WB=np.dstack([np.repeat(np.linspace(255,226,H)[:,None],W,1).astype(np.uint8)]*3)
def tag(t):
    f=F(30,0);w=int(tl(t,f))+36;im=Image.new("RGBA",(w,50));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,49),9,fill=(25,25,30,205));d.text((w/2,27),t,font=f,fill="white",anchor="mm");return np.array(im)
def txt(d,x,y,s,z,c=DK,b=1,an="mm",mw=None):
    f=F(z,b)
    while mw and d.textlength(s,f)>mw: f=F(f.size-2,b)
    d.text((x,y),s,font=f,fill=c,anchor=an)
def layer(fn): im=Image.new("RGBA",(W,H));fn(im,ImageDraw.Draw(im));return np.array(im)
def pop(fr,a,cx,cy,u):
    if u<=0:return
    z=ease(u/.3)*(1+.12*math.sin(min(1,u/.3)*math.pi));q=cv2.resize(a,None,fx=max(.05,z),fy=max(.05,z),interpolation=cv2.INTER_AREA) if u<.32 else a;T.blit(fr,q,cx-q.shape[1]/2,cy-q.shape[0]/2,min(1,u/.15))
def box(w,h,fn,hot=0):
    im,d,p=base(w,h)
    if hot: d.rounded_rectangle((p,p,p+w,p+h),22,fill=RED)
    fn(im,d,p);return np.array(im)
def pan(e,a_,b_,hot=0,w=720): return box(w,600,lambda im,d,p:(im.alpha_composite(emoji(e,220),(int(p+w/2-110),p+45)),txt(d,p+w/2,p+375,a_,88,"white" if hot else DK,mw=w-50),txt(d,p+w/2,p+500,b_,72,"white" if hot else GR,0,mw=w-50)),hot)
hd=lambda s,c=DK:layer(lambda im,d:txt(d,800,110,s,110,c,mw=1400))
big=lambda s,c=DK,z=84:layer(lambda im,d:txt(d,960,915,s,z,c,mw=1700))
def multi(head,ps,note=None,nt=None):
    """white graphic: heading, 2 or 3 panels that pop at their voice times, optional line at the bottom"""
    n=len(ps);xs=(540,1380) if n==2 else (330,960,1590)
    def f(t,x,y):
        fr=WB.copy();T.blit(fr,head,0,0,min(1,(t-x)/.25))
        for (a,tt),cx in zip(ps,xs): pop(fr,a,cx,545,t-tt)
        if note is not None:
            if note.shape[1]==W: T.blit(fr,note,0,0,ease((t-(nt or x+.3))/.3))
            else: T.blit(fr,note,(W-note.shape[1])//2,925,ease((t-(nt or x+.3))/.3))
        return fr
    return f

def W_(): return WB.copy()
def H1(s,c=DK,y=150,z=96): return layer(lambda im,d:txt(d,720,y,s,z,c,mw=1300))
def CH(s,z,c,y,x=960,mw=1700,b=1): return layer(lambda im,d:txt(d,x,y,s,z,c,b,mw=mw))
def seq(parts,bg=None):
    """parts: (layer or sprite, voice time, position or None)"""
    def f(t,x,y):
        fr=W_()
        for a,v,pos in parts:
            u=t-B(v)
            if pos is None: T.blit(fr,a,0,int((1-ease(u/.3))*30),min(1,max(0,u/.25)))
            else: pop(fr,a,pos[0],pos[1],u)
        return fr
    return f
def em(e,s): return np.array(emoji(e,s))
def chip(a,b_,w=500,h=230,hot=0): return box(w,h,lambda im,d,p:(txt(d,p+w/2,p+h*.38,a,76,"white" if hot else RED,mw=w-40),txt(d,p+w/2,p+h*.77,b_,46,"white" if hot else GR,0,mw=w-40)),hot)
# map of the four districts
def mapf(t,a,b):
    fr=W_();u=t-a
    m=Image.open("gujmap.png").convert("RGBA");return fr
M0=Image.open("gujmap.png").convert("RGBA");k=940/M0.height;M0=M0.resize((int(M0.width*k),940),Image.LANCZOS)
def mapbase():
    im=Image.new("RGBA",(W,H));al=M0.getchannel("A");col=Image.new("RGBA",M0.size,(228,225,222,255));ed=al.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.MaxFilter(3))
    im.paste(col,(60,60),al);im.paste(Image.new("RGBA",M0.size,RED+(255,)),(60,60),ed);return np.array(im)
MB=mapbase()
def lab(s): 
    f=F(46);w=int(tl(s,f))+50;im=Image.new("RGBA",(w,80));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,79),16,fill=RED);d.text((w/2,44),s,font=f,fill="white",anchor="mm");return np.array(im)
PT=[("દેવભૂમિ દ્વારકા",230,590,9.3,(-20,-70)),("જામનગર",430,555,10.5,(90,-20)),("પોરબંદર",340,725,11.4,(-30,70)),("કચ્છ",330,290,12.3,(0,-70))]
LBS=[lab(p[0]) for p in PT];PIN=em("📍",90)
MT=CH("ચાર જિલ્લામાં",70,DK,480,1540,700);MT2=CH("દુષ્કાળ!",150,RED,620,1540,700)
def MAP(t,a,b):
    fr=W_();T.blit(fr,MB,0,0)
    for (n,x,y,v,off),L in zip(PT,LBS):
        X,Y=60+x*k,60+y*k;u=t-B(v)
        pop(fr,PIN,X,Y-40,u);pop(fr,L,max(150,X+off[0]),Y+off[1],u-.1)
    T.blit(fr,MT,0,0,ease((t-B(9.4))/.3));T.blit(fr,MT2,0,0,ease((t-B(10.2))/.3));return fr
DEC=seq([(H1("સરકારે પોતે જાહેર કર્યો",DK),13.3,None),(chip("4","જિલ્લા",520,330),13.4,(400,560)),(chip("23","તાલુકા",520,330),14.6,(960,560)),(chip("દુષ્કાળ","સરકારી જાહેરાત",520,330,1),16.2,(1520,560))])
LS=seq([(em("🏛️",420),18.1,(960,430)),(CH("લોકસભામાં શું ખૂલ્યું?",130,RED,800),18.3,None)])
ST=[("મહારાષ્ટ્ર",30221,20.9),("કર્ણાટક",22400,24.3),("તેલંગણા",20046,26.85),("રાજસ્થાન",4024,30.25),("આંધ્ર પ્રદેશ",1873,32.55),("ગુજરાત",0,34.6)]
HDB=H1("NDRF પાસે માગેલી સહાય",DK,140,84);NOTE=CH("લોકસભામાં કેન્દ્ર સરકારનો લેખિત જવાબ (₹ કરોડ)",38,GR,975,720,1300,0)
NIL=lab("કંઈ માગ્યું નથી!")
def BAR(t,a,b):
    im=Image.new("RGBA",(W,H));d=ImageDraw.Draw(im)
    for i,(n,v,tt) in enumerate(ST):
        u=t-B(tt)
        if u<0: continue
        y=290+i*112;g=ease(u/.6);c=RED if n=="ગુજરાત" else DK
        txt(d,420,y,n,58,c,an="rm")
        if v:
            wd=int(720*v/30221*g);d.rounded_rectangle((450,y-38,450+max(20,wd),y+38),10,fill=(190,140,40) if i else (160,110,30));txt(d,470+max(20,wd),y,f"₹{int(v*g):,}",48,DK,an="lm")
        else: d.rounded_rectangle((450,y-38,470,y+38),6,fill=RED)
    fr=W_();T.blit(fr,HDB,0,0);T.blit(fr,NOTE,0,0);T.blit(fr,np.array(im),0,0);pop(fr,NIL,800,850,t-B(36.6));return fr
PRO=seq([(H1("કહેવત છે ને...",GR),38.4,None),(CH("“મોસાળમાં જમણવાર ને મા પીરસનારી”",84,DK,420),38.6,None),(em("🍽️",260),40.6,(960,620)),(CH("પણ ભાણેજે થાળી જ ન માંડી!",110,RED,870),40.8,None)])
SON=seq([(em("🎵",200),43.4,(300,330)),(em("🚂",300),43.6,(960,330)),(em("🎶",200),43.9,(1620,330)),(CH("“ડબલ એન્જિન, ડબલ શાન,",110,DK,660),43.6,None),(CH("અરજી લખતાં નીકળે જાન!”",120,RED,830),45.6,None)])
NXT=seq([(em("✋",300),48.65,(960,380)),(CH("પણ અસલી વાત હજી બાકી છે!",120,RED,750),48.75,None)])
SIGN=seq([(H1("ઈસુદાન ગઢવીનો આક્ષેપ",RED),55.4,None),(em("✍️",320),56.2,(960,500)),(CH("“CMને મેમોરેન્ડમ પર સહીનો પણ સમય નથી”",82,DK,830),56.4,None),(tag("AAP પ્રદેશ પ્રમુખનો આક્ષેપ"),55.6,(960,950))])
AID=seq([(H1("સરકારે શું આપ્યું? (હેક્ટરે)",DK),61.0,None),(chip("₹8,500","પહેલાં",480,280),61.4,(420,500)),(em("➡️",170),63.0,(810,500)),(chip("₹11,000","હવે",580,280,1),63.6,(1260,500)),(CH("પણ 2 હેક્ટર સુધી જ",84,DK,790),65.2,None),(CH("વધુમાં વધુ ₹22,000",104,RED,920),67.0,None)])
OLD=seq([(H1("જૂનો હિસાબ: 2018નો દુષ્કાળ",DK),69.0,None),(chip("₹1,725 કરોડ","ગુજરાતે માગ્યા",760,340),71.8,(500,560)),(chip("₹127.60 કરોડ","કેન્દ્રે મંજૂર કર્યા",760,340,1),74.8,(1400,560)),(CH("સ્ત્રોત: ગૃહ મંત્રાલયની અખબારી યાદી, જાન્યુઆરી 2019",36,GR,940,b=0),71.8,None)])
FEAR=seq([(em("🤔",330),78.0,(960,380)),(CH("“ઓછું મળશે” એ બીકે",100,DK,680),78.2,None),(CH("માગ્યું જ નહીં?",150,RED,860),79.6,None)])
def face(fn,n,r):
    im,d,p=base(520,620);q=Image.open(R+"website/neta/"+fn+".webp").convert("RGB").resize((420,420),Image.LANCZOS);im.paste(q,(p+50,p+30));txt(d,p+260,p+505,n,58,DK,mw=490);txt(d,p+260,p+575,r,48,RED,0,mw=490);return np.array(im)
CMS=seq([(H1("અરજી ક્યારે મોકલશો?",RED),81.1,None),(face("m41","ભૂપેન્દ્ર પટેલ","મુખ્યમંત્રી"),81.7,(500,630)),(face("m105","જીતુ વાઘાણી","કૃષિ મંત્રી"),83.6,(1220,630))])
MPS=seq([(H1("દિલ્હીમાં બોલશો ક્યારે?",RED),86.15,None),(chip("પૂનમબેન માડમ","સાંસદ, જામનગર",560,300),87.1,(340,560)),(chip("મનસુખ માંડવિયા","સાંસદ, પોરબંદર",560,300),88.6,(960,560)),(chip("વિનોદ ચાવડા","સાંસદ, કચ્છ",560,300),89.9,(1580,560))])
OPP=seq([(H1("વિપક્ષ પણ સાંભળે!",DK),93.8,None),(em("🌾",320),95.0,(960,500)),(CH("નિવેદનથી ઘાસચારો ઊગતો નથી!",108,RED,850),95.2,None)])
COW=seq([(H1("માલધારી પૂછે છે...",DK),97.9,None),(em("🐄",380),98.4,(960,500)),(CH("ઢોર વાઇબ્રન્ટનાં બેનર ખાશે?",112,RED,850),99.0,None),(CH("કોમેન્ટમાં લખજો",80,DK,980),101.2,None)])
fn=dict(MAP=MAP,DEC=DEC,LS=LS,BAR=BAR,PRO=PRO,SON=SON,NXT=NXT,SIGN=SIGN,AID=AID,OLD=OLD,FEAR=FEAR,CMS=CMS,MPS=MPS,OPP=OPP,COW=COW)
CL={"src":"src.mp4","bite":"bite.mp4"}
s=lambda a,b,c,st,cx=.5,cy=.5,z=1.:("s",(c,st,cx,cy,z),a,b);g=lambda n,a,b:(n,None,a,b)
SA=[s(0,2.9,"src",24.0,.52,.5,1.05),s(2.9,5.6,"src",98.0,.52,.32,1.6),s(5.6,AL,"src",170.0,.5,.4,1.35)]
def G(n,a,b): return g(n,B(a),B(b))
SB=[g("MAP",0,B(13.2)),G("DEC",13.2,18.05),G("LS",18.05,20.75),G("BAR",20.75,38.3),G("PRO",38.3,43.35),G("SON",43.35,48.55),G("NXT",48.55,50.85),
s(B(50.85),BS,"src",98.0,.5,.45,1.15),s(BS,BS+BZ+.3,"bite",BA,.5,.45,1.),
G("SIGN",55.3,60.6),G("AID",60.6,69.0),G("OLD",69.0,77.75),G("FEAR",77.75,81.3),G("CMS",81.3,86.35),G("MPS",86.35,93.5),G("OPP",93.5,97.75),G("COW",97.75,102.35),s(B(102.35),END,"src",196.0,.5,.45,1.1)]
LA=[(0,2.8,C_("5 રાજ્યોએ માગ્યા કરોડો!",[("દુષ્કાળ માટે ",0),("કેન્દ્ર પાસે",1)])),(3.0,5.5,C_("ગુજરાતે કેટલા?",[("ચાર જિલ્લા ",0),("સૂકાભઠ",1)])),(5.7,AL+1,C_("જુઓ પૂરો અહેવાલ",[("જવાબ ",0),("અંદર છે",1)]))]
LB=[(B(50.95),BS-.05,C_("ઈસુદાન ગઢવી",[("પ્રદેશ પ્રમુખ, ",0),("આમ આદમી પાર્ટી",1)])),(BS+.15,BS+BZ,C_("“11 હજાર આપી નાટક”",[("ઈસુદાન ગઢવીનો ",0),("આક્ષેપ",1)]))]
def rep():
    f,g_=F(44,0),F(52);t=REP;a=int(tl("અહેવાલ",f)+50);w=a+int(tl(t,g_)+60);h=112;p=30;im=shadowed(w,h,p,16);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+a,p+h),16,fill=RED);d.rectangle((p+a-18,p,p+a,p+h),fill=RED)
    d.text((p+a/2,p+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");d.text((p+a+(w-a)/2,p+h/2+4),t,font=g_,fill=DK,anchor="mm");return np.array(im)
RP=rep();RT=B(102.45)
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((640,470),Image.LANCZOS);y=50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+60
    d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=110;f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=72;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def raw(sc,f,t,mute):
    n,p,a,b=sc
    if n=="s": q=T.fit(f,p[2],p[3],p[4]*(1+.012*(t-a)))
    else: q=fn[n](t,a,b)
    if mute: q=cv2.addWeighted(q,.72,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
    return q
def draw(fr,part,t,n):
    G=t if part=="A" else AL+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if n=="s" and not(part=="C" and BS<=t<BS+BZ+.3): T.watermark(fr,G)
    T.cards(fr,LA if part=="A" else LB,t)
    if part=="C" and t>=RT and n=="s": i=ease((t-RT)/.35);T.blit(fr,RP,20-(1-i)*900,20,i)
def its(sc,off,n): return frames(CL[sc[1][0]],sc[1][1]+off,n) if sc[0]=="s" else (None for _ in range(n))
def play(S,part,sink):
    prev=None;i=0
    for sc in S:
        n=int(round(sc[3]*FPS))-i
        for j,f in enumerate(its(sc,0,n)):
            t=i/FPS;fr=raw(sc,f,max(t,sc[2]),part=="A")
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j==n-1: last=fr.copy()
            draw(fr,part,t,sc[0]);sink(fr);i+=1
        prev=last
def still(x):
    part,t=("A",x) if x<AL else ("C",x-AL)
    sc=[q for q in(SA if part=="A" else SB) if q[2]<=t<q[3]][0];f=next(iter(its(sc,t-sc[2],1)));fr=raw(sc,f,t,part=="A");draw(fr,part,t,sc[0]);return fr
if __name__=="__main__":
    if STILL:
        r=[cv2.resize(still(x),(640,360),interpolation=cv2.INTER_AREA) for x in STILL]
        while len(r)%3: r.append(np.zeros_like(r[0]))
        cv2.imwrite("st.jpg",np.vstack([np.hstack(r[i:i+3]) for i in range(0,len(r),3)]));print(TOT);sys.exit()
    M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
    def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    def fade(x,a=.01,b=.04):
        x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
    vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL;IS=O+END
    put(vs(0,8.55),0);put(vs(V0,VB),O);put(vs(VB,VE),O+B(VB+.02))
    bt=load("bite.mp4",BA,BZ,jb.BITE_AF);rm=lambda x:np.sqrt((x**2).mean());put(fade(bt,.05,.12),O+BS,rm(vs(12,34))/rm(bt)*.95)
    put(load(R+"assets/brand/redlogo.wav"),IS,.55);put(fade(bed(IN-2.4),.3,.4),IS+2.4)
    put(load(R+"assets/brand/closing_voice.wav"),IS+IN,1.9);put(S["ding"],IS+IN+1.2,.6)
    put(fade(bed(AL),.2,.3),0);put(fade(bed(BS-.2),.4,.5),O);put(fade(bed(END-(BS+BZ)),.4,.6),O+BS+BZ);put(fade(bed(5.3),.4,.6),IS+IN);put(S["stamp"],.1,.9)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
    for a,_,_ in LB: put(S["whoosh"],O+a,.9);put(S["ding"],O+a+.28,.8)
    for v in(13.4,14.6,16.2,18.3,38.6,40.8,43.6,45.6,48.75,61.4,63.6,71.8,74.8,79.6,81.7,83.6,87.1,88.6,89.9,95.2,99.0): put(S["whoosh"],O+B(v)-.1,.5);put(S["stamp"],O+B(v)+.1,.6)
    for v in(9.3,10.5,11.4,12.3,20.9,24.3,26.85,30.25,32.55): put(S["ding"],O+B(v),.7)
    put(S["stamp"],O+B(36.6),1.3);put(S["whoosh"],O+RT);M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
    out=f"1_YouTube_Long_{NAME}_16x9.mp4"
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
    w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w)
    play(SB,"C",w)
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v",str(int(round(IN*30))),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
    for _ in range(int(5.3*FPS)): w(EC)
    e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
