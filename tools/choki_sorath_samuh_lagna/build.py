import sys,json
from gfx import *
FMT=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=FMT=="916";T=Theme(V,"ચોકી સોરઠ, જૂનાગઢ" if V else "ચોકી સોરઠ, તાલુકો અને જિલ્લો જૂનાગઢ");W,H=T.W,T.H
AL,IN=9.2,4.3;V0=9.16;C1=73.80;SB=(36.5,47.42);G1=SB[1]-SB[0]+.2
def B(v): return v-V0+(G1 if v>C1+.001 else 0)
END=B(85.36);TOT=AL+IN+END+5.3;B1=B(C1)+.05
GFX=("MAP","BLR")
SA=[("7044",3.4,.7,0,1.72,.5,.76),("7048",3,1,1.72,3.1,.62,.45),("7036",1.5,1.9,3.1,6.4,.62,.62),("7041",2,1,6.4,8.0,.45,.6),("7036",14.5,1,8.0,AL,.45,.6)]
SC=[("MAP",0,1,0,B(11.62)),("8194",.3,1,B(11.62),B(13.65),.45,.5),("7044",3.2,.8,B(13.65),B(17.4),.5,.62),("7044",19.0,.38,B(17.4),B(19.78),.5,.22),
("BLR",0,1,B(19.78),B(27.42)),("7041",4,1,B(27.42),B(32.22),.5,.6),("7036",0,1.35,B(32.22),B(35.92),.5,.6),("7048",7,1,B(35.92),B(36.55),.6,.45),("7036",.2,1,B(36.55),B(38.9),.3,.7),
("8193",.3,1,B(38.9),B(42.45),.5,.5),("8184",1,1,B(42.45),B(46.05),.5,.5),("7051",.2,1,B(46.05),B(48.38),.5,.6),("BLR",0,1,B(48.38),B(54.77)),("7044",9.5,.7,B(54.77),B(57.58),.5,.76),
("BLR",0,1,B(57.58),B(64.95)),("7051",3,1,B(64.95),B(67.7),.5,.6),("7035",3,1,B(67.7),B(70.72),.5,.5),("7036",12,1,B(70.72),B(C1)+.05,.5,.6),
("8200",SB[0],1,B1,B1+G1,.36,.5),("7036",15.5,.5,B1+G1,B(77.85),.5,.6),("BLR",0,1,B(77.85),B(82.55)),("8178",1,1,B(82.55),END,.5,.5)]
C=T.card
LA=[(0,2.95,C("કબાટ ગણી લો!",[("કંકોત્રી ",0),("પછી વંચાશે",1)])),(3.15,6.25,C("100+ વસ્તુ!",[("ને એ પણ ",0),("લગ્ન પહેલાં!",1)])),(6.45,AL+1,C("દીકરીઓ કેટલી?",[("જવાબ માટે જુઓ ",0),("પૂરો અહેવાલ",1)]))]
LC=[(.2,B(11.55),C("ચોકી સોરઠ",[("તાલુકો અને જિલ્લો ",0),("જૂનાગઢ",1)])),(B(11.8),B(13.6),C("ભક્તિધામ આશ્રમ",[("અહીં યોજાશે ",0),("સમૂહ લગ્ન",1)])),(B(13.85),B(17.3),C("પાંચમો સમૂહ લગ્નોત્સવ",[("સેનવંશી ",0),("વાણંદ સમાજ",1)])),
(B(17.55),B(19.7),C("મહંત વિજયબાપુ",[("શ્રી ",0),("ભક્તિધામ આશ્રમ",1)])),(B(27.6),B(29.6),C("રસ્તો બદલ્યો!",[("ચોકી સોરઠે ",0),("કરી બતાવ્યું",1)])),(B(29.7),B(32.15),C("દેખાડો ઓછો,",[("સાથ ",0),("ઝાઝો!",1)])),
(B(39.1),B(42.35),C("10 દિવસ પહેલાં જ!",[("લગ્ન પહેલાં ",0),("કરિયાવર અર્પણ",1)])),(B(65.0),B(67.6),C("આગેવાનો આવશે",[("સાથે ",0),("સાધુ-સંતો પણ",1)])),(B(67.85),B(70.6),C("યુવાનો ખડેપગે!",[("તૈયારીમાં ",0),("સમાજના નવયુવાનો",1)])),
(B(70.8),B(C1)+.05,C("દીકરીઓ કેટલી?",[("સાંભળો ",0),("વિજયબાપુના મોઢે",1)])),(B1+.15,B1+4.6,C("6 દીકરીઓ!",[("મહંત ",0),("વિજયબાપુ",1)])),(B1+4.8,B1+G1-.2,C("સૌને આમંત્રણ",[("દીકરીઓને ",0),("આશીર્વાદ આપવા",1)])),
(B(82.65),B(83.6),C("કોમેન્ટમાં લખજો",[("તમારો ",0),("મત શું છે?",1)]))]
def pair(title,items,foot=None,ks=None):
    n=len(items);w,h=(980,430+(90 if foot else 0)) if V else (1240,280+(66 if foot else 0));out=[];hh=78 if V else 62
    for k in range(n+1+(1 if foot else 0)):
        im,d,p=base(w,h);d.rounded_rectangle((p,p,p+w,p+hh+20),22,fill=RED);d.rectangle((p,p+hh,p+w,p+hh+20),fill="white");d.text((p+w/2,p+hh/2+3),title,font=F(48 if V else 40),fill="white",anchor="mm");y2=430 if V else 280
        for i,(e,a) in enumerate(items):
            x=p+w*(1+2*i)/(2*n);on=i<k;s=140 if V else 104
            if on:
                g=emoji(e,s);im.alpha_composite(g,(int(x-g.width/2),p+hh+(40 if V else 22)));f=F(54 if V else 46)
                while tl(a,f)>w/n-40: f=F(f.size-2)
                d.text((x,p+y2-(60 if V else 44)),a,font=f,fill=RED,anchor="mm")
            else: d.text((x,p+hh+(y2-hh)/2),"?",font=F(110),fill=(214,215,220),anchor="mm")
            if i: q=p+w*i/n;d.line((q,p+hh+20,q,p+y2-20),fill=(214,215,220),width=4)
        if foot:
            d.line((p+30,p+y2-4,p+w-30,p+y2-4),fill=(228,229,233),width=2)
            if k>n: d.text((p+w/2,p+y2+(38 if V else 26)),foot,font=F(50 if V else 42,0),fill=DK,anchor="mm")
        out.append(im)
    return out
def count():
    w,h=(900,340) if V else (900,250);out=[]
    for s in("1","20","40","60","80","100+"):
        im,d,p=base(w,h);d.text((p+w/2,p+h*.38),s,font=F(170 if V else 140),fill=RED,anchor="mm");d.text((p+w/2,p+h*.82),"ઘરવપરાશની વસ્તુઓનો કરિયાવર",font=F(52 if V else 46,0),fill=DK,anchor="mm");out.append(im)
    return out
def date(e,big,l1,l2):
    w,h=1100,260;im,d,p=base(w,h);d.rounded_rectangle((p,p,p+300,p+h),22,fill=RED);d.rectangle((p+270,p,p+300,p+h),fill=RED);d.text((p+150,p+100),big,font=F(150),fill="white",anchor="mm");d.text((p+150,p+212),"જાન્યુઆરી",font=F(44,0),fill="white",anchor="mm")
    d.text((p+340,p+92),l1,font=F(76),fill=RED,anchor="lm");d.text((p+340,p+190),l2,font=F(46,0),fill=GR,anchor="lm");g=emoji(e,110);im.alpha_composite(g,(p+w-g.width-24,p+h-g.height-20));return im
TN=["ધોરાજી","મેંદરડા","ગોંડલ","જેતપુર","ભેસાણ","વિસાવદર","જામ ખંભાળિયા","ભાણવડ"]
def towns():
    w,h=1440,330;out=[]
    for k in range(9):
        im,d,p=base(w,h);hh=66;d.rounded_rectangle((p,p,p+w,p+hh+20),22,fill=RED);d.rectangle((p,p+hh,p+w,p+hh+20),fill="white");d.text((p+w/2,p+hh/2+3),"ક્યાં ક્યાંથી આવશે મહેમાનો?",font=F(42),fill="white",anchor="mm")
        for i,s in enumerate(TN):
            x=p+24+(i%4)*350;y=p+hh+26+(i//4)*116;on=i<k;d.rounded_rectangle((x,y,x+334,y+96),16,fill=(253,238,239) if on else (241,242,244))
            if on: g=emoji("📍",50);im.alpha_composite(g,(x+16,y+23));f=F(44 if len(s)<9 else 36);d.text((x+62,y+51),s,font=f,fill=RED if i==k-1 else DK,anchor="lm")
        out.append(im)
    return out
def girls():
    w,h=1240,300;out=[]
    for k in range(9):
        im,d,p=base(w,h)
        for i in range(6):
            x=p+w*(1+2*i)/12;g=emoji("👰",120)
            if i>=k: a=np.array(g);a[...,:3]=225;g=Image.fromarray(a)
            im.alpha_composite(g,(int(x-g.width/2),p+26))
        y=p+222;f=F(58);segs=[("6 દીકરી",6),("1 માંડવો",7),("આખો સમાજ",8)]
        for i,(s,n) in enumerate(segs):
            if k>=n: d.text((p+w*(1+2*i)/6,y+10),s,font=f,fill=RED,anchor="mm")
        out.append(im)
    return out
AR=[("ભદ્રેશ રાઠોડ","કલાકાર"),("કવિતાબેન ભટ્ટી","કલાકાર"),("નિલેશભાઈ ભરવાડ","કલાકાર"),("બાલાભાઈ","સાંજીદા ગ્રુપ")]
ST=[] if V else [States(T,pair("આજકાલ લગ્ન એટલે શું?",[("🎉","એક દિવસનો વટ"),("💸","વર્ષોના હપ્તા")],"લોકો ભૂલી જાય, બાપ વ્યાજ ભરે!"),[B(19.95),B(21.4),B(22.7),B(24.3)],B(27.3)),
States(T,count(),[B(32.45),B(33.0),B(33.3),B(33.6),B(33.85),B(34.1)],B(35.85)),States(T,pair("કરિયાવરમાં આખું ઘર!",[("🚪","કબાટ"),("🛏️","પલંગ"),("🍽️","વાસણ")]),[B(35.95)-.02,B(35.98),B(36.55),B(37.1)],B(38.8)),
States(T,pair("સરકારી સહાય હોત તો...",[("📝","ફોર્મમાં ભૂલ!"),("⏳","હજી રાહ જુઓ!")]),[B(42.55),B(44.3),B(45.2)],B(45.95)),States(T,[date("🎶","1","લોકડાયરો","ભક્તિધામ આશ્રમ")],[B(46.15)],B(48.3)),States(T,names(T,"લોકડાયરામાં રમઝટ",AR),[B(48.4),B(48.55),B(49.5),B(50.65),B(52.0)],B(54.7)),
States(T,[date("💍","2","સમૂહ લગ્ન","શનિવાર, ચોકી સોરઠ")],[B(54.95)],B(57.5)),States(T,towns(),[B(57.6)-.02]+[B(x) for x in(57.65,58.35,59.05,59.65,60.4,61.1,61.95,63.1)],B(64.85)),
States(T,girls(),[B(73.95)-.03]+[B(73.95)+.1*i for i in range(6)]+[B(75.0),B(76.1)],B(77.75)),States(T,pair("તમને શું સારું લાગે?",[("🎆","લાખોનો દેખાડો?"),("🤝","આવો સમૂહ લગ્નોત્સવ?")]),[B(77.95),B(79.0),B(80.7)],B(82.45))]
if not V: ST[8].times[0]=B(73.93);ST[8].times[1]=B(74.2);ST[8].times[2:7]=[B(74.3+.1*i) for i in range(5)]
_b=T.fit(list(frames("raw/7036.mp4",17,1))[0],.5,.6,1.0);BL=cv2.addWeighted(cv2.resize(cv2.GaussianBlur(cv2.resize(_b,(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),1.8),(W,H),interpolation=cv2.INTER_CUBIC),.82,np.full((H,W,3),(238,238,240),np.uint8),.18,0)
MapScene.PIN=(533,732);ms=MapScene(T)
def reporter():
    a,b="અહેવાલ","નયનભાઈ રાવરાણી";fa,fb=F(40 if V else 34,0),F(56 if V else 50);w=int(tl(b,fb))+75;h=165 if V else 142;p=24
    im=shadowed(w,h,p,16,140,10);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+16,p+h),8,fill=RED);d.text((p+42,p+h*.27),a,font=fa,fill=RED,anchor="lm");d.text((p+42,p+h*.66),b,font=fb,fill=DK,anchor="lm");return np.array(im)
RP=reporter();RT=B(83.5)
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
    if not(part=="C" and t<B(11.62)): T.watermark(fr,G)
    T.cards(fr,LA if part=="A" else LC,t)
    if part=="C":
        for s in ST: s.draw(fr,t)
        rpt(fr,t)
def raw(cl,f,tc,t,s,mute):
    if cl=="MAP": return ms.frame(t,s[3],s[4])
    if cl=="BLR": return BL.copy()
    cx,cy=s[5:7];return T.fit(f,cx,cy,1.0+.012*(t-s[3]),mute)
def src(cl): return f"raw/{cl}.mp4"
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
put(vs(0,9.1),0);put(load(R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4"),AL)
put(vs(V0,C1),O);put(vs(C1,85.38),O+B(C1+.01)-.01)
x=load("raw/8200.mp4",SB[0]-1,SB[1]+.3,AMB);put(fade(x[SR:int((1+SB[1]-SB[0])*SR)],.02,.2),O+B1,1.)
put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
b=bed(AL,.05);k=int(.3*SR);b[:k]*=np.linspace(0,1,k)[:,None];put(fade(b,.01,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O)
put(S["stamp"],0,.9)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a);put(S["stamp" if i in(5,6,10) else "ding"],O+a+.28)
for s in ST:
    put(S["whoosh"],O+s.times[0])
    for x in s.times[1:]: put(S["stamp"],O+x,.8);put(S["ding"],O+x,.5)
put(S["whoosh"],O+RT,.7)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix{FMT}.wav"],input=M.tobytes())
out=f"BharatSetu_Choki_Sorath_{'9x16' if V else '16x9'}.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix{FMT}.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","4M","-bufsize","8M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(fr.tobytes())
play(SA,"A",w)
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE).stdout)
play(SC,"C",w)
for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
