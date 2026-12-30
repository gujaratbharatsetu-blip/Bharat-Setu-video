# Gopalpur station, Gandhidham (30 Dec 2026): 16:9 long video. python3 k.py [preview seconds...]
import sys,os,math,subprocess
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
import jb
R=jb.R
def toli(w):
    q=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-c:v","libvpx-vp9","-i",R+"assets/brand/newyear_2027/logo_toli_both.webm","-vf",f"fps=30,scale={w}:-2","-f","rawvideo","-pix_fmt","rgba","-"],capture_output=True).stdout,np.uint8)
    h=int(round(w*296/490/2))*2;return q.reshape(-1,h,w,4)
jb.santa=lambda w:toli(490)
from gfx import *
T=Theme(False,"ગાંધીધામ, જિલ્લો કચ્છ");W,H=T.W,T.H;T.SX,T.SY=1422,8
AL,BE,IN,EN=7.4,111.0,4.0,5.3;TOT=BE+IN+EN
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
im=Image.open("v2_cut.png");
m5=Image.open("malti.webp").convert("RGBA");m5.save("malti.png")
MapScene.PIN=(452,410);MS=MapScene(T)
KL=box(480,150,lambda im,d,p:(txt(d,p+240,p+56,"ગાંધીધામ",84,RED),txt(d,p+240,p+122,"જિલ્લો કચ્છ",40,GR,0)))
def MAP(t,a,b): fr=MS.frame(t,a-.3,b);pop(fr,KL,W/2+380,H*.46,t-a-.6);return fr
V=multi(hd("લોકાર્પણ: 15 સપ્ટેમ્બર",RED),[(person("v2_cut.png","અશ્વિની વૈષ્ણવ","રેલવે મંત્રી"),11.9),(person("ch_cut.png","ત્રિકમ છાંગા","રાજ્યમંત્રી"),16.0)],big("વીડિયો કોન્ફરન્સથી લોકાર્પણ",DK,66),13.7,label="ફાઇલ ફોટા")
def namecard():
    return box(600,565,lambda im,d,p:(im.alpha_composite(emoji("👤",230),(p+185,p+90)),d.rectangle((p,p+400,p+600,p+408),fill=RED),txt(d,p+300,p+462,"વિનોદભાઈ ચાવડા",56,RED,mw=570),txt(d,p+300,p+525,"સાંસદ, કચ્છ",40,GR,0)))
L2=multi(hd("અહેવાલ મુજબ હાજર"),[(namecard(),19.0),(person("malti.png","માલતીબેન મહેશ્વરી","ધારાસભ્ય, ગાંધીધામ"),21.3)],big("અને રેલવે અધિકારીઓ",DK,66),23.1,label="ફાઇલ ફોટા")
CNT=multi(hd("અને હવે..."),[(box(1200,520,lambda im,d,p:(txt(d,p+600,p+95,"15 સપ્ટેમ્બરથી",64,GR,0),txt(d,p+600,p+280,"સાડા ત્રણ મહિના",150,RED,mw=1150),txt(d,p+600,p+440,"ટાઇલ્સનું રાજીનામું! 📄".replace(" 📄",""),76,DK))),26.6)])
CEM=multi(hd("સાહેબ, એક સવાલ",RED),[(pan("🧱","સિમેન્ટ?","લગાડ્યો હતો?"),39.8),(pan("🧴","કે ગુંદર?","ચોંટ્યો જ નહીં!",1),41.0)])
TEA=multi(hd("પણ થોભો..."),[(box(1400,480,lambda im,d,p:(im.alpha_composite(emoji("🤫",170),(p+615,p+40)),txt(d,p+700,p+340,"અસલી વાત હજી બાકી છે",120,RED,mw=1340))),59.95)])
WAT=multi(hd("પાણીનાં વલખાં",RED),[(pan("🚰","પાણી નથી","બાથરૂમ, હાથ ધોવા",w=560),62.6),(pan("🔒","લાઇન બંધ","ઘણી વાર",w=560),68.2),(pan("🗑️","ગંદકી","દેખાઈ હતી",1,w=560),70.6)],big("આક્ષેપ: સૂત્રો અને અગાઉ વાયરલ વીડિયો મુજબ",GR,48),62.4)
TIK=multi(hd("ટિકિટ બારી"),[(pan("🎫","3 બારી","હોવી જોઈએ"),72.3),(pan("😤","ચાલુ માત્ર 1","લાંબી રાહ",1),73.6)],big("મુસાફરોની ફરિયાદ",GR,56),74.5)
RPF=multi(hd("અને સુરક્ષા?",RED),[(pan("👮","પોલીસ સ્ટાફ","દેખાતો નથી"),79.0),(pan("1️⃣","માંડ એક","RPF અધિકારી",1),81.0)],big("આક્ષેપ મુજબ",GR,48),78.2)
AUG=multi(hd("યાદ કરો: ઑગસ્ટ"),[(pan("🛣️","રસ્તા ખરાબ","સ્ટેશન તરફના"),84.6),(pan("💰","135 કરોડ","રિંગરોડ",w=720),87.3)],big("ત્યારના અહેવાલ મુજબ કામ શરૂ થયું નહોતું",DK,62),89.0)
ASK=multi(hd("જવાબ આપો",RED),[(person("v2_cut.png","રેલવે મંત્રી","અશ્વિની વૈષ્ણવ",w=520),91.9),(person("ch_cut.png","રાજ્યમંત્રી","ત્રિકમ છાંગા",w=520),92.6),(person("malti.png","ધારાસભ્ય","માલતીબેન",w=520),93.8)],big("લોકાર્પણ પછી પાછા આવ્યા ખરા?",RED,84),96.2,label="ફાઇલ ફોટા",cy=606)
def SONG(lines):
    ims=[layer(lambda im,d,l=l:(d.rounded_rectangle((360,800,1560,940),30,fill=(178,14,28,235)),txt(d,960,872,l,66,"white",mw=1120))) for l,_,_ in lines];N=np.array(emoji("🎵",90))
    def f(fr,t):
        for im,(l,a,b) in zip(ims,lines):
            if a<=t<b:
                T.blit(fr,im,0,0,min(1,(t-a)/.25))
                for i,x in enumerate((230,1590)): T.blit(fr,N,x,820+28*math.sin(t*7+i*2))
    return f
SG=SONG([("ફોટા પડ્યા ને તાળી પડી...",49.3,52.8),("પછી કોઈ ન આવ્યું રે...",52.8,55.4),("ઝાડવું બિચારું પૂછે છે,",55.4,57.4),("પાણી કોણ પાશે રે!",57.4,59.6)])
fn=dict(MAP=MAP,V=V,L2=L2,CNT=CNT,CEM=CEM,TEA=TEA,WAT=WAT,TIK=TIK,RPF=RPF,AUG=AUG,ASK=ASK)
# footage: (clip,start,cx,cy,zoom)
s=lambda a,b,c,st,cx=.5,cy=.5,z=1.:("s",(c,st,cx,cy,z),a,b);g=lambda n,a,b:(n,None,a,b)
SA=[s(0,2.1,"p2",0,.45,.6,1.15),s(2.1,4.0,"tiles",0,.5,.45,1.05),s(4.0,5.7,"g1",0,.55,.55,1.1),s(5.7,AL,"stn",0,.5,.45)]
SB=[s(AL,8.4,"stn",2.0),g("MAP",8.4,10.7),g("V",10.7,18.5),g("L2",18.5,26.1),g("CNT",26.1,30.0),
s(30.0,31.8,"tiles",3.2),s(31.8,34.0,"g2",0,.55,.55,1.05),s(34.0,37.1,"tiles",6.0),s(37.1,39.6,"p1",0,.5,.6,1.15),g("CEM",39.6,42.4),
s(42.4,46.1,"garden",0),s(46.1,49.2,"garden",6.0,.5,.55,1.2),s(49.2,52.8,"garden",9.5),s(52.8,56.0,"garden",13.0,.45,.55,1.25),s(56.0,59.6,"garden",16.0),
g("TEA",59.6,62.2),g("WAT",62.2,72.0),g("TIK",72.0,77.9),g("RPF",77.9,83.0),g("AUG",83.0,91.6),g("ASK",91.6,98.8),
s(98.8,103.0,"tiles",9.0,.5,.5,1.1),s(103.0,106.4,"stn",6.0),s(106.4,BE,"stn",9.5,.5,.5,1.05)]
LA=[(0,3.95,C_("દીવાલ ઉખડી ગઈ!",[("રિબન કપાઈ, ",0),("તાળીઓ પડી...",1)])),(4.15,5.65,C_("ગોપાલપુરમાં શું થયું?",[("નવું ",0),("રેલવે સ્ટેશન",1)])),(5.85,AL+1,C_("જુઓ પૂરો અહેવાલ",[("જવાબ ",0),("અંદર છે",1)]))]
LB=[(AL+.15,8.35,C_("ગોપાલપુર સ્ટેશન",[("ગાંધીધામ, ",0),("કચ્છ",1)])),(30.1,33.9,C_("ગેટ પણ તૂટ્યો!",[("બહારનો ગેટ ",0),("બેહાલ",1)])),(34.1,37.0,C_("હલકું કામ?",[("ગુણવત્તા સામે ",0),("આક્ષેપ",1)])),(37.2,39.55,C_("ઊંચું સ્ટેશન...",[("ઉખડેલી ",0),("ટાઇલ્સ!",1)])),
(42.6,46.0,C_("બગીચો સુકાયો",[("લીલોછમ હતો, ",0),("આજે સૂકો",1)])),(46.3,49.1,C_("પાણી પણ નથી?",[("ઝાડને પાણી ન મળ્યાનો ",0),("આક્ષેપ",1)])),(98.95,102.9,C_("કામ પાસ કોણે કર્યું?",[("ફરી ક્યારે ",0),("કરાવશો?",1)])),(103.15,106.3,C_("રામ ભરોસે?",[("કોમેન્ટમાં ",0),("લખજો",1)]))]
def rep():
    a_,n,q="અહેવાલ","એન. વિશ્વકર્મા","પત્રકાર, કચ્છ";f,g_,h_=F(46),F(56),F(40,0);a=int(tl(a_,f)+56);w=a+int(max(tl(n,g_),tl(q,h_))+64);h=150;p=30;im=shadowed(w,h,p,16);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+a,p+h),16,fill=RED);d.rectangle((p+a-18,p,p+a,p+h),fill=RED)
    d.text((p+a/2,p+h/2+3),a_,font=f,fill="white",anchor="mm");d.text((p+a+32,p+48),n,font=g_,fill=DK,anchor="lm");d.text((p+a+32,p+110),q,font=h_,fill=RED,anchor="lm");return np.array(im)
RP=rep();RT=106.55
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/newyear_2027/Final_Logo_ByeBye2026.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((640,470),Image.LANCZOS);y=40;e.paste(L,((W-L.width)//2,y),L);y+=L.height+60
    d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=110;f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=72;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def raw(sc,f,t,mute):
    n,p,a,b=sc
    if n=="s": q=T.fit(f,p[2],p[3],p[4]*(1+.015*(t-a)))
    else: q=fn[n](t,a,b)
    if mute: q=cv2.addWeighted(q,.75,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.25,-3)
    return q
def draw(fr,part,t,n):
    T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,t)
    if n=="s" and not 49.2<=t<59.6: T.watermark(fr,t)
    T.cards(fr,LA if part=="A" else LB,t)
    if part=="B": SG(fr,t)
    if part=="B" and t>=RT: i=ease((t-RT)/.35);T.blit(fr,RP,20-(1-i)*900,20,i)
def its(sc,off,n): return frames(sc[1][0]+".mp4",sc[1][1]+off,n) if sc[0]=="s" else (None for _ in range(n))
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
    put(fade(load("voice.wav",0,BE)),0)
    put(load(R+"assets/brand/redlogo.wav")[:int(IN*SR)],BE,.55)
    put(load(R+"assets/brand/closing_voice.wav"),BE+IN,1.9);put(S["ding"],BE+IN+1.2,.6)
    for sc in SA+SB:
        if sc[0]=="s" and sc[1][0] in("tiles","stn","garden"): put(fade(load(sc[1][0]+".mp4",sc[1][1],sc[1][1]+sc[3]-sc[2],"loudnorm=I=-24:TP=-3"),.15,.2),sc[2],.09)
    put(fade(bed(TOT),.3,.6),0,.9);put(S["stamp"],.1,.9)
    for a,_,_ in LA[1:]+LB: put(S["whoosh"],a,.8);put(S["ding"],a+.28,.7)
    for v in(11.9,16.0,19.0,21.3,26.6,39.8,41.0,59.95,62.6,68.2,70.6,72.3,73.6,79.0,81.0,84.6,87.3,91.9,92.6,93.8,96.2): put(S["whoosh"],v-.1,.5);put(S["stamp"],v+.1,.8)
    put(S["whoosh"],RT);M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
    out="1_YouTube_Long_Gopalpur_Station_16x9.mp4"
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","21","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
    w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w);play(SB,"B",w)
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v",str(int(IN*30)),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
    for _ in range(int(EN*FPS)): w(EC)
    e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
