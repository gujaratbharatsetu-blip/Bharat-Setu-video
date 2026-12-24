import sys,json
from gfx import *
FMT=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=FMT=="916";T=Theme(V,"પંચવટી સોસાયટી, જેતપુર" if V else "પંચવટી સોસાયટી, ધોરાજી રોડ, જેતપુર");W,H=T.W,T.H
AL,IN=7.0,4.3;V0=7.15;C1=29.55;C2=40.43;G1=8.6;G2=9.3
def B(v): return v-V0+(G1 if v>C1+.001 else 0)+(G2 if v>C2+.001 else 0)
END=B(60.1);TOT=AL+IN+END+5.3;B1=B(C1)+.12;B2=B(C2)+.12
PV={k:[(0,.5),(90,.5)] for k in("121","138","139","140","141","146","148","159","162","165","168","169")}
PV["138"]=[(0,.36),(9,.36)];PV["162"]=[(0,.59),(30,.59)];PV["165"]=[(0,.44),(10,.43),(14,.40),(19,.37)];PV["139"]=[(0,.5),(6,.36),(9,.45),(13,.62)];PV["159"]=[(0,.42),(6,.5),(17,.45)];PV["148"]=[(0,.42),(11,.5)];PV["169"]=[(0,.45),(18,.45)];PV["140"]=[(0,.4),(6,.4),(13,.35)];PV["168"]=[(0,.4),(16,.45)]
def view(clip,tc):
    if not V: return .5,.5,1.0
    k=PV[clip[:3]];ts=[a[0] for a in k];return float(np.mean([np.interp(tc+d,ts,[a[1] for a in k]) for d in(-.3,-.15,0,.15,.3)])),.5,1.0
GFX=("MAP","SAT","WEST","EAST")
SA=[("138",0,1,0,2.6),("159",6.6,1,2.6,4.1),("148",.3,1,4.1,AL)]
SC=[("MAP",0,1,0,B(8.95)),("SAT",0,1,B(8.95),B(10.95)),("WEST",0,1,B(10.95),B(12.1)),("EAST",0,1,B(12.1),B(13.12)),("159",0,1,B(13.12),B(15.05)),("138",2.8,1,B(15.05),B(17.5)),("141",.3,1,B(17.5),B(21.1)),("121",7,1,B(21.1),B(22.7)),("139",6.5,1,B(22.7),B(25.25)),("140",5.5,1,B(25.25),B(27.9)),("168",.5,1,B(27.9),B(C1)+.05),
("165",10.35,1,B(C1)+.05,B1+8.42),("146",1.5,1,B1+8.42,B(32.15)),("169",6,1,B(32.15),B(36.1)),("121",12,1,B(36.1),B(C2)+.05),("162",0,1,B(C2)+.05,B2+9.08),
("168",6,1,B2+9.08,B(45.2)),("148",5,1,B(45.2),B(47.7)),("159",9,1,B(47.7),B(51.6)),("169",9,1,B(51.6),B(56.1)),("139",9,1,B(56.1),B(57.4)),("159",1.5,1,B(57.4),END)]
C=T.card
LA=[(0,2.55,C("નકશામાં નથી!",[("જેતપુરની ",0),("આ નદી",1)])),(2.68,4.05,C("4 દિવસથી વહે છે!",[("સોસાયટીમાં ",0),("પાણી જ પાણી",1)])),(4.18,AL+1,C("નદી બનાવી કોણે?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
LC=[(.25,B(8.88),C("જેતપુર",[("ધોરાજી રોડ, ",1),("રાજકોટ જિલ્લો",0)])),(B(9.1),B(10.9),C("પંચવટી સોસાયટી",[("ધોરાજી રોડ, ",0),("જેતપુર",1)])),(B(11.05),B(13.08),C("રસ્તો કોરો!",[("ઓક્ટોબરમાં ",1),("સોસાયટી આવી હતી",0)])),(B(13.2),B(15.0),C("અને અત્યારે? નદી!",[("એ જ ",0),("પંચવટી સોસાયટી",1)])),
(B(15.15),B(17.42),C("અહીં તૂટી લાઈન!",[("નગરપાલિકાની ",0),("પાણીની લાઈન",1)])),(B(21.2),B(25.18),C("રહીશો મજબૂર!",[("રસ્તા પર ",0),("પાણીમાં ચાલવાનું",1)])),(B(25.35),B(29.45),C("રિપેરિંગ ક્યારે?",[("અનેક વખત રજૂઆત: ",0),("રહીશો",1)])),
(B1+.25,B1+8.35,C("કોઈ જવાબ નહીં!",[("બાઈટ: ",1),("સ્થાનિક રહીશ, પંચવટી સોસાયટી",0)])),(B(29.9),B(32.1),C("ફોન પર ફોન!",[("સુધરાઈ સદસ્યોને ",0),("અનેક ફોન",1)])),(B(32.25),B(36.02),C("રહીશોનો આક્ષેપ",[("સદસ્યો ",0),("વિસ્તારમાં આવતા નથી",1)])),
(B2+.25,B2+9.0,C("રામ ભરોસે!",[("બાઈટ: ",1),("સ્થાનિક બહેનો, પંચવટી સોસાયટી",0)])),(B(40.8),B(45.1),C("તાત્કાલિક રિપેર કરો!",[("નગરપાલિકા પાસે ",0),("રહીશોની માંગ",1)])),(B(45.35),B(47.6),C("આવ્યું કોણ?",[("ચાર દિવસમાં ",0),("સોસાયટીમાં",1)])),(B(47.85),B(50.3),C("સદસ્યો નહીં...",[("રહીશોના ",0),("કહેવા મુજબ",1)])),(B(50.36),B(51.5),C("ફક્ત પાણી!",[("ચાર દિવસથી ",0),("હાજર",1)])),
(B(51.75),B(56.0),C("સદસ્ય કે ચૂંટણી?",[("ફરિયાદ પછી ",0),("કોણ વહેલું આવે?",1)])),(B(56.2),END+1,C("કોમેન્ટમાં લખજો",[("તમારા વિસ્તારની ",0),("હાલત શું છે?",1)]))]
def days(T):
    w,h=(980,400) if V else (1180,268);out=[]
    for k in range(5):
        im,d,p=base(w,h);hh=112 if V else 84;d.text((p+w/2,p+hh/2+6),"તૂટેલી લાઈન, ગણો દિવસ!",font=F(62 if V else 50),fill=DK,anchor="mm");bw=(w-60)/4
        for i in range(4):
            x=p+30+i*bw;on=i<k;c=RED if on else (232,233,237);d.rounded_rectangle((x+10,p+hh+10,x+bw-10,p+h-24),18,fill=c);cx=x+bw/2;cy=(p+hh+10+p+h-24)/2
            d.text((cx,cy-(28 if V else 16)),str(i+1),font=F(120 if V else 78),fill="white" if on else (190,192,200),anchor="mm");d.text((cx,cy+(74 if V else 46)),"દિવસ",font=F(44 if V else 34,0),fill="white" if on else (190,192,200),anchor="mm")
        out.append(im)
    return out
def lines(T):
    w,h=(980,440) if V else (1300,270);out=[];rh=(h-20)/2
    for k in range(3):
        im,d,p=base(w,h)
        for i,(e,a) in enumerate((("🚰","પાણીની લાઈન"),("📞","સંપર્કની લાઈન"))):
            y=p+10+rh*i+rh/2;g=emoji(e,110 if V else 78);im.alpha_composite(g,(p+38,int(y-g.height/2)));d.text((p+(190 if V else 160),y+4),a,font=F(66 if V else 54),fill=DK,anchor="lm")
            if i<k: f=F(60 if V else 50);bw=tl("તૂટી!",f)+56;d.rounded_rectangle((p+w-bw-36,y-rh*.32,p+w-36,y+rh*.32),16,fill=RED);d.text((p+w-36-bw/2,y+4),"તૂટી!",font=f,fill="white",anchor="mm")
        d.line((p+30,p+h/2,p+w-30,p+h/2),fill=(222,223,228),width=3);out.append(im)
    return out
ST=[States(T,days(T),[B(17.55),B(17.75),B(18.62),B(19.55),B(19.95)],B(21.05)),States(T,lines(T),[B(36.15),B(38.0),B(39.55)],B(C2))]
def lab(t):
    f=F(36 if V else 30,0);w=int(tl(t,f))+36;im=Image.new("RGBA",(w,62 if V else 52));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,im.height-1),10,fill=(20,20,26,180));d.text((w/2,im.height/2+2),t,font=f,fill="white",anchor="mm");return np.array(im)
LB=[(B(8.95),B(10.95),lab("સેટેલાઈટ તસવીર: Google")),(B(10.95),B(13.12),lab("તસવીર: Google, ઓક્ટોબર 2026"))]
IM={k:cv2.imread(k+("9" if V and k!="sat" else "")+".jpg") for k in("west","east","sat")}
def crop(a,x,y,w): # x,y centre
    h=w*H/W;M=np.float32([[W/w,0,-(x-w/2)*W/w],[0,H/h,-(y-h/2)*H/h]]);return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def photo(k,t,s):
    z=1+.05*(t-s[3]);w=(466 if V else 1350)/z;q=crop(IM[k],300 if V else 731,(485 if V else 442),w);return cv2.addWeighted(q,1.4,cv2.GaussianBlur(q,(0,0),2.5),-.4,0)
PX,PY=674,434
def satf(t,s):
    u=ease(0)+(lambda z:z*z*(3-2*z))(min(1,max(0,(t-s[3])/1.5)));w0,w1=(355,235) if V else (995,560);w=w0*(w1/w0)**u
    x0,y0=(674,385) if V else (945,342);x=x0+(PX-x0)*u;y=y0+(PY+(28 if V else 30)-y0)*u;fr=crop(IM["sat"],x,y,w);k=W/w;px,py=int(W/2+(PX-x)*k),int(H/2+(PY-y)*k)
    for j in range(2):
        ph=(((t-s[3])+j*.6)%1.2)/1.2;ov=fr.copy();cv2.circle(ov,(px,py),int(20+110*ph),(28,14,178),7,cv2.LINE_AA);cv2.addWeighted(ov,.85*(1-ph),fr,1-.85*(1-ph),0,fr)
    r=34;yy=py-88;cv2.fillPoly(fr,[np.array([[px-29,yy+17],[px+29,yy+17],[px,py]],np.int32)],(28,14,178),cv2.LINE_AA);cv2.circle(fr,(px,yy),r,(28,14,178),-1,cv2.LINE_AA);cv2.circle(fr,(px,yy),14,(255,255,255),-1,cv2.LINE_AA);return fr
MapScene.PIN=(550,711);ms=MapScene(T)
def reporter():
    a,b="અહેવાલ","નયનભાઈ રાવરાણી";fa,fb=F(40 if V else 34,0),F(62 if V else 54);w=int(tl(b,fb))+75;h=165 if V else 142;p=24
    im=shadowed(w,h,p,16,140,10);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+16,p+h),8,fill=RED);d.text((p+42,p+h*.27),a,font=fa,fill=RED,anchor="lm");d.text((p+42,p+h*.66),b,font=fb,fill=DK,anchor="lm");return np.array(im)
RP=reporter();RT=B(57.45)
def rpt(fr,t):
    if t>=RT: i=ease((t-RT)/.4);T.blit(fr,RP,16-(1-i)*560,200 if V else 24,i)
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((760,580) if V else (560,425),Image.LANCZOS)
    y=360 if V else 50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+(90 if V else 45);d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(56 if V else 52,0),fill=GR,anchor="mm");y+=130 if V else 105
    f=F(64 if V else 58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=170 if V else 125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(46 if V else 42,0),fill=GR,anchor="mm");y+=80 if V else 68;d.text((W/2,y),"9326358974",font=F(76 if V else 64,0),fill=RED,anchor="mm")
    d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def draw(fr,part,t):
    T.blit(fr,T.ov,0,0);G=t if part=="A" else AL+IN+t
    if not(part=="C" and any(x[0] in GFX and x[3]<=t<x[4] for x in SC)): T.watermark(fr,G)
    T.cards(fr,LA if part=="A" else LC,t)
    if part=="C":
        for s in ST: s.draw(fr,t)
        rpt(fr,t)
        for a,b,im in LB:
            if a<=t<b: T.blit(fr,im,24,200 if V else 28,min(1,(t-a)/.3))
def raw(cl,f,tc,t,s,mute):
    if cl=="MAP": return ms.frame(t,s[3],s[4])
    if cl=="SAT": return satf(t,s)
    if cl in("WEST","EAST"): return photo(cl.lower(),t,s)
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
BAF="highpass=f=110,afftdn=nr=8:nf=-38,equalizer=f=3000:t=q:w=1.0:g=2,acompressor=threshold=-22dB:ratio=3:attack=8:release=150:makeup=2,loudnorm=I=-16:TP=-1.5"
put(vs(0,6.95),0);put(load(R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4"),AL)
put(vs(V0,C1),O);put(vs(C1,C2),O+B(C1+.01)-.01);put(vs(C2,59.87),O+B(C2+.01)-.01)
def bite(f,a,b,t): x=load(f"raw/{f}.mp4",0,b+1,BAF);put(fade(x[int(a*SR):int(b*SR)],.03,.05),O+t,1.0)
bite("165",10.42,18.70,B1);bite("162",0.02,8.97,B2)
amb=lambda f,a,b,t,g:put(fade(load(f"raw/{f}.mp4",a,b,"highpass=f=120,loudnorm=I=-22:TP=-3"),.15,.4),t,g)
amb("138",0,6.6,0,.22);amb("138",2.8,5.3,O+B(15.05),.18);amb("138",0,3.6,O+B(17.5),.10);amb("139",6.5,9.1,O+B(22.7),.08)
put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
b=bed(AL,.05);k=int(.3*SR);b[:k]*=np.linspace(0,1,k)[:,None];put(fade(b,.01,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O)
put(S["stamp"],0,.9)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a);put(S["stamp" if i in(3,4,10,14) else "ding"],O+a+.28)
for j,s in enumerate(ST):
    put(S["whoosh"],O+s.times[0])
    for x in s.times[1:]: put(S["stamp"],O+x,1.);put(S["ding"],O+x,.5)
put(S["whoosh"],O+RT,.7)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix{FMT}.wav"],input=M.tobytes())
out=f"BharatSetu_Jetpur_Panchvati_{'9x16' if V else '16x9'}.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix{FMT}.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(fr.tobytes())
play(SA,"A",w)
w2=subprocess.run(["ffmpeg","-v","error","-i",R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE).stdout;e.stdin.write(w2)
play(SC,"C",w)
for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
