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
STILL=[float(x) for x in sys.argv[1:]];T=Theme(False,"ઝાલોદ • લીમડી • દાહોદ");W,H=T.W,T.H
def toli(w,h):
    q=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-c:v","libvpx-vp9","-i",R+"assets/brand/newyear_2027/logo_toli_both.webm","-vf",f"fps=30,scale={w}:{h}","-f","rawvideo","-pix_fmt","rgba","-"],capture_output=True).stdout,np.uint8).reshape(-1,h,w,4);return list(q)
T.sant=toli(490,296);T.SX,T.SY=1422,8
NAME="Jhalod_Ration";REP="કિશોર ડબગર, દાહોદ જિલ્લા પત્રકાર"
AL,IN,V0,VE=7.95,4.3,8.2,112.66;VB=70.3;BA,BZ=37.6,51.7;BG=.3+(BZ-BA)+.3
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

M0=Image.open("gujmap.png").convert("RGBA");k=940/M0.height;M0=M0.resize((int(M0.width*k),940),Image.LANCZOS)
def mapbase():
    im=Image.new("RGBA",(W,H));al=M0.getchannel("A");col=Image.new("RGBA",M0.size,(228,225,222,255));ed=al.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.MaxFilter(3))
    im.paste(col,(60,60),al);im.paste(Image.new("RGBA",M0.size,RED+(255,)),(60,60),ed);return np.array(im)
MB=mapbase()
def lab(s,z=54):
    f=F(z);w=int(tl(s,f))+50;im=Image.new("RGBA",(w,90));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,89),16,fill=RED);d.text((w/2,49),s,font=f,fill="white",anchor="mm");return np.array(im)
PIN=em("📍",130);JL=lab("ઝાલોદ • લીમડી")
M1=CH("દાહોદ જિલ્લો",110,RED,430,1520,740);M2=CH("સસ્તા અનાજના",80,DK,600,1520,740);M3=CH("દુકાનદારો",100,DK,730,1520,740)
def MAP(t,a,b):
    fr=W_();T.blit(fr,MB,0,0);X,Y=60+1173*k,60+396*k;pop(fr,PIN,X,Y-60,t-a-.5);pop(fr,JL,X-60,Y+50,t-a-.7)
    for L,v in((M1,8.5),(M2,11.4),(M3,12.3)): T.blit(fr,L,0,0,ease((t-B(v))/.3))
    return fr
DEM=seq([(H1("દુકાનદારોની માંગ શું?",RED),19.9,None),(chip("કમિશન","વધારો",560,250),21.2,(360,470)),(chip("97% શરત","રદ કરો",560,250,1),22.2,(960,470)),(chip("સહાયક","વૃદ્ધ-બીમાર માટે",560,250),24.6,(1560,470)),(chip("વજન ઘટ","મંજૂર કરો",560,250),27.7,(660,765)),(chip("CBDC","દબાણ બંધ કરો",560,250,1),30.1,(1260,765))])
OLD=seq([(H1("જૂનો હિસાબ: નવેમ્બર 2025",DK),35.3,None),(em("✊",200),35.6,(960,330)),(CH("આશરે 17 હજાર દુકાનદારોની હડતાળ",90,DK,500),38.1,None),(chip("₹20,000","લઘુત્તમ કમિશન",600,300),43.3,(500,750)),(em("➡️",170),44.8,(960,750)),(chip("₹30,000","ત્યારની માંગ",600,300,1),45.5,(1420,750))])
SAME=seq([(H1("એક વર્ષ વીત્યું...",DK),46.95,None),(CH("માંગ ત્યાં ને ત્યાં!",150,RED,450),47.9,None),(CH("“ધીરજનાં ફળ મીઠાં”",96,DK,700),51.7,None),(CH("...પણ ફાઈલો માટે, દુકાનદાર માટે નહીં!",76,RED,870),54.2,None)])
SON=seq([(em("🎵",200),57.2,(300,300)),(em("🗂️",340),57.4,(960,310)),(em("🎶",200),57.8,(1620,300)),(CH("“ફાઈલ ફરે, ફાઈલ ફરે,",116,DK,660),57.5,None),(CH("ગાંધીનગરમાં ગોળ ગોળ ફરે!”",116,RED,850),59.9,None)])
NXT=seq([(em("✋",300),62.7,(960,380)),(CH("પણ અસલી વાત હજી બાકી છે!",120,RED,750),62.8,None)])
MEET=seq([(H1("28 ડિસેમ્બરની બેઠક",RED),71.3,None),(CH("સંગઠનો અને પુરવઠા સચિવ",90,DK,330),72.5,None),(chip("ઉકેલ નહીં","અહેવાલ મુજબ",620,300,1),75.6,(960,560)),(CH("CBDC: અઠવાડિયામાં પરિપત્રની વાત",70,DK,800),77.6,None),(CH("કમિશન: તાત્કાલિક નિર્ણય નહીં",82,RED,920),80.7,None),(tag("સ્ત્રોત: ગુજરાત સમાચાર"),71.6,(1750,1000-20))])
ULT=seq([(H1("દુકાનદારોની ચીમકી",RED),83.4,None),(chip("31 ડિસેમ્બર","ઉકેલની છેલ્લી તારીખ",640,330),85.4,(470,520)),(em("➡️",170),87.0,(960,520)),(chip("1 જાન્યુઆરી","2027થી",640,330,1),87.6,(1450,520)),(CH("અસહકાર આંદોલન!",140,RED,850),88.8,None)])
def face():
    im,d,p=base(520,660);q=Image.open(R+"assets/people/ramanbhai_solanki_minister_cutout.png").convert("RGBA");q=q.crop(q.getbbox());q.thumbnail((460,470),Image.LANCZOS);im.alpha_composite(q,(p+260-q.width//2,p+490-q.height));txt(d,p+260,p+540,"રમણભાઈ સોલંકી",58,DK,mw=490);txt(d,p+260,p+612,"અન્ન અને પુરવઠા મંત્રી",40,RED,0,mw=490);return np.array(im)
MIN=seq([(H1("મંત્રી સાહેબ, જવાબ આપો!",RED),95.85,None),(face(),96.0,(470,590)),(CH("નવા વર્ષની મીઠાઈ પછી!",76,DK,450,1330,1050),98.0,None),(CH("1 તારીખે ગરીબનું",92,RED,660,1330,1050),100.2,None),(CH("રેશન કોણ આપશે?",108,RED,800,1330,1050),101.4,None)])
fn=dict(MAP=MAP,DEM=DEM,OLD=OLD,SAME=SAME,SON=SON,NXT=NXT,MEET=MEET,ULT=ULT,MIN=MIN)
CL={x:x+".mp4" for x in("give","give2","read","bite","grp")}
s=lambda a,b,c,st,cx=.5,cy=.5,z=1.:("s",(c,st,cx,cy,z),a,b);g=lambda n,a,b:(n,None,a,b)
def G(n,a,b): return g(n,B(a),B(b))
def S(a,b,c,st,cx=.5,cy=.5,z=1.): return s(B(a),B(b),c,st,cx,cy,z)
SA=[s(0,3.0,"give",1.0,.55,.5,1.1),s(3.0,5.9,"bite",2.0,.45,.45,1.05),s(5.9,AL,"give2",5.0,.6,.45,1.25)]
SB=[g("MAP",0,B(13.5)),S(13.5,17.4,"grp",0,.5,.55,1.0),S(17.4,19.8,"give",.5,.55,.45,1.3),G("DEM",19.8,33.5),G("OLD",33.5,46.9),G("SAME",46.9,57.1),G("SON",57.1,62.6),G("NXT",62.6,64.75),
s(B(64.75),BS,"bite",4.0,.45,.45,1.05),s(BS,BS+BZ-BA+.3,"bite",BA,.5,.45,1.),
G("MEET",71.1,83.3),G("ULT",83.3,90.6),S(90.6,95.6,"read",1.0,.6,.45,1.15),G("MIN",95.6,103.55),S(103.55,109.4,"read",0,.62,.4,1.3),s(B(109.4),END,"grp",0,.5,.55,1.0)]
CHIP="ઝાલોદ-લીમડી, દાહોદ"
LA=[(0,2.8,C_("હાથમાં અરજી!",[("ગરીબને અનાજ ",0),("આપનારા",1)],CHIP)),(3.0,5.8,C_("સમય કેટલો બાકી?",[("સરકાર પાસે ",0),("હવે",1)],CHIP)),(5.95,AL+1,C_("જુઓ પૂરો અહેવાલ",[("જવાબ ",0),("અંદર છે",1)],CHIP))]
LB=[(B(13.8),B(19.6),C_("ધારાસભ્યને આવેદન",[("મહેશ ભુરીયા, ",0),("130-ઝાલોદ",1)])),(B(64.9),BS-.05,C_("મહેન્દ્રભાઈ કતીજા",[("પ્રમુખ, ",0),("ઝાલોદ તાલુકા એસોસિએશન",1)])),(BS+.2,BS+BZ-BA,C_("“કમિશન વધારો”",[("પ્રમુખ મહેન્દ્રભાઈ કતીજાની ",0),("માંગ",1)])),(B(90.8),B(95.5),C_("“દબાણ-ધમકી નહીં”",[("ધારાસભ્યને દુકાનદારોની ",0),("વિનંતી",1)])),(B(103.7),B(109.3),C_("આવેદન પહોંચશે?",[("કે ટેબલ પર જ ",0),("આરામ?",1)]))]
def rep():
    f,g_=F(44,0),F(52);t=REP;a=int(tl("અહેવાલ",f)+50);w=a+int(tl(t,g_)+60);h=112;p=30;im=shadowed(w,h,p,16);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+a,p+h),16,fill=RED);d.rectangle((p+a-18,p,p+a,p+h),fill=RED)
    d.text((p+a/2,p+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");d.text((p+a+(w-a)/2,p+h/2+4),t,font=g_,fill=DK,anchor="mm");return np.array(im)
RP=rep();RT=B(109.5)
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
    if n=="s" and not(part=="C" and BS<=t<BS+BZ-BA+.3): T.watermark(fr,G)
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
    put(vs(0,AL-.05),0);put(vs(V0,VB),O);put(vs(VB,VE),O+B(VB+.02))
    bt=load("bite.mp4",BA,BZ,jb.BITE_AF);rm=lambda x:np.sqrt((x**2).mean());put(fade(bt,.05,.12),O+BS,rm(vs(12,34))/rm(bt)*.95)
    put(load(R+"assets/brand/redlogo.wav"),IS,.55);put(fade(bed(IN-2.4),.3,.4),IS+2.4)
    put(load(R+"assets/brand/closing_voice.wav"),IS+IN,1.9);put(S["ding"],IS+IN+1.2,.6)
    put(fade(bed(AL),.2,.3),0);put(fade(bed(BS-.2),.4,.5),O);put(fade(bed(END-(BS+BZ-BA)),.4,.6),O+BS+BZ-BA);put(fade(bed(5.3),.4,.6),IS+IN);put(S["stamp"],.1,.9)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
    for a,_,_ in LB: put(S["whoosh"],O+a,.9);put(S["ding"],O+a+.28,.8)
    for v in(21.2,22.2,24.6,27.7,30.1,38.1,43.3,45.5,47.9,57.5,59.9,62.8,75.6,77.6,80.7,85.4,87.6,88.8,96.0,100.2): put(S["whoosh"],O+B(v)-.1,.5);put(S["stamp"],O+B(v)+.1,.6)
    put(S["whoosh"],O+RT);M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
    out=f"1_YouTube_Long_{NAME}_16x9.mp4"
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
    w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w)
    play(SB,"C",w)
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v",str(int(round(IN*30))),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
    for _ in range(int(5.3*FPS)): w(EC)
    e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
