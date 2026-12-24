import sys,json
from gfx import *
FMT=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=FMT=="916";T=Theme(V,"રેસકોર્સ, રાજકોટ" if V else "રેસકોર્સ મેદાન, રાજકોટ");W,H=T.W,T.H
AL,IN=9.75,4.3;V0=9.95;C1=31.2;SB=(1.6,6.5);G1=SB[1]-SB[0]+.15
def B(v): return v-V0+(G1 if v>C1+.001 else 0)
END=B(70.45);TOT=AL+IN+END+5.3;B1=B(C1)
IMG={};GFX=("MAP",)
# clip,start,speed,t0,t1,zoom
SA=[("hor",1.35,1,0,3.65,1),("ver",5.9,1,3.65,6.7,1.1),("ver",.4,1,6.7,AL,1.05)]
SC=[("MAP",0,1,0,B(12.0)),("hor",36,1,B(12.0),B(15.9),1),("hor",10.6,1,B(15.9),B(19.9),1),("ver",0,.95,B(19.9),B(24.75),1),("hor",.05,.36,B(24.75),B(28.55),1),("hor",1.35,.42,B(28.55),B(C1),1.05),
("hor",SB[0],1,B(C1),B(31.35),1),("ver",5.6,1,B(31.35),B(35.35),1),("hor",2.1,.62,B(35.35),B(38.6),1.08),("ver",6.6,.6,B(38.6),B(40.5),1.25),("hor",34.5,1,B(40.5),B(44.7),1),("hor",21.5,1,B(44.7),B(48.4),1),
("ver",8.3,.8,B(48.4),B(49.8),1.1),("hor",3.9,.95,B(49.8),B(53.15),1),("ver",7.0,1,B(53.15),B(57.9),1.1),("ver",10.6,1,B(57.9),B(61.3),1.1),("hor",13.6,1,B(61.3),B(64.4),1),("hor",.05,.43,B(64.4),B(68.1),1),("hor",38.2,1,B(68.1),END,1)]
C=T.card
LA=[(0,3.55,C("ઘોડો ભડક્યો!",[("મંત્રી ઘોડા પર, ",0),("માઇક મોઢા પર",1)])),(3.95,6.55,C("કોણ સમજાવે?",[("ઘોડાને કહો, આ ",0),("કેબિનેટ મંત્રી છે",1)])),(6.85,8.15,C("લગામ કોણે પકડી?",[("પછી ",0),("શું થયું?",1)])),(8.3,AL+1,C("લગામ કોણે પકડી?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
LC=[(.3,B(11.9),C("રેસકોર્સ, રાજકોટ",[("અશ્વ શો ",0),("2026",1)])),(B(12.15),B(15.8),C("2 દિવસનો અશ્વ શો",[("રાજકોટ ",0),("મહાનગરપાલિકા",1)])),(B(16.05),B(19.8),C("જીતુભાઈ વાઘાણી",[("કેબિનેટ મંત્રી, ",1),("ગુજરાત રાજ્ય",0)])),(B(20.1),B(23.2),C("ટોપી, ચશ્માં, ઘોડો!",[("નીચે ",0),("સફેદ ઘોડો",1)])),(B(23.4),B(24.65),C("વટ પડ્યો!",[("એ તો ",0),("માનવું પડે",1)])),
(B(24.95),B(28.45),C("ઘોડા પર ઇન્ટરવ્યૂ!",[("મીડિયા સાથે ",0),("સીધી વાત",1)])),(B(28.75),B(31.1),C("લાંબો લાગ્યો!",[("ઘોડાને ",0),("ઇન્ટરવ્યૂ",1)])),(B1+.3,B1+G1-.25,C("જુઓ અસલ દૃશ્ય",[("ઘોડો ",0),("ભડક્યો ત્યારે...",1)])),
(B(31.5),B(33.2),C("ઉદ્ઘાટન અશ્વ શોનું...",[("પણ ",0),("અસલી શો?",1)])),(B(33.3),B(35.2),C("ઘોડાએ બતાવ્યો!",[("અસલી ",0),("શો તો",1)])),(B(35.55),B(38.5),C("સંતુલન બગડ્યું!",[("અચાનક ",0),("ઘોડો ભડક્યો",1)])),(B(38.75),B(40.35),C("માંડ બચ્યા!",[("પડતાં પડતાં ",0),("રહી ગયા",1)])),
(B(45.0),B(48.3),C("ચર્ચા એક જ સવારીની!",[("પહેલા જ ",0),("દિવસે",1)])),(B(48.6),B(49.7),C("બચાવ્યા કોણે?",[("લગામ કોના ",0),("હાથમાં?",1)])),(B(50.0),B(53.0),C("પોલીસ જવાનોએ!",[("અને ",0),("ઘોડેસવારોએ",1)])),(B(53.4),B(55.7),C("તરત લગામ પકડી!",[("ઘોડો ",0),("કાબૂમાં",1)])),(B(55.9),B(57.8),C("દુર્ઘટના ટળી!",[("સમયસર ",0),("પહોંચ્યા",1)])),
(B(61.5),B(64.3),C("ઘોડાને શું પ્રોટોકોલ?",[("એ તો ",0),("માણસો માટે!",1)])),(B(67.0),B(68.0),C("કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ",1)]))]
def count(T):
    w,h=(980,380) if V else (1240,250);out=[]
    for n in (0,40,80,120,160,190):
        im,d,p=base(w,h);e=emoji("🏇",190 if V else 140);im.alpha_composite(e,(p+50,p+int(h/2-e.height/2)));cx=p+w*.63
        d.text((cx,p+h*.40),f"{n}+" if n==190 else str(n),font=F(190 if V else 130),fill=RED,anchor="mm");d.text((cx,p+h*.80),"અશ્વસવારો બતાવશે કૌશલ્ય",font=F(48 if V else 40,0),fill=DK,anchor="mm");out.append(im)
    return out
def chair(T):
    w,h=(980,400) if V else (1240,270);out=[];f=F(56 if V else 48);es=165 if V else 115
    for k in(1,2):
        im,d,p=base(w,h);m=p+w/2
        if k==2: d.rounded_rectangle((m,p,p+w,p+h),22,fill=RED);d.rectangle((m,p,m+30,p+h),fill=RED)
        else: d.line((m,p+40,m,p+h-40),fill=(214,215,220),width=4)
        y=p+h-(80 if V else 54);a=emoji("🪑",es);im.alpha_composite(a,(int(p+w/4-a.width/2),p+(48 if V else 28)));d.text((p+w/4,y),"પકડી રખાય",font=f,fill=GR,anchor="mm")
        if k==2: b=emoji("🐎",es);im.alpha_composite(b,(int(p+w*3/4-b.width/2),p+(60 if V else 34)));d.text((p+w*3/4,y),"આ તો ઘોડો!",font=f,fill="white",anchor="mm")
        else: d.text((p+w*3/4,p+h/2),"?",font=F(150 if V else 110),fill=(214,215,220),anchor="mm")
        out.append(im)
    return out
def ask(T):
    w,h=(980,300) if V else (1240,210);im,d,p=base(w,h);d.text((p+w/2,p+h*.33),"ઘોડા પર ઇન્ટરવ્યૂ?",font=F(100 if V else 78),fill=RED,anchor="mm");d.text((p+w/2,p+h*.74),"🙂"[:0]+"તમે હો તો આપો?",font=F(62 if V else 50,0),fill=DK,anchor="mm");return [im]
ST=[States(T,count(T),[B(40.75),B(41.0),B(41.2),B(41.4),B(41.6),B(41.85)],B(44.6)),States(T,chair(T),[B(58.2),B(59.95)],B(61.25)),States(T,ask(T),[B(64.7)],B(66.9))]
KH=([0,1.6,2,2.4,2.8,3.2,3.6,4,4.4,4.8,5.2,5.6,6,6.4,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,33,34,35,36,37,38,39,40],[.72,.62,.55,.48,.30,.22,.27,.30,.48,.56,.6,.52,.54,.46,.42,.43,.45,.45,.43,.4,.4,.45,.55,.45,.4,.38,.45,.5,.5,.5,.38,.4,.36,.48,.6,.55,.47,.52,.42,.42,.45,.5])
KV=([0,3,4,5.6,7,8,10,14],[.47,.58,.5,.72,.66,.55,.58,.6])
def view(cl,tc,z):
    if cl=="hor": return (float(np.interp(tc,*KH)),.5,z) if V else (.5,.5,z)
    x=float(np.interp(tc,*KV));return (x,.60,1.32*z) if V else (x,float(np.interp(tc,[0,3,5.6,8,14],[.50,.52,.50,.46,.46])),z)
def lab(t):
    f=F(36 if V else 30,0);w=int(tl(t,f))+36;im=Image.new("RGBA",(w,62 if V else 52));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,im.height-1),10,fill=(20,20,26,180));d.text((w/2,im.height/2+2),t,font=f,fill="white",anchor="mm");return np.array(im)
SLOW=lab("સ્લો મોશન")
MapScene.PIN=(594,586);ms=MapScene(T)
def reporter():
    a,b="અહેવાલ","ભારત સેતુ ન્યૂઝ ડેસ્ક";fa,fb=F(40 if V else 34,0),F(56 if V else 50);w=int(tl(b,fb))+75;h=165 if V else 142;p=24
    im=shadowed(w,h,p,16,140,10);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+16,p+h),8,fill=RED);d.text((p+42,p+h*.27),a,font=fa,fill=RED,anchor="lm");d.text((p+42,p+h*.66),b,font=fb,fill=DK,anchor="lm");return np.array(im)
RP=reporter();RT=B(68.3)
def rpt(fr,t):
    if t>=RT: i=ease((t-RT)/.4);T.blit(fr,RP,16-(1-i)*700,200 if V else 24,i)
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((760,580) if V else (560,425),Image.LANCZOS)
    y=360 if V else 50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+(90 if V else 45);d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(56 if V else 52,0),fill=GR,anchor="mm");y+=130 if V else 105
    f=F(64 if V else 58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=170 if V else 125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(46 if V else 42,0),fill=GR,anchor="mm");y+=80 if V else 68;d.text((W/2,y),"9326358974",font=F(76 if V else 64,0),fill=RED,anchor="mm")
    d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def draw(fr,part,t):
    T.blit(fr,T.ov,0,0);G=t if part=="A" else AL+IN+t
    if not(part=="C" and t<B(12.0)): T.watermark(fr,G)
    T.cards(fr,LA if part=="A" else LC,t)
    if part=="C":
        for s in ST: s.draw(fr,t)
        rpt(fr,t)
        if B(35.35)<=t<B(40.5): T.blit(fr,SLOW,24,212 if V else 28,1)
GAM=np.clip(((np.arange(256)/255)**.78)*262,0,255).astype(np.uint8)
def raw(cl,f,tc,t,s,mute):
    if cl=="MAP": return ms.frame(t,s[3],s[4])
    x,y,z=view(cl,tc,s[5]*(1+.012*(t-s[3])));q=T.fit(f,x,y,z,mute);return cv2.LUT(q,GAM) if cl=='ver' else q
def src(cl): return f"raw/{cl[:3]}.mp4"
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        cl,ss,sp,t0,t1=s[:5];n=int(round(t1*FPS))-i;it=frames(src(cl),ss,n,sp) if cl not in GFX else (None for _ in range(n))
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
        cl,ss,sp,t0,t1=s[:5];tc=ss+(t-t0)*sp;f=None if cl in GFX else list(frames(src(cl),max(0,tc-.05),2))[-1];fr=raw(cl,f,tc,t,s,part=="A");draw(fr,part,t);o.append(fr)
    r=[cv2.resize(x,(W//3,H//3),interpolation=cv2.INTER_AREA) for x in o];n=8 if V else 4
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st{FMT}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));sys.exit()
M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL+IN
AMB="highpass=f=110,afftdn=nr=8:nf=-38,acompressor=threshold=-22dB:ratio=3:attack=8:release=150:makeup=2,loudnorm=I=-17:TP=-1.5"
put(vs(0,9.55),0);put(load(R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4"),AL)
put(vs(V0,C1),O);put(vs(C1,70.42),O+B(C1+.01)-.01)
x=load("raw/hor.mp4",SB[0]-1,SB[1]+.3,AMB);put(fade(x[SR:int((1+SB[1]-SB[0])*SR)],.1,.3),O+B1,1.)
put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
b=bed(AL,.05);k=int(.3*SR);b[:k]*=np.linspace(0,1,k)[:,None];put(fade(b,.01,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O)
put(S["stamp"],0,.9)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a);put(S["stamp" if i in(4,6,9,10,11,14,16) else "ding"],O+a+.28)
for s in ST:
    put(S["whoosh"],O+s.times[0])
    for x in s.times[1:]: put(S["stamp"],O+x,.8);put(S["ding"],O+x,.5)
put(S["whoosh"],O+RT,.7)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix{FMT}.wav"],input=M.tobytes())
out=f"BharatSetu_Rajkot_Ashva_Show_{'9x16' if V else '16x9'}.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix{FMT}.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","4M","-bufsize","8M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(fr.tobytes())
play(SA,"A",w)
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE).stdout)
play(SC,"C",w)
for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
