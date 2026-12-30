# Gopalpur station, Gandhidham (30 Dec 2026): 16:9 long video. python3 k.py [preview seconds...]
import sys,os,math,subprocess
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
import jb
R=jb.R
jb.santa=lambda w:[np.zeros((10,10,4),np.uint8)]
from gfx import *
T=Theme(False,"ઉના, જિલ્લો ગીર સોમનાથ");W,H=T.W,T.H
def _lg(w):
    l=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");l=l.crop(l.getbbox());l=l.resize((w,int(l.height*w/l.width)),Image.LANCZOS);p=14
    c=Image.new("RGBA",(w+2*p,l.height+2*p));a=Image.new("L",c.size);a.paste(l.getchannel("A"),(p,p));g=a.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(4));c.paste((255,255,255,255),mask=g);c.alpha_composite(l,(p,p));return np.array(c)
LG=_lg(250);T.logo=lambda fr,t:T.blit(fr,LG,W-LG.shape[1]-14,8)
AL,BE,IN,EN=8.45,80.1,4.0,5.3;TOT=BE+IN+EN
def _wm(fr,G):
    w=T.wm.shape[1];P=[(50,850),(W-w-50,860),(50,820),(W-w-50,830)];k=G%5;x,y=P[int(G//5)%4];T.blit(fr,T.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
T.watermark=_wm
C_=T.card;WB=np.dstack([np.repeat(np.linspace(255,226,H)[:,None],W,1).astype(np.uint8)]*3)
def txt(d,x,y,s,z,c=DK,b=1,an="mm",mw=None):
    f=F(z,b)
    while mw and d.textlength(s,f)>mw: f=F(f.size-2,b)
    d.text((x,y),s,font=f,fill=c,anchor=an)
def layer(fn): im=Image.new("RGBA",(W,H));fn(im,ImageDraw.Draw(im));return np.array(im)
def tag(t):
    f=F(30,0);w=int(tl(t,f))+36;im=Image.new("RGBA",(w,50));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,49),9,fill=(25,25,30,215));d.text((w/2,27),t,font=f,fill="white",anchor="mm");return np.array(im)
def pop(fr,a,cx,cy,u):
    if u<=0:return
    q=cv2.resize(a,None,fx=max(.05,ease(u/.3)),fy=max(.05,ease(u/.3))) if u<.3 else a;T.blit(fr,q,cx-q.shape[1]/2,cy-q.shape[0]/2,min(1,u/.15))
def box(w,h,fn,hot=0):
    im,d,p=base(w,h)
    if hot: d.rounded_rectangle((p,p,p+w,p+h),22,fill=RED)
    fn(im,d,p);return np.array(im)
def pan(e,a_,b_,hot=0,w=720): return box(w,560,lambda im,d,p:(im.alpha_composite(emoji(e,210),(int(p+w/2-105),p+40)),txt(d,p+w/2,p+350,a_,84,"white" if hot else DK,mw=w-44),txt(d,p+w/2,p+465,b_,62,"white" if hot else GR,0,mw=w-44)),hot)
def person(path,name,role,hot=0,w=600):
    def f(im,d,p):
        q=Image.open(path).convert("RGBA");q=q.crop(q.getbbox());q.thumbnail((w-40,390),Image.LANCZOS)
        im.alpha_composite(q,(int(p+w/2-q.width/2),p+400-q.height));d.rectangle((p,p+400,p+w,p+408),fill=RED)
        txt(d,p+w/2,p+462,name,56,RED,mw=w-30);txt(d,p+w/2,p+525,role,40,GR,0,mw=w-30)
    return box(w,565,f)
hd=lambda s,c=DK:layer(lambda im,d:txt(d,720,120,s,104,c,mw=1280))
big=lambda s,c=DK,z=80:layer(lambda im,d:txt(d,960,925,s,z,c,mw=1700))
def multi(head,ps,note=None,nt=None,label="ગ્રાફિક્સ",cy=560):
    n=len(ps);xs={1:(960,),2:(540,1380),3:(330,960,1590)}[n];TG=tag(label)
    def f(t,x,y):
        fr=WB.copy();T.blit(fr,head,0,0,min(1,(t-x)/.25))
        for (a,tt),cx in zip(ps,xs): pop(fr,a,cx,cy,t-tt)
        if note is not None: T.blit(fr,note,0,0,ease((t-(nt or x+.3))/.3))
        T.blit(fr,TG,40,215);return fr
    return f
SHOT=lambda p:p

MapScene.PIN=(590,890);MS=MapScene(T)
KL=box(700,160,lambda im,d,p:(txt(d,p+350,p+58,"ઉના",84,RED),txt(d,p+350,p+128,"ભાવનગર નેશનલ હાઈવે",44,GR,0)))
def MAP(t,a,b): fr=MS.frame(t,a-.3,b);pop(fr,KL,W/2+520,H*.46,t-a-.7);return fr
TEA=multi(hd("પણ થોભો..."),[(box(1400,480,lambda im,d,p:(im.alpha_composite(emoji("🤫",170),(p+615,p+40)),txt(d,p+700,p+340,"અસલી વાત હજી બાકી છે",120,RED,mw=1340))),32.1)])
BUS=multi(hd("મે 2026: માંગરોળ, જૂનાગઢ",RED),[(pan("🦌","નીલગાય","આડે આવી",w=560),34.6),(pan("🚌","બસ પલટી","યાત્રાળુઓની",w=560),38.6),(pan("🕯️","2 મહિલા","જીવ ગુમાવ્યા",1,w=560),40.3)],big("અગાઉનો બનાવ · સ્રોત: સમાચાર અહેવાલ",GR,48),34.4,label="ગ્રાફિક્સ")
def cnt(n,lab,hot,t0):
    def card(v): return box(780,450,lambda im,d,p:(txt(d,p+390,p+180,f"{v:,}",190,"white" if hot else RED,mw=720),txt(d,p+390,p+355,lab,76,"white" if hot else DK)),hot)
    return [card(int(n*ease(k/20))) for k in range(21)]
C1=cnt(17302,"અકસ્માત",0,46.1);C2=cnt(10408,"મોત",1,48.6)
STH=hd("ગુજરાત નેશનલ હાઈવે: 5 વર્ષ",DK);STN=big("તમામ કારણોથી · સ્રોત: ગુજરાત સમાચાર, 30 માર્ચ 2026",GR,46);TG=tag("ગ્રાફિક્સ")
def STAT(t,a,b):
    fr=WB.copy();T.blit(fr,STH,0,0,min(1,(t-a)/.25))
    for C,cx,t0 in((C1,530,45.9),(C2,1390,48.4)):
        if t>t0: pop(fr,C[min(20,int((t-t0)*16))],cx,560,t-t0)
    T.blit(fr,STN,0,0,ease((t-a-.4)/.3));T.blit(fr,TG,40,215);return fr
PIL_=multi(hd("પશુ ચેતવણીનો પ્રયોગ",RED),[(pan("📢","જયપુર-આગ્રા","હાઈવે"),52.3),(pan("📢","જયપુર-રેવાડી","હાઈવે"),53.6)],big("NHAI નો પ્રાયોગિક પ્રોજેક્ટ, જાન્યુઆરી 2026",GR,48),51.0)
def _m():
    q=Image.open(R+"website/neta/m93.webp").convert("RGBA").resize((390,390),Image.LANCZOS);q.save("m93.png")
_m()
def ldr(path,name,role,hot=0): return person(path,name,role,hot,w=540)
ASK=multi(hd("જવાબ આપો",RED),[(ldr(R+"assets/people/nitin_gadkari_cutout.png","નીતિન ગડકરી","કેન્દ્રીય માર્ગ પરિવહન મંત્રી"),63.3),(ldr(R+"assets/people/arjun_modhwadia_van_mantri.png","અર્જુન મોઢવાડિયા","વન મંત્રી, ગુજરાત"),65.2),(ldr("m93.png","કાળુભાઈ રાઠોડ","ધારાસભ્ય, ઉના"),67.6)],label="ફાઇલ ફોટા")
QQ=multi(hd("આ રસ્તે...",RED),[(pan("⚠️","ચેતવણી બોર્ડ","?",w=560),70.9),(pan("💡","લાઈટ","?",w=560),72.3),(pan("🚧","વાડ","?",1,w=560),73.1)],big("ક્યાં છે, ને ક્યાં નથી?",RED,92),74.0)
def SONG(lines):
    ims=[layer(lambda im,d,l=l:(d.rounded_rectangle((300,770,1620,920),30,fill=(178,14,28,235)),txt(d,960,845,l,70,"white",mw=1180))) for l,_,_ in lines];N=np.array(emoji("🎵",90))
    def f(fr,t):
        for im,(l,a,b) in zip(ims,lines):
            if a<=t<b:
                T.blit(fr,im,0,0,min(1,(t-a)/.25))
                for i,x in enumerate((170,1660)): T.blit(fr,N,x,800+28*math.sin(t*7+i*2))
    return f
SG=SONG([("હાઈવે રે હાઈવે, તારાં કેવાં કેવાં કામ,",25.45,28.4),("નામ તારું નેશનલ, ને મુસાફર ભરોસે રામ!",28.4,31.85)])
fn=dict(MAP=MAP,TEA=TEA,BUS=BUS,STAT=STAT,PIL=PIL_,ASK=ASK,QQ=QQ)
import cv2
IMG={}
def img(n):
    if n not in IMG: IMG[n]=cv2.imread(n+".png")
    return IMG[n]
# shots: ("s",clip offset,a,b) video; ("i",(name,cx,cy,zoom),a,b) photo; else graphic
v=lambda a,b,o:("s",o,a,b);i_=lambda a,b,n,cx=.5,cy=.5,z=1.:("i",(n,cx,cy,z),a,b);g=lambda n,a,b:(n,None,a,b)
SA=[i_(0,3.3,"w1"),v(3.3,5.2,2.0),i_(5.2,6.8,"b3",.48,.36,1.0),i_(6.8,AL,"w5")]
SB=[g("MAP",AL,11.6),i_(11.6,14.3,"b6",.5,.33),i_(14.3,16.9,"b1",.5,.34,1.1),i_(16.9,19.45,"b3",.4,.25,1.6),i_(19.45,23.4,"w5"),v(23.4,25.45,6.0),
i_(25.45,28.4,"b5",.52,.45,1.0),v(28.4,31.9,8.6),g("TEA",31.9,34.0),g("BUS",34.0,42.1),g("STAT",42.1,50.65),g("PIL",50.65,55.95),
i_(55.95,58.45,"b2",.5,.33),i_(58.45,60.8,"b1",.55,.3,1.15),i_(60.8,63.1,"w1"),g("ASK",63.1,70.2),g("QQ",70.2,75.7),v(75.7,78.2,0.5),i_(78.2,BE,"w5")]
LA=[(0,3.15,C_("ટોલ પાકો, સલામતી?",[("હિસાબ ",0),("ક્યાં?",1)])),(3.35,6.65,C_("નીલગાય આડે આવી!",[("હાઈવે પર ",0),("અફરાતફરી",1)])),(6.85,AL+1,C_("જુઓ પૂરો અહેવાલ",[("અસલી વાત ",0),("અંદર છે",1)]))]
LB=[(11.75,14.2,C_("અચાનક નીલગાય!",[("ને સીધો ",0),("ધડામ",1)])),(14.45,16.8,C_("બોનેટ વળી ગયું!",[("પાપડની ",0),("જેમ",1)])),(17.0,19.35,C_("કાચના ચૂરેચૂરા",[("કરોળિયાના ",0),("જાળા જેવો",1)])),(19.6,23.25,C_("ગંભીર ઈજા",[("કારમાં સવાર લોકો ",0),("હોસ્પિટલમાં",1)])),(23.5,25.35,C_("અફરાતફરી",[("નેશનલ ",0),("હાઈવે પર",1)])),
(56.05,58.35,C_("ઉનાનો વારો ક્યારે?",[("ચેતવણી ",0),("કોણ આપશે?",1)])),(58.6,63.0,C_("ચેતતો નર સદા સુખી",[("પણ નરને ",0),("ચેતવે કોણ?",1)]))]
def rep():
    a_,n,q="અહેવાલ","રસીદ સુમરા","અમરેલી જિલ્લા પત્રકાર";f,g_,h_=F(46),F(56),F(40,0);a=int(tl(a_,f)+56);w=a+int(max(tl(n,g_),tl(q,h_))+64);h=150;p=30;im=shadowed(w,h,p,16);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+a,p+h),16,fill=RED);d.rectangle((p+a-18,p,p+a,p+h),fill=RED)
    d.text((p+a/2,p+h/2+3),a_,font=f,fill="white",anchor="mm");d.text((p+a+32,p+48),n,font=g_,fill=DK,anchor="lm");d.text((p+a+32,p+110),q,font=h_,fill=RED,anchor="lm");return np.array(im)
RP=rep();RT=75.9
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((640,470),Image.LANCZOS);y=40;e.paste(L,((W-L.width)//2,y),L);y+=L.height+60
    d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=110;f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=72;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def raw(sc,f,t,mute):
    n,p,a,b=sc
    if n=="s": q=f.copy()
    elif n=="i": q=T.fit(img(p[0]),p[1],p[2],p[3]*(1+.022*(t-a)))
    else: q=fn[n](t,a,b)
    if mute: q=cv2.addWeighted(q,.75,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.25,-3)
    return q
def draw(fr,part,t,n):
    T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,t)
    if n in("s","i") and not 25.4<=t<31.9: T.watermark(fr,t)
    T.cards(fr,LA if part=="A" else LB,t)
    if part=="B": SG(fr,t)
    if part=="B" and t>=RT: i=ease((t-RT)/.35);T.blit(fr,RP,20-(1-i)*900,20,i)
def its(sc,off,n): return frames("clip16.mp4",sc[1]+off,n) if sc[0]=="s" else (None for _ in range(n))
def play(S,part,sink):
    prev=None;i=int(round(S[0][2]*FPS))
    for sc in S:
        n=int(round(sc[3]*FPS))-i
        for j,f in enumerate(its(sc,0,n)):
            t=i/FPS;fr=raw(sc,f,max(t,sc[2]),part=="A")
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j==n-1: last=fr.copy()
            draw(fr,part,t,sc[0]);sink(fr);i+=1
        prev=last
def still(t):
    if t>=BE+IN: return EC.copy()
    if t>=BE: return EC.copy()
    part="A" if t<AL else "B";sc=[q for q in(SA if t<AL else SB) if q[2]<=t<q[3]][0];f=next(iter(its(sc,t-sc[2],1)));fr=raw(sc,f,t,part=="A");draw(fr,part,t,sc[0]);return fr
if __name__=="__main__":
    ST=[float(x) for x in sys.argv[1:]]
    if ST:
        r=[cv2.resize(still(x),(640,360),interpolation=cv2.INTER_AREA) for x in ST]
        while len(r)%3: r.append(np.zeros_like(r[0]))
        cv2.imwrite("st.jpg",np.vstack([np.hstack(r[i:i+3]) for i in range(0,len(r),3)]));print(TOT);sys.exit()
    M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
    def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    def fade(x,a=.01,b=.04):
        x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
    put(fade(load("voice.wav",0,79.95)),0)
    put(load(R+"assets/brand/redlogo.wav")[:int(IN*SR)],BE,.55)
    put(load(R+"assets/brand/closing_voice.wav"),BE+IN,1.9);put(S["ding"],BE+IN+1.2,.6)
    for sc in SA+SB:
        if sc[0]=="s": put(fade(load("clip.mp4",sc[1],sc[1]+sc[3]-sc[2],"loudnorm=I=-24:TP=-3"),.15,.2),sc[2],.09)
    put(fade(bed(TOT),.3,.6),0,.9);put(S["stamp"],.1,.9);put(S["stamp"],13.65,1.2)
    for a,_,_ in LA[1:]+LB: put(S["whoosh"],a,.8);put(S["ding"],a+.28,.7)
    for v_ in(32.1,34.6,38.6,40.3,45.9,48.4,52.3,53.6,63.3,65.2,67.6,70.9,72.3,73.1): put(S["whoosh"],v_-.1,.5);put(S["stamp"],v_+.1,.8)
    put(S["whoosh"],RT);M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
    out="1_YouTube_Long_Una_Nilgai_16x9.mp4"
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","21","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
    w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w);play(SB,"B",w)
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v",str(int(IN*30)),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
    for _ in range(int(EN*FPS)): w(EC)
    e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
