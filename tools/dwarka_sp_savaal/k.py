import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]]
import jb,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
def logo0(w):
    l=Image.open(jb.R+"assets/brand/bharat_setu_logo.png").convert("RGBA");l=l.crop(l.getbbox());w=int(w*.80);l=l.resize((w,int(l.height*w/l.width)),Image.LANCZOS)
    im=Image.new("RGBA",(l.width+30,l.height+30));s=Image.new("RGBA",im.size);s.paste((0,0,0,150),(15,18),l.getchannel("A"));im=s.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l,(15,15));return [np.array(im)]
jb.santa=logo0
from gfx import *
import gfx
V=MODE!="169";YT=MODE=="yt";T=Theme(V,"દ્વારકા, દેવભૂમિ દ્વારકા" if V else "દ્વારકા, જિ. દેવભૂમિ દ્વારકા");W,H=T.W,T.H;C=T.card
AL,IN=8.05,4.3;B0,BC,B2=8.45,28.85,29.3;BS=(69.6,77.85);BL=BS[1]-BS[0]
BT=BC-B0+.1;O2=BT+BL+.12-B2;END=74.5+O2
v=lambda x:x-B0 if x<=BC else x+O2
QE=6.75;VE=(74.98,78.97) if YT else (6.85,8.05);EL=4.15 if YT else 3.1;TOT=QE+EL if V else AL+IN+END+5.3
SRC="/mnt/user-data/uploads/3b0a2043-1000311244.mp4"
class Clip:
    def __init__(s,p): s.p,s.i,s.c=p,-1,None
    def at(s,t):
        n=max(0,int(t*30+.01))
        if s.c is None or n<s.i or n>s.i+90: s.c=cv2.VideoCapture(s.p);s.c.set(cv2.CAP_PROP_POS_FRAMES,n);s.i=n-1
        while s.i<n:
            ok,f=s.c.read();s.i+=1
            if ok:s.f=f
        return s.f
CL=Clip(SRC)
def mutef(q): return cv2.addWeighted(q,.65,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.35,-4)
def sharp(q): return cv2.addWeighted(q,1.4,cv2.GaussianBlur(q,(0,0),4),-.4,0)
def win(im,w,h,cx,cy,z):
    fh,fw=im.shape[:2];cw=fw/z;ch=cw*h/w
    if ch>fh/z: ch=fh/z;cw=ch*w/h
    x=np.clip(cx*fw-cw/2,0,fw-cw);y=np.clip(cy*fh-ch/2,0,fh-ch);k=w/cw
    return cv2.warpAffine(im,np.float32([[k,0,-x*k],[0,k,-y*k]]),(w,h),flags=cv2.INTER_CUBIC if k>1 else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
def person(tc,u,mute=0):
    f=CL.at(tc)
    if V: q=sharp(win(f,W,H,.5,.9,1.5+.02*u))
    else:
        b=cv2.GaussianBlur(cv2.resize(f[300:570],(240,135),interpolation=cv2.INTER_AREA),(0,0),6);q=cv2.convertScaleAbs(cv2.resize(b,(W,H),interpolation=cv2.INTER_CUBIC),alpha=.62)
        w,h=1000,H-T.bh;p=sharp(win(f[315:],w,h,.5,.45,1.02+.01*u));x=(W-w)//2;q[:h,x-8:x+w+8]=255;q[:h,x:x+w]=p
    return mutef(q) if mute else q
TM=cv2.imread(jb.R+"assets/places/dwarkadhish_mandir_dwarka_gate.jpg")
def temple(u,a,b,mute=0):
    e=min(1,max(0,u));e=e*.5+e*e*(3-2*e)*.5;q=win(TM,W,H,*[a[i]+(b[i]-a[i])*e for i in range(3)]);q=sharp(q);return mutef(q) if mute else q
def zoom(q,u,k=.012):
    z=1+k*u;return cv2.warpAffine(q,np.float32([[z,0,-W*(z-1)/2],[0,z,-H*(z-1)*.6]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def studio():
    b=cv2.GaussianBlur(cv2.resize(win(TM,W,H,.42,.38,1.0),(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),3);b=cv2.resize(b,(W,H),interpolation=cv2.INTER_CUBIC);return cv2.addWeighted(b,.26,np.full_like(b,255),.74,0)
def cut(im,p,h,x,y=None,foot=1.):
    c=Image.open(p).convert("RGBA");c=c.crop((0,0,c.width,int(c.height*foot)));c=c.crop(c.getbbox());c=c.resize((int(c.width*h/c.height),h),Image.LANCZOS)
    a=c.getchannel("A");pad=30;g=Image.new("L",(c.width+2*pad,c.height+2*pad));g.paste(a,(pad,pad));x0=int(x-c.width/2);y0=H-T.bh-h if y is None else y
    im.paste("white",(x0-pad,y0-pad),g.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(2)));im.paste(c,(x0,y0),c)
def nm(a,b):
    f,g=F(66),F(42,0);w=int(max(tl(a,f),tl(b,g)))+80;h=168;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),18,fill=RED);d.text((30+w/2,30+58),a,font=f,fill="white",anchor="mm");d.text((30+w/2,30+130),b,font=g,fill="white",anchor="mm");return np.array(im)
bgr=lambda im:np.array(im.convert("RGB"))[...,::-1].copy();rgb=lambda a:Image.fromarray(a[...,::-1])
def lab(t):
    f=F(38 if V else 32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LD=lab("રાહુલભાઈનો દાવો");LV,LG_,LF=lab("રાહુલભાઈનો વીડિયો"),lab("ગ્રાફિક્સ"),lab("ફાઇલ ફોટો")
# clock
def clock(t,stop,dark=.45):
    q=cv2.convertScaleAbs(win(TM,W,H,.42,.35,1.05),alpha=dark);cx,cy=W//2,int(H*(.41 if V else .37));r=300 if V else 320
    o=cv2.resize(q,None,fx=1,fy=1);cv2.circle(o,(cx,cy+10),r+26,(20,20,20),-1,cv2.LINE_AA);cv2.circle(o,(cx,cy),r+18,(28,14,178),-1,cv2.LINE_AA);cv2.circle(o,(cx,cy),r-8,(255,255,255),-1,cv2.LINE_AA)
    for i in range(60):
        a=i*np.pi/30;l=r-(62 if i%5==0 else 36);p=lambda k:(int(cx+k*np.sin(a)),int(cy-k*np.cos(a)));cv2.line(o,p(l),p(r-22),(52,45,45),10 if i%5==0 else 4,cv2.LINE_AA)
    if stop: m=11.2+.06*np.sin(t*34)*(1 if t%1<.35 else 0);h=10+m/60;sc=52+1.1*abs(np.sin(t*18))*(1 if t%1<.35 else 0)
    else: h=9+t*9;m=(h%1)*60;sc=t*40
    for a,l,w,c in((h/12*2*np.pi,r*.5,22,(52,45,45)),(m/60*2*np.pi,r*.74,14,(52,45,45)),(sc/60*2*np.pi,r*.8,6,(28,14,178))): cv2.line(o,(int(cx-22*np.sin(a)),int(cy+22*np.cos(a))),(int(cx+l*np.sin(a)),int(cy-l*np.cos(a))),c,w,cv2.LINE_AA)
    cv2.circle(o,(cx,cy),20,(28,14,178),-1,cv2.LINE_AA);return o
def head():
    a,b=("દ્વારકા","જિ. દેવભૂમિ દ્વારકા");f,g=(F(138),F(50,0)) if V else (F(96),F(38,0));w=int(max(tl(a,f),tl(b,g)))+70;h=250 if V else 160;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head();HX,HY=(0,170) if V else (6,0)
def src():
    f,g,k=F(40,0),F(44),F(34,0);a="રાહુલભાઈનો વીડિયો";b="અને સંદેશનો અહેવાલ";w1=tl("સ્રોત",f)+46;w=int(w1+tl(a,g)+60);im=Image.new("RGBA",(w+6,130));d=ImageDraw.Draw(im);d.rounded_rectangle((2,2,w,126),14,fill="white",outline=(200,200,206),width=3);d.rounded_rectangle((2,2,w1,126),14,fill=RED);d.text((w1/2,66),"સ્રોત",font=f,fill="white",anchor="mm");m=(w1+w)/2;d.text((m,44),a,font=g,fill=DK,anchor="mm");d.text((m,96),b,font=k,fill=RED,anchor="mm");return np.array(im)
RP=src()
def versus(q1,a,ea,b,eb):
    w,h=1240,300;out=[]
    for k in(1,2):
        im,d,p=base(w,h);m=p+w/2;f=F(66)
        while max(tl(a,f),tl(b,f))>w/2-70: f=F(f.size-2)
        if k==2: d.rounded_rectangle((m,p,p+w,p+h),22,fill=RED);d.rectangle((m,p,m+30,p+h),fill=RED)
        else: d.line((m,p+40,m,p+h-40),fill=(214,215,220),width=4)
        e=emoji(ea,130);im.alpha_composite(e,(int(p+w/4-e.width/2),p+28));d.text((p+w/4,p+h-68),a,font=f,fill=DK,anchor="mm")
        if k==2: e=emoji(eb,130);im.alpha_composite(e,(int(p+w*3/4-e.width/2),p+28));d.text((p+w*3/4,p+h-68),b,font=f,fill="white",anchor="mm")
        d.ellipse((m-44,p+h/2-44,m+44,p+h/2+44),fill="white",outline=RED,width=5);d.text((m,p+h/2+4),q1,font=F(40),fill=RED,anchor="mm");out.append(im)
    return out
LA=[(0,2.35,C("24 કલાકમાં ફરિયાદ!",[("રાહુલભાઈનો દાવો: ",0),("નાના માણસ પર",1)])),(2.5,4.35,C("ઘડિયાળ બંધ?",[("મોટા માણસ ",1),("વખતે",0)])),(4.5,6.72 if V else 6.75,C("કાયદો એક, કે બે?",[("દ્વારકામાં ",0),("સીધો સવાલ",1)])),(6.88,AL+1,C("એસ.પી.ને સવાલ!",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
SA=[("P",0,2.42,69.8),("CK",2.42,4.42,1),("T",4.42,6.8 if not V else QE,(.45,.62,1.0),(.42,.30,1.0) if not V else (.45,.40,1.25),1),("P",6.8,AL,16.0)]
L=[];S_=[];PL=[]
def K(a,b,*x): L.append((v(a),v(b),C(*x)))
if not V:
    gfx.MapScene.PIN=(222,592);ms=MapScene(T);ms.px,ms.py=ms.P+ms.K*222,ms.P+ms.K*592
    st=studio()
    im=rgb(st.copy());ph=Image.open(jb.R+"assets/people/jayrajsinh_vala_sp_dwarka_uniform.jpg").convert("RGB");k=690/ph.height;ph=ph.resize((int(ph.width*k),690),Image.LANCZOS)
    s=shadowed(ph.width+20,ph.height+20,40,24,150,18);im.paste(s,(W//2-ph.width//2-50,30),s);d=ImageDraw.Draw(im);x=W//2-ph.width//2;d.rounded_rectangle((x-10,60,x+ph.width+10,770),22,fill="white");m=Image.new("L",ph.size);ImageDraw.Draw(m).rounded_rectangle((0,0,ph.width-1,ph.height-1),16,fill=255);im.paste(ph,(x,70),m);SP=bgr(im)
    im=rgb(st.copy());cut(im,"mb.png",830,540);cut(im,"kg.png",830,1330);DUO=bgr(im)
    im=rgb(st.copy());cut(im,jb.R+"assets/rajkot_vyo_katha/harsh_sanghvi_cutout.png",850,960,foot=.625);HS=bgr(im)
    NS,NM,NK,NH=nm("જયરાજસિંહ વાળા","એસ.પી., દેવભૂમિ દ્વારકા"),nm("મોરારીબાપુ","કથાકાર"),nm("કીર્તિદાન ગઢવી","લોકગાયક"),nm("હર્ષ સંઘવી","નાયબ મુખ્યમંત્રી")
    EV=np.array(emoji("📧",250))
    K(8.75,10.1,"દ્વારકા",[("દેવભૂમિ દ્વારકા ",1),("જિલ્લો",0)]);K(10.35,12.0,"મોબાઇલ બંધ!",[("મંદિરની અંદર ",0),("પ્રતિબંધ",1)]);K(12.15,13.6,"બધા માટે સરખો",[("નિયમ એટલે ",0),("નિયમ",1)]);K(13.8,16.1,"બોર્ડ પર તો સરખો!",[("ઓછામાં ",0),("ઓછું",1)])
    K(16.5,19.15,"રાહુલભાઈ",[("સપ્ટેમ્બરમાં મંદિરમાં ",0),("વીડિયો ઉતાર્યો",1)]);K(19.4,21.2,"ભૂલ કબૂલી લીધી",[("નિયમ ",0),("તૂટ્યો હતો",1)]);K(21.35,22.6,"ગુનો નોંધાયો",[("પોલીસની ",0),("કાર્યવાહી",1)]);K(22.8,25.1,"24 કલાકમાં જ!",[("રાહુલભાઈનો ",0),("દાવો",1)])
    L.append((BT+.3,BT+4.7,C("“આ લોકોની કેમ નથી થઈ?”",[("બાઈટ: ",1),("રાહુલભાઈ",0)])));L.append((BT+4.85,BT+BL,C("“હાથ ક્યાં બંધાયેલા છે?”",[("બાઈટ: ",1),("રાહુલભાઈ",0)])))
    K(29.4,30.75,"“આ લોકો” કોણ?",[("મોટો ",0),("સવાલ",1)]);K(30.9,33.25,"નામ લીધું નથી",[("રાહુલભાઈએ વીડિયોમાં ",0),("કોઈનું",1)]);K(33.5,37.2,"નવેમ્બર, બીજો વીડિયો",[("મંદિરની ",0),("અંદરનો",1)]);K(41.6,43.95,"કોણે ઉતાર્યો?",[("હજી ",0),("સ્પષ્ટ નથી",1)])
    K(51.2,53.75,"ઈમેલ લાઈનમાં!",[("દર્શનની ",0),("લાઈન નડી ગઈ?",1)]);K(56.95,58.95,"કાયદો કામ ક્યારે કરશે?",[("રાહુલભાઈનો ",0),("સવાલ",1)]);K(59.15,60.4,"બીજા વીડિયોનું શું?",[("ઘડિયાળ ",0),("ક્યાં અટકી?",1)]);K(60.6,63.35,"મંદિર તંત્ર ચૂપ",[("સંદેશના ",1),("અહેવાલ મુજબ",0)])
    K(63.6,66.45,"માહિતી મળી નથી",[("પોલીસે પગલાં લીધાં હોય ",0),("એવી",1)]);K(66.6,69.85,"જવાબની રાહ",[("મળશે તો ",0),("એ પણ બતાવીશું",1)]);K(73.65,90,"કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ શું?",1)])
    S_=[States(T,versus("સામે","ફરિયાદ: 24 કલાક","⚡","ઈમેલ: 1 અઠવાડિયું","🐌"),[v(44.3),v(46.3)],v(49.1)),States(T,versus("કે","ગુનો જોઈને?","⚖️","માણસ જોઈને?","👑"),[v(70.9),v(72.3)],v(73.55))]
    PL=[(v(25.9),v(28.85),NS,W//2,770),(v(38.1),v(44.1),NM,540,790),(v(39.3),v(44.1),NK,1370,790),(v(54.6),v(56.85),NH,W//2,800)]
    PL[1]=(v(38.1),v(41.5),NM,540,790);PL[2]=(v(39.3),v(41.5),NK,1370,790)
SC=[("MAP",0,v(10.2)),("T",v(10.2),v(13.65),(.45,.40,1.0),(.5,.62,1.35),0),("T",v(13.65),v(16.2),(.62,.42,1.7),(.625,.40,2.3),0),("P",v(16.2),v(19.25),4.5),("P",v(19.25),v(22.65),31.0),("CK",v(22.65),v(25.2),0),("SP",v(25.2),BT,),("B",BT,BT+BL),("P",BT+BL,v(33.35),97.0),("T",v(33.35),v(37.35),(.6,.66,2.2),(.5,.5,1.05),0),("DUO",v(37.35),v(44.1)),("P",v(44.1),v(49.15),88.0),("Q",v(49.15),v(53.8)),("HS",v(53.8),v(59.05)),("CK",v(59.05),v(60.5),1),("T",v(60.5),v(63.45),(.4,.24,1.0),(.4,.40,1.0),0),("SP",v(63.45),v(66.5)),("T",v(66.5),v(69.95),(.5,.60,1.1),(.42,.36,1.0),0),("P",v(69.95),END+.02,118.0)]
def raw(s,t):
    k=s[0];u=max(0,t-s[1]);d=s[2]-s[1]
    if k=="P": return person(s[3]+u,u,s[1]<7 and s in SA)
    if k=="B": return person(BS[0]+u,u)
    if k=="CK": return clock(u,s[3])
    if k=="T": return temple(u/d,*s[3:])
    if k=="MAP": return ms.frame(t,s[1],s[2])
    if k=="SP": return zoom(SP,u)
    if k=="DUO": return zoom(DUO,u,.006)
    if k=="HS": return zoom(HS,u)
    q=temple(u/d,(.5,.80,1.0),(.5,.76,1.08));e=min(1,u/1.7);e=1-(1-e)**2;x=W*.10+(W*.40)*e+(7*np.sin(u*26) if u>1.7 and (u%1.1)<.4 else 0);T.blit(q,EV,x-125,250+8*np.sin(u*9)*(1-e));return q
def over(fr,part,t,s):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov,0,0);T.logo(fr,G);k=s[0]
    if k!="MAP": T.watermark(fr,G)
    if part=="A": T.blit(fr,HD,HX,HY)
    top=(480 if V else 215) if part=="A" else 30;rt=v(66.7) if not V else 99
    if part=="C" and t>=rt: i=ease((t-rt)/.35);T.blit(fr,RP,30-(1-i)*800,30,i)
    else:
        l={"P":LV,"B":LV,"CK":LG_,"Q":LG_,"SP":LF,"DUO":LF,"HS":LF}.get(k)
        if part=="C" and v(44.1)<=t<v(49.15): l=LD
        if l is not None: T.blit(fr,l,36,top)
    if part=="C":
        for a,b,im,x,y in PL:
            if a<=t<b: i=ease((t-a)/.3)*ease((b-t)/.2);T.blit(fr,im,x-im.shape[1]//2,y+(1-i)*60,i)
    T.cards(fr,LA if part=="A" else L,t)
    if part=="C":
        for q in S_: q.draw(fr,t)
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        n=int(round(s[2]*FPS))-i
        for j in range(n):
            t=i/FPS;fr=raw(s,max(t,s[1]))
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j>=n-1: last=fr.copy()
            over(fr,part,t,s);sink(fr);i+=1
        prev=last
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);l=Image.open(jb.R+"assets/brand/bharat_setu_logo.png").convert("RGBA");l=l.crop(l.getbbox());l.thumbnail((560,420),Image.LANCZOS);y=60;e.paste(l,((W-l.width)//2,y),l);y+=l.height+60;d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=105
    f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm");y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=68;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return bgr(e)
if V:
    src_=open("/home/claude/dh_short.py").read();_PL=PL
    exec(src_[src_.index("def shape("):src_.index("if YT: QC=")])
    if YT: QC=boxc(1000,170,40,530,"એસ.પી.ને શું પૂછ્યું?",96,RED,"white",24);PL=boxc(860,118,60,1212,"આખો સવાલ અહીં, દબાવો!",66,"white",RED,59)
    else: QC=boxc(1000,170,40,530,"દ્વારકાનો પૂરો વીડિયો જુઓ",96,RED,"white",24);PL=boxc(960,124,60,1225,"YouTube પર: ભારત સેતુ ન્યૂઝ",66,"white",RED,59);BIO=boxc(760,96,160,1410,"લિંક અમારા બાયોમાં છે",54,DK,"white",20)
    exec(src_[src_.index("def tn():"):src_.index("LG=T.ov")].replace("1_YouTube_Long_Thumbnail_Dhoraji_Kachro.jpg","1_YouTube_Long_Dwarka_SP_Savaal_Thumbnail.jpg"))
    LG=T.ov.copy();LG[H-T.bh:]=0;_f=temple(1,(.45,.5,1.0),(.45,.5,1.0));BG=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(_f,(135,240),interpolation=cv2.INTER_AREA),(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.42)
    ENDPL=PL;PL=_PL
    def endf(t):
        fr=BG.copy();T.blit(fr,LG,0,0);T.logo(fr,QE+t);T.blit(fr,HD,HX,HY);T.blit(fr,QC,0,500)
        if MODE=="ig": T.blit(fr,BIO,0,1380,ease((t-.6)/.3))
        i=ease(t/.35);T.blit(fr,TN,0,680+(1-i)*140,i);r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,540-r.shape[1]//2,957-r.shape[0]//2,ease((t-.25)/.25));j=ease((t-.35)/.3);T.blit(fr,ENDPL,0,(1182 if YT else 1195)+(1-j)*50,j)
        if YT and t>.65: arrow(fr,ease((t-.65)/.5),0 if t<1.15 else 13*np.sin((t-1.15)*2*np.pi*1.5))
        return fr
if V: SA=SA[:3]
if ST:
    o=[]
    for x in ST:
        if V and x>=QE: o.append(endf(x-QE));continue
        part,t=("A",x) if x<AL else ("C",x-AL-IN);S=SA if part=="A" else SC
        if part=="C" and t>=END: o.append(endcard());continue
        s=[s for s in S if s[1]<=t<s[2]][0];fr=raw(s,t);over(fr,part,t,s);o.append(fr)
    n=6 if V else 3;r=[cv2.resize(x,(330,587) if V else (640,360),interpolation=cv2.INTER_AREA) for x in o]
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st_{MODE}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));sys.exit()
S=sfx();t_=np.arange(int(1.1*SR))/SR;S["boom"]=st2(np.sin(2*np.pi*(48*t_+14*np.exp(-t_*9)))*np.exp(-t_*4)*.42);tk=np.arange(int(.05*SR))/SR;S["tick"]=st2(np.sin(2*np.pi*2100*tk)*np.exp(-tk*120)*.16);M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
def hook():
    put(S["boom"],0)
    for i,(a,_,_) in enumerate(LA[1:]):
        if V and a>QE: continue
        put(S["whoosh"],a);put(S["boom" if i==1 else "ding"],a+.2,.8)
if V: put(vs(0,6.75),0);put(vs(*VE),QE+.1);put(fade(bed(TOT,.05),.1,.3),0);hook();put(S["whoosh"],QE,.8);put(S["whoosh"],QE+.65,.6);put(S["ding"],QE+1.15,.9)
else:
    O=AL+IN;IR=jb.R+"assets/brand/BharatSetu_RedIntro_16x9.mp4";put(vs(0,AL),0);put(fade(bed(AL,.05),.1,.3),0);hook();put(load(IR),AL);put(vs(B0,BC),O);put(fade(load(SRC,*BS,"highpass=f=100,afftdn=nr=8:nf=-38,equalizer=f=3000:t=q:w=1.0:g=2,acompressor=threshold=-22dB:ratio=3:attack=8:release=150:makeup=2,loudnorm=I=-16:TP=-1.5"),.03,.06),O+BT);put(vs(B2,74.5),O+v(B2));put(fade(bed(TOT-O,.05),.4,.6),O);put(load(jb.R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    for i,(a,_,_) in enumerate(L): put(S["whoosh"],O+a,.8);put(S["stamp" if i in(3,6,10,13,17) else "ding"],O+a+.25,.8)
    for q in S_:
        for x in q.times: put(S["whoosh"],O+x,.7);put(S["ding"],O+x+.1,.45)
    for a,_,_,_,_ in PL: put(S["whoosh"],O+a,.7);put(S["stamp"],O+a+.2,.8)
    for j in range(5): put(S["tick"],O+v(22.75)+j*.5)
    put(S["whoosh"],O+v(66.7),.6)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{MODE}.wav"],input=M.tobytes())
out={"169":"1_YouTube_Long_Dwarka_SP_Savaal_16x9.mp4","yt":"2_YouTube_Short_Dwarka_SP_Savaal_9x16.mp4","ig":"3_Instagram_Dwarka_SP_Savaal_9x16.mp4"}[MODE]
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","4.6M" if not V else "8M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
if V:
    for q in range(int(EL*FPS)): w(endf(q/FPS))
else:
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
    for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
