import sys,json
from gfx import *
FMT=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=FMT=="916";T=Theme(V,"લાદી રોડ, જેતપુર" if V else "લાદી રોડ, જેતપુર, જિલ્લો રાજકોટ");W,H=T.W,T.H
AL,IN=9.65,4.3;V0=10.32;C1=27.95;C2=49.9;G1=12.85;G2=15.7
def B(v): return v-V0+(G1 if v>C1+.001 else 0)+(G2 if v>C2+.001 else 0)
END=B(72.68);TOT=AL+IN+END+5.3;B1=B(C1)+.1;B2=B(C2)+.1
PV=dict(z8230=.5,z8231=.42,z8232=.47,z8233=.3,z8235=.45,z8242=.38,z8244=.48,z8245=.45,z8246=.4)
def view(clip,tc): return (PV["z"+clip[:4]] if V else .5),.5,1.0
GFX=("MAP","PH1","PH2")
SA=[("8230",0,1,0,2.65),("8235",.5,1,2.65,4.65),("8246",.3,1,4.65,7.7),("8230",4,1,7.7,AL)]
SC=[("MAP",0,1,0,B(12.65)),("8230",3,1,B(12.65),B(15.95)),("8246",.5,1,B(15.95),B(19.85)),("8245",0,1,B(19.85),B(23.45)),("8235",5.2,1,B(23.45),B(25.7)),("8233",1,1,B(25.7),B(C1)+.03),
("8244",7.38,1,B(C1)+.03,B1+4.3),("8246",5,1,B1+4.3,B1+7.4),("8244",14.85,1,B1+7.4,B(28.1)),("8232",8.6,1,B(28.1),B(31.85)),("8242",7,1,B(31.85),B(34.7)),("8231",1,1,B(34.7),B(38.85)),("8233",5,1,B(38.85),B(40.3)),
("8232",0,1,B(40.3),B(46.65)),("8235",.5,1,B(46.65),B(C2)+.03),("8244",37.13,1,B(C2)+.03,B2+13.75),("8244",62.95,1,B2+13.75,B(50.15)),
("PH1",0,1,B(50.15),B(52.6)),("PH2",0,1,B(52.6),B(55.35)),("8242",7.6,1,B(55.35),B(57.1)),("8246",0,1,B(57.1),B(60.9)),("8246",3.8,1,B(60.9),B(62.85)),
("8245",3.5,1,B(62.85),B(64.65)),("8231",5.5,1,B(64.65),B(66.95)),("8235",5.6,1,B(66.95),B(69.25)),("8233",3,1,B(69.25),B(70.25)),("8230",6,1,B(70.25),END)]
C=T.card
LA=[(0,2.55,C("નળમાં લાલ પાણી!",[("લાદી રોડ, ",0),("જેતપુર",1)])),(2.72,4.6,C("તંત્ર ઊંઘમાં!",[("15 દિવસથી ",1),("ફરિયાદ",0)])),(4.85,7.6,C("સાહેબ માટે એક ગ્લાસ",[("ધારાસભ્ય માટે ",0),("ભરી રાખ્યો છે",1)])),(7.75,AL+1,C("ગ્લાસ શેનો?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
LC=[(.25,B(12.55),C("જેતપુર",[("સાડીના રંગ માટે ",0),("જાણીતું",1)])),(B(12.8),B(15.85),C("હવે નળ પણ રંગીન!",[("લાદી રોડ વિસ્તાર, ",0),("જેતપુર",1)])),
(B(19.95),B(21.1),C("રસોઈ કેમ કરવી?",[("લાલ પાણીથી ",1),("રાંધવું કેમ?",0)])),(B(21.2),B(23.4),C("સાફ કે રંગીન?",[("આ પાણીમાં કપડાં ",0),("ધોવાય?",1)])),(B(23.6),B(25.6),C("લોકો થાક્યા!",[("ફરિયાદ ",0),("કરી કરીને",1)])),(B(25.85),B(27.85),C("તંત્ર ન થાક્યું!",[("હજી ",0),("ઊંઘ ચાલુ છે",1)])),
(B1+.25,B1+12.5,C("પોતાના પૈસે ટાંકી!",[("બાઈટ: ",1),("જીલુબેન, સ્થાનિક રહીશ",0)])),(B(28.3),B(31.75),C("પાણી વેચાતું!",[("પીવા માટે ",0),("ટેન્કરનો સહારો",1)])),(B(31.95),B(34.6),C("ખિસ્સા પર માર",[("ગરીબ અને ",0),("મધ્યમવર્ગ",1)])),
(B(47.0),B(49.8),C("હવે કોનો વારો?",[("લાદી રોડનો વારો આવે, ",0),("પછી જાગશે?",1)])),
(B2+.25,B2+7,C("ચૂંટણીમાં હાથ જોડે!",[("બાઈટ: ",1),("જીલુબેન, સ્થાનિક રહીશ",0)])),(B2+7.1,B2+13.6,C("પછી ધ્યાન કોણ દે?",[("બાઈટ: ",1),("જીલુબેન, સ્થાનિક રહીશ",0)])),(B2+13.75,B2+15.6,C("ત્રાસી ગયા છીએ!",[("બાઈટ: ",1),("જીલુબેન",0)])),
(B(50.3),B(52.5),C("જયેશભાઈ રાદડિયા",[("ધારાસભ્ય, ",0),("જેતપુર",1)])),(B(52.8),B(55.25),C("મતનો રસ્તો જડે!",[("સાહેબ, ",1),("લાદી રોડ તો એ જ છે",0)])),(B(55.5),B(57.0),C("પાણીનો કેમ નહીં?",[("એ જ રસ્તે ",0),("લાલ પાણી છે",1)])),
(B(57.3),B(60.8),C("લાલ પાણીનો ગ્લાસ!",[("સાહેબ, ",0),("તમારા માટે",1)])),(B(61.05),B(62.75),C("જોવા તો આવો!",[("પીવા નહીં, ",0),("સાહેબ",1)])),
(B(62.95),B(66.85),C("શુદ્ધ પાણી આપો!",[("રહીશોની માંગ: ",0),("તાત્કાલિક ઉકેલ",1)])),(B(67.15),B(69.2),C("પહેલાં કોણ જાગશે?",[("તંત્ર ",0),("કે રોગચાળો?",1)])),(B(69.35),END+1,C("કોમેન્ટમાં લખજો",[("તમારા નળમાં ",0),("કેવું પાણી આવે છે?",1)]))]
STAMP=(3,5,13,16)
def counter(end,top,bot,seq):
    w,h=(860,470) if V else (760,300);out=[]
    for n in seq:
        im,d,p=base(w,h);d.text((p+w/2,p+h*.17),top,font=F(56 if V else 40,0),fill=GR,anchor="mm");d.text((p+w/2,p+h*.51),str(n),font=F(230 if V else 150),fill=RED,anchor="mm");d.text((p+w/2,p+h*.86),bot,font=F(66 if V else 46),fill=DK,anchor="mm");out.append(im)
    return out
def sick():
    w,h=(980,330) if V else (1320,230);out=[];its=[("🚽","ઝાડા"),("🤢","ઉલટી"),("🤒","તાવ"),("🩹","ચામડીના રોગ")];bw=(w-40)/4
    for k in range(5):
        im,d,p=base(w,h)
        for i,(e,a) in enumerate(its):
            if i>=k: d.rounded_rectangle((p+20+i*bw+8,p+22,p+20+(i+1)*bw-8,p+h-22),16,fill=(238,239,243));continue
            x=p+20+i*bw;d.rounded_rectangle((x+8,p+22,x+bw-8,p+h-22),16,fill=(253,232,234));g=emoji(e,110 if V else 88);im.alpha_composite(g,(int(x+bw/2-g.width/2),p+(50 if V else 34)));f=F(46 if V else 44)
            while tl(a,f)>bw-30: f=F(f.size-2)
            d.text((x+bw/2,p+h-62),a,font=f,fill=RED,anchor="mm")
        out.append(im)
    return out
n15=list(range(1,16));n30=[2,5,8,11,14,17,20,23,26,28,30]
ST=[States(T,counter(15,"લાદી રોડ પર લાલ પાણીના","દિવસ!",n15),[B(16.1)+i*.085 for i in range(15)],B(19.7)),
States(T,sick(),[B(34.95),B(35.35),B(36.1),B(36.7),B(37.35)],B(38.8)),
States(T,counter(30,"કાગવડ, તાલુકો જેતપુર","ઝાડા-ઉલટીના કેસ",n30),[B(43.4)+i*.18 for i in range(11)],B(46.55))]
LC.insert(9,(B(40.45),B(43.25),C("કાગવડ યાદ છે?",[("તાલુકો જેતપુર, ",0),("આ જ મહિને",1)])))
def lab(t):
    f=F(36 if V else 30,0);w=int(tl(t,f))+36;im=Image.new("RGBA",(w,62 if V else 52));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,im.height-1),10,fill=(20,20,26,180));d.text((w/2,im.height/2+2),t,font=f,fill="white",anchor="mm");return np.array(im)
FL=lab("ફાઇલ ફોટો")
LB=[(B(43.4),B(46.55),lab("સ્ત્રોત: ગુજરાત સમાચાર, 12 ડિસેમ્બર 2026")),(B(50.15),B(55.35),FL),(B(57.3),B(62.8),FL)]
def crop(a,x,y,w):
    h=w*H/W;M=np.float32([[W/w,0,-(x-w/2)*W/w],[0,H/h,-(y-h/2)*H/h]]);return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
P1,P2=cv2.imread("p1.jpg"),cv2.imread("p2.jpg")
def photo(k,t,s):
    z=1+.035*(t-s[3])
    q=crop(P1,(630 if V else 600),337,(379 if V else 1200)/z) if k=="PH1" else crop(P2,(420 if V else 400),(250 if V else 225),(281 if V else 800)/z)
    return cv2.addWeighted(q,1.35,cv2.GaussianBlur(q,(0,0),2.5),-.35,0)
# MLA cut-out + glass (graphic)
mc=Image.open("mla_b.png");mc=mc.crop(mc.getchannel("A").getbbox())
def cut(h):
    p=mc.resize((int(mc.width*h/mc.height),h),Image.LANCZOS);o=Image.new("RGBA",(p.width+80,h+40));a=Image.new("L",o.size);a.paste(p.getchannel("A"),(40,40));z=Image.new("L",o.size)
    o=Image.merge("RGBA",(z,z,z,a.filter(ImageFilter.GaussianBlur(16)).point(lambda q:int(q*.6))));o.alpha_composite(p,(40,40));return np.array(o)
MH=760 if V else 720;MC=cut(MH)
def glass(lv,k=2):
    w,h=(340,520);im=Image.new("RGBA",(w*k,h*k));d=ImageDraw.Draw(im);q=lambda pts:[(x*k,y*k) for x,y in pts]
    d.polygon(q([(40,30),(300,30),(262,490),(78,490)]),fill=(255,255,255,70))
    if lv>0:
        y=470-lv*370;f=(y-30)/460;xl=40+38*f;xr=300-38*f
        d.polygon(q([(xl+8,y),(xr-8,y),(256,474),(84,474)]),fill=(126,18,30,238));d.ellipse((*[(xl+8)*k,(y-14)*k],*[(xr-8)*k,(y+14)*k]),fill=(166,40,52,255))
    d.line(q([(40,30),(78,490),(262,490),(300,30)]),fill=(255,255,255,240),width=9*k,joint="curve");d.ellipse((40*k,16*k,300*k,44*k),outline=(255,255,255,240),width=7*k);d.line(q([(82,90),(104,420)]),fill=(255,255,255,120),width=10*k)
    im=im.resize((w,h),Image.LANCZOS);sh=Image.new("RGBA",(w,h));a=im.getchannel("A").filter(ImageFilter.GaussianBlur(10)).point(lambda v:int(v*.5));z=Image.new("L",(w,h));sh=Image.merge("RGBA",(z,z,z,a));sh.alpha_composite(im);return np.array(sh)
GLS=[glass(i/24) for i in range(25)]
def mla(fr,t,t0,t1,g0=None):
    if not t0<=t<t1: return
    dim=fr[:]; fr[:]=cv2.addWeighted(fr,.72,np.zeros_like(fr),0,0)
    i=ease((t-t0)/.4);x=(W-MC.shape[1])//2+(130 if g0 is not None else 0) if V else (W-MC.shape[1]-20 if g0 is not None else W-MC.shape[1]-140);y=(1500-MC.shape[0]-80) if V else H-T.bh-MC.shape[0]
    T.blit(fr,MC,x+(1-i)*500,y,i)
    if g0 is not None:
        u=min(1,max(0,(t-g0)/1.6));T.blit(fr,GLS[int(round(u*24))],(20 if V else 330),(560 if V else 230)+(1-i)*80,i)
MapScene.PIN=(550,711);ms=MapScene(T)
def reporter():
    a,b="અહેવાલ","ચિરાગ સોલંકી, જેતપુર";fa,fb=F(40 if V else 34,0),F(62 if V else 54);w=int(tl(b,fb))+75;h=165 if V else 142;p=24
    im=shadowed(w,h,p,16,140,10);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+16,p+h),8,fill=RED);d.text((p+42,p+h*.27),a,font=fa,fill=RED,anchor="lm");d.text((p+42,p+h*.66),b,font=fb,fill=DK,anchor="lm");return np.array(im)
RP=reporter();RT=B(70.0)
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
    if part=='A': mla(fr,t,4.75,7.7)
    else: mla(fr,t,B(57.1),B(62.85),B(57.9))
    T.blit(fr,T.ov,0,0);G=t if part=="A" else AL+IN+t
    if not(part=="C" and any(x[0]=='MAP' and x[3]<=t<x[4] for x in SC)): T.watermark(fr,G)
    T.cards(fr,LA if part=="A" else LC,t)
    if part=="C":
        for s in ST: s.draw(fr,t)
        rpt(fr,t)
        for a,b,im in LB:
            if a<=t<b: T.blit(fr,im,24,200 if V else 28,min(1,(t-a)/.3))
def raw(cl,f,tc,t,s,mute):
    if cl=="MAP": return ms.frame(t,s[3],s[4])
    if cl in("PH1","PH2"): return photo(cl,t,s)
    return T.fit(f,*view(cl,tc),mute)
def play(S,part,sink):
    prev=None;N=int(round(S[-1][4]*FPS));i=0
    for s in S:
        cl,ss,sp,t0,t1=s;n=int(round(t1*FPS))-i;it=frames(f"raw/{cl[:4]}.mp4",ss,n,sp) if cl not in GFX else (None for _ in range(n))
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
        cl,ss,sp,t0,t1=s;tc=ss+(t-t0)*sp;f=None if cl in GFX else list(frames(f"raw/{cl[:4]}.mp4",max(0,tc-.05),2))[-1];fr=raw(cl,f,tc,t,s,part=="A");draw(fr,part,t);o.append(fr)
    r=[cv2.resize(x,(W//4,H//4),interpolation=cv2.INTER_AREA) for x in o];n=8 if V else 4
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st{FMT}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));sys.exit()
# ---- sound
M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL+IN
BAF="highpass=f=110,afftdn=nr=8:nf=-38,equalizer=f=3000:t=q:w=1.0:g=2,acompressor=threshold=-22dB:ratio=3:attack=8:release=150:makeup=2,loudnorm=I=-16:TP=-1.5"
put(vs(0,9.62),0);put(load(R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4"),AL)
put(vs(V0,C1),O);put(vs(C1+.2,C2),O+B(C1+.2));put(vs(C2+.25,72.8),O+B(C2+.25))
bw=load("raw/8244.mp4",None,None,BAF)
def bite(a,b,t): put(fade(bw[int(a*SR):int(b*SR)],.03,.06),O+t,1.0)
bite(7.45,20.03,B1);bite(37.2,50.95,B2);bite(62.97,64.62,B2+13.8)
amb=lambda f,a,b,t,g:put(fade(load(f"raw/{f}.mp4",a,b,"highpass=f=120,loudnorm=I=-24:TP=-3"),.15,.4),t,g)
amb("8230",0,9.4,0,.16);amb("8230",3,6.3,O+B(12.65),.12);amb("8246",0,3.8,O+B(57.1),.12)
put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
b=bed(AL,.05);k=int(.3*SR);b[:k]*=np.linspace(0,1,k)[:,None];put(fade(b,.01,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O)
put(S["stamp"],0,.9)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a);put(S["stamp" if i in STAMP else "ding"],O+a+.28)
for j,s in enumerate(ST):
    put(S["whoosh"],O+s.times[0])
    if len(s.times)<8:
        for x in s.times[1:]: put(S["stamp"],O+x,.8)
    else: put(S["stamp"],O+s.times[-1]);put(S["ding"],O+s.times[-1],.7)
put(S["whoosh"],O+RT,.7)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix{FMT}.wav"],input=M.tobytes())
out=f"1_YouTube_Long_Jetpur_LadiRoad_{'9x16' if V else '16x9'}.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix{FMT}.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(fr.tobytes())
play(SA,"A",w)
w2=subprocess.run(["ffmpeg","-v","error","-i",R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE).stdout;e.stdin.write(w2)
play(SC,"C",w)
for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
