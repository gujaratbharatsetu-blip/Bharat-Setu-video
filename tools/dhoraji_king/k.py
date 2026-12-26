import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]]
import jb
def _logo(w):
    from PIL import Image as I,ImageFilter as Q
    l=I.open(jb.R+"assets/brand/bharat_setu_logo.png").convert("RGBA");l=l.crop(l.getbbox());l=l.resize((w,int(w*l.height/l.width)),I.LANCZOS);o=I.new("RGBA",(l.width+24,l.height+24));s=I.new("L",o.size);s.paste(l.getchannel("A"),(12,15));o.putalpha(s.filter(Q.GaussianBlur(6)).point(lambda v:int(v*.6)));o.alpha_composite(l,(12,12));return [jb.np.array(o)]
jb.santa=_logo
from gfx import *
V=MODE!="169";YT=MODE=="yt";T=Theme(V,"ધોરાજી, જિ. રાજકોટ");W,H=T.W,T.H;C=T.card
V0=9.55;AL,IN=9.2,4.3;CUT=38.42;BA,BB=8.80,20.90;J1=CUT-V0+.08;K1=J1+BB-BA+.08
v=lambda x:x-V0 if x<=CUT else K1+x-CUT-.12
END=v(82.05);QE=7.72;VE=(82.36,85.45) if YT else (7.86,9.15);EL=4.7 if YT else 3.1
TOT=QE+EL if V else AL+IN+END+5.3
U="/mnt/user-data/uploads/"
def P(n,k=1):
    from PIL import Image as I;q=I.open(n).convert("RGB");q=q.resize((int(q.width*k),int(q.height*k)),I.LANCZOS);return np.array(q)[...,::-1].copy()
FACE=P(U+"769802ca-image.webp",3);PO1=P(U+"f4cf4897-image.jpg",2);PO2=P(U+"80db5b4f-image.jpg",2)
FACE=cv2.addWeighted(FACE,1.6,cv2.GaussianBlur(FACE,(0,0),4),-.6,8)
LUTB=np.array([255*(i/255)**.68 for i in range(256)]).clip(0,255).astype(np.uint8);LUTA=np.array([255*(i/255)**.85 for i in range(256)]).astype(np.uint8)
def cam(f,cx,cy,z,mute,br):
    """crop around (cx,cy); may run past the bottom edge, where the cards sit"""
    h,w=f.shape[:2];ch=h/z;cw=ch*W/H
    if cw>w/z: cw=w/z;ch=cw*H/W
    x=np.clip(cx*w-cw/2,0,w-cw);y=max(0,cy*h-ch/2);k=W/cw;q=cv2.warpAffine(f,np.float32([[k,0,-x*k],[0,k,-y*k]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    q=cv2.addWeighted(q,1.6,cv2.GaussianBlur(q,(0,0),4),-.6,0);q=cv2.LUT(q,LUTB if br else LUTA)
    if mute: q=cv2.addWeighted(q,.65,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.35,-4)
    return q
def blurbg(im,a=.5):
    s=T.fit(im,.5,.4,1);return cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(s,(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),5),(W,H),interpolation=cv2.INTER_CUBIC),alpha=a)
def framed(im,h,ang):
    q=Image.fromarray(im[...,::-1]);q=q.resize((int(q.width*h/q.height),h),Image.LANCZOS);o=Image.new("RGBA",(q.width+80,h+80));s=Image.new("L",o.size);ImageDraw.Draw(s).rectangle((28,36,52+q.width,60+h),fill=170);o.putalpha(s.filter(ImageFilter.GaussianBlur(14)));ImageDraw.Draw(o).rectangle((30,30,50+q.width,50+h),fill="white");o.paste(q,(40,40));return np.array(o.rotate(ang,Image.BICUBIC,expand=True))
if not V: BGF=blurbg(FACE,.55);FP1=framed(PO1,690,2.5);FP2=framed(PO2,720,-2.5);FPF=framed(FACE,560,1.5)
def lab(t):
    f=F(38 if V else 32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LP,LG_,LD=lab("ફિલ્મનું પોસ્ટર"),lab("ગ્રાફિક્સ"),lab("ધોરાજી")
lerp=lambda a,b,u:[a[i]+(b[i]-a[i])*u for i in range(3)]
def posters(t,s):
    u=t-s[1];fr=BGF.copy();sh=12*u
    if s[3]!=1: a=FP2;i=ease((u-.12)/.4);T.blit(fr,a,(930 if s[3]==2 else 700)+sh,-4+(1-i)*220,i)
    if s[3]!=0: a=FP1;i=ease(u/.4);T.blit(fr,a,(190 if s[3]==2 else 560)-sh,6+(1-i)*220,i)
    return fr
# film strip: the disputed frame gets snipped out
FW,FH=430,330
def cell(kind):
    im=Image.new("RGB",(FW,FH+130),(26,26,32));d=ImageDraw.Draw(im)
    for x in range(20,FW,62):
        for y in(18,FH+82): d.rounded_rectangle((x,y,x+36,y+30),6,fill=(238,238,242))
    if kind: d.rectangle((10,65,FW-10,65+FH),fill=RED);d.text((FW/2,190),"વિવાદિત",font=F(74),fill="white",anchor="mm");d.text((FW/2,290),"દૃશ્ય",font=F(74),fill="white",anchor="mm")
    else: q=Image.fromarray(cv2.resize(FACE[:,120:1206],(FW-20,FH))[...,::-1]);im.paste(q,(10,65))
    return np.array(im.convert("RGBA"))
CE=[cell(0),cell(1)];SCI=np.array(emoji("✂️",250))
def strip(t,s):
    fr=np.full((H,W,3),(246,245,244),np.uint8)
    for q in range(-H,W,64): cv2.line(fr,(q,H),(q+H,0),(238,237,235),18,cv2.LINE_AA)
    u=t-s[1];S=v(55.35)-s[1];y=262;e=ease(u/.6);gap=FW*ease((u-S-.65)/.45);x0=W/2-FW/2-FW*2-(1-e)*900
    for i in range(5):
        x=x0+i*FW+(gap/2 if i<2 else -gap/2 if i>2 else 0)
        if i==2:
            if u<S: T.blit(fr,CE[1],x,y)
            else:
                g=u-S;a=Image.fromarray(CE[1]).rotate(-60*g,Image.BICUBIC,expand=True);T.blit(fr,np.array(a),W/2-a.width/2+80*g,y+1500*g*g)
        else: T.blit(fr,CE[0],x,y)
    if u<S+.5:
        i=ease((u-.5)/.9);sq=1-.25*abs(np.sin(max(0,u-.6)*9)) if u<S else .7;a=cv2.resize(SCI,None,fx=1,fy=sq);T.blit(fr,a,W/2-FW/2-a.shape[1]/2+ (430 if u>=S else 430*ease((u-S+.35)/.35)),-188+(1-0)*300*i,1-ease((u-S-.2)/.3))
    return fr
# --- cards made of steps
def steps(title,items,k,hot,w=1560):
    h=320;im,d,p=base(w,h);d.text((p+w/2,p+44),title,font=F(44,0),fill=GR,anchor="mm");n=len(items);cw=(w-20-20*n)/n
    for i,(e,a,b) in enumerate(items):
        if i>=k: continue
        x=p+20+i*(cw+20);z=i==hot;d.rounded_rectangle((x,p+84,x+cw,p+h-20),18,fill=RED if z else (240,240,243));q=emoji(e,80 if n<4 else 66);im.alpha_composite(q,(int(x+16),int(p+190-q.height/2)));c="white" if z else DK;tx=x+16+q.width+16;mw=x+cw-14-tx;g=F(58)
        while tl(a,g)>mw: g=F(g.size-2)
        r=F(42,0)
        while tl(b,r)>mw: r=F(r.size-2,0)
        d.text((tx,p+152),a,font=g,fill=c,anchor="lm");d.text((tx,p+228),b,font=r,fill=c,anchor="lm")
    return im
def versus(a,ea,b,eb,k):
    w,h=1300,300;im,d,p=base(w,h);f=F(60);m=p+w/2
    if k==2: d.rounded_rectangle((m,p,p+w,p+h),22,fill=RED);d.rectangle((m,p,m+30,p+h),fill=RED)
    else: d.line((m,p+40,m,p+h-40),fill=(214,215,220),width=4)
    e=emoji(ea,125);im.alpha_composite(e,(int(p+w/4-e.width/2),p+30));d.text((p+w/4,p+h-66),a,font=f,fill=DK,anchor="mm")
    if k==2: e=emoji(eb,125);im.alpha_composite(e,(int(p+w*3/4-e.width/2),p+30));d.text((p+w*3/4,p+h-66),b,font=f,fill="white",anchor="mm")
    d.ellipse((m-44,p+h/2-44,m+44,p+h/2+44),fill="white",outline=RED,width=5);d.text((m,p+h/2+4),"કે",font=F(44),fill=RED,anchor="mm");return im
LA=[(0,1.85,C("'KING' પગ નીચે!",[("ધોરાજીમાં ",0),("ભારે વિરોધ",1)])),(2.05,3.25,C("પડદા પર રાજા",[("શાહરૂખ ખાનની ",0),("નવી ફિલ્મ",1)])),(3.3,5.15,C("પોસ્ટરના ચીંથરાં!",[("અને ",0),("રસ્તા પર...",1)])),(5.35,AL+1,C("શાહરૂખે શું કર્યું?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
L=[];S_=[]
def K(a,b,*x): L.append((v(a),v(b),C(*x)))
if not V:
    K(9.65,11.35,"ધોરાજી",[("જિલ્લો ",0),("રાજકોટ",1)]);K(11.55,14.65,"વિરોધના નારા!",[("હાથમાં ",0),("'KING'નું પોસ્ટર",1)]);K(14.95,17.0,"બજરંગ દળ અને VHP",[("વિશ્વ હિન્દુ પરિષદ, ",0),("ધોરાજી",1)]);K(17.2,19.8,"ફિલ્મનો બહિષ્કાર!",[("સંગઠનોનું ",0),("એલાન",1)]);K(20.15,23.1,"પગ નીચે કચડાયું!",[("ફિલ્મનું ",0),("પોસ્ટર",1)]);K(23.4,24.55,"વાંધો શેનો છે?",[("ફિલ્મ ",0),("'KING'",1)])
    it=[("🎬","ફાઈટ દૃશ્ય","ફિલ્મ 'KING'નું"),("🛕","જગ્યા","દુર્ગાપૂજાનો પંડાલ"),("❗","આક્ષેપ","માતા દુર્ગાના સ્વરૂપનો ઉપયોગ")];S_.append(States(T,[steps("શું છે વિવાદ?",it,i,i-1) for i in(1,2,3)],[v(24.75),v(26.5),v(28.6)],v(34.2)))
    K(34.5,38.3,"આસ્થા મસાલો નથી!",[("સંગઠનોનું ",0),("કહેવું છે",1)]);L.append((J1+.2,J1+4.6,C("બજરંગ દળ, ધોરાજી",[("🎤 ".strip("🎤 ")+"બાઈટ: ",1),("સંગઠનના કાર્યકર",0)])));L.append((J1+7.2,J1+BB-BA-.05,C("સહન નહીં કરીએ!",[("બજરંગ દળની ",0),("ચીમકી",1)])))
    K(38.7,40.15,"વાત અહીં અટકી નથી",[("મામલો ",0),("કાનૂની નોટિસ સુધી",1)])
    it=[("⚖️","કાનૂની નોટિસ","એડવોકેટ અમિતા સચદેવા"),("✂️","દૃશ્ય હટાવો","અને સ્પષ્ટતા કરો"),("⏳","7 દિવસ","નોટિસની મુદત")];S_.append(States(T,[steps("ફિલ્મના નિર્માતાઓને નોટિસ, 25 ડિસેમ્બર 2026",it,i,i-1) for i in(1,2,3)],[v(40.4),v(45.2),v(49.1)],v(50.45)))
    K(50.8,52.2,"કોણ ઝૂક્યું?",[("હવે ",0),("જવાબ સાંભળો",1)]);K(55.35,56.15,"કાતર ચાલી!",[("બીજા જ ",0),("દિવસે",1)]);K(56.4,59.85,"દૃશ્ય હટાવી દીધું!",[("શાહરૂખ ખાનની ",0),("X પર જાહેરાત",1)]);K(60.15,64.15,"લાગણી દુભાવવી નથી",[("શાહરૂખ ખાન: ",1),("ફિલ્મ મનોરંજન માટે છે",0)])
    it=[("🎬","ફિલ્મ","બની ગઈ"),("✅","સેન્સર","પાસ થઈ"),("🎟️","થિયેટર","પહોંચી ગઈ"),("😲","હવે?","દૃશ્ય વાંધાજનક!")];S_.append(States(T,[steps("વાહ રે વ્યવસ્થા!",it,i,i-1 if i==4 else 9,1640) for i in(1,2,3,4)],[v(64.45),v(66.5),v(68.2),v(69.6)],v(71.95)))
    S_.append(States(T,[versus("ફિલ્મ બનાવનાર","🎬","સેન્સર બોર્ડ","📋",i) for i in(1,2)],[v(73.7),v(75.4)],v(77.95)));K(72.35,73.6,"ભૂલ કોની?",[("એક ",0),("ગંભીર પ્રશ્ન",1)]);K(78.1,82.0,"કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ શું?",1)])
    MapScene.PIN=(521,716);ms=MapScene(T)
E9=[(.43,.5,1.02)]
# (kind,t0,t1,clip start,speed,from,to,mute,brighten)
G1,G2=(((.565,.62,1.0),(.565,.70,1.15)) if V else ((.60,.70,1.1),(.60,.76,1.3)))
SA=[("C",0,1.95,18.95,.75 if V else 1,G1,G2,1,1),("F",1.95,3.3,(.48,.42,1.0),(.48,.42,1.15),1),("C",3.3,5.22,22.0,.65,(.50,.70,1.1),(.47,.72,1.35),1,1),("F",5.22,AL if not V else QE,(.48,.42,1.08),(.49,.38,1.5),0)]
SC=[] if V else [("MAP",0,v(11.4)),("C",v(11.4),v(14.75),.3,1,(.5,.5,1.0),(.46,.5,1.12),0,0),("C",v(14.75),v(17.0),4.2,1,(.55,.4,1.35),(.6,.4,1.45),0,0),("PO",v(17.0),v(19.95),2),("C",v(19.95),v(23.3),18.9,.95,(.60,.68,1.1),(.55,.74,1.3),0,1),("PO",v(23.3),v(24.65),0),("F",v(24.65),v(28.5),(.48,.55,1.0),(.48,.58,1.12),0),("PO",v(28.5),v(34.35),2),("C",v(34.35),J1,5.6,1,(.45,.5,1.0),(.45,.45,1.15),0,0),
("B",J1,J1+4.8,BA,1,(.5,.52,1.0),(.52,.5,1.08),0,0),("B",J1+4.8,J1+9,BA+4.8,1,(.52,.5,1.35),(.52,.5,1.42),0,0),("B",J1+9,v(38.55),BA+9,1,(.5,.52,1.0),(.52,.5,1.1),0,0),
("C",v(38.55),v(40.25),10.2,1,(.55,.5,1.05),(.55,.5,1.15),0,0),("F",v(40.25),v(45.05),(.48,.58,1.12),(.48,.55,1.0),0),("PO",v(45.05),v(50.65),1),("F",v(50.65),v(52.3),(.48,.42,1.1),(.49,.38,1.6),0),("STRIP",v(52.3),v(56.25)),("F",v(56.25),v(60.0),(.48,.42,1.0),(.48,.4,1.15),0),("PO",v(60.0),v(64.3),0),("C",v(64.3),v(68.2),11.6,1,(.6,.55,1.05),(.6,.6,1.15),0,0),("PO",v(68.2),v(72.15),2),("C",v(72.15),v(75.3),15.4,1,(.5,.55,1.0),(.52,.55,1.1),0,0),("F",v(75.3),v(78.0),(.48,.58,1.15),(.48,.55,1.0),0),("C",v(78.0),END+.02,6.0,.85,(.5,.5,1.12),(.5,.5,1.0),0,0)]
def plate():
    a,b="ધોરાજી","જિ. રાજકોટ";f,g=(F(150),F(54,0)) if V else (F(96),F(40,0));w=int(max(tl(a,f),tl(b,g)))+80;h=260 if V else 164;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=plate();HX,HY=(0,170) if V else (6,0)
from thumb import desk
_i=Image.new("RGBA",(1100,160));desk(ImageDraw.Draw(_i),6,6);RP=np.array(_i.crop(_i.getbbox()))
CAM={"C":"raw/p.mp4","B":"raw/b.mp4"}
def raw(s,f,t):
    k=s[0];u=(t-s[1])/(s[2]-s[1])
    if k=="MAP": return ms.frame(t,s[1],s[2])
    if k=="PO": return posters(t,s)
    if k=="STRIP": return strip(t,s)
    if k in CAM: return cam(f,*lerp(s[5],s[6],u),s[7],s[8])
    q=T.fit(FACE,*lerp(s[3],s[4],u*.6+.4*u*u));return cv2.convertScaleAbs(q,alpha=.85 if s[5] else 1)
def over(fr,part,t,s):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov,0,0);T.logo(fr,G);k=s[0]
    if k in("C","B","F"): T.watermark(fr,G)
    top=480 if V else 215
    if part=="A": T.blit(fr,HD,HX,HY)
    else: top=30
    if part=="C" and t>=v(79.3): i=ease((t-v(79.3))/.35);T.blit(fr,RP,30-(1-i)*900,30,i)
    elif k in CAM:
        if part=="C": T.blit(fr,LD,36,top)
    elif k!="MAP": T.blit(fr,LG_ if k=="STRIP" else LP,36,top)
    if V and t>=3.3: i=ease((t-3.3)/.35);T.blit(fr,RP,36-(1-i)*900,1030,i)
    T.cards(fr,LA if part=="A" else L,t)
    if part=="C":
        for q in S_: q.draw(fr,t)
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        n=int(round(s[2]*FPS))-i;c=s[0] in CAM;it=frames(CAM[s[0]],s[3],n,s[4]) if c else (None for _ in range(n))
        for j,f in enumerate(it):
            t=i/FPS;fr=raw(s,f,max(t,s[1]))
            if prev is not None and j<4: fr=cv2.addWeighted(fr,(j+1)/5,prev,1-(j+1)/5,0)
            if j>=n-1: last=fr.copy()
            over(fr,part,t,s);sink(fr);i+=1
        prev=last
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);l=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");l=l.crop(l.getbbox());l.thumbnail((560,440),Image.LANCZOS);y=50;e.paste(l,((W-l.width)//2,y),l);y+=l.height+50;d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=105
    f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm");y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=68;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
if V:
    src=open(R+"tools/dhoraji_kachro_bhag2/short.py").read();exec(src[src.index("def shape("):src.index("if YT: QC=")])
    if YT: QC=boxc(1000,170,40,530,"રાજા ઝૂક્યો કે નહીં?",96,RED,"white",24);PL=boxc(860,118,60,1212,"જવાબ અહીં છે, દબાવો!",66,"white",RED,59)
    else: QC=boxc(1000,170,40,530,"ધોરાજીનો પૂરો વિડિયો જુઓ",96,RED,"white",24);PL=boxc(960,124,60,1225,"YouTube પર: ભારત સેતુ ન્યૂઝ",66,"white",RED,59);BIO=boxc(760,96,160,1410,"લિંક અમારા બાયોમાં છે",54,DK,"white",20)
    exec(src[src.index("def tn():"):src.index("LG=T.ov")].replace("1_YouTube_Long_Thumbnail_Dhoraji_Kachro.jpg","1_YouTube_Long_Dhoraji_King_Thumbnail.jpg"))
    LG=T.ov.copy();LG[H-T.bh:]=0;BG=blurbg(FACE,.42)
    def endf(t):
        fr=BG.copy();T.blit(fr,LG,0,0);T.logo(fr,QE+t);T.blit(fr,HD,HX,HY);T.blit(fr,QC,0,500)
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
        s=[s for s in S if s[1]<=t<s[2]][0];f=list(frames(CAM[s[0]],s[3]+(t-s[1])*s[4],1))[0] if s[0] in CAM else None;fr=raw(s,f,t);over(fr,part,t,s);o.append(fr)
    n=6 if V else 4;r=[cv2.resize(x,(330,587) if V else (512,288),interpolation=cv2.INTER_AREA) for x in o]
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st_{MODE}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));sys.exit()
S=sfx();t_=np.arange(int(1.1*SR))/SR;S["boom"]=st2(np.sin(2*np.pi*(48*t_+14*np.exp(-t_*9)))*np.exp(-t_*4)*.42);M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
def hook():
    put(S["boom"],0)
    for i,(a,_,_) in enumerate(LA[1:]): put(S["whoosh"],a);put(S["boom" if i==2 else "stamp" if i==1 else "ding"],a+.2,.8)
if V: put(vs(0,7.72),0);put(vs(*VE),QE+.12);put(fade(bed(TOT,.05),.1,.3),0);hook();put(S["whoosh"],QE,.8);put(S["whoosh"],QE+.65,.6);put(S["ding"],QE+1.15,.9)
else:
    O=AL+IN;IR=R+"assets/brand/BharatSetu_RedIntro_16x9.mp4";put(vs(0,9.2),0);put(fade(bed(AL,.05),.1,.3),0);hook();put(load(IR),AL);put(vs(V0,CUT),O);put(fade(load(U+"40b182b9-1000311250.mp4",BA,BB,BITE_AF),.03,.08),O+J1);put(vs(38.54,82.1),O+v(38.54));put(fade(bed(TOT-O,.05),.4,.6),O);put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    for i,(a,_,_) in enumerate(L): put(S["whoosh"],O+a);put(S["stamp" if i in(4,8,11,12) else "boom" if i==10 else "ding"],O+a+.25,.9)
    for q in S_:
        put(S["whoosh"],O+q.times[0])
        for x in q.times[1:]: put(S["ding"],O+x,.45)
    put(S["stamp"],O+v(55.35),1.2);put(S["whoosh"],O+v(55.4));put(S["whoosh"],O+v(79.3),.7);put(S["stamp"],O+.75,.7)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{MODE}.wav"],input=M.tobytes())
if MODE=="169" and len(sys.argv)>9: sys.exit()
out={"169":"1_YouTube_Long_Dhoraji_King_16x9.mp4","yt":"2_YouTube_Short_Dhoraji_King_9x16.mp4","ig":"3_Instagram_Dhoraji_King_9x16.mp4"}[MODE]
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","4.4M" if not V else "8M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
if V:
    for q in range(int(EL*FPS)): w(endf(q/FPS))
else:
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
    for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
