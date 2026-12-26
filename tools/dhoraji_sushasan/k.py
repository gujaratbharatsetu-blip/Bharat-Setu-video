import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]]
import jb,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
def logo0(w):
    l=Image.open(jb.R+"assets/brand/bharat_setu_logo.png").convert("RGBA");l=l.crop(l.getbbox());w=int(w*.80);l=l.resize((w,int(l.height*w/l.width)),Image.LANCZOS)
    im=Image.new("RGBA",(l.width+30,l.height+30));s=Image.new("RGBA",im.size);s.paste((0,0,0,150),(15,18),l.getchannel("A"));im=s.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l,(15,15));return [np.array(im)]
jb.santa=logo0
from gfx import *
import gfx
from repcard import rep
V=MODE!="169";YT=MODE=="yt";T=Theme(V,"ધોરાજી, રાજકોટ" if V else "ધોરાજી, જિ. રાજકોટ");W,H=T.W,T.H;C=T.card
AL,IN=7.72,4.3;B0,BC,B2=11.8,27.36,27.58;BS=(20.95,35.12);BL=BS[1]-BS[0]
BT=BC-B0+.1;O2=BT+BL+.1-B2;END=69.62+O2
v=lambda x:x-B0 if x<=BC else x+O2
QE=6.3;VE=(7.78,11.5) if YT else (6.45,7.72);EL=4.1 if YT else 3.2;TOT=QE+EL if V else AL+IN+END+5.3
class Clip:
    def __init__(s,n): s.p,s.i,s.c=f"c{n}.mp4",-1,None
    def at(s,t):
        n=max(0,int(t*30+.01))
        if s.c is None or n<s.i or n>s.i+90: s.c=cv2.VideoCapture(s.p);s.c.set(cv2.CAP_PROP_POS_FRAMES,n);s.i=n-1
        while s.i<n:
            ok,f=s.c.read();s.i+=1
            if ok:s.f=f
        return s.f
CL={n:Clip(n) for n in(323,324,325,326,328,329,331,333)}
def mutef(q): return cv2.addWeighted(q,.72,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
bgr=lambda im:np.array(im.convert("RGB"))[...,::-1].copy()
def lab(t):
    f=F(38 if V else 32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LG_=lab("ગ્રાફિક્સ")
def head():
    a,b=("ધોરાજી","જિલ્લો રાજકોટ");f,g=(F(165),F(54,0)) if V else (F(100),F(38,0));w=int(max(tl(a,f),tl(b,g)))+70;h=250 if V else 160;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head();HX,HY=(0,170) if V else (6,0);RP=np.array(rep(.95))
LA=[(0,2.15,C("સુશાસન દિવસ!",[("ધોરાજી શહેર ",0),("ભાજપ કાર્યાલય",1)])),(2.3,3.95,C("ફૂલ ચડ્યાં...",[("હાથ ",0),("જોડાયા",1)])),(4.15,QE if V else 6.35,C("સુશાસન એટલે શું?",[("ખરેખર ",1),("જવાબ ખબર છે?",0)])),(6.5,AL+1,C("જવાબ અંદર છે!",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
# clip,start,speed,t0,t1,(zoom,cx,cy)
SA=[(331,.2,.9,0,2.2,(1.0,.44,.45)),(328,.2,1,2.2,4.1,(1.12,.46,.5)),(331,4.2,1,4.1,QE,(1.0,.48,.5)) if V else (333,.3,1,4.1,6.4,(1.0,.5,.45))]+([] if V else [(324,4.5,1,6.4,AL,(1.05,.55,.5))])
L=[];S_=[]
def K(a,b,*x): L.append((v(a),v(b),C(*x)))
def two(l,le,r,re):
    w,h=1300,290;out=[]
    for k in(1,2):
        im,d,p=base(w,h);m=p+w/2;f=F(60)
        while max(tl(l,f),tl(r,f))>w/2-60: f=F(f.size-2)
        if k==2: d.rounded_rectangle((m,p,p+w,p+h),22,fill=RED);d.rectangle((m,p,m+30,p+h),fill=RED)
        else: d.line((m,p+40,m,p+h-40),fill=(214,215,220),width=4)
        e=emoji(le,130);im.alpha_composite(e,(int(p+w/4-e.width/2),p+26));d.text((p+w/4,p+h-62),l,font=f,fill=DK,anchor="mm")
        if k==2: e=emoji(re,130);im.alpha_composite(e,(int(p+w*3/4-e.width/2),p+26));d.text((p+w*3/4,p+h-62),r,font=f,fill="white",anchor="mm")
        else: d.text((p+w*3/4,p+h/2),"?",font=F(120),fill=(214,215,220),anchor="mm")
        out.append(im)
    return out
if not V:
    gfx.MapScene.PIN=(521,716);ms=MapScene(T)
    y=np.linspace(253,228,H)[:,None,None];GB=np.broadcast_to(y,(H,W,3)).astype(np.uint8).copy()
    A0=Image.open("atal.png").convert("RGB")
    def port(h,ang=0):
        p=A0.resize((int(A0.width*h/A0.height),h),Image.LANCZOS);im=shadowed(p.width+16,h+16,40,8,150,18);im.paste("white",(40,40,56+p.width,56+h));im.paste(p,(48,48));return np.array(im.rotate(ang,Image.BICUBIC,expand=True))
    P1=port(830,1.5);P2=port(760,1.2)
    def txt(s,f,c):
        w=int(tl(s,f))+30;im=Image.new("RGBA",(w,int(f.size*1.7)));ImageDraw.Draw(im).text((15,im.height/2),s,font=f,fill=c,anchor="lm");return np.array(im)
    AT=[txt("ભારત રત્ન",F(64),GR),txt("અટલ બિહારી",F(150),RED),txt("વાજપેયી",F(150),RED),txt("પૂર્વ વડાપ્રધાન",F(70,0),DK)]
    def row(e,a,b):
        w,h=1080,200;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,210,30+h),22,fill=RED);d.rectangle((180,30,210,30+h),fill=RED);x=emoji(e,110);im.alpha_composite(x,(int(120-x.width/2),int(130-x.height/2)));f=F(80)
        while tl(a,f)>w-240: f=F(f.size-2)
        d.text((245,30+h*.37),a,font=f,fill=DK,anchor="lm");d.text((245,30+h*.79),b,font=F(42,0),fill=RED,anchor="lm");return np.array(im)
    RW=[row("🔍","પારદર્શક વહીવટ","કામ ખુલ્લું, હિસાબ ખુલ્લો"),row("✍️","જવાબદાર અધિકારી","સવાલ પૂછો, જવાબ મળે"),row("🏠","છેવાડાના માનવી સુધી","સરકારી યોજનાનો લાભ")];RT=[v(46.85),v(48.15),v(49.65)]
    TT=txt("સુશાસન એટલે શું?",F(92),RED)
    CH=emoji("🪑",330);CR=np.array(emoji("👑",150));MN=emoji("🙋‍♂️",420) 
    K(11.95,13.4,"ધોરાજી",[("જિલ્લો ",0),("રાજકોટ",1)]);K(13.85,15.7,"શહેર ભાજપ કાર્યાલય",[("શ્રી ",0),("કમલમ્",1)]);K(15.85,18.6,"અટલજીની જન્મજયંતિ",[("ભારત ",0),("રત્ન",1)]);K(18.85,20.8,"સુશાસન દિવસ",[("25 ",1),("ડિસેમ્બર",0)])
    K(21.0,23.95,"આગેવાનો, બહેનો, કાર્યકરો",[("સૌ ",0),("હાજર",1)]);K(24.2,27.3,"પુષ્પાંજલિ",[("એક પછી ",0),("એક",1)])
    L.append((BT+.3,BT+4.4,C("ધોરાજી આગેવાન",[("બાઈટ: ",1),("શહેર ભાજપ કાર્યાલય",0)])));L.append((BT+4.75,BT+8.7,C("દરેક મોરચાના આગેવાનો",[("ઉપસ્થિત ",0),("રહ્યા",1)])));L.append((BT+8.9,BT+BL-.05,C("અટલજીને પુષ્પાંજલિ",[("કાર્યક્રમ ",0),("યોજાયો",1)])))
    K(32.6,35.3,"સંસદમાં બોલે...",[("તો આખો દેશ ",0),("સાંભળે",1)]);K(35.5,39.6,"સામાન્ય માણસ, કાયમ!",[("વડાપ્રધાન બન્યા ",0),("પછી પણ",1)])
    K(40.6,43.55,"માણસ જ ભુલાઈ જાય!",[("ખુરશી ",1),("મળે એટલે",0)]);K(43.7,44.95,"હવે જવાબ",[("સવાલનો ",0),("જવાબ",1)])
    K(57.7,59.4,"ગંભીર સવાલ",[("હવે ",0),("તમને",1)]);K(64.75,65.8,"કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ શું?",1)])
    S_=[States(T,two("ફૂલ ચડાવવાં સહેલાં","💐","રસ્તે ચાલવું અઘરું","🛣️"),[v(53.1),v(55.2)],v(57.55)),States(T,two("તમારા ઘર સુધી?","🏠","દીવાલ પર જ?","🖼️"),[v(59.5),v(62.2)],v(64.6))]
SC=[("MAP",0,1,0,v(13.7)),(323,.3,1,v(13.7),v(15.8),(1.0,.5,.5)),(333,.2,1,v(15.8),v(18.7),(1.05,.5,.42)),(324,.2,1,v(18.7),v(20.85),(1.0,.5,.5)),(326,3.0,1,v(20.85),v(24.05),(1.05,.5,.5)),(331,.1,1,v(24.05),BT,(1.0,.48,.5)),(329,BS[0],1,BT,BT+BL,(1.0,.5,.5)),
("ATAL",0,1,BT+BL,v(32.45)),(333,2.5,1,v(32.45),v(35.35),(1.12,.48,.36)),(331,7.0,1,v(35.35),v(39.55),(1.15,.46,.5)),("CHAIR",0,1,v(39.55),v(43.45)),(324,4.0,1,v(43.45),v(44.98),(1.12,.55,.55)),("GOV",0,1,v(44.98),v(52.9)),(328,.1,1,v(52.9),v(55.05),(1.2,.45,.5)),(325,7.0,1,v(55.05),v(57.5),(1.12,.6,.5)),(324,.3,1,v(57.5),v(61.95),(1.1,.55,.52)),(323,1.0,1,v(61.95),v(65.75),(1.05,.5,.45)),(326,.2,1,v(65.75),END+.03,(1.0,.5,.5))]
def gscene(k,t,a,b):
    if k=="MAP": return ms.frame(t,a,b)
    fr=GB.copy();u=t-a
    if k=="ATAL":
        i=ease(u/.5);T.blit(fr,P1,190-(1-i)*300,60+4*np.sin(u*1.4),i);y=250
        for j,x in enumerate(AT): q=ease((u-.25-j*.18)/.35);T.blit(fr,x,960+(1-q)*160,y,q);y+=[105,190,215,0][j]
    elif k=="GOV":
        i=ease(u/.5);T.blit(fr,P2,60,150,i);T.blit(fr,TT,720,70+(1-i)*40,i)
        for j,(x,r) in enumerate(zip(RW,RT)): q=ease((t-r)/.35);T.blit(fr,x,690+(1-q)*500,215+j*235,q)
    else:
        s=1+.55*ease(u/2.6);c=CH.resize((int(CH.width*s),int(CH.height*s)),Image.BILINEAR);T.blit(fr,np.array(c),620-c.width//2,720-c.height)
        if u>.5: T.blit(fr,CR,545,720-c.height-130+8*np.sin(u*5),ease((u-.5)/.3))
        z=1-.72*min(1,max(0,(u-1.0)/2.0));m=MN.resize((int(MN.width*z),int(MN.height*z)),Image.BILINEAR);T.blit(fr,np.array(m),1290-m.width//2,720-m.height)
        cv2.line(fr,(330,724),(1560,724),(190,190,195),5,cv2.LINE_AA)
    return fr
def raw(s,t):
    k=s[0];u=max(0,t-s[3])
    if isinstance(k,str): return gscene(k,t,s[3],s[4])
    f=CL[k].at(s[1]+u*s[2]);z,cx,cy=s[5];q=T.fit(f,cx,cy,z*(1+(.0 if k==329 else .05)*u/(s[4]-s[3])),0);return mutef(q) if s in SA else q
def over(fr,part,t,s):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if not isinstance(s[0],str): T.watermark(fr,G)
    if part=="A": T.blit(fr,HD,HX,HY)
    else:
        a=v(65.9)
        if t>=a: i=ease((t-a)/.35);T.blit(fr,RP,30-(1-i)*900,30,i)
        elif s[0] in("ATAL","GOV","CHAIR"): T.blit(fr,LG_,36,30)
    T.cards(fr,LA if part=="A" else L,t)
    if part=="C":
        for q in S_: q.draw(fr,t)
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        n=int(round(s[4]*FPS))-i
        for j in range(n):
            t=i/FPS;fr=raw(s,max(t,s[3]))
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j>=n-1: last=fr.copy()
            over(fr,part,t,s);sink(fr);i+=1
        prev=last
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);l=Image.open(jb.R+"assets/brand/bharat_setu_logo.png").convert("RGBA");l=l.crop(l.getbbox());l.thumbnail((560,420),Image.LANCZOS);y=60;e.paste(l,((W-l.width)//2,y),l);y+=l.height+60;d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=105
    f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm");y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=68;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return bgr(e)
if V:
    q=open("short_base.py").read();exec(q[q.index("def shape("):q.index("if YT: QC=")])
    if YT: QC=boxc(1000,170,40,530,"સુશાસન એટલે ખરેખર શું?",96,RED,"white",24);PL=boxc(860,118,60,1212,"સાચો અર્થ અહીં, દબાવો!",66,"white",RED,59)
    else: QC=boxc(1000,170,40,530,"ધોરાજીનો પૂરો વીડિયો જુઓ",96,RED,"white",24);PL=boxc(960,124,60,1225,"YouTube પર: ભારત સેતુ ન્યૂઝ",66,"white",RED,59);BIO=boxc(760,96,160,1410,"લિંક અમારા બાયોમાં છે",54,DK,"white",20)
    exec(q[q.index("def tn():"):q.index("LG=T.ov")].replace("1_YouTube_Long_Thumbnail_Dhoraji_Kachro.jpg","1_YouTube_Long_Dhoraji_Sushasan_Thumbnail.jpg"))
    LG=T.ov.copy();LG[H-T.bh:]=0;_f=raw(SA[0],1.);BG=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(_f,(135,240),interpolation=cv2.INTER_AREA),(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.42)
    def endf(t):
        fr=BG.copy();T.logo(fr,QE+t);T.blit(fr,HD,HX,HY);T.blit(fr,QC,0,500)
        if not YT: T.blit(fr,BIO,0,1380,ease((t-.6)/.3))
        i=ease(t/.35);T.blit(fr,TN,0,680+(1-i)*140,i);r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,540-r.shape[1]//2,957-r.shape[0]//2,ease((t-.25)/.25));j=ease((t-.35)/.3);T.blit(fr,PL,0,(1182 if YT else 1195)+(1-j)*50,j)
        if YT and t>.65: arrow(fr,ease((t-.65)/.5),0 if t<1.15 else 13*np.sin((t-1.15)*2*np.pi*1.5))
        return fr
if ST:
    o=[]
    for x in ST:
        if V and x>=QE: o.append(endf(x-QE));continue
        part,t=("A",x) if x<AL else ("C",x-AL-IN);S=SA if part=="A" else SC
        if part=="C" and t>=END: o.append(endcard());continue
        s=[s for s in S if s[3]<=t<s[4]][0];fr=raw(s,t);over(fr,part,t,s);o.append(fr)
    n=5 if V else 4;r=[cv2.resize(x,(390,693) if V else (640,360),interpolation=cv2.INTER_AREA) for x in o]
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st_{MODE}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));print(AL+IN,BT,BL,END,TOT);sys.exit()
S=sfx();t_=np.arange(int(1.1*SR))/SR;S["boom"]=st2(np.sin(2*np.pi*(48*t_+14*np.exp(-t_*9)))*np.exp(-t_*4)*.42);M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
def hook():
    put(S["boom"],0)
    for i,(a,_,_) in enumerate(LA[1:]):
        if V and a>QE: continue
        put(S["whoosh"],a);put(S["boom" if i==1 else "ding"],a+.2,.8)
if V: put(vs(0,6.3),0);put(vs(*VE),QE+.05);put(fade(bed(TOT,.05),.1,.3),0);hook();put(S["whoosh"],QE,.8);put(S["whoosh"],QE+.65,.6);put(S["ding"],QE+1.15,.9)
else:
    O=AL+IN;IR=jb.R+"assets/brand/BharatSetu_RedIntro_16x9.mp4";put(vs(0,7.7),0);put(fade(bed(AL,.05),.1,.3),0);hook();put(load(IR),AL);put(vs(B0,BC),O);put(fade(load("c329.mp4",*BS,"highpass=f=100,afftdn=nr=8:nf=-38,equalizer=f=3000:t=q:w=1.0:g=2,acompressor=threshold=-22dB:ratio=3:attack=8:release=150:makeup=2,loudnorm=I=-16:TP=-1.5"),.03,.06),O+BT);put(vs(B2,69.6),O+v(B2));put(fade(bed(TOT-O,.05),.4,.6),O);put(load(jb.R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    for i,(a,_,_) in enumerate(L): put(S["whoosh"],O+a,.8);put(S["stamp" if i in(3,11,13) else "ding"],O+a+.25,.8)
    for q in S_:
        for x in q.times: put(S["whoosh"],O+x,.7);put(S["ding"],O+x+.1,.45)
    for x in RT: put(S["whoosh"],O+x,.7);put(S["stamp"],O+x+.2,.8)
    for x in(BT+BL,v(39.55),v(44.98),v(65.9)): put(S["whoosh"],O+x,.7)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{MODE}.wav"],input=M.tobytes())
out={"169":"1_YouTube_Long_Dhoraji_Sushasan_16x9.mp4","yt":"2_YouTube_Short_Dhoraji_Sushasan_9x16.mp4","ig":"3_Instagram_Dhoraji_Sushasan_9x16.mp4"}[MODE]
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","3.6M" if not V else "8M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
if V:
    for q in range(int(EL*FPS)): w(endf(q/FPS))
else:
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
    for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
