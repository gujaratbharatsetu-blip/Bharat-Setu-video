import sys,os
from gfx import *
from repcard import rep
FMT=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=FMT=="916";T=Theme(V,"વેળાકોટ, ગીર ગઢડા" if V else "વેળાકોટ, તાલુકો ગીર ગઢડા, જિલ્લો ગીર સોમનાથ");W,H=T.W,T.H
AL,IN=8.05,4.3;V0=8.82;BS,BE=35.95,55.62;CUT=32.72;RES=33.08
BT0=CUT+.12-V0;BT1=BT0+BE-BS;SH=BT1+.12-(RES-V0);B=lambda v:v-V0+(SH if v>32.9 else 0)
END=B(67.6);TOT=AL+IN+END+5.3
I=cv2.imread;PH={"L1":I("leo1.jpg"),"L2":I("leo2.jpg")};CUTL=cv2.imread("cut.png",-1);VID=("b","h","i1","i2")
def aff(src,cx,cy,z):
    h,w=src.shape[:2];ar=W/H;ch=h/z;cw=ch*ar
    if cw>w/z: cw=w/z;ch=cw/ar
    x=np.clip(cx*w-cw/2,0,w-cw);y=np.clip(cy*h-ch/2,0,h-ch);k=W/cw;return np.float32([[k,0,-x*k],[0,k,-y*k]])
def lab(t):
    f=F(38 if V else 32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LF,LB=lab("ફાઇલ તસવીર"),lab("દૃશ્ય બ્લર કરેલું છે")
def tone(q,m): return cv2.addWeighted(q,.6,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.4,-4) if m else q
def photo(k,u,a,b):
    e=u*u*(3-2*u)*.5+u*.5;cx,cy,z=[a[i]+(b[i]-a[i])*e for i in range(3)];im=PH[k];M=aff(im,cx,cy,z);q=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA if M[0,0]<.7 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    if k=="L2":
        g=1+.05*e;D=np.float32([[g,0,1050*(1-g)],[0,g,1160*(1-g)],[0,0,1]]);c=cv2.warpAffine(CUTL,(np.vstack([M,[0,0,1]])@D)[:2].astype(np.float32),(W,H));al=cv2.merge([c[...,3]]*3);q=cv2.add(cv2.multiply(q,255-al,scale=1/255),cv2.multiply(c[...,:3],al,scale=1/255))
    return q
MapScene.PIN=(608,881);ms=MapScene(T);mid=(.5,.5,1.02)
SA=[("b",0,1.2,(48.5,1),(.5,.5,1.05)),("b",1.2,2.72,(72,1),(.5,.5,1.05)),("L2",2.72,4.05,(.36,.40,1.2),(.28,.34,1.75)),("b",4.05,6.1,(138.6,1),(.62,.5,1.12)),("L1",6.1,AL,(.43,.38,1.3),(.42,.38,1.75))]
SC=[("MAP",0,B(12.72),0,0),("b",B(12.72),B(15.4),(6,1),mid),("b",B(15.4),B(18.32),(50,1),mid),
("L2",B(18.32),B(19.98),(.45,.45,1.05),(.32,.38,1.5)),("L1",B(19.98),B(22.2),(.45,.42,1.1),(.42,.38,1.75)),("b",B(22.2),B(23.75),(55,1),mid),("b",B(23.75),B(25.3),(19.5,1),(.5,.5,1.15)),("L2",B(25.3),B(27.15),(.40,.42,1.3),(.6,.5,1.03)),
("b",B(27.15),B(29.8),(85.5,1),(.5,.5,1.05)),("h",B(29.8),BT0,(.5,1),(.5,.45,1.0)),
("i1",BT0,BT0+11.0,(BS,1),(.5,.45,1.03)),("b",BT0+11.0,BT0+15.2,(180.5,1),mid),("i1",BT0+15.2,BT1,(BS+15.2,1),(.5,.42,1.1)),
("h",BT1,B(35.75),(5.5,1),(.5,.45,1.0)),("b",B(35.75),B(37.45),(132.5,1),(.5,.5,1.1)),("b",B(37.45),B(38.6),(186,1),mid),
("b",B(38.6),B(40.25),(162.5,1),mid),("b",B(40.25),B(44.2),(193,1),mid),("L1",B(44.2),B(47.7),(.5,.45,1.03),(.45,.40,1.3)),("b",B(47.7),B(50.8),(173.5,1),(.4,.5,1.08)),
("b",B(50.8),B(52.6),(127,1),(.45,.5,1.15)),("b",B(52.6),B(54.12),(145,1),(.6,.5,1.05)),("L2",B(54.12),B(56.85),(.5,.47,1.03),(.36,.40,1.35)),("b",B(56.85),B(58.75),(97,1),mid),("b",B(58.75),B(61.0),(183,1),(.5,.5,1.12)),
("b",B(61.0),B(65.1),(199,1),mid),("b",B(65.1),END,(9,1),(.5,.5,1.08))]
C=T.card;S0=lambda *a:[(x,i%2) for i,x in enumerate(a)]
LA=[(0,1.2,C("ઘરનું આંગણું",S0("રમવાની ","સલામત જગ્યા?"))),(1.28,2.68,C("સાડા ત્રણ વર્ષની દીકરી",S0("આંગણામાં ","રમતી હતી"))),(2.8,4.0,C("સામે દીપડો!",S0("અને ","અચાનક..."))),(4.15,6.08,C("પાંજરું આવે છે!",S0("ગીર ગઢડામાં ","આવે ખરું..."))),(6.16,7.0,C("પણ ક્યારે?",S0("જવાબ ","છેલ્લે મળશે"))),(7.05,AL+1,C("પૂરો અહેવાલ",S0("જવાબ માટે ","જુઓ")))]
LC=[(.15,B(10.35),C("ગીર સોમનાથ",S0("ગુજરાતનો ","દરિયાકાંઠાનો જિલ્લો"))),(B(10.5),B(12.65),C("વેળાકોટ",S0("તાલુકો ","ગીર ગઢડા"))),(B(12.95),B(15.35),C("વાડી વિસ્તાર",S0("અભયભાઈ બારૈયાનું ","ઘર"))),(B(15.65),B(18.25),C("ક્રિષ્ના, 3.5 વર્ષ",S0("આંગણામાં ","રમતી હતી"))),
(B(18.5),B(19.95),C("દીપડો ત્રાટક્યો!",S0("આંગણામાં ","અચાનક"))),(B(20.15),B(22.15),C("ગળું પકડવાનો પ્રયાસ",S0("સીધો ","હુમલો"))),(B(22.4),B(23.7),C("દીકરીની ચીસ!",S0("પરિવારે ","સાંભળી"))),(B(23.95),B(25.25),C("બૂમાબૂમ!",S0("પરિવારે ","મચાવી"))),(B(25.4),B(27.1),C("દીપડો ભાગ્યો",S0("દીકરીને ","છોડીને"))),
(BT0+.3,BT0+4.6,C("સ્થાનિક, વેળાકોટ",S0("દીપડાના હુમલા વિશે ","શું કહ્યું?"))),(BT0+11.2,BT0+15.0,C("દીપડાને પાંજરે પૂરો",S0("ગામ લોકોની ","માંગ"))),
(B(33.2),B(35.6),C("વન વિભાગ પહોંચ્યો",S0("ટીમ આવી ","હોસ્પિટલે"))),(B(35.95),B(37.4),C("પાંજરાં ગોઠવાયાં",S0("વન વિભાગની ","કાર્યવાહી"))),(B(37.5),B(38.55),C("હુમલા પછી!",S0("પણ ","ક્યારે?"))),(B(38.8),B(40.2),C("આ પહેલો બનાવ નથી",S0("ગીર પંથકમાં ","વારંવાર"))),
(B(51.05),B(52.5),C("પાંજરું ક્યારે આવે?",S0("હવે ","જવાબ"))),(B(52.8),B(54.05),C("જવાબ સીધો છે",S0("ધ્યાનથી ","સાંભળો"))),(B(56.98),B(58.65),C("સરનામું ખબર છે!",S0("દીપડાને ","ઘરનું"))),(B(58.9),B(60.9),C("હુમલા પછી જડે!",S0("તંત્રને ","સરનામું")))]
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
def cases():
    R_=[("પાલડી, ઉના","ડિસેમ્બર 2026","3 વર્ષની બાળકી ઈજાગ્રસ્ત"),("સણોસરી, ગીર ગઢડા","ઓક્ટોબર 2026","3 વર્ષના બાળકનું મોત"),("થોરડી, ગીર ગઢડા","જૂન 2026","4 લોકો પર હુમલો")];w,h=1380,370;out=[]
    for k in range(4):
        im,d,p=base(w,h);d.rounded_rectangle((p,p,p+w,p+90),22,fill=RED);d.rectangle((p,p+68,p+w,p+90),fill="white");d.text((p+w/2,p+36),"ગીર પંથક: દીપડાના હુમલા",font=F(44),fill="white",anchor="mm")
        for i,(a,b,c) in enumerate(R_):
            y=p+116+i*88
            if i: d.line((p+30,y-44+3,p+w-30,y-44+3),fill=(222,223,228),width=3)
            if i<k: g=emoji("🐆",58);im.alpha_composite(g,(p+34,int(y-g.height/2)));d.text((p+115,y+3),a,font=F(44),fill=DK,anchor="lm");d.text((p+650,y+3),b,font=F(34,0),fill=GR,anchor="lm");d.text((p+w-34,y+3),c,font=fitf(c,40,440),fill=RED,anchor="rm")
        out.append(im)
    return out
def fitf(t,s,mw):
    while tl(t,F(s))>mw: s-=2
    return F(s)
QA=[("🪤","પાંજરું પહેલાં?"),("🐆","દીપડો પહેલાં?")]
ST=[] if V else [States(T,pair("બાઇક પર જીવ બચાવવાની દોડ",[("🏍️","વેળાકોટ"),("🏥","ગીર ગઢડા"),("🏥","ઉના")],"⏳",1),[B(27.3),B(27.6),B(29.98),B(31.05)],BT0-.05),
States(T,cases(),[B(40.35),B(40.75),B(44.5),B(47.95)],B(50.75)),
States(T,pair("ગીર ગઢડાનો ક્રમ",[("🐆","પહેલાં: દીપડો"),("🔒","પછી: પાંજરું!")],"❓",1),[B(54.2),B(54.5),B(55.85)],B(56.8)),
States(T,pair("તમારા ગામમાં?",[("🔒","પાંજરું પહેલાં?"),("🐆","દીપડો પહેલાં?")])+pair("કોમેન્ટમાં લખજો!",[("🔒","પાંજરું પહેલાં?"),("🐆","દીપડો પહેલાં?")])[-1:],[B(61.1),B(61.95),B(63.15),B(63.95)],B(64.95))]
RP=np.array(rep(1.0));RT=B(65.2)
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
        if t>=RT: i=ease((t-RT)/.35);T.blit(fr,RP,(W-RP.shape[1])//2-(1-i)*900,H-T.bh-RP.shape[0]-22,i)
def raw(s,f,t,mute):
    k,t0,t1,a,b=s;u=(t-t0)/(t1-t0)
    if k=="MAP": return ms.frame(t,t0,t1)
    if k in PH: q=tone(photo(k,u,a,b),mute);T.blit(q,LF,40,565 if V else 30);return q
    q=tone(T.fit(f,b[0],b[1],b[2]*(1+.05*u),0),mute)
    if k=="h": T.blit(q,LB,40,565 if V else 30)
    return q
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
put(vs(0,8.04),0);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL);put(vs(V0,CUT),O);put(vs(RES,67.7),O+B(RES))
put(fade(load("raw/i1.mp4",BS,BE,BITE_AF),.04,.08),O+BT0,.95)
put(load(R+"assets/brand/closing_voice.wav"),O+END+.1,1.9);put(S["ding"],O+END+1.2,.6)
b=bed(AL,.05);k=int(.3*SR);b[:k]*=np.linspace(0,1,k)[:,None];put(fade(b,.01,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O);put(S["stamp"],0,.9)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
put(S["stamp"],2.8,1.2)
for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a,.6 if BT0<a<BT1 else 1);put(S["stamp" if i in(4,5,6,13,16,18) else "ding"],O+a+.28,.9)
for s in ST:
    put(S["whoosh"],O+s.times[0])
    for x in s.times[1:]: put(S["stamp"],O+x);put(S["ding"],O+x,.5)
put(S["whoosh"],O+RT);put(S["ding"],O+RT+.28)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix169.wav"],input=M.tobytes())
out="1_YouTube_Long_Velakot_Dipdo_16x9.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix169.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
play(SA,"A",w)
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
play(SC,"C",w)
for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
