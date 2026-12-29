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
STILL=[float(x) for x in sys.argv[1:]];T=Theme(False,"ઉપલેટા, જિલ્લો રાજકોટ");W,H=T.W,T.H
NAME="Upleta_King";REP="નયનભાઈ રાવરાણી, રાજકોટ જિલ્લા રિપોર્ટર"
AL,IN,V0,VE=6.6,4.3,6.9,101.95;VB=34.7;BA,BZ=13.1,23.75;BG=.3+(BZ-BA)+.3
B=lambda v:v-V0+(BG if v>VB+.01 else 0);BS=B(VB)+.3;END=B(VE);TOT=AL+IN+END+5.3
def _wm(fr,G):
    w=T.wm.shape[1];P=[(50,830),(W-w-50,850),(50,880),(W-w-50,820)];k=G%5;x,y=P[int(G//5)%4];T.blit(fr,T.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
T.watermark=_wm   # low corners only, never on a face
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
P3=lambda e,a,b,h=0:pan(e,a,b,h,560)
MapScene.PIN=(486,714);MS=MapScene(T)
KL=box(470,150,lambda im,d,p:(txt(d,p+235,p+56,"ઉપલેટા",84,RED),txt(d,p+235,p+122,"જિલ્લો રાજકોટ",40,GR,0)))
def MAP(t,a,b): fr=MS.frame(t,a-.5,b);pop(fr,KL,W/2+350,H*.46-30,t-a-.55);return fr
DEM=multi(hd("માંગ ત્રણ છે",RED),[(P3("🚫","ફિલ્મ પર","દેશવ્યાપી પ્રતિબંધ"),B(36.9)),(P3("⚖️","શાહરૂખ ખાન સામે","કાયદેસર કાર્યવાહી"),B(40.0)),(P3("🪑","સેન્સર બોર્ડના","જવાબદાર સભ્યો દૂર",1),B(43.2))],tag("વિરોધ કાર્યક્રમના આયોજકોની માંગ"))
TL=multi(hd("હવે બીજી બાજુ"),[(P3("🎬","24 ડિસેમ્બર","ફિલ્મ રિલીઝ"),B(47.9)),(P3("📢","વિરોધ","ઉઠ્યો"),B(49.93)),(P3("✂️","26 ડિસેમ્બર","“દૃશ્ય કાઢી નાખ્યું”",1),B(50.9))],tag("ફિલ્મની ટીમની જાહેરાત મુજબ"),B(53.7))
CH=hd("ફિલ્મમાંથી કુલ કપાઈ");CT=tag("અહેવાલો મુજબ, સેન્સર બોર્ડના રેકોર્ડમાં આઠ કાપ");SCI=np.array(emoji("✂️",200))
def CNT(t,a,b):
    fr=WB.copy();T.blit(fr,CH,0,0,min(1,(t-a)/.25));u=ease((t-B(57.9))/1.3);s=int(round(534*u));im=Image.new("RGBA",(W,H));d=ImageDraw.Draw(im)
    txt(d,960,520,f"{s//60} મિનિટ {s%60:02d} સેકન્ડ",230,RED,mw=1500);T.blit(fr,np.array(im),0,0);T.blit(fr,SCI,120,150);T.blit(fr,CT,(W-CT.shape[1])//2,880,ease((t-a-.4)/.3));return fr
HALF=multi(hd("સેન્સર બોર્ડની કાતર"),[(pan("✂️","રિલીઝ પહેલાં પણ","ફેરફાર કરાવ્યો હતો"),B(62.7)),(pan("🌗","કાતર ચાલી,","પણ અડધી!",1),B(67.5))],tag("અહેવાલો મુજબ"))
PROV=multi(hd("કહેવત હતી..."),[(pan("🐎","ઘોડા છૂટ્યા","પછી"),B(71.2)),(pan("🔒","તબેલાને","તાળાં!"),B(72.4))])
NEWP=multi(hd("સેન્સર બોર્ડની નવી કહેવત",RED),[(pan("🎬","ફિલ્મ છૂટ્યા","પછી"),B(75.6)),(pan("✂️","કાતરને","ધાર!",1),B(76.7))])
DELHI=multi(hd("સવાલ સીધો દિલ્હીને",RED),[(P3("🏛️","સેન્સર બોર્ડ","તમારું"),B(80.07)),(P3("📜","પ્રમાણપત્ર","તમારું"),B(81.56)),(P3("✂️","કાતર પણ","તમારી",1),B(83.05))],big("તો પહેલી વારમાં પૂરું કેમ ન કપાયું?",RED),B(84.36))
CYC=multi(hd("દરેક વખતે..."),[(P3("✅","પહેલાં","પાસ"),B(87.7)),(P3("🔥","પછી","વિવાદ"),B(88.72)),(P3("✂️","પછી","કાપકૂપ",1),B(89.66))],big("ક્યાં સુધી?",RED,110),B(90.97))
WHO=multi(hd("જવાબદાર કોણ?",RED),[(pan("🎬","ફિલ્મ","બનાવનાર?"),B(93.85)),(pan("🙈","આંખ મીંચીને","પાસ કરનાર?",1),B(94.97))],big("કોમેન્ટમાં લખજો"),B(97.06))
fn=dict(MAP=MAP,DEM=DEM,TL=TL,CNT=CNT,HALF=HALF,PROV=PROV,NEWP=NEWP,DELHI=DELHI,CYC=CYC,WHO=WHO)
CL={k:k+".mp4" for k in("crowd1","crowd2","crowd3","crowd4","poster","bite")}
# scenes: ("s",(clip,start,cx,cy,zoom),t0,t1) footage | (name,None,t0,t1) graphics
s=lambda a,b,c,st,cx=.5,cy=.5,z=1.:("s",(c,st,cx,cy,z),a,b);g=lambda n,a,b:(n,None,a,b)
SA=[s(0,2.7,"crowd3",.3),s(2.7,5.2,"poster",13.2,.5,.5,1.05),s(5.2,AL,"crowd1",11.0)]
SB=[g("MAP",0,B(9.75)),s(B(9.75),B(12.4),"crowd4",.2),s(B(12.4),B(18.6),"crowd1",0),s(B(18.6),B(20.3),"poster",1.0,.5,.55,1.05),s(B(20.3),B(26.4),"crowd2",.3),s(B(26.4),B(32.5),"crowd3",.6),s(B(32.5),BS,"poster",14.2,.5,.5,1.05),
s(BS,BS+BZ-BA+.3,"bite",BA,.5,.42,1.),g("DEM",B(34.85),B(46.3)),s(B(46.3),B(47.6),"crowd1",16.0),g("TL",B(47.6),B(56.0)),g("CNT",B(56.0),B(60.3)),s(B(60.3),B(61.6),"crowd3",3.2),g("HALF",B(61.6),B(70.2)),g("PROV",B(70.2),B(73.5)),g("NEWP",B(73.5),B(77.8)),
s(B(77.8),B(79.9),"crowd1",22.0),g("DELHI",B(79.9),B(86.6)),g("CYC",B(86.6),B(91.7)),s(B(91.7),B(93.7),"crowd4",2.0),g("WHO",B(93.7),B(98.3)),s(B(98.3),END,"crowd2",4.6)]
LA=[(0,2.55,C_("“દૃશ્ય કાપી નાખ્યું”",[("ફિલ્મવાળા ",0),("કહે છે",1)])),(2.8,5.05,C_("તો ઉપલેટા રસ્તા પર કેમ?",[("ગાંધી ચોક, ",0),("ઉપલેટા",1)])),(5.25,AL+1,C_("જુઓ પૂરો અહેવાલ",[("જવાબ ",0),("અંદર છે",1)]))]
LB=[(B(9.95),B(12.3),C_("ગાંધી ચોક ગુંજ્યો",[("કેસરી ખેસ, ",0),("એક જ અવાજ",1)])),(B(12.6),B(18.5),C_("હિન્દુ સમાજ રસ્તા પર",[("વિશ્વ હિન્દુ પરિષદ, ",0),("બજરંગ દળ ઉપલેટા પ્રખંડ",1)])),(B(18.75),B(20.2),C_("કારણ? ફિલ્મ ‘કિંગ’",[("શાહરૂખ ખાનની ",0),("ફિલ્મ",1)])),
(B(20.5),B(26.3),C_("મા દુર્ગાનું અપમાન?",[("વિરોધ કરનારાઓનો ",0),("આરોપ",1)])),(B(26.6),B(32.4),C_("‘જય સનાતન’ના નારા",[("વંદે માતરમ, ",0),("ભારત માતા કી જય",1)])),(B(32.7),BS-.05,C_("પોસ્ટર ફાડ્યું",[("ફિલ્મ ",0),("‘કિંગ’નું",1)])),
(BS+.15,BS+BZ-BA,C_("રમેશભાઈ રામચંદાણી",[("બાઈટ: ઉપપ્રમુખ, ",0),("વિશ્વ હિન્દુ પરિષદ, ઉપલેટા",1)])),(B(46.4),B(47.5),C_("હવે બીજી બાજુ",[("ફિલ્મની ટીમ ",0),("શું કહે છે?",1)])),(B(60.4),B(61.5),C_("અને મજાની વાત!",[("સેન્સર બોર્ડની ",0),("કાતર",1)])),
(B(78.0),B(79.8),C_("સવાલ સીધો દિલ્હીને",[("સેન્સર બોર્ડ ",0),("કેન્દ્ર સરકારનું",1)])),(B(91.9),B(93.6),C_("જવાબદાર કોણ?",[("તમે ",0),("કહો",1)])),(B(98.45),END,C_("કોમેન્ટમાં લખજો",[("જવાબદાર ",0),("કોણ?",1)]))]
def rep():
    f,g_=F(44,0),F(48);t=REP;a=int(tl("અહેવાલ",f)+50);w=a+int(tl(t,g_)+60);h=112;p=30;im=shadowed(w,h,p,16);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+a,p+h),16,fill=RED);d.rectangle((p+a-18,p,p+a,p+h),fill=RED)
    d.text((p+a/2,p+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");d.text((p+a+(w-a)/2,p+h/2+4),t,font=g_,fill=DK,anchor="mm");return np.array(im)
RP=rep();RT=B(98.6)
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
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if n=="s" and not(part=="C" and BS<=t<BS+BZ-BA+.3): T.watermark(fr,G)
    T.cards(fr,LA if part=="A" else LB,t)
    if part=="C" and t>=RT: i=ease((t-RT)/.35);T.blit(fr,RP,20-(1-i)*900,20,i)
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
    part,t=("A",x) if x<AL else ("C",x-AL-IN)
    if part=="C" and t>=END: return EC.copy()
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
    vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL+IN
    put(vs(0,6.5),0);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL);put(vs(V0,VB),O);put(vs(VB,VE),O+B(VB+.02))
    bt=load("bite.mp4",BA,BZ,jb.BITE_AF);rm=lambda x:np.sqrt((x**2).mean());put(fade(bt,.05,.12),O+BS,rm(vs(12,34))/rm(bt)*.95)
    for part,SS,o in(("A",SA,0),("C",SB,O)):   # low natural sound under the footage
        for sc in SS:
            if sc[0]=="s" and sc[1][0]!="bite": put(fade(load(CL[sc[1][0]],sc[1][1],sc[1][1]+sc[3]-sc[2],"loudnorm=I=-20:TP=-2"),.15,.2),o+sc[2],.2 if part=="A" else .13)
    put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    put(fade(bed(AL),.2,.3),0);put(fade(bed(BS-.2),.4,.5),O);put(fade(bed(TOT-O-(BS+BZ-BA)),.4,.6),O+BS+BZ-BA);put(S["stamp"],.1,.9)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
    for a,_,_ in LB: put(S["whoosh"],O+a,.9);put(S["ding"],O+a+.28,.8)
    for v in(36.9,40.0,43.2,47.9,49.93,50.9,57.9,62.7,67.5,71.2,72.4,75.6,76.7,80.07,81.56,83.05,84.36,87.7,88.72,89.66,90.97,93.85,94.97,97.06): put(S["whoosh"],O+B(v)-.1,.6);put(S["stamp"],O+B(v)+.1,.9)
    put(S["whoosh"],O+RT);M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
    out=f"1_YouTube_Long_{NAME}_16x9.mp4"
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
    w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w)
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v",str(int(round(IN*30))),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
    play(SB,"C",w)
    for _ in range(int(5.3*FPS)): w(EC)
    e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
