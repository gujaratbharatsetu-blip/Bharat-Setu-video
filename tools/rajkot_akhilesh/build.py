import sys,json
from gfx import *
FMT=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=FMT=="916";T=Theme(V,"રાજકોટ" if V else "રાજકોટ એરપોર્ટ");W,H=T.W,T.H
AL,IN=7.65,4.3
BG1=(24.9,43.9);BV=(5.2,16.75)
X1=86.12-8.31+.2;X1e=X1+BG1[1]-BG1[0];C2=X1e+.12;X2=C2+101.37-86.44+.15;X2e=X2+BV[1]-BV[0];C3=X2e+.1
def B(v): return v-8.31 if v<86.3 else v-86.44+C2 if v<101.55 else v-101.70+C3
END=B(116.55);TOT=AL+IN+END+5.3;GFX=("MAP",);IMG={}
def view(clip,tc):
    c=clip[:3];z=1.35 if clip.endswith("Z") else 1.0
    if c=="vrt": return .5,.42,1.0
    x=.47 if c=="gov" else .475
    if V: return x,.5,1.0
    return (x if z>1 else .5),(.40 if z>1 else .5),z
SA=[("aap",3.0,.9,0,3.4),("vrt",6.5,1,3.4,5.05),("govZ",26.6,.9,5.05,AL)]
SC=[("MAP",0,1,0,B(10.35)),("vrt",60,1,B(10.35),B(14.2)),("aap",1.5,.95,B(14.2),B(20.2)),("aapZ",20.5,.95,B(20.2),B(24.5)),("aap",11.2,1,B(24.5),B(28.6)),("aapZ",15.6,.9,B(28.6),B(31.2)),("aap",18.6,.95,B(31.2),B(33.95)),
("gov",.4,1,B(33.95),B(37.7)),("govZ",4.6,1,B(37.7),B(42.9)),("aap",22.5,1,B(42.9),B(47.4)),("vrt",34,1,B(47.4),B(52.65)),("gov",12.2,1,B(52.65),B(57.85)),("vrt",40,1,B(57.85),B(64.3)),("aapZ",27.2,1,B(64.3),B(67.7)),
("gov",15.4,1,B(67.7),B(73.65)),("govZ",18.6,1,B(73.65),B(76.8)),("aap",31.5,1,B(76.8),B(80.3)),("gov",9.0,1,B(80.3),B(83.4)),("govZ",22.0,1,B(83.4),X1),
("gov",BG1[0],1,X1,X1+7.6),("govZ",BG1[0]+7.6,1,X1+7.6,X1e),("aap",24.4,1,X1e,B(90.0)),("aap",3.2,.9,B(90.0),B(95.0)),("vrt",46,1,B(95.0),X2),("vrt",BV[0],1,X2,X2e),
("vrt",17.0,1,X2e,B(107.7)),("gov",44.6,1,B(107.7),B(111.0)),("aap",33.8,1,B(111.0),END)]
C=T.card
def Q(a,b,l,seg,chip=None): return (a,b,C(l,seg,chip))
LA=[Q(0,1.32,"ટોપી સપાની!",[("રાજકોટ એરપોર્ટ પર ",0),("અખિલેશ યાદવ",1)]),Q(1.42,3.4,"ધારાસભ્ય આપના!",[("ને બાજુમાં ",0),("ઊભા કોણ?",1)]),Q(3.5,4.95,"સવાલ કોંગ્રેસનો!",[("રાહુલના ",0),("નિવેદન પર",1)]),Q(5.1,6.4,"ખલનાયક કોણ?",[("અખિલેશે ",0),("કોનું નામ લીધું?",1)]),Q(6.52,AL+1,"પૂરો અહેવાલ",[("જવાબ માટે ",0),("જુઓ",1)])]
LC=[Q(.15,B(10.25),"રાજકોટ એરપોર્ટ",[("ગુજરાતની મુલાકાતે ",0),("અખિલેશ યાદવ",1)]),Q(B(11.2),B(14.1),"અખિલેશ યાદવ",[("અધ્યક્ષ, ",0),("સમાજવાદી પાર્ટી",1)]),Q(B(14.45),B(16.35),"સામાજિક સંમેલન",[("આવવાનું ",0),("કારણ",1)]),Q(B(16.7),B(20.0),"રાજકારણ પણ સાથે!",[("નેતા આવે, ને રાજકારણ ",0),("ઘરે રહે?",1)]),
Q(B(20.9),B(24.4),"હેમંત ખવા",[("ધારાસભ્ય, ",0),("આમ આદમી પાર્ટી",1)]),Q(B(28.75),B(31.1),"“આમ આદમી તો અમે પણ છીએ!”",[("અખિલેશ યાદવ ",1),("હસતાં હસતાં",0)]),Q(B(31.35),B(33.85),"દરેક નેતા આમ આદમી!",[("ચૂંટણી ",0),("આવે એટલે",1)]),
Q(B(34.9),B(37.6),"જવાહર ચાવડા",[("ભાજપના ",0),("પૂર્વ મંત્રી",1)]),Q(B(38.8),B(42.7),"“સૌ એક થઈ રહ્યા છે”",[("દળ કોઈ પણ હોય, ",0),("એ મોટી વાત",1)]),
Q(B(47.75),B(50.8),"બેઠકોની વહેંચણી?",[("ઉત્તર પ્રદેશમાં ",0),("સપા અને કોંગ્રેસ",1)]),Q(B(51.1),B(52.55),"આંકડો ન આપ્યો!",[("જવાબમાં મળી ",0),("ફોર્મ્યુલા",1)]),Q(B(61.45),B(64.3),"સાથી પક્ષોને સાથે",[("આગળ પણ ",0),("લઈને લડશે",1)]),Q(B(64.55),B(67.6),"બેઠકો કેટલી?",[("સવાલ ",0),("એરપોર્ટ પર જ રહી ગયો!",1)]),
Q(B(68.0),B(70.15),"બહેનોની વાત",[("અખિલેશે ",0),("છેડ્યો મુદ્દો",1)]),Q(B(73.85),B(76.7),"શું વાંક?",[("ગુજરાતની ",0),("બહેનોનો",1)]),Q(B(77.0),B(80.2),"ચૂંટણી ટાણે જ યાદ?",[("નેતાઓને ",0),("બહેનો",1)]),
Q(B(80.55),B(83.4),"અલગ રાજકીય છબી?",[("સવાલ ",0),("યાદવ સમાજનો",1)]),Q(B(84.6),B(86.1),"ગોવર્ધન પર્વત!",[("જવાબ પહોંચ્યો ",0),("સીધો",1)]),
Q(X1+.6,X1+5.2,"અખિલેશ યાદવ",[("અધ્યક્ષ, ",0),("સમાજવાદી પાર્ટી",1)],"બાઈટ"),Q(X1+12.6,X1e-.1,"સૌનો સાથ જરૂરી",[("ગોવર્ધનનો ",0),("દાખલો",1)],"બાઈટ"),
Q(B(87.6),B(89.95),"સૌના સાથ વગર",[("આગળ ",0),("ન વધાય",1)]),Q(B(95.3),B(97.9),"હવે એ સવાલ!",[("જેની ",0),("સૌ રાહ જુએ છે",1)]),Q(B(98.15),B(100.1),"‘ગદ્દાર’ નિવેદન",[("રાહુલ ",0),("ગાંધીનું",1)]),Q(B(100.2),X2-.02,"શું કહ્યું?",[("અખિલેશે ",0),("જવાબમાં",1)]),
Q(B(103.75),B(107.6),"પરિસ્થિતિ!",[("ખલનાયક ",0),("કોઈ નેતા નહીં",1)]),Q(B(115.75),END+1,"કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ શું?",1)])]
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
def rupee():
    out=[];w,h=(940,420) if V else (1180,290)
    for n in (1000,3000,5000,7000,9000,10000):
        im,d,p=base(w,h);g=emoji("👩",150 if V else 130);im.alpha_composite(g,(p+40,p+int(h/2-g.height/2)));x=p+(w+170)/2
        d.text((x,p+h*.38),"₹"+f"{n:,}",font=F(170 if V else 150),fill=RED,anchor="mm");d.text((x,p+h*.80),"UPમાં ચૂંટણી પહેલાં મહિલાઓને",font=F(50 if V else 44,0),fill=GR,anchor="mm");out.append(im)
    return out
def say(l1,l2,l3):
    """left-hand quote panel beside the upright bite clip"""
    w,h=900,470;im,d,p=base(w,h);d.rounded_rectangle((p,p,p+20,p+h),9,fill=RED);d.rounded_rectangle((p+56,p+36,p+190,p+94),12,fill=RED);d.text((p+123,p+67),"બાઈટ",font=F(34,0),fill="white",anchor="mm")
    f=F(120)
    while tl(l1,f)>w-110: f=F(f.size-3)
    d.text((p+56,p+190),l1,font=f,fill=RED,anchor="lm");f=F(64)
    while tl(l2,f)>w-110: f=F(f.size-2)
    d.text((p+56,p+310),l2,font=f,fill=DK,anchor="lm");d.text((p+56,p+402),l3,font=F(42,0),fill=GR,anchor="lm");return np.array(im)
SAY=[(X2+.2,X2+4.6,say("ખલનાયક કોણ?","સાંભળો જવાબ...","અખિલેશ યાદવ, અધ્યક્ષ, સમાજવાદી પાર્ટી")),(X2+4.75,X2+8.0,say("પરિસ્થિતિ!","સૌથી મોટી ખલનાયક","અખિલેશ યાદવ, અધ્યક્ષ, સમાજવાદી પાર્ટી")),(X2+8.15,X2e-.05,say("પોતાનો અનુભવ","દરેક વ્યક્તિના અનુભવની વાત","અખિલેશ યાદવ, અધ્યક્ષ, સમાજવાદી પાર્ટી"))]
ST=[States(T,checklist("આ કેવું સંમેલન?",["સંમેલન: સામાજિક","મહેમાન: રાજકીય","અટકળો: મફત!"],"🤔"),[B(42.85),B(43.3),B(44.65),B(46.1)],B(47.45)),
States(T,checklist("PDA ફોર્મ્યુલા",["P: પછાત","D: દલિત","A: અલ્પસંખ્યક"],"🗳️"),[B(52.7),B(55.1),B(56.2),B(56.85)],B(61.25)),
States(T,rupee(),[B(70.4)+i*.24 for i in range(5)]+[B(72.6)],B(73.65)),
States(T,pair("રાજકારણનો પર્વત",[("⛰️","ઊંચકવા ઓછા"),("📸","ફોટામાં બધા!")]),[B(90.2),B(91.5),B(93.1)],B(95.0)),
States(T,checklist("સૌથી સલામત જવાબ",["પરિસ્થિતિ ખંડન નહીં કરે","માનહાનિનો કેસ પણ નહીં!"],"😌"),[B(107.85),B(108.6),B(109.6)],B(111.05)),
States(T,pair("અસલી ખલનાયક કોણ?",[("🌪️","પરિસ્થિતિ"),("🪑","ખુરશી")]),[B(111.3),B(114.05),B(114.9)],B(115.65))]
MapScene.PIN=(594,586);ms=MapScene(T)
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
        for a,b,im in SAY:
            if a<=t<b: i=ease((t-a)/.35);T.blit(fr,im,40-(1-i)*500,300,i)
def raw(cl,f,tc,t,s,mute):
    if cl=="MAP": return ms.frame(t,s[3],s[4])
    if cl[:3]=="vrt" and not V: return panel(f,mute,(X2<=t<X2e and not mute))
    return T.fit(f,*view(cl,tc),mute)
def panel(f,mute,bite):
    """upright phone clip: whole faces, sharp, on a blurred fill"""
    h,w=f.shape[:2]
    k=cv2.resize(f[int(h*.2):int(h*.62)],(240,135),interpolation=cv2.INTER_AREA);bg=cv2.resize(cv2.GaussianBlur(k,(0,0),5),(W,H),interpolation=cv2.INTER_CUBIC);bg=cv2.addWeighted(bg,.62,np.full_like(bg,255),.12,0)
    c=f[int(h*.22):int(h*.22)+474];pw=H-T.bh
    q=cv2.resize(c,(pw,pw),interpolation=cv2.INTER_CUBIC);q=cv2.addWeighted(q,1.4,cv2.GaussianBlur(q,(0,0),3),-.4,0)
    x=(W-pw-30-0) if bite else (W-pw)//2
    if bite: x=W-pw
    cv2.rectangle(bg,(x-8,0),(x+pw+8,pw),(255,255,255),-1);bg[:pw,x:min(W,x+pw)]=q
    if mute: bg=cv2.addWeighted(bg,.5,cv2.cvtColor(cv2.cvtColor(bg,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.5,-6)
    return bg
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

put(vs(0,7.55),0);put(load(R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4"),AL)
put(vs(8.27,86.25),O-.04);put(vs(86.36,101.5),O+C2-.08);put(vs(101.63,116.5),O+C3-.07)
AF="highpass=f=120,loudnorm=I=-24:TP=-3"
BF="highpass=f=110,afftdn=nr=8:nf=-38,equalizer=f=3000:t=q:w=1.0:g=2,acompressor=threshold=-22dB:ratio=3:attack=8:release=150:makeup=2,loudnorm=I=-16:TP=-1.5"
put(fade(load("raw/gov.mp4",*BG1,BF),.06,.12),O+X1);put(fade(load("raw/vrt.mp4",*BV,BF),.06,.12),O+X2)
amb=load("raw/aap.mp4",None,None,AF);put(fade(amb[int(3*SR):int(6.4*SR)],.05,.4),0,.4);put(fade(amb[int(1.5*SR):int(7*SR)],.3,.5),O+B(14.2),.22)
put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
b=bed(AL,.05);k=int(.3*SR);b[:k]*=np.linspace(0,1,k)[:,None];put(fade(b,.01,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O)
put(S["stamp"],0,.9)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a);put(S["stamp" if i%4==3 else "ding"],O+a+.28,.8)
for j,s in enumerate(ST):
    put(S["whoosh"],O+s.times[0])
    for x in s.times[1:]: put(S["stamp"],O+x,1.);put(S["ding"],O+x,.5)
for a,_,_ in SAY: put(S["whoosh"],O+a,.6)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix{FMT}.wav"],input=M.tobytes())
out=f"BharatSetu_Rajkot_Akhilesh_{'9x16' if V else '16x9'}.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix{FMT}.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(fr.tobytes())
play(SA,"A",w)
w2=subprocess.run(["ffmpeg","-v","error","-i",R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE).stdout;e.stdin.write(w2)
play(SC,"C",w)
for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
