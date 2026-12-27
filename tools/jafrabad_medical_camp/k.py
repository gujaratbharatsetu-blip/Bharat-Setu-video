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
V=MODE!="169";YT=MODE=="yt";T=Theme(V,"જાફરાબાદ, અમરેલી" if V else "જાફરાબાદ, જિલ્લો અમરેલી");W,H=T.W,T.H;C=T.card
AL,IN=8.4,4.3;B0,BE=11.86,70.56
v=lambda x:x-B0
END=v(BE);QE=6.98;VE=(8.43,11.5) if YT else (7.08,8.36);EL=4.45 if YT else 3.2;TOT=QE+EL if V else AL+IN+END+5.3
class Clip:
    def __init__(s,n): s.p,s.i,s.c=f"c{n}.mp4",-1,None
    def at(s,t):
        n=max(0,int(t*30+.01))
        if s.c is None or n<s.i or n>s.i+90: s.c=cv2.VideoCapture(s.p);s.c.set(cv2.CAP_PROP_POS_FRAMES,n);s.i=n-1
        while s.i<n:
            ok,f=s.c.read();s.i+=1
            if ok:s.f=f
        return s.f
CL={n:Clip(n) for n in range(1,13)}
PH={}
def mutef(q): return cv2.addWeighted(q,.72,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
bgr=lambda im:np.array(im.convert("RGB"))[...,::-1].copy()
def lab(t):
    f=F(38 if V else 32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LG_=lab("ગ્રાફિક્સ")
def head():
    a,b=("જાફરાબાદ","તા. જાફરાબાદ, જિ. અમરેલી");f,g=(F(142),F(50,0)) if V else (F(100),F(38,0));w=int(max(tl(a,f),tl(b,g)))+70;h=250 if V else 160;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head();HX,HY=(0,170) if V else (6,0);RP=np.array(rep(.95))
LA=[(0,1.55,C("6 નિષ્ણાત ડોક્ટર!",[("એક જ ",0),("દિવસે નહીં, એક જ જગ્યાએ" if 0 else "જગ્યાએ",1)])),(1.7,4.1,C("લેબ, ECG, દવાઓ!",[("બધું ",0),("સાથે",1)])),(4.25,5.6,C("એક જ જગ્યાએ!",[("જાફરાબાદમાં ",0),("મેડિકલ કેમ્પ",1)])),(5.8,QE if V else 6.95,C("બિલ કેટલું આવ્યું?",[("જવાબ ",0),("ચોંકાવશે!",1)])),(7.1,AL+1,C("જવાબ અંદર છે!",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
SA=[(6,5.2,1,0,1.6,(1.0,.70,.5) if V else (1.0,.5,.5)),(8,.6,1,1.6,3.0,(1.0,.56,.5) if V else (1.05,.5,.5)),(9,6.0,1,3.0,4.2,(1.0,.63,.5) if V else (1.0,.5,.5)),(5,1.0,1,4.2,5.7,(1.0,.42,.5) if V else (1.1,.42,.5)),(4,1.8,1,5.7,QE if V else AL,(1.0,.72,.5) if V else (1.0,.5,.5))]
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
    gfx.MapScene.PIN=(712,900);ms=MapScene(T)
    y=np.linspace(253,226,H)[:,None,None];GB=np.broadcast_to(y,(H,W,3)).astype(np.uint8).copy()
    def txt(s,f,c,bg=None):
        w=int(tl(s,f))+44;im=Image.new("RGBA",(w,int(f.size*1.7)));d=ImageDraw.Draw(im)
        if bg: d.rounded_rectangle((0,0,w-1,im.height-1),14,fill=bg)
        d.text((w/2,im.height/2+2),s,font=f,fill=c,anchor="mm");return np.array(im)
    def docs(rows):
        cw,rh,hh=590,124,78;w,h=3*cw+20,hh+2*rh+10;out=[]
        for k in range(len(rows)+1):
            im,d,p=base(w,h);d.rounded_rectangle((p,p,p+w,p+hh+20),22,fill=RED);d.rectangle((p,p+hh,p+w,p+hh+20),fill="white");d.text((p+w/2,p+hh/2+3),"6 નિષ્ણાત ડોક્ટર, એક જ સ્થળે",font=F(46),fill="white",anchor="mm")
            for i,(e,r_,n) in enumerate(rows[:k]):
                x,y=p+24+(i%3)*cw,p+hh+8+(i//3)*rh;hot=i==k-1;g=emoji(e,78);im.alpha_composite(g,(int(x+46-g.width/2),int(y+rh/2-g.height/2)));d.text((x+104,y+40),r_,font=fitf(r_,50,cw-130),fill=RED if hot else DK,anchor="lm");d.text((x+104,y+93),n,font=F(40,0),fill=GR,anchor="lm")
            out.append(im)
        return out
    def fitf(s,z,mw):
        while tl(s,F(z))>mw: z-=2
        return F(z)
    def tiles(it):
        w,h=1500,250;cw=w/3;out=[]
        for k in range(1,4):
            im,d,p=base(w,h)
            for i,(e,s) in enumerate(it):
                x=p+cw*(i+.5)
                if i: d.line((p+cw*i,p+36,p+cw*i,p+h-36),fill=(214,215,220),width=4)
                if i<k: g=emoji(e,112);im.alpha_composite(g,(int(x-g.width/2),p+22));d.text((x,p+h-56),s,font=F(60),fill=RED if i==k-1 else DK,anchor="mm")
                else: d.text((x,p+h/2),"?",font=F(110),fill=(214,215,220),anchor="mm")
            out.append(im)
        return out
    BW,BHH=1010,900
    def bill(k,z):
        im=shadowed(BW,BHH,30,8);d=ImageDraw.Draw(im);d.rectangle((30,30,30+BW,30+BHH),fill="white")
        for x in range(30,30+BW,40): d.polygon([(x,30+BHH),(x+20,30+BHH-20),(x+40,30+BHH)],fill=(232,232,236))
        d.rectangle((30,30,30+BW,140),fill=RED);d.text((30+BW/2,88),"કેમ્પનું બિલ",font=F(70),fill="white",anchor="mm")
        for i,s in enumerate(["ડોક્ટરની તપાસ","લેબોરેટરી","બ્લડ સુગર","ECG","દવાઓ (જરૂરિયાતમંદોને)"]):
            y=205+i*98;d.text((80,y),s,font=F(52,0),fill=DK,anchor="lm");d.line((80,y+49,BW-20,y+49),fill=(222,223,228),width=3)
            d.text((BW-20,y),("₹0" if z else "?") if i<k else "",font=F(58),fill=RED,anchor="rm")
        d.rectangle((60,700,BW,705),fill=DK);d.text((80,800),"કુલ બિલ",font=F(88),fill=DK,anchor="lm");d.text((BW-20,800),"₹0" if z else "₹ ?",font=F(150),fill=RED,anchor="rm");return np.array(im)
    BI=[bill(k,0) for k in range(6)];BZ=bill(5,1)
    _s=Image.new("RGBA",(900,300));_d=ImageDraw.Draw(_s);_d.rounded_rectangle((12,12,888,288),30,fill=(255,255,255,235),outline=RED,width=16);_d.text((450,156),"નિઃશુલ્ક!",font=F(170),fill=RED,anchor="mm");STP=np.array(_s.rotate(9,Image.BICUBIC,expand=True))
    Z1=txt("હવે આવીએ",F(84,0),DK);Z2=txt("બિલ પર!",F(170),RED);Z3=txt("કુલ બિલ...",F(128),DK);Z4=txt("શૂન્ય!",F(260),RED);Z5=txt("એક રૂપિયો પણ નહીં",F(70),DK)
    K(11.95,14.75,"રોગ પછી પકડાય",[("ખિસ્સું ",0),("પહેલાં!",1)]);K(15.0,16.2,"ખિસ્સું પહેલાં!",[("આજકાલનું ",0),("દવાખાનું",1)]);K(16.45,18.95,"અહીં ઊંધું થયું!",[("જાફરાબાદ, ",0),("જિ. અમરેલી",1)])
    K(19.4,22.05,"સ્વ. કરણભાઈ બારૈયા",[("ભગવાનભાઈ બારૈયાના પુત્ર" if 0 else "સ્મૃતિમાં ",0),("સેવાનું કામ",1)]);K(22.2,24.3,"મેડિકલ નિદાન કેમ્પ",[("સ્થળ: ",0),("જાફરાબાદ",1)])
    K(25.5,27.15,"જનસેવા ટ્રસ્ટ",[("આયોજક, ",0),("જાફરાબાદ",1)]);K(27.35,29.3,"સદ્વિચાર હોસ્પિટલ",[("આયોજક, ",0),("રાજુલા",1)]);K(29.55,33.2,"દર્દીઓ ઊમટ્યા!",[("શહેર અને ",0),("આસપાસનાં ગામડાંમાંથી",1)])
    K(39.95,41.95,"ડો. રમેશ મંજેઠિયા",[("ફિઝિયોથેરાપિસ્ટ ",0),("પણ હાજર",1)]);K(42.2,43.45,"બધા એક જ સ્થળે!",[("6 ડોક્ટર ",0),("+ ફિઝિયોથેરાપી",1)]);K(47.55,49.55,"દવાઓ પણ અહીં જ!",[("જરૂરિયાતમંદ ",0),("દર્દીઓને",1)])
    K(56.4,57.6,"ગંભીર પ્રશ્ન",[("હવે ",0),("જવાબ જોઈએ",1)]);K(65.35,66.4,"જવાબ કોણ આપશે?",[("આ સવાલ ",0),("ગંભીર છે",1)]);K(66.65,67.55,"કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ શું?",1)])
    S_=[States(T,docs([("🩺","જનરલ ફિઝિશિયન","ડો. મેહુલ પટેલ"),("👩","સ્ત્રીરોગ","ડો. સીસારા"),("👁️","આંખ","ડો. સુગત દેવમુરારી"),("🦷","દાંત","ડો. જાનકી પટેલ"),("👶","બાળરોગ","ડો. મનિષ સીસારા"),("🏥","જનરલ સર્જન","ડો. ધર્મેશ પરમાર")]),[v(x) for x in(33.4,33.5,34.65,35.45,36.0,36.6,37.5)],v(39.85)),States(T,tiles([("🔬","લેબોરેટરી"),("🩸","બ્લડ સુગર"),("💓","ECG")]),[v(43.65),v(44.5),v(45.45)],v(47.4)),States(T,two("ટ્રસ્ટ + હોસ્પિટલ: કરી બતાવ્યું","🤝","ગરીબ દર્દી: રોજ કેમ નહીં?","🏚️"),[v(58.05),v(61.4)],v(65.15))]
RT=[]
SC=[(12,.5,1,0,v(14.9),(1.0,.5,.5)),(10,1.0,1,v(14.9),v(16.3),(1.0,.5,.5)),("MAP",0,1,v(16.3),v(19.15)),(3,3.0,.75,v(19.15),v(22.1),(1.0,.5,.45)),(2,.2,1,v(22.1),v(24.45),(1.0,.5,.5)),(3,.4,1,v(24.45),v(27.2),(1.25,.45,.2)),(6,3.6,1,v(27.2),v(29.4),(1.0,.5,.5)),(4,2.2,1,v(29.4),v(31.4),(1.0,.5,.5)),(1,.5,1,v(31.4),v(33.35),(1.0,.5,.5)),
(5,.3,1,v(33.35),v(36.5),(1.0,.5,.35)),(7,1.3,1,v(36.5),v(39.9),(1.0,.5,.35)),(1,8.0,1,v(39.9),v(42.1),(1.0,.5,.5)),(6,6.0,1,v(42.1),v(43.55),(1.0,.5,.5)),(12,3.5,1,v(43.55),v(45.3),(1.0,.5,.4)),(8,1.0,1,v(45.3),v(47.4),(1.0,.5,.4)),(9,6.2,1,v(47.4),v(49.65),(1.0,.5,.5)),("BILL",0,1,v(49.65),v(56.2)),
(1,18.6,1,v(56.2),v(57.8),(1.0,.5,.5)),(11,1.2,1,v(57.8),v(61.3),(1.0,.5,.35)),(4,3.2,1,v(61.3),v(65.2),(1.0,.5,.35)),(7,4.4,1,v(65.2),v(66.55),(1.0,.5,.5)),(6,1.0,1,v(66.55),v(67.7),(1.0,.5,.5)),(5,3.6,1,v(67.7),END+.03,(1.0,.5,.5))]
def gscene(k,t,a,b,s):
    if k=="MAP": return ms.frame(t,a,b)
    u=t-a;fr=GB.copy();i=ease(u/.35);z=v(52.13)
    n=int(min(5,max(0,(u-.35)/.28)));T.blit(fr,BI[n] if t<z else BZ,90,40+(1-i)*200,i)
    def cen(im,y,x0,cx=1500): T.blit(fr,im,cx-im.shape[1]//2,y+(1-ease((t-x0)/.25))*40,ease((t-x0)/.25))
    if t<v(51.3): cen(Z1,330,v(49.8));cen(Z2,450,v(50.2))
    elif t<z: cen(Z3,430,v(51.33))
    else:
        cen(Z4,300,z)
        if t>=v(52.9): cen(Z5,690,v(53.1))
        x=v(54.87)
        if t>=x: e=ease((t-x)/.16);m=1+.9*(1-e);q=cv2.resize(STP,None,fx=m,fy=m) if m>1.01 else STP;T.blit(fr,q,600-q.shape[1]//2,480-q.shape[0]//2,e)
    return fr
def raw(s,t):
    k=s[0];u=max(0,t-s[3])
    if isinstance(k,str): 
        if k in PH: z,cx,cy=s[5];return T.fit(PH[k],cx,cy,z*(1+.07*u/(s[4]-s[3])),0)
        return gscene(k,t,s[3],s[4],s)
    f=CL[k].at(s[1]+u*s[2]);z,cx,cy=s[5];q=T.fit(f,cx,cy,z*(1+(.0 if k==2 else .05)*u/(s[4]-s[3])),0);return mutef(q) if s in SA else q
def over(fr,part,t,s):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if not isinstance(s[0],str) or s[0] in PH: T.watermark(fr,G)
    if part=="A":
        T.blit(fr,HD,HX,HY)
        if V and t>2.5: i=ease((t-2.5)/.35);T.blit(fr,RP,0-(1-i)*800,470,i)
    else:
        a=v(67.85)
        if t>=a: i=ease((t-a)/.35);T.blit(fr,RP,30-(1-i)*900,30,i)
        elif s[0]=="BILL": T.blit(fr,LG_,1160,940)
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
    if YT: QC=boxc(1000,170,40,530,"બિલ કેટલું આવ્યું?",96,RED,"white",24);PL=boxc(860,118,60,1212,"બિલનો આંકડો અહીં છે, દબાવો!",66,"white",RED,59)
    else: QC=boxc(1000,170,40,530,"જાફરાબાદનો પૂરો વીડિયો જુઓ",96,RED,"white",24);PL=boxc(960,124,60,1225,"YouTube પર: ભારત સેતુ ન્યૂઝ",66,"white",RED,59);BIO=boxc(760,96,160,1410,"લિંક અમારા બાયોમાં છે",54,DK,"white",20)
    exec(q[q.index("def tn():"):q.index("LG=T.ov")].replace("1_YouTube_Long_Thumbnail_Dhoraji_Kachro.jpg","1_YouTube_Long_Jafrabad_Medical_Camp_Thumbnail.jpg"))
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
    cv2.imwrite(f"st_{MODE}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));print(AL+IN,END,TOT);sys.exit()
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
mu=load(jb.R+"assets/music/lokdayro_instrumental_90s.mp3");mu=np.concatenate([mu[:int(74*SR)]]*2);mu*=.035/np.sqrt((mu**2).mean())
def bg(T): return fade(mu[:int(T*SR)],.2,.6)
if V: put(vs(0,6.95),0);put(vs(*VE),QE+.1);put(bg(TOT),0);hook();put(S["whoosh"],QE,.8);put(S["whoosh"],QE+.65,.6);put(S["ding"],QE+1.15,.9)
else:
    O=AL+IN;IR=jb.R+"assets/brand/BharatSetu_RedIntro_16x9.mp4";put(vs(0,8.36),0);put(bg(AL),0);hook();put(load(IR),AL);put(vs(B0,BE),O);put(bg(TOT-O),O);put(load(jb.R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    for i,(a,_,_) in enumerate(L): put(S["whoosh"],O+a,.8);put(S["stamp" if i in(2,12) else "ding"],O+a+.25,.8)
    for w_ in S_:
        for x in w_.times: put(S["whoosh"],O+x,.7);put(S["ding"],O+x+.1,.45)
    for x,n in((52.13,"boom"),(54.87,"stamp")): put(S[n],O+v(x),1.)
    for i in range(5): put(S["ding"],O+v(50.0)+i*.28,.35)
    for x in(16.3,49.65,67.85): put(S["whoosh"],O+v(x),.7)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{MODE}.wav"],input=M.tobytes())
out={"169":"1_YouTube_Long_Jafrabad_Medical_Camp_16x9.mp4","yt":"2_YouTube_Short_Jafrabad_Medical_Camp_9x16.mp4","ig":"3_Instagram_Jafrabad_Medical_Camp_9x16.mp4"}[MODE]
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","3.6M" if not V else "8M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
if V:
    for q in range(int(EL*FPS)): w(endf(q/FPS))
else:
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
    for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
