import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]]
import jb,gfx,numpy as np,cv2,subprocess
from PIL import Image,ImageDraw,ImageFilter
def logo0(w):
    l=Image.open(jb.R+"assets/brand/bharat_setu_logo.png").convert("RGBA");l=l.crop(l.getbbox());w=int(w*.80);l=l.resize((w,int(l.height*w/l.width)),Image.LANCZOS)
    im=Image.new("RGBA",(l.width+30,l.height+30));s=Image.new("RGBA",im.size);s.paste((0,0,0,150),(15,18),l.getchannel("A"));im=s.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l,(15,15));return [np.array(im)]
jb.santa=logo0
from gfx import *
V=MODE!="169";YT=MODE=="yt";T=Theme(V,"વાંકીયા, જિ. અમરેલી" if V else "વાંકીયા, તા. અમરેલી, જિ. અમરેલી");W,H=T.W,T.H;C=T.card
IN=4.3;P1=(15.55,57.45);P2=(57.55,84.6);P3=(84.72,106.527);BA=(46.2,60.2);BB=(83.3,103.87)
O1=0;TA=P1[1]-P1[0]+.12;O2=TA+BA[1]-BA[0]+.12;TB=O2+P2[1]-P2[0]+.12;O3=TB+BB[1]-BB[0]+.12;END=O3+P3[1]-P3[0]+.35
def v(x): return x-P1[0] if x<=P1[1] else O2+x-P2[0] if x<=P2[1] else O3+x-P3[0]
AL=10.95
QE=6.55 if YT else 9.5;EL=4.55 if YT else 3.2;TOT=QE+EL if V else AL+IN+END+5.3
U="/mnt/user-data/uploads/";SR_={"99":"17e65180-1000312099","100":"6d836c05-1000312100","101":"ef55c7e4-1000312101","102":"04b8ced9-1000312102","103":"21f93923-1000312103"}
class Clip:
    def __init__(s,p): s.p,s.i,s.c=p,-1,None
    def at(s,t):
        n=max(0,int(t*30+.01))
        if s.c is None or n<s.i or n>s.i+60: s.c=cv2.VideoCapture(s.p);s.c.set(cv2.CAP_PROP_POS_FRAMES,n);s.i=n-1
        while s.i<n:
            ok,f=s.c.read();s.i+=1
            if ok:s.f=f
        return s.f
CL={}
def grab(k,t,slot=0):
    q=(k,slot)
    if q not in CL: CL[q]=Clip(U+SR_[k]+".mp4")
    return CL[q].at(t)
def mutef(q): return cv2.addWeighted(q,.65,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.35,-4)
def sharp(q): return cv2.addWeighted(q,1.4,cv2.GaussianBlur(q,(0,0),3),-.4,4)
def win(im,w,h,cx,cy,z):
    fh,fw=im.shape[:2];cw=fw/z;ch=cw*h/w
    if ch>fh/z: ch=fh/z;cw=ch*w/h
    x=np.clip(cx*fw-cw/2,0,fw-cw);y=np.clip(cy*fh-ch/2,0,fh-ch);k=w/cw
    return cv2.warpAffine(im,np.float32([[k,0,-x*k],[0,k,-y*k]]),(w,h),flags=cv2.INTER_CUBIC if k>1 else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
def sh(p,w,h,u,slot=0):
    k,t0,cx,cy,z=p[:5];return sharp(win(grab(k,t0+u*(p[5] if len(p)>5 else 1),slot),w,h,cx,cy,z+.012*u))
def shot(s,u,mute=0):
    """s: list of 1 or 2 shots (clip,start,cx,cy,zoom)"""
    if V: q=sh(s[0],W,H,u)
    elif len(s)==2:
        h=H-T.bh;q=np.full((H,W,3),255,np.uint8);q[:h,:955]=sh(s[0],955,h,u);q[:h,965:]=sh(s[1],955,h,u,1)
    else:
        f=grab(s[0][0],s[0][1]+u*(s[0][5] if len(s[0])>5 else 1));b=cv2.GaussianBlur(cv2.resize(f[int(f.shape[0]*.3):int(f.shape[0]*.62)],(240,135),interpolation=cv2.INTER_AREA),(0,0),7);q=cv2.convertScaleAbs(cv2.resize(b,(W,H),interpolation=cv2.INTER_CUBIC),alpha=.6)
        w,h=1080,H-T.bh;x=(W-w)//2;q[:h,x-8:x+w+8]=255;q[:h,x:x+w]=sh(s[0],w,h,u)
    return mutef(q) if mute else q
bgr=lambda im:np.array(im.convert("RGB"))[...,::-1].copy()
def lab(t):
    f=F(38 if V else 32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LV,LS,LB=lab("સ્થળ પરનો વીડિયો"),lab("સ્રોત: ગુજરાત સમાચાર"),lab("સરપંચનો આક્ષેપ")
def head():
    a,b=("વાંકીયા","તા. અમરેલી, જિ. અમરેલી");f,g=(F(138),F(44,0)) if V else (F(100),F(36,0));w=int(max(tl(a,f),tl(b,g)))+70;h=250 if V else 164;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head();HX,HY=(0,170) if V else (6,0)
def src():
    f,g,k=F(40,0),F(44),F(34,0);a="સરપંચનો વીડિયો";b="વાંકીયા, અમરેલી";w1=tl("સ્રોત",f)+46;w=int(w1+tl(a,g)+60);im=Image.new("RGBA",(w+6,130));d=ImageDraw.Draw(im);d.rounded_rectangle((2,2,w,126),14,fill="white",outline=(200,200,206),width=3);d.rounded_rectangle((2,2,w1,126),14,fill=RED);d.text((w1/2,66),"સ્રોત",font=f,fill="white",anchor="mm");m=(w1+w)/2;d.text((m,44),a,font=g,fill=DK,anchor="mm");d.text((m,96),b,font=k,fill=RED,anchor="mm");return np.array(im)
RP=src()
def panels(items,mid=None,cross=False,red=None):
    """row card: items appear one by one. items=[(emoji,text)]"""
    n=len(items);w,h=1300,300;out=[];cw=w/n
    f=F(62)
    while max(tl(t,f) for _,t in items)>cw-60: f=F(f.size-2)
    for k in range(1,n+1):
        im,d,p=base(w,h)
        for i in range(n):
            x=p+cw*i
            if i<k and red==i:
                d.rounded_rectangle((x,p,x+cw,p+h),22,fill=RED)
                if i<n-1: d.rectangle((x+cw-30,p,x+cw,p+h),fill=RED)
                if i: d.rectangle((x,p,x+30,p+h),fill=RED)
            elif i: d.line((x,p+40,x,p+h-40),fill=(214,215,220),width=4)
        for i,(e,t) in enumerate(items[:k]):
            c=p+cw*(i+.5);e=emoji(e,135);im.alpha_composite(e,(int(c-e.width/2),p+26));d.text((c,p+h-66),t,font=f,fill="white" if red==i else DK,anchor="mm")
            if cross: d.line((c-85,p+165,c+85,p+30),fill="white",width=24);d.line((c-85,p+165,c+85,p+30),fill=RED,width=14)
        if mid: m=p+w/2;d.ellipse((m-46,p+h/2-46,m+46,p+h/2+46),fill="white",outline=RED,width=5);d.text((m,p+h/2+4),mid,font=F(40),fill=RED,anchor="mm")
        out.append(im)
    return out
L=[];S_=[]
def K(a,b,t,*seg): L.append((v(a),v(b),C(t,list(seg))))
def KB(a,b,t,*seg): L.append((a,b,C(t,list(seg))))
if V:
    c1=C("એક મોબાઈલે કર્યું!",[("આખું તંત્ર ",0),("ન કરી શક્યું",1)]);c2=C("ગાડી શા માટે?",[("ખાણ ખનીજની ગાડી ",1),("ગામમાં",0)]);c3=C("ચોંકાવનારો આક્ષેપ!",[("વાંકીયાનાં ",0),("મહિલા સરપંચ",1)])
    if YT: LA=[(0,4.25,c1),(4.4,QE,c3)];SA=[(0,2.1,[("101",10.0,.5,.5,1.0)]),(2.1,4.3,[("102",44.6,.5,.5,1.12)]),(4.3,QE,[("103",82.2,.5,.5,1.12)])];VA=[(0,4.33,0),(7.3,9.42,4.36)];VE=(11.0,15.3)
    else: LA=[(0,4.25,c1),(4.4,7.15,c2),(7.3,QE,c3)];SA=[(0,2.1,[("101",10.0,.5,.5,1.0)]),(2.1,4.3,[("102",44.6,.5,.5,1.12)]),(4.3,7.2,[("101",17.9,.5,.5,1.0,.5)]),(7.2,QE,[("103",82.2,.5,.5,1.12)])];VA=[(0,9.42,0)];VE=(9.48,10.85)
else:
    LA=[(0,4.25,C("એક મોબાઈલે કરી બતાવ્યું!",[("આખું તંત્ર ",0),("ન કરી શક્યું",1)])),(4.4,7.15,C("ગાડી શા માટે આવે છે?",[("ખાણ ખનીજની ગાડી ",1),("ગામમાં",0)])),(7.3,9.4,C("ચોંકાવનારો આક્ષેપ!",[("વાંકીયાનાં ",0),("મહિલા સરપંચ",1)])),(9.5,AL+1,C("જુઓ પૂરો અહેવાલ",[("જવાબ ",0),("આ જ વીડિયોમાં",1)]))]
    SA=[(0,2.1,[("101",10.0,.5,.58,1.0),("101",3.0,.5,.40,1.0)]),(2.1,4.3,[("102",44.6,.5,.52,1.0),("102",12.2,.5,.42,1.0)]),(4.3,7.2,[("101",17.9,.5,.5,1.0,.5),("101",26.9,.5,.42,1.0,.7)]),(7.2,AL,[("103",80.6,.5,.52,1.0)])];VA=[(0,10.85,0)]
    gfx.MapScene.PIN=(681,746);ms=MapScene(T);ms.px,ms.py=ms.P+ms.K*681,ms.P+ms.K*746
    K(15.7,17.2,"વાંકીયા",("તા. અમરેલી, ",0),("જિ. અમરેલી",1));K(17.4,18.95,"શેત્રુજી નદીનો પટ",("વાંકીયા ગામ, ",0),("અમરેલી",1));K(19.15,22.45,"નદી ખાલી થાય!",("લોડર ચાલે, ",0),("ડમ્પર ભરાય",1));K(22.7,25.8,"તંત્ર ક્યાં છે?",("ખાણ ખનીજ ",1),("વિભાગને સવાલ",0))
    K(32.7,36.85,"નયનાબેન તાતેવાડિયા",("સરપંચ, ",1),("વાંકીયા ગામ",0));K(37.05,39.05,"લાકડી નહીં, બંદૂક નહીં",("હાથમાં ",0),("શું હતું?",1));K(39.2,40.85,"ફક્ત એક મોબાઈલ!",("સરપંચનું ",0),("હથિયાર",1));K(41.0,44.45,"પાડ્યો દરોડો!",("સીધાં ",0),("નદીના પટમાં",1));K(44.7,48.25,"હિંમત બંધ!",("કેમેરો ચાલુ થયો, ",0),("માફિયા ભાગ્યા",1));K(48.45,52.95,"મોબાઈલે કરી બતાવ્યું!",("જે આખું તંત્ર ",0),("ન કરી શક્યું",1));K(53.15,57.45,"શું શું ખોદાઈ ગયું?",("વાત ",0),("ફક્ત રેતીની નથી",1))
    n=BA[1]-BA[0];KB(TA+.3,TA+8.5,"“ઢોર ચારવાની તકલીફ”",("બાઈટ: ",1),("નયનાબેન, સરપંચ",0));KB(TA+8.65,TA+n,"“ગૌચર ખોદે છે”",("બાઈટ: ",1),("નયનાબેન, સરપંચ",0))
    K(61.6,64.7,"મરેલાંને પણ શાંતિ નહીં?",("સ્મશાનની ",0),("બાજુમાં ખોદકામ",1));K(64.95,67.8,"દરોડા પાડતાં આવડે છે!",("તંત્રને ",0),("બધું આવડે છે",1));K(68.0,72.2,"આંબા, તા. લીલીયા",("આ જ ",0),("શેત્રુજી નદી",1));K(74.2,76.1,"₹31 લાખનો મુદ્દામાલ",("આંબામાં ",0),("જપ્ત થયો હતો",1));K(76.35,78.35,"વાંકીયાનો રસ્તો નથી જડતો?",("ખાણ ખનીજ ",0),("વિભાગને સવાલ",1));K(78.5,80.05,"સરનામું જોઈએ છે?",("કહો તો ",0),("મોકલી દઈએ, સાહેબ!",1));K(80.25,84.6,"હવે સાંભળો એ વાત",("કેમેરા સામે, ",0),("ખુલ્લેઆમ",1))
    n=BB[1]-BB[0];KB(TB+.3,TB+12.9,"“પૈસા માટે ગાડી ઉતરે છે”",("સરપંચનો આક્ષેપ: ",1),("નયનાબેન તાતેવાડિયા",0));KB(TB+15.4,TB+n,"“15 જણા મારવા આવ્યા”",("સરપંચનો આક્ષેપ: ",1),("નયનાબેન તાતેવાડિયા",0))
    K(84.9,86.65,"આ આક્ષેપ સરપંચનો છે",("સાબિત ",0),("થયેલો નથી",1));K(86.85,90.25,"જવાબ પણ બતાવીશું",("ખાણ ખનીજ વિભાગનો ",1),("જવાબ મળશે તો",0));K(90.4,92.95,"વીડિયો વાયરલ!",("સરપંચે ",0),("સોશિયલ મીડિયામાં મૂક્યો",1));K(93.15,95.65,"‘ખબર નહોતી’ નહીં ચાલે!",("હવે ",0),("બહાનું નહીં",1));K(95.85,100.45,"સરપંચે જ પકડવાના?",("સવાલ ",0),("સીધો છે",1));K(105.45,109,"કોમેન્ટમાં લખજો",("તમારો ",0),("જવાબ શું?",1))
    S_=[States(T,panels([("👑","ધૃતરાષ્ટ્ર: દેખાતું નહોતું"),("🙈","તંત્ર: જોવું જ નથી?")],"અને",red=1),[v(26.05),v(31.0)],v(32.5)),States(T,panels([("🏞️","નદી"),("🐄","ગૌચર"),("🪦","સ્મશાનની બાજુ")],cross=True),[v(57.7),v(58.6),v(59.6)],v(61.45)),States(T,panels([("🚛","3 ડમ્પર"),("🚜","2 ટ્રેક્ટર")],"+"),[v(72.35),v(72.95)],v(74.1)),States(T,panels([("🏢","તંત્રને?"),("📱","નયનાબેનને?")],"કે",red=1),[v(100.6),v(104.35)],v(105.35))]
D=lambda *a:list(a)
SC=[] if V else [("MAP",0,v(19.0)),(v(19.0),v(22.55),D(("101",3.2,.5,.40,1.0),("101",26.9,.5,.42,1.0,.6))),(v(22.55),v(25.9),D(("102",30.0,.5,.55,1.0),("103",70.5,.5,.6,1.0))),(v(25.9),v(32.55),D(("103",9.0,.5,.45,1.0),("102",49.6,.5,.55,1.0))),
 (v(32.55),v(36.95),D(("101",35.8,.5,.45,1.0,.75),("101",52.6,.5,.36,1.0))),(v(36.95),v(40.95),D(("99",0,.45,.36,1.0,.2),("101",17.9,.5,.5,1.0,.35))),(v(40.95),v(44.6),D(("102",0.2,.5,.5,1.0),("102",2.2,.5,.42,1.0))),(v(44.6),v(48.35),D(("101",10.0,.5,.55,1.0),("102",12.2,.5,.42,1.0))),(v(48.35),v(53.05),D(("102",43.6,.5,.52,1.0),("99",0,.45,.36,1.0,.17))),(v(53.05),TA,D(("103",2.0,.5,.5,1.0),("103",12.0,.5,.45,1.0))),
 (TA,TA+BA[1]-BA[0],D(("103",BA[0],.5,.52,1.0)),"B"),(TA+BA[1]-BA[0],v(61.5),D(("103",70.0,.5,.6,1.0),("102",36.2,.5,.55,1.0))),(v(61.5),v(64.8),D(("103",47.4,.5,.55,1.0),("102",28.8,.5,.6,1.0))),(v(64.8),v(67.9),D(("102",24.0,.5,.5,1.0),("102",52.0,.5,.5,1.0))),(v(67.9),v(76.25),D(("101",3.0,.5,.42,1.0),("102",27.5,.5,.5,1.0)),"X"),(v(76.25),v(80.15),D(("102",49.8,.5,.55,1.0),("102",58.6,.5,.45,1.0))),(v(80.15),TB,D(("103",75.4,.5,.52,1.0))),
 (TB,TB+BB[1]-BB[0],D(("103",BB[0],.5,.52,1.0)),"B2"),(TB+BB[1]-BB[0],v(86.75),D(("103",107.0,.5,.55,1.0))),(v(86.75),v(90.3),D(("103",71.0,.5,.6,1.0),("102",39.0,.5,.5,1.0))),(v(90.3),v(95.75),D(("99",0,.45,.36,1.0,.15),("101",10.0,.5,.55,1.0,.7))),(v(95.75),v(100.5),D(("102",12.2,.5,.42,1.0),("102",47.0,.5,.5,1.0))),(v(100.5),END+.02,D(("102",52.0,.5,.52,1.0),("101",35.8,.5,.45,1.0,.5)))]
def raw(s,t,part):
    if s[0]=="MAP": return ms.frame(t,s[1],s[2])
    u=max(0,t-s[0]);q=shot(s[2],u,part=="A")
    if len(s)>3 and s[3]=="X": q=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(q,(W//6,H//6),interpolation=cv2.INTER_AREA),(0,0),3),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.7)
    return q
def over(fr,part,t,s):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov,0,0);T.logo(fr,G)
    if s[0]!="MAP": T.watermark(fr,G)
    if part=="A": T.blit(fr,HD,HX,HY)
    top=(480 if V else 215) if part=="A" else 30;rt=v(95.8) if not V else 99
    if part=="C" and t>=rt: i=ease((t-rt)/.35);T.blit(fr,RP,30-(1-i)*800,30,i)
    elif s[0]!="MAP": x=s[3] if len(s)>3 else "";T.blit(fr,LS if x=="X" else LB if x=="B2" else LV,36,top)
    T.cards(fr,LA if part=="A" else L,t)
    if part=="C":
        for q in S_: q.draw(fr,t)
E_=lambda s:s[2] if s[0]=="MAP" else s[1]
B_=lambda s:s[1] if s[0]=="MAP" else s[0]
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        n=int(round(E_(s)*FPS))-i
        for j in range(n):
            t=i/FPS;fr=raw(s,max(t,B_(s)),part)
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j>=n-1: last=fr.copy()
            over(fr,part,t,s);sink(fr);i+=1
        prev=last
K7=open("/home/claude/repo/tools/dwarka_sp_savaal/k.py").read();exec(K7[K7.index("def endcard():"):K7.index("if V:\n    src_=")])
if V:
    s_=open("/home/claude/repo/tools/dwarka_sp_savaal/short_base.py").read();exec(s_[s_.index("def shape("):s_.index("if YT: QC=")])
    if YT: QC=boxc(1000,170,40,530,"ખનીજની ગાડી શા માટે?",96,RED,"white",24);PL=boxc(860,118,60,1212,"સરપંચનો જવાબ અહીં, દબાવો!",66,"white",RED,59)
    else: QC=boxc(1000,170,40,530,"વાંકીયાનો પૂરો વીડિયો જુઓ",96,RED,"white",24);PL=boxc(960,124,60,1225,"YouTube પર: ભારત સેતુ ન્યૂઝ",66,"white",RED,59);BIO=boxc(760,96,160,1410,"લિંક અમારા બાયોમાં છે",54,DK,"white",20)
    exec(s_[s_.index("def tn():"):s_.index("LG=T.ov")].replace("1_YouTube_Long_Thumbnail_Dhoraji_Kachro.jpg","1_YouTube_Long_Vankiya_Reti_Chori_Thumbnail.jpg"))
    LG=T.ov.copy();LG[H-T.bh:]=0;_f=shot([("102",47.4,.5,.5,1.1)],0);BG=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(_f,(135,240),interpolation=cv2.INTER_AREA),(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.42)
    def endf(t):
        fr=BG.copy();T.blit(fr,LG,0,0);T.logo(fr,QE+t);T.blit(fr,HD,HX,HY);T.blit(fr,QC,0,500)
        if MODE=="ig": T.blit(fr,BIO,0,1380,ease((t-.6)/.3))
        i=ease(t/.35);T.blit(fr,TN,0,680+(1-i)*140,i);r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,540-r.shape[1]//2,957-r.shape[0]//2,ease((t-.25)/.25));j=ease((t-.35)/.3);T.blit(fr,PL,0,(1182 if YT else 1195)+(1-j)*50,j)
        if YT and t>.65: arrow(fr,ease((t-.65)/.5),0 if t<1.15 else 13*np.sin((t-1.15)*2*np.pi*1.5))
        return fr
if ST:
    if ST[0]<0:
        ST=[x+.8 for x in ([s[0] for s in SA]+([QE] if V else [])) ]+([] if V else sorted([AL+IN+a+.75 for a,_,_ in L]+[AL+IN+q.t1-.5 for q in S_]))
    o=[]
    for x in ST:
        if V and x>=QE: o.append(endf(x-QE+.9));continue
        part,t=("A",x) if x<AL else ("C",x-AL-IN);S=SA if part=="A" else SC
        if part=="C" and t>=END: o.append(endcard());continue
        s=[s for s in S if B_(s)<=t<E_(s)][0];fr=raw(s,t,part);over(fr,part,t,s);o.append(fr)
    n=6 if V else 4;r=[cv2.resize(x,(330,587) if V else (480,270),interpolation=cv2.INTER_AREA) for x in o]
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st_{MODE}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));print(TOT);sys.exit()
S=sfx();t_=np.arange(int(1.1*SR))/SR;S["boom"]=st2(np.sin(2*np.pi*(48*t_+14*np.exp(-t_*9)))*np.exp(-t_*4)*.42);M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);BF="highpass=f=130,afftdn=nr=12:nf=-34,equalizer=f=300:t=q:w=1.0:g=-3,equalizer=f=3000:t=q:w=1.0:g=4,acompressor=threshold=-24dB:ratio=3.5:attack=8:release=150:makeup=2,loudnorm=I=-15:TP=-1.5"
def hook():
    put(S["boom"],0)
    for i,(a,_,_) in enumerate(LA[1:]): put(S["whoosh"],a);put(S["boom" if i==1 else "ding"],a+.2,.8)
for a,b,at in VA: put(vs(a,b),at)
hook()
if V: put(vs(*VE),QE+.1);put(fade(bed(TOT,.05),.1,.3),0);put(S["whoosh"],QE,.8);put(S["whoosh"],QE+.65,.6);put(S["ding"],QE+1.15,.9)
else:
    O=AL+IN;IR=jb.R+"assets/brand/BharatSetu_RedIntro_16x9.mp4";B3=U+SR_["103"]+".mp4";put(fade(bed(AL,.05),.1,.3),0);put(load(IR),AL)
    put(vs(*P1),O);put(vs(*P2),O+O2);put(vs(*P3),O+O3);put(fade(load(B3,*BA,BF),.03,.06),O+TA);put(fade(load(B3,*BB,BF),.03,.06),O+TB)
    put(fade(bed(TOT-O,.05),.4,.6),O);put(load(jb.R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    for i,(a,_,_) in enumerate(L): put(S["whoosh"],O+a,.8);put(S["stamp" if i in(3,6,7,8,9,13,16,23) else "ding"],O+a+.25,.8)
    for q in S_:
        for x in q.times: put(S["whoosh"],O+x,.7);put(S["stamp"],O+x+.15,.8)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{MODE}.wav"],input=M.tobytes())
out={"169":"1_YouTube_Long_Vankiya_Reti_Chori_16x9.mp4","yt":"2_YouTube_Short_Vankiya_Reti_Chori_9x16.mp4","x":"5_X_Vankiya_Reti_Chori_9x16.mp4","ig":"3_Instagram_Vankiya_Reti_Chori_9x16.mp4"}[MODE]
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","4.2M" if not V else "8M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
if V:
    for q in range(int(EL*FPS)): w(endf(q/FPS))
else:
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E9=endcard()
    for _ in range(int(5.3*FPS)): w(E9)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
