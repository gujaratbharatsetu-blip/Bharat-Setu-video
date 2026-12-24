import sys,json
from gfx import *
FMT=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=FMT=="916";T=Theme(V,"જામનગર" if V else "જામનગર, રાજકોટ રેન્જ");W,H=T.W,T.H
AL,IN=9.0,4.3;V0=9.17
B=lambda v:v-V0
END=B(62.85);TOT=AL+IN+END+5.3;GFX=("MAP",);IMG={}
def view(clip,tc):
    c=clip[:3];z=1.3 if clip.endswith("Z") else 1.0
    if c=="kaf": x=np.interp(tc,[0,2.0,2.7,3.4,6,8,9.2,10,13],[.38,.72,.84,.42,.62,.72,.5,.42,.42]);y=.62
    elif c=="ins": x=np.interp(tc,[0,1.4,2.2,3.3,4.1,4.8,7,8.5],[.34,.36,.47,.51,.52,.48,.49,.44]);y=.45
    else: x,y=.565,.5
    if V: return x,.5,1.0
    return (x if z>1 else .5),y,z
SA=[("kaf",.2,1,0,4.5),("insZ",1.9,.9,4.5,6.25),("tlk",.3,1,6.25,AL)]
SC=[("MAP",0,1,0,B(12.95)),("kaf",3.4,1,B(12.95),B(15.42)),("kafZ",6.0,.8,B(15.42),B(18.85)),("ins",4.0,1,B(18.85),B(21.9)),("tlk",.5,1,B(21.9),B(25.5)),("kaf",8.6,1,B(25.5),B(29.05)),("tlkZ",2.8,1,B(29.05),B(34.25)),
("insZ",5.7,.95,B(34.25),B(37.65)),("kaf",.2,.9,B(37.65),B(41.45)),("kafZ",3.6,1,B(41.45),B(45.1)),("ins",1.6,1,B(45.1),B(46.6)),("tlkZ",0,.97,B(46.6),B(55.4)),("ins",2.6,1,B(55.4),B(61.75)),("kaf",9.0,1,B(61.75),END)]
C=T.card
LA=[(0,1.75,C("થર્ટી ફર્સ્ટ!",[("પાર્ટી ",0),("હજી બાકી છે",1)])),(1.9,4.45,C("પોલીસમાં દોડધામ!",[("જામનગરમાં ",0),("અત્યારથી",1)])),(4.6,6.1,C("કહ્યા વગર એન્ટ્રી!",[("સાહેબ ",0),("ઓચિંતા પહોંચ્યા",1)])),(6.3,7.7,C("કહ્યું શું?",[("સાહેબે ",0),("અધિકારીઓને",1)])),(7.88,AL+1,C("પૂરો અહેવાલ",[("જવાબ માટે ",0),("જુઓ",1)]))]
LC=[(.15,B(10.95),C("જામનગર",[("થર્ટી ફર્સ્ટ પહેલાં ",0),("ઓચિંતી મુલાકાત",1)])),(B(11.05),B(12.85),C("નિર્લિપ્ત રાય",[("રેન્જ આઈજી, ",1),("રાજકોટ રેન્જ",0)])),(B(13.1),B(15.4),C("મચી દોડધામ!",[("જામનગર ",0),("પોલીસ તંત્રમાં",1)])),
(B(34.45),B(37.5),C("નશા સામે કાર્યવાહી",[("NDPSના ",1),("ગુનેગારો સામે",0)])),(B(37.8),B(41.3),C("તંત્ર વધુ સતર્ક!",[("સાહેબની ",0),("ઓચિંતી મુલાકાતથી",1)])),(B(45.15),B(46.55),C("કહી શું ગયા?",[("સાહેબ ",0),("અધિકારીઓને",1)])),(B(61.95),END+1,C("કોમેન્ટમાં લખજો",[("તમે ",0),("શું માનો છો?",1)]))]
def checklist(title,items,e0):
    w=960 if V else 1240;rh=104 if V else 74;hh=100 if V else 76;out=[]
    for k in range(len(items)+1):
        im,d,p=base(w,hh+rh*len(items)+16);d.rounded_rectangle((p,p,p+w,p+hh+20),22,fill=RED);d.rectangle((p,p+hh,p+w,p+hh+20),fill="white");d.text((p+34,p+hh/2+4),title,font=F(56 if V else 44),fill="white",anchor="lm")
        g=emoji(e0,66 if V else 50);im.alpha_composite(g,(p+w-g.width-30,int(p+hh/2-g.height/2)))
        for i,t in enumerate(items):
            y=p+hh+6+rh*i+rh/2;r=27 if V else 21;x=p+60
            if i: d.line((p+24,y-rh/2,p+w-24,y-rh/2),fill=(228,229,233),width=2)
            if i<k: g=emoji("✅",2*r+6);im.alpha_composite(g,(int(x-g.width/2),int(y-g.height/2)))
            else: d.ellipse((x-r,y-r,x+r,y+r),outline=(195,196,202),width=5)
            f=F(58 if V else 46,0)
            while tl(t,f)>w-160: f=F(f.size-2,0)
            d.text((p+114,y+4),t,font=f,fill=(RED if i==k-1 else DK) if i<k else (175,176,182),anchor="lm")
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
ST=[States(T,checklist("ક્યાં ક્યાં તપાસ?",["સમર્પણ સર્કલ","દિગજામ સર્કલ","મહાકાળી સર્કલ","એરફોર્સ સ્ટેશન રોડ"],"📍"),[B(15.45),B(15.75),B(16.85),B(17.95),B(22.1)],B(25.4)),
States(T,names(T,"સાથે કોણ કોણ?",[("ડો. રવિ મોહન સૈની","એસપી, જામનગર"),("ડીવાયએસપી","પેટ્રોલિંગમાં જોડાયા"),("એલસીબી","પોલીસ કાફલો"),("એસઓજી","પોલીસ કાફલો")]),[B(25.8),B(26.2),B(29.3),B(30.4),B(31.5)],B(34.15)),
States(T,pair("વાહ!",[("👨\u200d🏫","પરીક્ષક આવે..."),("🙋","ક્લાસ સીધો!")]),[B(41.6),B(42.25),B(43.45)],B(45.0)),
States(T,checklist("સાહેબની સૂચના",["કાયદો-વ્યવસ્થા જળવાય","નાગરિકોની સુરક્ષા","અધિકારીઓને જરૂરી સૂચનાઓ"],"📋"),[B(46.75),B(47.3),B(49.6),B(53.3)],B(55.25)),
States(T,pair("થર્ટી ફર્સ્ટ પછી?",[("🚨","સતર્કતા રહેશે?"),("🚗","ગાડી સાથે રવાના?")]),[B(55.65),B(57.0),B(59.55)],B(61.7))]
MapScene.PIN=(441,550);ms=MapScene(T)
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

put(vs(0,8.95),0);put(load(R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4"),AL)
put(vs(V0-.03,62.8),O-.03)
AF="highpass=f=120,loudnorm=I=-24:TP=-3"
amb=load("raw/kaf.mp4",None,None,AF);put(fade(amb[int(.2*SR):int(4.7*SR)],.05,.4),0,.5);put(fade(amb[int(3.4*SR):int(5.9*SR)],.2,.3),O+B(12.95),.35)
put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
b=bed(AL,.05);k=int(.3*SR);b[:k]*=np.linspace(0,1,k)[:,None];put(fade(b,.01,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O)
put(S["stamp"],0,.9)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a);put(S["stamp" if i in(2,4) else "ding"],O+a+.28)
for j,s in enumerate(ST):
    put(S["whoosh"],O+s.times[0])
    for x in s.times[1:]: put(S["stamp"],O+x,1.);put(S["ding"],O+x,.5)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix{FMT}.wav"],input=M.tobytes())
out=f"BharatSetu_Jamnagar_IG_Visit_{'9x16' if V else '16x9'}.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix{FMT}.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(fr.tobytes())
play(SA,"A",w)
w2=subprocess.run(["ffmpeg","-v","error","-i",R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE).stdout;e.stdin.write(w2)
play(SC,"C",w)
for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
