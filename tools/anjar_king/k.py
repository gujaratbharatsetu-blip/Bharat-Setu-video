# Anjar KING film: 16:9 long video. python3 k.py [preview seconds...]
import sys,os,math
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
import jb
def lg(w):
    L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L=L.resize((w,int(L.height*w/L.width)),Image.LANCZOS)
    im=Image.new("RGBA",(L.width+24,L.height+24));s=Image.new("RGBA",im.size);s.paste((0,0,0,130),(12,15),L.getchannel("A"));im=Image.alpha_composite(s.filter(ImageFilter.GaussianBlur(5)),im);im.alpha_composite(L,(12,12));return [np.array(im)]
R=jb.R;jb.santa=lg
from gfx import *
STILL=[float(x) for x in sys.argv[1:]];T=Theme(False,"અંજાર, જિલ્લો કચ્છ");W,H=T.W,T.H;PH=H-T.bh
AL,IN,V0,VE=10.62,4.3,11.28,91.62;B=lambda v:v-V0;END=B(VE);TOT=AL+IN+END+5.3
DH=R+"videos/2026-12-26-dhoraji-king/1_YouTube_Long_Dhoraji_King_16x9.mp4"
CL={"sa":"sa.mp4","st":"st.mp4","dh":DH};C_=T.card
P={k:cv2.imread(k+".jpg") for k in("trishul","cards","face")};WB=np.dstack([np.repeat(np.linspace(255,226,H)[:,None],W,1).astype(np.uint8)]*3)
sharp=lambda q,a=.4:cv2.addWeighted(q,1+a,cv2.GaussianBlur(q,(0,0),2.5),-a,0)
def tag(t):
    f=F(30,0);w=int(tl(t,f))+36;im=Image.new("RGBA",(w,50));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,49),9,fill=(25,25,30,205));d.text((w/2,27),t,font=f,fill="white",anchor="mm");return np.array(im)
TG=tag("ફિલ્મની પ્રચાર તસવીર");TD=tag("ધોરાજી (અગાઉનો અહેવાલ)");TC=tag("ગ્રાફિક્સ")
def panel(f,w,h,cy,z):
    """crop the clip frame to a w x h panel around height cy"""
    fh,fw=f.shape[:2];cw=fw/z;ch=cw*h/w
    if ch>fh: ch=fh;cw=ch*w/h
    x=(fw-cw)/2;y=np.clip(cy*fh-ch/2,0,fh-ch);k=w/cw;return sharp(cv2.warpAffine(f,np.float32([[k,0,-x*k],[0,k,-y*k]]),(w,h),flags=cv2.INTER_CUBIC))
def split(fs,cy,u):
    fr=np.full((H,W,3),255,np.uint8);n=len(fs);g=10;w=(W-g*(n-1))//n
    for i,f in enumerate(fs): fr[:PH,i*(w+g):i*(w+g)+w]=panel(f,w,PH,cy[i],1+.018*u)
    return fr
def bgd(q):
    h,w=q.shape[:2];c=int(w*9/16);y=max(0,(h-c)//2);return cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(q[y:y+c],(240,135),interpolation=cv2.INTER_AREA),(0,0),6),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.55)
BGS={k:bgd(v) for k,v in P.items()};BIG={k:sharp(cv2.resize(P[k],None,fx=h/P[k].shape[0],fy=h/P[k].shape[0],interpolation=cv2.INTER_LANCZOS4)) for k,h in(("trishul",690),("cards",715),("face",715))}
def framed(fr,q,x,y):
    h,w=q.shape[:2];x,y=int(x),int(y);cv2.rectangle(fr,(x-9,y-9),(x+w+8,y+h+8),(255,255,255),-1);x0,x1=max(x,0),min(x+w,W)
    y1=min(y+h,H)
    if x1>x0: fr[y:y1,x0:x1]=q[:y1-y,x0-x:x1-x]
def photo(n,u):
    fr=BGS[n].copy();q=BIG[n];z=1+.02*u;h,w=q.shape[:2];q=cv2.warpAffine(q,np.float32([[z,0,w*.5*(1-z)],[0,z,h*.4*(1-z)]]),(w,h));framed(fr,q,(W-w)//2,34);T.blit(fr,TG,(W-w)//2+14,48);return fr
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
def pan(e,a_,b_,hot,w=720): return box(w,600,lambda im,d,p:(im.alpha_composite(emoji(e,220),(int(p+w/2-110),p+45)),txt(d,p+w/2,p+375,a_,88,"white" if hot else DK,mw=w-50),txt(d,p+w/2,p+500,b_,72,"white" if hot else GR,0,mw=w-50)),hot)
hd=lambda s,c=DK:layer(lambda im,d:txt(d,800,110,s,110,c,mw=1400))
def two(head,a,b,ta,tb,note=None):
    def f(t,x,y):
        fr=WB.copy();T.blit(fr,head,0,0,min(1,(t-x)/.25));pop(fr,a,540,560,t-ta);pop(fr,b,1380,560,t-tb)
        if note is not None: T.blit(fr,note,(W-note.shape[1])//2,930,ease((t-x-.3)/.3))
        return fr
    return f
MapScene.PIN=(434,411);MS=MapScene(T)
KL=box(420,150,lambda im,d,p:(txt(d,p+210,p+56,"અંજાર",84,RED),txt(d,p+210,p+122,"જિલ્લો કચ્છ",40,GR,0)))
def MAP(t,a,b): fr=MS.frame(t,a-.5,b);pop(fr,KL,W/2+330,H*.46-30,t-a-.55);return fr
SC_=np.array(emoji("✂️",230).transpose(Image.FLIP_LEFT_RIGHT))
def strip():
    q=cv2.resize(P["trishul"],None,fx=620/345,fy=620/345,interpolation=cv2.INTER_LANCZOS4);h,w=q.shape[:2];s=np.zeros((800,W+400,4),np.uint8);s[...,3]=255;s[...,:3]=(28,28,32)
    for x in range(20,W+400,80):
        for y in(22,728): cv2.rectangle(s,(x,y),(x+44,y+50),(240,240,240,255),-1)
    for i in range(-2,4):
        x=(W+400)//2-w//2+i*(w+24);x0,x1=max(0,x),min(W+400,x+w)
        if x1>x0: s[90:90+h,x0:x1,:3]=q[:620,x0-x:x1-x,::-1]
    return s
ST=strip();CX=(W+400)//2
def CUT(t,a,b):
    fr=WB.copy();u=t-a;c=B(29.6)-a;g=ease((u-c)/.5)*170;T.blit(fr,ST[:,:CX],-200-g,120);T.blit(fr,ST[:,CX:],CX-200+g,120);p=min(1,max(0,u/c))
    if u<c+.25: T.blit(fr,np.rot90(SC_).copy(),W/2-115,920-p*840)
    return fr
NOTE=tag("અહેવાલો મુજબ, બોર્ડે અગાઉ આ સીનમાં ફેરફાર કરાવ્યો હતો")
PROV=two(hd("કહેવત છે..."),pan("🥛","દૂધનો","દાઝ્યો",0),pan("💨","છાશ પણ","ફૂંકીને પીએ!",0),B(34.8),B(36.4))
BOLL=two(hd("પણ બોલિવૂડ?",RED),pan("🔥","પહેલાં","દાઝે",0),pan("💨","પછી","ફૂંકે!",1),B(38.8),B(39.8))
CENS=two(hd("સેન્સર બોર્ડ"),pan("✂️","કાતર","એમની પાસે",0),pan("📢","યાદ કરાવ્યું","પ્રજાએ!",1),B(42.2),B(43.3),NOTE)
ASK=two(hd("સવાલ સેન્સર બોર્ડને",RED),pan("✂️","વિરોધ પછી","કાપવો પડ્યો",0),pan("👀","પહેલાં કેમ","ન દેખાયો?",1),B(76.5),B(80.1))
NA=layer(lambda im,d:(txt(d,960,430,"ના!",430,RED),txt(d,960,790,"હવે નથી ચાલતો",96,DK)))
def NO(t,a,b):
    fr=WB.copy();u=t-a;z=1+.6*(1-ease(u/.18));q=cv2.warpAffine(NA,np.float32([[z,0,W/2*(1-z)],[0,z,H*.45*(1-z)]]),(W,H));T.blit(fr,q,0,0,min(1,u/.1));return fr
def tile(e,n): return box(400,440,lambda im,d,p:(im.alpha_composite(emoji(e,190),(p+105,p+45)),txt(d,p+200,p+330,n,84,RED,mw=370)))
TI=[tile(*x) for x in(("🛣️","રસ્તા?"),("🚰","પાણી?"),("🧹","સફાઈ?"),("🚦","ટ્રાફિક?"))];TH=layer(lambda im,d:(txt(d,800,120,"અંજારવાસીઓ, તમે કહો!",104,RED,mw=1400),))
TF=layer(lambda im,d:txt(d,960,890,"સૌથી પહેલાં કાતર કોના પર?",80,DK))
def TILES(t,a,b):
    fr=WB.copy();T.blit(fr,TH,0,0,min(1,(t-a)/.25))
    for i,q in enumerate(TI): pop(fr,q,285+i*450,520,t-B(81.95)-i*.5)
    T.blit(fr,TF,0,0,ease((t-B(85.5))/.3));return fr
fn=dict(MAP=MAP,CUT=CUT,PROV=PROV,BOLL=BOLL,CENS=CENS,ASK=ASK,NO=NO,TILES=TILES,TRI=lambda t,a,b:photo("trishul",t-a),CARDS=lambda t,a,b:photo("cards",t-a),FACE=lambda t,a,b:photo("face",t-a))
# scenes: ("s",[(clip,start,centre height)..],t0,t1) footage panels | (name,None,t0,t1) graphics
s=lambda a,b,*c:("s",c,a,b);g=lambda n,a,b:(n,None,a,b)
SA=[s(0,3.5,("sa",3.0,.62),("sa",51.4,.6)),s(3.5,5.65,("sa",7.1,.5),("sa",39.3,.55)),g("CARDS",5.65,8.5),s(8.5,AL,("sa",17.0,.62),("st",24.3,.5))]
SB=[g("MAP",0,B(13.6)),g("CARDS",B(13.6),B(15.08)),s(B(15.08),B(17.2),("sa",51.3,.6),("sa",47.0,.62)),g("TRI",B(17.2),B(19.5)),s(B(19.5),B(23.0),("sa",12.3,.62),("sa",22.3,.68)),g("TRI",B(23.0),B(27.05)),g("CUT",B(27.05),B(31.1)),g("FACE",B(31.1),B(34.45)),
g("PROV",B(34.45),B(37.85)),g("BOLL",B(37.85),B(40.85)),g("CENS",B(40.85),B(45.65)),("d",("dh",54.8),B(45.65),B(47.8)),s(B(47.8),B(50.8),("sa",28.4,.6),("st",11.6,.45)),
s(B(50.8),B(53.9),("sa",5.1,.55),("sa",42.4,.62)),s(B(53.9),B(56.95),("sa",17.0,.62),("st",25.0,.5)),s(B(56.95),B(59.25),("sa",39.0,.6),("st",38.0,.55)),g("NO",B(59.25),B(60.35)),s(B(60.35),B(65.1),("st",41.5,.55),("sa",36.2,.68)),
s(B(65.1),B(68.3),("sa",46.0,.62),("sa",8.2,.5)),s(B(68.3),B(71.25),("sa",22.4,.68),("st",3.2,.5)),s(B(71.25),B(75.75),("sa",51.2,.6),("sa",30.0,.66)),g("ASK",B(75.75),B(81.55)),g("TILES",B(81.55),B(87.45)),s(B(87.45),END,("sa",46.0,.62),("st",47.0,.55))]
LA=[(0,3.35,C_("સિનેમામાં ભગવો ખેસ!",[("અંજારમાં ",0),("શું થયું?",1)])),(3.55,5.5,C_("ટિકિટ નહીં, હિસાબ!",[("‘કિંગ’ ફિલ્મનો ",0),("વિવાદ",1)])),(5.8,8.4,C_("સીન પડદે છે, કે ગયો?",[("‘કિંગ’નો ",0),("વિવાદિત સીન",1)])),(8.6,AL+1,C_("જુઓ પૂરો અહેવાલ",[("જવાબ ",0),("અંદર છે",1)]))]
LB=[(B(13.7),B(15.0),C_("‘કિંગ’ પડદા પર",[("શાહરૂખ ખાનની ",0),("ફિલ્મ",1)])),(B(15.2),B(17.1),C_("વિવાદ પડદાની બહાર!",[("અંજાર, ",0),("કચ્છ",1)])),(B(17.4),B(19.4),C_("વાંધો શેનો?",[("ફિલ્મનો ",0),("એક ફાઇટ સીન",1)])),(B(19.7),B(26.9),C_("આસ્થાનું અપમાન?",[("વિરોધ કરનારાઓનો ",0),("આક્ષેપ",1)])),(B(29.9),B(31.0),C_("સીન કપાયો!",[("નિર્માતાઓની ",0),("જાહેરાત",1)])),
(B(31.4),B(34.3),C_("“હેતુ માત્ર મનોરંજન”",[("શાહરૂખ ખાન, ",1),("X પર",0)])),(B(45.9),B(47.7),C_("ધોરાજી: પોસ્ટર ફાટ્યાં",[("‘કિંગ’ સામે ",0),("ઉગ્ર વિરોધ",1)])),(B(48.0),B(50.7),C_("અંજાર: વાતચીત!",[("રસ્તો ",0),("જુદો નીકળ્યો",1)])),(B(51.1),B(56.0),C_("સીધી મુલાકાત",[("હિન્દુ યુવા સંગઠન ભારત, ",1),("અંજાર",0)])),(B(57.05),B(59.1),C_("સીન હજી ચાલે છે?",[("સિનેમાના પ્રતિનિધિઓને ",0),("સવાલ",1)])),
(B(60.6),B(65.0),C_("વિવાદિત દ્રશ્યો હટાવાયાં",[("સંગઠનના ",0),("જણાવ્યા મુજબ",1)])),(B(65.4),B(68.2),C_("હંગામો નહીં!",[("સંગઠનનો ",0),("દાવો",1)])),(B(68.5),B(71.1),C_("સમસ્યાનો ઉકેલ",[("સંગઠન કહે છે, ",0),("આ અમારો હેતુ",1)])),(B(71.6),B(75.6),C_("બહિષ્કારની હાકલ",[("આસ્થાનું અપમાન કરતી ફિલ્મો સામે, ",0),("સંગઠનની",1)])),(B(87.6),B(91.6),C_("કોમેન્ટમાં લખજો",[("અંજારની ",0),("મોટી સમસ્યા કઈ?",1)]))]
def rep():
    f,g_=F(44,0),F(48);t="એન. વિશ્વકર્મા, કચ્છ જિલ્લા પત્રકાર";a=int(tl("અહેવાલ",f)+50);w=a+int(tl(t,g_)+60);h=112;p=30;im=shadowed(w,h,p,16);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+a,p+h),16,fill=RED);d.rectangle((p+a-18,p,p+a,p+h),fill=RED)
    d.text((p+a/2,p+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");d.text((p+a+(w-a)/2,p+h/2+4),t,font=g_,fill=DK,anchor="mm");return np.array(im)
RP=rep();RT=B(88.6)
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((640,470),Image.LANCZOS);y=50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+60
    d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=110;f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=72;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def raw(sc,fs,t,mute):
    n,p,a,b=sc
    if n=="s": q=split(fs,[c[2] for c in p],t-a)
    elif n=="d":
        q=T.fit(fs[0][0:740,330:1580],.5,.5,1+.02*(t-a));T.blit(q,TD,30,30)
    else: q=fn[n](t,a,b)
    if mute: q=cv2.addWeighted(q,.72,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
    return q
def draw(fr,part,t,n):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if n in("s","d"): T.watermark(fr,G)
    T.cards(fr,LA if part=="A" else LB,t)
    if part=="C" and t>=RT: i=ease((t-RT)/.35);T.blit(fr,RP,20-(1-i)*900,20,i)
def its(sc,off,n):
    c=sc[1];c=[c] if sc[0]=="d" else (c or []);r=[frames(CL[x[0]],x[1]+off*(.5 if x[0]=="dh" else 1),n,.5 if x[0]=="dh" else 1.) for x in c]
    return zip(*r) if r else (None for _ in range(n))
def play(S,part,sink):
    prev=None;i=0
    for sc in S:
        n=int(round(sc[3]*FPS))-i
        for j,fs in enumerate(its(sc,0,n)):
            t=i/FPS;fr=raw(sc,fs,max(t,sc[2]),part=="A")
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j==n-1: last=fr.copy()
            draw(fr,part,t,sc[0]);sink(fr);i+=1
        prev=last
def still(x):
    part,t=("A",x) if x<AL else ("C",x-AL-IN)
    if part=="C" and t>=END: return EC.copy()
    sc=[q for q in(SA if part=="A" else SB) if q[2]<=t<q[3]][0];fs=next(iter(its(sc,t-sc[2],1)));fr=raw(sc,fs,t,part=="A");draw(fr,part,t,sc[0]);return fr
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
    put(vs(0,10.6),0);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL);put(vs(V0,VE),O);put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    b=bed(AL);put(fade(b,.2,.3),0);put(fade(bed(TOT-O),.4,.6),O);put(S["stamp"],.1,.9)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
    for a,_,_ in LB: put(S["whoosh"],O+a,.9);put(S["ding"],O+a+.28,.8)
    for v in(11.85,29.6,34.8,36.4,38.8,39.8,42.2,43.3,59.25,76.5,80.1,81.95,82.45,82.95,83.45,85.5): put(S["whoosh"],O+B(v)-.1,.6);put(S["stamp"],O+B(v)+.1,.9)
    put(S["whoosh"],O+RT);M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
    out="1_YouTube_Long_Anjar_King_16x9.mp4"
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
    w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w)
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v",str(int(round(IN*30))),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
    play(SB,"C",w)
    for _ in range(int(5.3*FPS)): w(EC)
    e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
