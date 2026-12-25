import sys,os
from gfx import *
from repcard import rep
FMT=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=FMT=="916";T=Theme(V,"જાળીયા, ગારિયાધાર" if V else "જાળીયા, તાલુકો ગારિયાધાર, જિલ્લો ભાવનગર");W,H=T.W,T.H
from dig import Dig,two
AL,IN=8.6,4.3;V0=9.12
I1=[(20.2,38.35),(43.42,47.0)];LX=I1[0][1]-I1[0][0];BL=LX+I1[1][1]-I1[1][0];I2=(92.42,95.62)
CUT,RES,CU2,RE2=33.45,33.76,52.12,52.42
BT0=CUT+.1-V0;BT1=BT0+BL;S1=BT1+.1-(RES-V0);BU0=CU2+.1-V0+S1;BU1=BU0+I2[1]-I2[0];S2=BU1+.1-(RE2-V0)
B=lambda v:v-V0+(S2 if v>=52.3 else S1 if v>=33.6 else 0)
END=B(78.22);TOT=AL+IN+END+5.3
I=cv2.imread;PH={"E1":I("e1.jpg"),"E2":I("e2.jpg"),"PS":I("ps.jpg"),"P2":I("ps2.jpg")};VID=("b1","b2","b3","b4","i1");DG=Dig()
def aff(src,cx,cy,z):
    h,w=src.shape[:2];ar=W/H;ch=h/z;cw=ch*ar
    if cw>w/z: cw=w/z;ch=cw/ar
    x=np.clip(cx*w-cw/2,0,w-cw);y=np.clip(cy*h-ch/2,0,h-ch);k=W/cw;return np.float32([[k,0,-x*k],[0,k,-y*k]])
def lab(t):
    f=F(38 if V else 32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LF,LG_,LP=lab("પ્રતીકાત્મક ફોટો"),lab("ગ્રાફિક્સ"),lab("ફાઇલ તસવીર")
def tone(q,m): return cv2.addWeighted(q,.6,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.4,-4) if m else q
def photo(k,u,a,b):
    e=u*u*(3-2*u)*.5+u*.5;cx,cy,z=[a[i]+(b[i]-a[i])*e for i in range(3)];im=PH[k];M=aff(im,cx,cy,z)
    return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA if M[0,0]<.7 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
MapScene.PIN=(756,760);ms=MapScene(T);mid=(.5,.5,1.0)
SA=[("E2",0,1.85,(.5,.5,1.0),(.62,.52,1.4)),("b3",1.85,3.85,(.6,1),(.5,.5,1.04)),("PS",3.85,6.2,(.5,.5,1.0),(.45,.45,1.04)),("Q",6.2,7.2,0,0),("b1",7.2,AL,(1,1),mid)]
SC=[("MAP",0,B(12.6),0,0),("DIG",B(12.6),B(15.7),0,None),("E1",B(15.7),B(17.95),(.35,.35,1.0),(.62,.6,1.3)),
("i1",B(17.95),B(21.0),(0,.31),(.5,.42,1.08)),("b2",B(21.0),B(22.45),(1,1),(.55,.5,1.05)),("DIG",B(22.45),B(25.1),6,0),("E2",B(25.1),B(27.62),(.62,.5,1.25),(.5,.5,1.0)),("DIG",B(27.62),B(31.0),9,2.6),("b4",B(31.0),BT0,(1,1),mid),
("i1",BT0,BT0+5.3,(20.2,1),(.5,.45,1.03)),("DIG",BT0+5.3,BT0+8.7,3,None),("i1",BT0+8.7,BT0+16.4,(28.9,1),(.5,.42,1.12)),("E2",BT0+16.4,BT0+LX+.8,(.45,.5,1.1),(.62,.5,1.35)),("i1",BT0+LX+.8,BT1,(I1[1][0]+.8,1),(.5,.45,1.03)),
("b1",BT1,B(37.92),(.5,1),mid),("b3",B(37.92),B(41.35),(3,1),(.5,.5,1.04)),("E1",B(41.35),B(45.0),(.5,.5,1.0),(.6,.55,1.2)),("b4",B(45.0),B(47.85),(4,1),(.5,.5,1.05)),("b2",B(47.85),BU0,(4.5,1),mid),
("i1",BU0,BU1,(I2[0],1),(.5,.42,1.12)),
("Q",BU1,B(54.7),0,0),("DIG",B(54.7),B(56.3),6,None),("PS",B(56.3),B(60.7),(.5,.5,1.0),(.45,.45,1.04)),("P2",B(60.7),B(64.58),mid,(.47,.4,1.04)),
("b1",B(64.58),B(68.0),(5,1),(.5,.5,1.05)),("b3",B(68.0),B(70.0),(5,1),(.5,.5,1.1)),("DIG",B(70.0),B(73.85),1,None),("E1",B(73.85),END,(.2,.25,1.5),(.3,.35,1.15))]
C=T.card;S0=lambda *a:[(x,i%2) for i,x in enumerate(a)]
LA=[(0,1.78,C("માટી પર સવાલ!",S0("જાળીયાના તળાવની ","માટી"))),(1.93,3.75,C("દીકરો હોસ્પિટલમાં!",S0("હુમલાનો આક્ષેપ, ","ફરિયાદ મુજબ"))),(3.98,6.1,C("ગામના જ બે જણ",S0("સામે ","પોલીસ ફરિયાદ"))),(6.28,7.15,C("કોણ છે એ બે?",S0("જવાબ ","છેલ્લે મળશે"))),(7.35,AL+1,C("પૂરો અહેવાલ",S0("જવાબ માટે ","જુઓ")))]
LC=[(.15,B(10.75),C("ભાવનગર જિલ્લો",S0("તાલુકો ","ગારિયાધાર"))),(B(10.95),B(12.5),C("ગામ જાળીયા",S0("ગારિયાધાર ","તાલુકો"))),(B(12.85),B(15.6),C("પાણી કેટલું?",S0("એ તો ","ખબર નથી!"))),(B(15.9),B(17.85),C("માટી પર નજર!",S0("અને એ પણ ","ઘણાની"))),
(B(18.2),B(20.9),C("રમેશચંદ્રભાઈ પરમાર",S0("ગ્રામ પંચાયતના ","સભ્ય"))),(B(21.15),B(22.4),C("જતિનભાઈ",S0("રમેશચંદ્રભાઈના ","પુત્ર"))),(B(23.65),B(27.5),C("JCB અને ટ્રેક્ટર",S0("માટી કઢાતી હોવાનો ","આરોપ"))),(B(28.0),B(30.9),C("પરવાનગી વિના નહીં!",S0("એટલું જ ","કહ્યું"))),(B(31.75),BT0-.05,C("કહેવું ભારે પડ્યું!",S0("બસ, ","આટલું જ"))),
(BT0+.3,BT0+5.0,C("રમેશચંદ્રભાઈ પરમાર",S0("ફરિયાદી, ","પંચાયત સભ્ય"))),(BT0+12.5,BT0+17.9,C("પરમિટ છે?",S0("રમેશચંદ્રભાઈએ ","પૂછ્યું"))),
(B(38.05),B(41.2),C("ગાળો અને ધમકી",S0("જાનથી મારી નાખવાની ધમકી, ","ફરિયાદ મુજબ"))),(BU0+.1,BU1-.02,C("સુરક્ષા આપો",S0("પોલીસ પ્રોટેક્શનની ","માંગ"))),
(B(52.6),B(54.6),C("ફરિયાદ કોની સામે?",S0("હવે ","જવાબ"))),(B(54.85),B(56.2),C("અહીં પણ પિતા-પુત્ર!",S0("સામે પક્ષે ","પણ"))),(B(60.95),B(64.45),C("ગુનો નોંધાયો",S0("ગારિયાધાર પોલીસની ","તપાસ ચાલુ"))),
(B(64.8),B(67.9),C("સભ્ય જ હોસ્પિટલમાં!",S0("સવાલ ","પૂછીને"))),(B(68.2),B(69.85),C("સામાન્ય માણસ?",S0("એ ","કોને પૂછે?"))),(B(70.2),B(73.7),C("તંત્રને કેમ ન દેખાય?",S0("તળાવમાં ","JCB ચાલે...")))]
_em=emoji
def emoji(e,s):
    if e not in("PIPE","STICK"): return _em(e,s)
    k=4;im=Image.new("RGBA",(200*k,200*k));d=ImageDraw.Draw(im)
    if e=="PIPE":
        for i in range(44*k): q=abs(i/(44*k)-.35);c=int(max(70,215-q*230));d.line((14*k,78*k+i,186*k,78*k+i),fill=(c,c+4,c+10,255))
        d.ellipse((174*k,78*k,198*k,122*k),fill=(120,124,132));d.ellipse((179*k,87*k,193*k,113*k),fill=(30,32,38));d.ellipse((4*k,78*k,24*k,122*k),fill=(150,154,162))
    else:
        d.polygon([(8*k,88*k),(190*k,72*k),(196*k,100*k),(190*k,128*k),(8*k,112*k)],fill=(150,96,48))
        for j in range(4): d.line((20*k,(93+j*5)*k,188*k,(82+j*12)*k),fill=(112,68,32),width=2*k)
        d.ellipse((182*k,72*k,202*k,128*k),fill=(205,150,90))
    im=im.rotate(38,Image.BICUBIC);im=im.crop(im.getbbox());r=s/max(im.size);return im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
def pair(title,items,mark="❓",arrow=0,hot=None):
    w,h=(980,440) if V else (1240,290);out=[]
    for k in range(len(items)+1):
        im,d,p=base(w,h);d.text((p+w/2,p+(54 if V else 40)),title,font=F(56 if V else 46),fill=DK,anchor="mm");n=len(items)
        for i,(e,a) in enumerate(items):
            x=p+w*(1+2*i)/(2*n);g=emoji(e if i<k else mark,160 if V else 104);im.alpha_composite(g,(int(x-g.width/2),p+(120 if V else 80)))
            if i<k:
                f=F(58 if V else 46)
                while tl(a,f)>w/n-50: f=F(f.size-2)
                d.text((x,p+h-(66 if V else 46)),a,font=f,fill=RED,anchor="mm")
            if i:
                X=p+w*i/n
                if arrow: d.polygon([(X-22,p+105),(X+22,p+132),(X-22,p+159)],fill=RED if i<k else (214,215,220))
                else: d.line((X,p+(112 if V else 80),X,p+h-30),fill=(214,215,220),width=4)
        out.append(im)
    return out
def fitf(t,s,mw):
    while tl(t,F(s))>mw: s-=2
    return F(s)
def vs2():
    w,h=1480,330;out=[]
    for k in range(4):
        im,d,p=base(w,h);d.rounded_rectangle((p,p,p+w,p+84),22,fill=RED);d.rectangle((p,p+62,p+w,p+84),fill="white");d.text((p+w/2,p+33),"જેમની સામે ફરિયાદ નોંધાઈ",font=F(42),fill="white",anchor="mm")
        for i,(n,r) in enumerate((("પ્રવીણભાઈ હકાભાઈ ગોહિલ","પિતા"),("તરંગભાઈ પ્રવીણભાઈ ગોહિલ","પુત્ર"))):
            x=p+w*(1+2*i)/4
            if i<k: d.text((x,p+150),n,font=fitf(n,48,w/2-50),fill=DK,anchor="mm");d.text((x,p+212),r,font=F(44),fill=RED,anchor="mm")
            else: d.text((x,p+180),"?",font=F(110),fill=(214,215,220),anchor="mm")
        d.line((p+w/2,p+100,p+w/2,p+245),fill=(214,215,220),width=4);d.text((p+w/2,p+h-36),"આરોપ ફરિયાદ મુજબ છે, પોલીસ તપાસ ચાલુ છે",font=F(34,0),fill=GR,anchor="mm");out.append(im)
    return out
ST=[] if V else [States(T,pair("ફરિયાદમાં આરોપ",[("PIPE","લોખંડનો પાઇપ"),("STICK","લાકડાનો ધોકો")]),[BT1+.15,B(34.9),B(36.2)],B(37.85)),
States(T,pair("ફરિયાદ મુજબ: માંગ્યું શું, મળ્યું શું?",[("📄","પરમિટ"),("PIPE","પાઇપ!")],"❓",1),[B(41.6),B(42.4),B(44.35)],B(45.0)),
States(T,pair("જતિનભાઈને રીફર કરાયા",[("🏥","ગારિયાધાર"),("🩻","CT સ્કેન"),("🏥","ભાવનગર")],"⏳",1),[B(45.4),B(46.0),B(48.7),B(50.75)],BU0-.05),
States(T,vs2()[:3],[B(56.4),B(57.0),B(59.6)],B(60.65)),
States(T,pair("તમારા ગામના તળાવમાં?",[("💧","પાણી?"),("🕳️","ખાલી ખાડા?")])+pair("કોમેન્ટમાં લખજો!",[("💧","પાણી?"),("🕳️","ખાલી ખાડા?")])[-1:],[B(74.05),B(75.3),B(76.2),B(77.2)],END+.3)]
RP=np.array(rep(.8));RT=B(64.9)
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((600,480),Image.LANCZOS)
    y=34;e.paste(L,((W-L.width)//2,y),L);y=max(y+L.height+45,470);d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=110
    f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=140;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=72;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm")
    d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard();LG=T.ov[:480,W-340:];LG=LG.copy()
def chrome(fr): T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.blit(fr,LG,W-340,0)
def draw(fr,part,t):
    G=t if part=="A" else AL+IN+t;chrome(fr)
    if not(part=="C" and t<SC[0][2]): T.watermark(fr,G)
    T.cards(fr,LA if part=="A" else LC,t)
    if part=="C":
        for s in ST: s.draw(fr,t)
        if t>=RT: i=ease((t-RT)/.35);T.blit(fr,RP,20-(1-i)*900,80,i)
def raw(s,f,t,mute):
    k,t0,t1,a,b=s;u=(t-t0)/(t1-t0)
    if k=="MAP": return ms.frame(t,t0,t1)
    if k=="DIG": q=DG.frame(t-t0+a,None if b is None else t-t0+b);T.blit(q,LG_,40,30);return q
    if k=="Q": return two(W,H,t-t0)
    if k in PH: q=tone(photo(k,u,a,b),mute);T.blit(q,LP if k[0]=="P" else LF,40,565 if V else 30);return q
    return tone(T.fit(f,b[0],b[1],b[2]*(1+.05*u),0),mute)
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        n=int(round(s[2]*FPS))-i;it=frames(f"raw/{s[0]}.mp4",s[3][0],n,s[3][1]) if s[0] in VID else (None for _ in range(n))
        for j,f in enumerate(it):
            t=i/FPS;fr=raw(s,f,max(t,s[1]),part=="A")
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j>=n-1: last=fr.copy()
            draw(fr,part,t);sink(fr);i+=1
        prev=last
def still(x):
    part,t=("A",x) if x<AL else ("C",x-AL-IN)
    if part=="C" and t>=END: return EC
    for s in(SA if part=="A" else SC):
        if s[1]<=t<s[2]: break
    f=list(frames(f"raw/{s[0]}.mp4",s[3][0]+(t-s[1])*s[3][1],1))[-1] if s[0] in VID else None;fr=raw(s,f,t,part=="A");draw(fr,part,t);return fr
if STILL and STILL[0]>=0:
    r=[cv2.resize(still(x),(W//3,H//3),interpolation=cv2.INTER_AREA) for x in STILL]
    while len(r)%4: r.append(np.zeros_like(r[0]))
    cv2.imwrite("st169.jpg",np.vstack([np.hstack(r[i:i+4]) for i in range(0,len(r),4)]));sys.exit()
if STILL: # auto: middle of every scene/card
    pts=[(a+min(b,AL))/2 for a,b,_ in LA]+[AL+IN+min(a+.8,b-.1) for a,b,_ in LC]+[AL+IN+s.t1-.35 for s in ST]+[AL+IN+RT+1,TOT-1]
    pts.sort();r=[cv2.resize(still(x),(W//4,H//4),interpolation=cv2.INTER_AREA) for x in pts]
    while len(r)%5: r.append(np.zeros_like(r[0]))
    cv2.imwrite("st169.jpg",np.vstack([np.hstack(r[i:i+5]) for i in range(0,len(r),5)]));print(len(pts),TOT,END);sys.exit()
#MAIN
M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL+IN
put(vs(0,8.58),0);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL);put(vs(V0,CUT),O);put(vs(RES,CU2),O+B(RES));put(vs(RE2,78.25),O+B(RE2))
bt=load("raw/i1.mp4",18,98,BITE_AF);bs=lambda a,b:fade(bt[int((a-18)*SR):int((b-18)*SR)],.03,.05)
put(bs(*I1[0]),O+BT0,.95);put(bs(*I1[1]),O+BT0+LX,.95);put(bs(*I2),O+BU0,.95)
put(load(R+"assets/brand/closing_voice.wav"),O+END+.1,1.9);put(S["ding"],O+END+1.2,.6)
b=bed(AL,.05);k=int(.3*SR);b[:k]*=np.linspace(0,1,k)[:,None];put(fade(b,.01,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O);put(S["stamp"],0,.9)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
put(S["stamp"],1.93,1.2)
for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a,.6 if BT0<a<BT1 or BU0<=a<BU1 else 1);put(S["stamp" if i in(8,11,13,14,18) else "ding"],O+a+.28,.9)
for s in ST:
    put(S["whoosh"],O+s.times[0])
    for x in s.times[1:]: put(S["stamp"],O+x);put(S["ding"],O+x,.5)
put(S["whoosh"],O+RT);put(S["ding"],O+RT+.28)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix169.wav"],input=M.tobytes())
out="1_YouTube_Long_Jaliya_Talav_16x9.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix169.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
play(SA,"A",w)
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
play(SC,"C",w)
for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
