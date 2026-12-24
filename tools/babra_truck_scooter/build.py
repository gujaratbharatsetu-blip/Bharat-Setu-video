import sys,json,os
from gfx import *
FMT=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=FMT=="916";T=Theme(V,"બાબરા, અમરેલી");W,H=T.W,T.H
AL,IN=8.95,4.3;V0=9.13
B=lambda v:v-V0
END=B(48.72);TOT=AL+IN+END+5.3;GFX=("MAP","TRN");IMG={}
def view(clip,tc):
    c=clip[:3];z=1.25 if clip.endswith("Z") else 1.0;y=.5
    if c=="trk": x=np.interp(tc,[1.5,3,4.8,6.4,8,9.6,10.3],[.40,.42,.47,.53,.60,.70,.72]);y=.55
    elif c=="scr": x=np.interp(tc,[0,1.2,2.5,3.6,4.6,6],[.68,.70,.75,.80,.68,.5]);y=.7
    elif c=="hoa": x=np.interp(tc,[0,3,5,6.5,10],[.72,.80,.74,.72,.70]);y=.6
    else: x=np.interp(tc,[0,1.2,2.4,3.2,4.5,6.7],[.72,.72,.66,.66,.66,.66]);y=.5
    if V: return x,.5,1.0
    return (x if z>1 else .5),y,z
SA=[("scr",.0,.8,0,2.25),("trk",1.6,1,2.25,4.45),("trkZ",4.2,1,4.45,7.5),("scrZ",2.0,.8,7.5,AL)]
SC=[("MAP",0,1,0,B(12.75)),("trk",1.6,1,B(12.75),B(15.6)),("scr",0,1,B(15.6),B(19.9)),("trk",6.2,1,B(19.9),B(22.5)),("TRN",0,1,B(22.5),B(26.5)),("trkZ",7.0,.75,B(26.5),B(30.2)),
("hoa",3.0,.95,B(30.2),B(33.95)),("hob",.1,1,B(33.95),B(39.3)),("hoaZ",6.4,.9,B(39.3),B(43.05)),("scrZ",.1,.75,B(43.05),B(45.8)),("trk",3.4,1,B(45.8),END)]
C=T.card
LA=[(0,2.15,C("ધીમા પડો!",[("સર્કલ આવ્યું, ",0),("જરા બ્રેક મારો",1)])),(2.3,4.35,C("ટ્રકને કોણ સમજાવે?",[("વળાંકમાં ",0),("ધીમા પડવાનું",1)])),(4.55,7.4,C("એવું તે શું થયું?",[("કે ",0),("લોકો દોડી આવ્યા",1)])),(7.6,AL+1,C("પૂરો અહેવાલ",[("જવાબ માટે ",0),("જુઓ",1)]))]
LC=[(.15,B(10.75),C("બાબરા",[("જિલ્લો ",0),("અમરેલી",1)])),(B(10.95),B(12.65),C("દયારામ સર્કલ",[("અહીં થયો ",0),("અકસ્માત",1)])),(B(13.0),B(15.5),C("ટ્રક અને સ્કૂટર",[("વચ્ચે ",0),("અકસ્માત",1)])),
(B(15.9),B(17.75),C("વળાંકમાં ટક્કર!",[("ટ્રકની ટક્કર ",0),("સ્કૂટરને વાગી",1)])),(B(17.9),B(19.8),C("ઇજાગ્રસ્ત",[("સ્કૂટર પર ",0),("સવાર હતાં તે",1)])),(B(20.15),B(22.4),C("રસ્તો બધાનો!",[("નિયમ પણ ",0),("બધાનો",1)])),
(B(30.45),B(33.85),C("દોડી આવ્યા લોકો",[("આસપાસના લોકો ",0),("મદદ માટે",1)])),(B(39.55),B(41.05),C("બંનેને ઇજા",[("અકસ્માતમાં ",0),("પતિ-પત્નીને",1)])),(B(41.15),B(42.95),C("સારવાર",[("બંનેને સારવાર અર્થે ",0),("ખસેડાયાં",1)])),
(B(43.3),B(45.85),C("જોખમી વળાંક કયો?",[("તમારા ",0),("ગામનો",1)])),(B(46.0),END+1,C("કોમેન્ટમાં લખજો",[("કદાચ ",0),("તંત્રને પણ દેખાય!",1)]))]
def couple(rows):
    w=960 if V else 1240;rh=150 if V else 112;hh=96 if V else 74;out=[]
    for k in range(3):
        im,d,p=base(w,hh+rh*2+10);d.rounded_rectangle((p,p,p+w,p+hh+20),22,fill=RED);d.rectangle((p,p+hh,p+w,p+hh+20),fill="white");d.text((p+w/2,p+hh/2+4),"સ્કૂટર પર સવાર હતાં પતિ-પત્ની",font=F(50 if V else 44),fill="white",anchor="mm")
        for i,(e,n,r) in enumerate(rows):
            y=p+hh+rh*i+rh/2+4
            if i: d.line((p+24,y-rh/2,p+w-24,y-rh/2),fill=(228,229,233),width=2)
            on=i<k;g=emoji(e if on else "❓",96 if V else 74);im.alpha_composite(g,(p+(90 if V else 76)-g.width//2,int(y-g.height/2)))
            if on: d.text((p+170,y+4),n,font=F(62 if V else 50),fill=RED,anchor="lm");d.text((p+w-34,y+4),r,font=F(44 if V else 38,0),fill=GR,anchor="rm")
        out.append(im)
    return out
def pair(title,items):
    w,h=(980,440) if V else (1240,290);out=[]
    for k in range(3):
        im,d,p=base(w,h);f=F(56 if V else 46);d.text((p+w/2,p+(54 if V else 40)),title,font=f,fill=DK,anchor="mm")
        for i,(e,a) in enumerate(items):
            x=p+w*(1+2*i)/4;g=emoji(e if i<k else "❓",160 if V else 104);im.alpha_composite(g,(int(x-g.width/2),p+(120 if V else 80)))
            if i<k:
                f=F(58 if V else 48)
                while tl(a,f)>w/2-50: f=F(f.size-2)
                d.text((x,p+h-(66 if V else 46)),a,font=f,fill=RED,anchor="mm")
        d.line((p+w/2,p+(112 if V else 80),p+w/2,p+h-30),fill=(214,215,220),width=4);out.append(im)
    return out
ST=[States(T,pair("આ તે કેવો હિસાબ?",[("🚛","ટક્કર મોટાની"),("🛵","હિસાબ નાનાનો?")]),[B(26.65),B(27.0),B(28.45)],B(30.1)),
States(T,couple([("👨","અરવિંદભાઈ મુળીયા","ઇજાગ્રસ્ત"),("👩","કાન્તાબેન","ઇજાગ્રસ્ત")]),[B(34.2),B(36.4),B(38.55)],B(39.2))]
MapScene.PIN=(616,646);ms=MapScene(T)
class Turn:
    """symbolic top view: a truck and a scooter side by side in a bend. No collision is shown."""
    def __init__(s):
        s.cx,s.cy=(W*.95,H*.43+0) if V else (W*.5,H*1.12);s.r=(330,860) if V else (400,900);k=2
        im=Image.new("RGB",(W,H),(226,232,222));d=ImageDraw.Draw(im);e=lambda r,c:d.ellipse((s.cx-r,s.cy-r,s.cx+r,s.cy+r),fill=c)
        a,b=s.r;e(b+26,(250,250,250));e(b+14,(84,87,95));e(a,(250,250,250));e(a-14,(150,186,140));e(a-60,(168,200,158))
        m=(a+b)/2+20
        for q in range(0,360,7): d.arc((s.cx-m,s.cy-m,s.cx+m,s.cy+m),q,q+3.4,fill=(235,235,235),width=7)
        s.bg=np.array(im)[...,::-1].copy();s.trk=s.truck();s.sc=s.scoot()
        f=F(40 if V else 34,0);t="પ્રતીકાત્મક ગ્રાફિક";w=int(tl(t,f))+44;l=Image.new("RGBA",(w,70));ImageDraw.Draw(l).rounded_rectangle((0,0,w-1,69),12,fill=(30,30,36,215));ImageDraw.Draw(l).text((w/2,38),t,font=f,fill="white",anchor="mm");s.lab=np.array(l)
        s.q=[np.array(emoji("❓",n)) for n in (150,158,166,174,182)]
    def truck(s):
        k=3;w,h=600,210;im=Image.new("RGBA",(w*k,h*k));d=ImageDraw.Draw(im);R_=lambda x0,y0,x1,y1,r,c:d.rounded_rectangle((x0*k,y0*k,x1*k,y1*k),r*k,fill=c)
        for x in(60,130,200,430):
            R_(x,8,x+56,28,6,(30,30,34));R_(x,182,x+56,202,6,(30,30,34))
        R_(20,20,440,190,10,(128,62,44));R_(32,32,428,178,6,(158,84,60))
        for x in range(60,428,40): d.line((x*k,34*k,x*k,176*k),fill=(128,62,44),width=4*k)
        R_(452,22,580,188,22,(178,14,28));R_(536,36,566,174,10,(60,80,100));R_(468,40,524,170,8,(200,40,50));R_(572,34,582,60,4,(255,226,140));R_(572,150,582,176,4,(255,226,140));R_(530,4,546,20,4,(40,40,46));R_(530,190,546,206,4,(40,40,46))
        return im.resize((w,h),Image.LANCZOS)
    def scoot(s):
        k=3;w,h=170,80;im=Image.new("RGBA",(w*k,h*k));d=ImageDraw.Draw(im);R_=lambda x0,y0,x1,y1,r,c:d.rounded_rectangle((x0*k,y0*k,x1*k,y1*k),r*k,fill=c)
        R_(6,34,40,46,5,(30,30,34));R_(130,34,166,46,5,(30,30,34));R_(22,24,146,56,14,(245,245,248));R_(118,8,128,72,4,(60,60,66));R_(30,28,92,52,8,(70,72,80))
        for x,c in((52,(196,70,90)),(88,(60,90,150))): R_(x-16,14,x+16,66,14,c);d.ellipse(((x-14)*k,26*k,(x+14)*k,54*k),fill=(40,40,44))
        return im.resize((w,h),Image.LANCZOS)
    def put(s,fr,im,r,th,sc=1.):
        a=np.deg2rad(th);x=s.cx+r*np.cos(a);y=s.cy+r*np.sin(a);z=im if sc==1 else im.resize((int(im.width*sc),int(im.height*sc)),Image.LANCZOS)
        g=np.array(z.rotate(-(th+90),Image.BICUBIC,expand=True));sh=g.copy();sh[...,:3]=0;sh[...,3]=(sh[...,3]*.35).astype(np.uint8);T.blit(fr,sh,x-g.shape[1]/2+8,y-g.shape[0]/2+12);T.blit(fr,g,x-g.shape[1]/2,y-g.shape[0]/2);return x,y
    def frame(s,t,T0,T1):
        fr=s.bg.copy();u=t-T0;a,b=s.r;rt=a+(b-a)*.30;rs=a+(b-a)*.76;dg=(162,8) if V else (250,8);th=dg[0]+dg[1]*u;ph=.5+.5*np.sin(u*7)
        ov=fr.copy();ts=th+(-3);rr=int(a+(b-a)*.76);cv2.ellipse(ov,(int(s.cx),int(s.cy)),(rr,rr),0,ts-17,ts+17,(40,30,235),int((b-a)*.36),cv2.LINE_AA);k=(.28+.32*ph)*ease((u-.5)/.4);fr=cv2.addWeighted(ov,k,fr,1-k,0)
        s.put(fr,s.trk,rt,th,.98 if V else 1.);x,y=s.put(fr,s.sc,rs,th-3,1.15)
        if u>1.6: g=s.q[int(ph*4.99)];T.blit(fr,g,x-g.shape[1]/2-(0 if V else 0),y-g.shape[0]-(70 if V else 60),ease((u-1.6)/.25))
        T.blit(fr,s.lab,40,(230 if V else 40));return fr
tn=Turn()
LC.append((B(22.75),B(26.4),C("દેખાય છે ખરું?",[("મોટાં વાહનને ",0),("નાનું વાહન",1)])))
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((760,580) if V else (560,425),Image.LANCZOS)
    y=360 if V else 50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+(90 if V else 45);d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(56 if V else 52,0),fill=GR,anchor="mm");y+=130 if V else 105
    f=F(64 if V else 58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=170 if V else 125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(46 if V else 42,0),fill=GR,anchor="mm");y+=80 if V else 68;d.text((W/2,y),"9326358974",font=F(76 if V else 64,0),fill=RED,anchor="mm")
    d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def draw(fr,part,t):
    T.blit(fr,T.ov,0,0);G=t if part=="A" else AL+IN+t
    if not(part=="C" and t<SC[0][4]): T.watermark(fr,G)
    T.cards(fr,LA if part=="A" else LC,t)
    if part=="C":
        for s in ST: s.draw(fr,t)
def raw(cl,f,tc,t,s,mute):
    if cl=="MAP": return ms.frame(t,s[3],s[4])
    if cl=="TRN": return tn.frame(t,s[3],s[4])
    return T.fit(f,*view(cl,tc),mute)
def play(S,part,sink):
    prev=None;N=int(round(S[-1][4]*FPS));i=0
    for s in S:
        cl,ss,sp,t0,t1=s;n=int(round(t1*FPS))-i;it=frames(f"raw/{cl[:3]}.mp4",ss,n,sp) if cl not in GFX else (None for _ in range(n))
        for j,f in enumerate(it):
            t=i/FPS;fr=raw(cl,f,ss+j/FPS*sp,t,s,part=="A")
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            keep=fr.copy() if j>=n-1 else None;draw(fr,part,t);sink(fr);i+=1
            if keep is not None: last=keep
        prev=last
if STILL:
    o=[]
    for x in STILL:
        part,t=("A",x) if x<AL else ("C",x-AL-IN)
        if part=="C" and t>=END: o.append(EC);continue
        for s in(SA if part=="A" else SC):
            if s[3]<=t<s[4]: break
        cl,ss,sp,t0,t1=s;tc=ss+(t-t0)*sp;f=None if cl in GFX else list(frames(f"raw/{cl[:3]}.mp4",max(0,tc-.05),2))[-1];fr=raw(cl,f,tc,t,s,part=="A");draw(fr,part,t);o.append(fr)
    r=[cv2.resize(x,(W//3,H//3),interpolation=cv2.INTER_AREA) for x in o];n=6 if V else 3
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st{FMT}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));sys.exit()
# ---- sound
M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL+IN

put(vs(0,8.85),0);put(load(R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4"),AL)
put(vs(V0-.03,48.7),O-.03)
AF="highpass=f=120,loudnorm=I=-24:TP=-3"
amb=load("raw/trk.mp4",None,None,AF);put(fade(amb[int(1.6*SR):int(9.1*SR)],.05,.5),0,.4);put(fade(amb[int(1.6*SR):int(8.6*SR)],.2,.5),O+B(12.75),.3)
put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
b=bed(AL,.05);k=int(.3*SR);b[:k]*=np.linspace(0,1,k)[:,None];put(fade(b,.01,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O)
put(S["stamp"],0,.9)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a);put(S["stamp" if i in(3,4,7) else "ding"],O+a+.28)
for j,s in enumerate(ST):
    put(S["whoosh"],O+s.times[0])
    for x in s.times[1:]: put(S["stamp"],O+x,1.);put(S["ding"],O+x,.5)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix{FMT}.wav"],input=M.tobytes())
out=f"BharatSetu_Babra_Truck_Scooter_{'9x16' if V else '16x9'}.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix{FMT}.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(fr.tobytes())
play(SA,"A",w)
w2=subprocess.run(["ffmpeg","-v","error","-i",R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE).stdout;e.stdin.write(w2)
play(SC,"C",w)
for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
