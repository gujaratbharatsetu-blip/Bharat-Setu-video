import sys,os
from gfx import *
from repcard import rep
FMT=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=FMT=="916";T=Theme(V,"ધોરાજી" if V else "ધોરાજી, જિ. રાજકોટ");W,H=T.W,T.H
AL,IN=10.87,4.3;V0=11.02
C1=42.46;b1=(40.55,54.62);G=.12
J1=C1-V0+G;K1=J1+b1[1]-b1[0]+G
def B(v): return v-V0 if v<=C1 else K1+v-C1
def X(s): return J1+s-b1[0]
END=B(78.5);TOT=AL+IN+END+5.3
RAW=("533","595","596","597","598","599","600","601","604","623","628","630","631","555")
def cvt(im): return cv2.cvtColor(np.array(im),cv2.COLOR_RGBA2BGRA if im.mode=="RGBA" else cv2.COLOR_RGB2BGR)
AMB=Image.open("/mnt/user-data/uploads/884f55d6-image.jpg").convert("RGBA")
PH=900 if V else 720
def soft(im,h):
    im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS);q=Image.new("RGBA",(im.width+100,h+60));m=Image.new("L",q.size);m.paste(im.getchannel("A"),(50,60));q.putalpha(m.filter(ImageFilter.GaussianBlur(18)).point(lambda v:int(v*.45)));q.alpha_composite(im,(50,40));f=ImageDraw.Draw(q);f.rectangle((44,34,56+im.width,46+im.height),outline="white",width=16);return np.array(q.rotate(1.3,Image.BICUBIC,expand=True))
PT=soft(AMB,PH)
# paper-like history background, warm grey
_yy,_xx=np.mgrid[0:H,0:W].astype(np.float32);_v=1-.30*(((_xx-W/2)/W)**2+((_yy-H/2)/H)**2)*2
HB=(np.array((206,226,238),np.float32)[None,None]*_v[...,None]).clip(0,255).astype(np.uint8)
_n=np.random.default_rng(3).normal(0,5,(H//2,W//2)).astype(np.float32);HB=np.clip(HB.astype(np.float32)+cv2.resize(_n,(W,H))[...,None],0,255).astype(np.uint8)
def txt(s,f,c,st=0,sc="white"):
    w=int(tl(s,f))+60;h=int(f.size*1.9);im=Image.new("RGBA",(w,h));ImageDraw.Draw(im).text((w/2,h/2),s,font=f,fill=c,anchor="mm",stroke_width=st,stroke_fill=sc);return np.array(im)
def AMBS(t,t0,t1):
    u=t-t0;fr=HB.copy();k=(.95+.05*ease(u/.5))*(1+.01*u);a=cv2.resize(PT,None,fx=k,fy=k);T.blit(fr,a,W/2-a.shape[1]/2,(30-(k-1)*300) if not V else 330);return fr
# calendar: years run back 2026 -> 1927, then portrait on the right
CX,CY=(W//2,760) if V else (560,400);YF=F(230)
def calcard():
    w,h=760,560;im=shadowed(w,h,40,26,130,16);d=ImageDraw.Draw(im);p=40;d.rounded_rectangle((p,p,p+w,p+h),26,fill="white");d.rounded_rectangle((p,p,p+w,p+170),26,fill=RED);d.rectangle((p,p+130,p+w,p+170),fill=RED);d.text((p+w/2,p+88),"25 ડિસેમ્બર",font=F(92),fill="white",anchor="mm")
    for x in(p+150,p+w-150): d.rounded_rectangle((x-13,p-34,x+13,p+34),13,fill=(70,70,78))
    return np.array(im)
CAL=calcard();YR={}
def yr(n):
    if n not in YR: YR[n]=txt(str(n),YF,RED if n==1927 else DK)
    return YR[n]
Y0,Y1=B(30.7),B(32.95)
def HIST(t,t0,t1):
    u=t-t0;fr=HB.copy();e=ease(u/.4);p=min(1,max(0,(t-Y0)/(Y1-Y0)));p=p*p*(3-2*p);n=int(round(2026-99*p))
    if not V: a=PT;j=ease((t-t0-.25)/.6);T.blit(fr,a,1000+(1-j)*300,30,j)
    y=CY-(1-e)*200;T.blit(fr,CAL,CX-CAL.shape[1]/2,y-CAL.shape[0]/2,e);a=yr(n);z=1+.35*(1-ease((t-Y1)/.3)) if t>=Y1 else 1
    if z!=1: a=cv2.resize(a,None,fx=z,fy=z)
    T.blit(fr,a,CX-a.shape[1]/2,y+88-a.shape[0]/2,e);return fr
# file going round and round: case -> jail -> bail -> back to the dispute
BGW=np.full((H,W,3),(248,247,246),np.uint8)
for q in range(-H,W,64): cv2.line(BGW,(q,H),(q+H,0),(241,240,238),18,cv2.LINE_AA)
QX,QY,RX,RY=W//2,(740 if V else 382),(330 if V else 560),(330 if V else 243)
def node(e,s,hot):
    im,d,p=base(330,190);g=emoji(e,86);im.alpha_composite(g,(int(p+165-g.width/2),p+16));d.rounded_rectangle((p,p+122,p+330,p+190),18,fill=RED if hot else (196,197,204));d.text((p+165,p+158),s,font=F(48),fill="white",anchor="mm");return np.array(im)
ND=[("🔥","વિવાદ"),("📋","કેસ"),("⛓","જેલ"),("⚖️","જામીન")];NI=[[node(e,s,h) for h in(0,1)] for e,s in ND]
FI=np.array(emoji("📁",190));NT=[B(59.35),B(60.1),B(61.0)]
def ang(t):
    if t<NT[0]-.5: return 0
    ks=[NT[0]-.5,NT[0],NT[1]-.35,NT[1],NT[2]-.35,NT[2],B(61.85),B(63.7),99999];vs=[0,1,1,2,2,3,3,8,8]
    return float(np.interp(t,ks,vs))
def ROUND(t,t0,t1):
    fr=BGW.copy();cv2.ellipse(fr,(QX,QY),(RX,RY),0,0,360,(205,206,212),12,cv2.LINE_AA);a=ang(t)
    pos=lambda q:(QX+RX*np.sin(q*np.pi/2),QY-RY*np.cos(q*np.pi/2))
    for i in range(4):
        x,y=pos(i);h=(i==0 and (t>=B(64.2) or t<NT[0]-.3)) or (i and t>=NT[i-1]);im=NI[i][int(h)]
        if i==0 and t>=B(64.85): z=1.12+.05*np.sin(t*9);im=cv2.resize(im,None,fx=z,fy=z)
        T.blit(fr,im,x-im.shape[1]/2,y-im.shape[0]/2,ease((t-t0-i*.08)/.3))
    x,y=pos(a);xx=QX+(x-QX)*.52;yy=QY+(y-QY)*.12;T.blit(fr,FI,xx-FI.shape[1]/2,yy-FI.shape[0]/2,ease((t-t0)/.3));return fr
MapScene.PIN=(521,716);ms=MapScene(T)
c=.5
SA=[("628",0,3.05,(3.45,1),(.5,.5,1.0),(.5,.5,1.06)),("623",3.05,5.42,(.2,1),(.45,.5,1.02),(.45,.42,1.12)),("601",5.42,8.02,(1.2,1),(.57,.35,1.5),(.58,.28,2.1)),("533",8.02,9.3,(2.5,1),(.5,.5,1.02),(.5,.5,1.1)),("604",9.3,AL,(3.4,1),(.5,.5,1.1),(.5,.5,1.02))]
SC=[("MAP",0,B(12.8)),("604",B(12.8),B(16.45),(5.2,1),(.25,.35,1.25),(.5,.4,1.02)),("595",B(16.45),B(19.05),(0,1),(.5,.4,1.02),(.6,.3,1.18)),("628",B(19.05),B(21.1),(3.3,1),(.5,.5,1.02),(.5,.5,1.1)),
("AMB",B(21.1),B(25.3)),("598",B(25.3),B(29.25),(1.6,1),(.5,.4,1.02),(.55,.35,1.12)),("HIST",B(29.25),B(36.5)),("AMB",B(36.5),B(38.6)),("555",B(38.6),J1,(3.0,1),(.45,.45,1.02),(.45,.42,1.1)),
("555",X(b1[0]),X(45.9),(b1[0],1),(.46,.42,1.05),(.46,.4,1.18)),("599",X(45.9),X(49.7),(1.0,1),(.5,.5,1.02),(.5,.45,1.1)),("555",X(49.7),B(42.47),(49.7,1),(.46,.42,1.2),(.46,.42,1.05)),
("631",B(42.47),B(44.7),(6.0,1),(.5,.45,1.02),(.55,.4,1.12)),("630",B(44.7),B(47.1),(1.0,1),(.5,.5,1.02),(.5,.5,1.1)),
("533",B(47.1),B(50.9),(4.6,1),(.5,.5,1.02),(.5,.5,1.12)),("601",B(50.9),B(53.85),(3.8,1),(.57,.33,1.35),(.58,.3,1.6)),("604",B(53.85),B(58.55),(8.5,1),(.5,.5,1.02),(.55,.45,1.15)),
("ROUND",B(58.55),B(65.85)),("595",B(65.85),B(69.5),(4.2,1),(.62,.32,1.4),(.62,.28,1.6)),
("600",B(69.5),B(72.6),(0,1),(.5,.5,1.02),(.5,.45,1.1)),("597",B(72.6),B(75.75),(1,1),(.5,.5,1.02),(.5,.5,1.12)),("630",B(75.75),END,(5,1),(.5,.5,1.1),(.5,.5,1.02))]
C=T.card
LA=[(0,2.95,C("વકીલનું પૂતળું ભડભડ!",[("ધોરાજીના ",0),("ચોકમાં આગ",1)])),(3.1,5.3,C("ધરપકડ કરો!",[("માંગ ",0),("એક જ",1)])),(5.5,7.9,C("જેલ તો જઈ આવ્યા!",[("એ પણ ",0),("એક વાર",1)])),(8.05,9.2,C("તો બહાર કેવી રીતે?",[("જવાબ ",0),("વીડિયોમાં",1)])),(9.35,AL+1,C("પૂરો અહેવાલ",[("જવાબ માટે ",0),("જુઓ",1)]))]
SP=lambda a,b:(a,b,C("જયેશ ચૌધરી",[("બાઈટ: ",1),("દલિત સમાજ આગેવાન, ધોરાજી",0)]))
LC=[(.5,B(12.75),C("ધોરાજી",[("જિ. ",0),("રાજકોટ",1)])),(B(13.0),B(16.4),C("ડૉ. આંબેડકર ચોક",[("સરકારી હોસ્પિટલ પાસે, ",0),("ધોરાજી",1)])),(B(17.0),B(21.0),C("અનિલ મિશ્રાનું પૂતળું દહન",[("એડવોકેટ, ",0),("ગ્વાલિયર",1)])),
(B(21.4),B(25.2),C("શું છે આક્ષેપ?",[("ડૉ. આંબેડકર વિશે ",0),("અભદ્ર ટિપ્પણી",1)])),(B(25.5),B(29.1),C("આક્ષેપ નં. 2",[("ડૉ. આંબેડકરના ",0),("પૂતળા દહનની વાત",1)])),
(B(33.3),B(38.5),C("મનુસ્મૃતિ દહન",[("મહાડ, મહારાષ્ટ્ર: ",0),("99 વર્ષ પહેલાં",1)])),(B(38.9),B(42.3),C("ચીમકી સાંભળો!",[("ધોરાજીના ",0),("આગેવાન પાસેથી",1)])),
SP(X(41.0),X(45.8)),(X(46.5),X(49.6),C("કાર્યવાહી નહીં તો...",[("સરકારને ",0),("ચીમકી",1)])),(X(50.0),X(54.4),C("ઉગ્ર આંદોલન!",[("જયેશ ચૌધરીની ",0),("ચીમકી",1)])),
(B(42.7),B(44.6),C("તાત્કાલિક ધરપકડ કરો",[("દલિત સમાજની ",0),("માંગ",1)])),(B(44.95),B(47.0),C("પહેલો ભાગ આવી ગયો!",[("આ ફિલ્મનો 🎬",0)] if 0 else [("આ ",0),("ફિલ્મનો",1)])),
(B(61.95),B(63.75),C("આખું ચક્કર ફરી!",[("ફાઈલ ",1),("ત્યાંની ત્યાં",0)])),(B(64.9),B(65.8),C("ત્યાંનો ત્યાં જ!",[("અને ",0),("વિવાદ?",1)])),(B(66.1),B(69.4),C("જવાબ મળ્યો નથી",[("અનિલ મિશ્રાનો ",0),("પક્ષ",1)])),(B(69.8),B(72.5),C("કાર્યવાહી થશે?",[("તમને ",0),("શું લાગે છે?",1)])),(B(72.75),B(74.7),C("કે ફરી એક ચક્કર?",[("ફાઈલ ",1),("મારશે",0)])),(B(74.8),B(75.9),C("કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ",1)]))]
def pair(title,items):
    n=len(items);w,h=1000 if V else 1360,300;out=[]
    for k in range(n+1):
        im,d,p=base(w,h);d.rounded_rectangle((p,p,p+20,p+h),9,fill=RED);d.text((p+w/2,p+44),title,font=F(52),fill=RED,anchor="mm")
        for i,(e,a) in enumerate(items):
            x=p+20+(w-20)*(1+2*i)/(2*n)
            if i<k:
                g=emoji(e,100);im.alpha_composite(g,(int(x-g.width/2),p+92));f=F(48)
                while tl(a,f)>w/n-26: f=F(f.size-2)
                d.text((x,p+h-46),a,font=f,fill=RED if i==k-1 else DK,anchor="mm")
            else: d.ellipse((x-12,p+145,x+12,p+169),fill=(214,215,220))
        out.append(im)
    return out
ST=[States(T,pair("જાન્યુઆરી 2026",[("🔥","પોસ્ટર સળગાવવાનો આરોપ"),("🚓","ધરપકડ"),("⛓","જેલ")]),[B(47.35),B(48.95),B(51.65),B(52.9)],B(53.8)),
States(T,pair("હાઈકોર્ટનો આદેશ",[("⚖️","જામીન આપ્યા"),("🚫","ધરપકડની રીત ખોટી")]),[B(54.0),B(54.95),B(57.3)],B(58.5))]
RP=np.array(rep(1.0));RT=B(76.0)
def place():
    f,g=F(150 if V else 118),F(46 if V else 38,0);a,b="ધોરાજી","જિ. રાજકોટ";w=int(max(tl(a,f),tl(b,g)))+70;h=290 if V else 226
    im=shadowed(w,h,30,24);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),24,fill="white");d.rounded_rectangle((30,30,48,30+h),9,fill=RED)
    d.text((30+w/2+6,30+h*.41),a,font=f,fill=RED,anchor="mm");d.text((30+w/2+6,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
PL_=place()
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((760,580) if V else (560,425),Image.LANCZOS)
    y=360 if V else 50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+45;d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=105
    f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=68;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm")
    d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def draw(fr,part,t):
    G_=t if part=="A" else AL+IN+t;T.blit(fr,T.ov,0,0)
    if part=="A": T.blit(fr,PL_,10,10)
    if not(part=="C" and t<SC[0][2]): T.watermark(fr,G_)
    T.cards(fr,LA if part=="A" else LC,t)
    if part=="C":
        for s in ST: s.draw(fr,t)
        if t>=RT: i=ease((t-RT)/.35);T.blit(fr,RP,(W-RP.shape[1])//2-(1-i)*900,H-T.bh-RP.shape[0]-22,i)
def raw(s,f,t,mute):
    k,t0,t1=s[:3];u=min(1,max(0,(t-t0)/(t1-t0)))
    if k=="MAP": return ms.frame(t,t0,t1)
    if k=="AMB": return AMBS(t,t0,t1)
    if k=="HIST": return HIST(t,t0,t1)
    if k=="ROUND": return ROUND(t,t0,t1)
    a,b=s[4],s[5];return T.fit(f,*[a[i]+(b[i]-a[i])*u for i in range(3)],0) if not mute else cv2.addWeighted(T.fit(f,*[a[i]+(b[i]-a[i])*u for i in range(3)],0),.7,T.fit(f,*[a[i]+(b[i]-a[i])*u for i in range(3)],1),.3,0)
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        n=int(round(s[2]*FPS))-i;it=frames(f"raw/{s[0]}.mp4",s[3][0],n,s[3][1]) if s[0] in RAW else (None for _ in range(n))
        for j,f in enumerate(it):
            t=i/FPS;fr=raw(s,f,max(t,s[1]),part=="A")
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            keep=fr.copy() if j>=n-1 else None;draw(fr,part,t);sink(fr);i+=1
            if keep is not None: last=keep
        prev=last
if STILL:
    o=[]
    if STILL==[-1]: STILL=[(s[1]+s[2])/2 for s in SA]+[AL+IN+s[1]+(s[2]-s[1])*.62 for s in SC]+[AL+IN+END+1]
    for x in STILL:
        part,t=("A",x) if x<AL else ("C",x-AL-IN)
        if part=="C" and t>=END: o.append(EC);continue
        for s in(SA if part=="A" else SC):
            if s[1]<=t<s[2]: break
        f=list(frames(f"raw/{s[0]}.mp4",s[3][0]+(t-s[1])*s[3][1],1))[-1] if s[0] in RAW else None;fr=raw(s,f,t,part=="A");draw(fr,part,t);o.append(fr)
    k=4;r=[cv2.resize(x,(W//k,H//k),interpolation=cv2.INTER_AREA) for x in o];n=6 if V else 4
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st{FMT}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));sys.exit()
S=sfx();O=AL+IN
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
def audio():
    M=np.zeros((int(TOT*SR)+SR,2),np.float32)
    def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
    put(vs(0,10.8),0);put(fade(load("raw/628.mp4",3.45,6.5),.05,.5),0,.16);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL);put(vs(V0,C1),O);put(vs(C1,78.5),O+B(C1+1e-6))
    put(fade(load("raw/555.mp4",*b1,BITE_AF),.05,.1),O+J1)
    put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    b=bed(AL,.05);k=int(.3*SR);b[:k]*=np.linspace(0,1,k)[:,None];put(fade(b,.01,.3),0);put(fade(bed(TOT-O,.045),.4,.6),O);put(S["stamp"],0,.9)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
    for a,_,_ in LC: q=J1<=a<K1;put(S["whoosh"],O+a,.45 if q else 1);put(S["ding"],O+a+.28,.35 if q else .9)
    put(S["stamp"],O+.8,.8)
    for s in ST:
        put(S["whoosh"],O+s.times[0])
        for x in s.times[1:]: put(S["ding"],O+x,.6);put(S["stamp"],O+x,.6)
    for i in range(14): put(S["ding"],O+Y0+(Y1-Y0)*i/14,.10+.02*i)
    put(S["stamp"],O+Y1,1.4)
    for x in NT: put(S["stamp"],O+x,1.1);put(S["ding"],O+x,.6)
    put(S["whoosh"],O+B(61.9));put(S["whoosh"],O+B(62.8));put(S["stamp"],O+B(64.9),1.3)
    put(S["whoosh"],O+RT);put(S["ding"],O+RT+.28)
    M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix169.wav"],input=M.tobytes())
if __name__=="__main__" and not V:
    audio();print("TOT",round(TOT,2),"END",round(END,2),flush=True)
    if os.environ.get("AUD"): sys.exit()
    ENC=lambda o:subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p",o],stdin=subprocess.PIPE)
    e=ENC("vid.mp4");w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w)
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
    play(SC,"C",w)
    for _ in range(int(5.3*FPS)): w(EC)
    e.stdin.close();e.wait()
    subprocess.run("ffmpeg -v error -y -i vid.mp4 -i mix169.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart 1_YouTube_Long_Dhoraji_Putlu_16x9.mp4",shell=True);print("done")
