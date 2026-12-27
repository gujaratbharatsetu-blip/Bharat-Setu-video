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
V=MODE!="169";YT=MODE=="yt";T=Theme(V,"ફતેપુરા, જિ. દાહોદ");W,H=T.W,T.H;C=T.card
AL,IN=11.2,4.3;B0=11.40
# voice pieces: [11.40,33.27] BITE1 [33.42,36.75] BITE2 [36.92,79.25]
BS1=(0.05,11.42);BS2=(30.15,36.85)
BT1=33.27-B0+.1;BL1=BS1[1]-BS1[0];O2=BT1+BL1+.1-33.42;BT2=36.75+O2+.1;BL2=BS2[1]-BS2[0];O3=BT2+BL2+.1-36.92;END=79.3+O3
v=lambda x:x-B0 if x<=33.3 else x+O2 if x<=36.8 else x+O3
QE=9.85;VE=(79.44,83.54) if YT else (10.02,11.16);EL=4.7 if YT else 3.2;TOT=QE+EL if V else AL+IN+END+5.3
class Clip:
    def __init__(s,n): s.p,s.i,s.c=f"c{n}.mp4",-1,None
    def at(s,t):
        n=max(0,int(t*30+.01))
        if s.c is None or n<s.i or n>s.i+90: s.c=cv2.VideoCapture(s.p);s.c.set(cv2.CAP_PROP_POS_FRAMES,n);s.i=n-1
        while s.i<n:
            ok,f=s.c.read();s.i+=1
            if ok:s.f=f
        return s.f
CL={n:Clip(n) for n in(117,118,119,126,127,128,129,130,132,136,137,139,140,147,148,149,150,152,153,155,156,159,184,185)}
def mutef(q): return cv2.addWeighted(q,.72,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
bgr=lambda im:np.array(im.convert("RGB"))[...,::-1].copy()
def lab(t):
    f=F(38 if V else 32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LG_=lab("ગ્રાફિક્સ")
def head():
    a,b=("ફતેપુરા","તા. ફતેપુરા, જિ. દાહોદ");f,g=(F(140),F(50,0)) if V else (F(100),F(38,0));w=int(max(tl(a,f),tl(b,g)))+70;h=250 if V else 160;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head();HX,HY=(0,170) if V else (6,0);RP=np.array(rep(1.15))
def rgba(n,h=None,w=None,flip=0):
    i=Image.open(n).convert("RGBA");i=i.crop(i.getbbox())
    if flip:i=i.transpose(Image.FLIP_LEFT_RIGHT)
    k=h/i.height if h else w/i.width;return i.resize((int(i.width*k),int(i.height*k)),Image.LANCZOS)
def sticker(n,h,flip=0):
    p=rgba(n,h,flip=flip);b=22;im=Image.new("RGBA",(p.width+2*b,p.height+b));m=Image.new("L",im.size);m.paste(p.getchannel("A"),(b,b));o=m.resize((im.width//2,im.height//2)).filter(ImageFilter.MaxFilter(9)).resize(im.size).filter(ImageFilter.GaussianBlur(1.5));im.paste((255,255,255,255),mask=o);im.alpha_composite(p,(b,b));return np.array(im)
def blurbg(n,t,al=.5):
    f=CL[n].at(t);f=T.fit(f,.5,.5,1.);return cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(f,(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),2.2),(W,H),interpolation=cv2.INTER_CUBIC),alpha=al)
CMP=sticker("cm.png",1150 if V else 800);CMB=blurbg(118,6,.55)
LA=[(0,2.45,C("કાદવનો શીરો?",[("કે પછી ",0),("નવો રોડ?",1)])),(2.6,5.0,C("એન્જિનિયર ક્યાં?",[("ફતેપુરાવાળા ",0),("પૂછે છે",1)])),(5.2,7.85,C("કોન્ટ્રાક્ટરનું શું?",[("ફરિયાદ ",1),("થાય તો?",0)])),(8.05,QE if V else 9.95,C("CM કહી ચૂક્યા છે!",[("શું કહ્યું? ",0),("જવાબ જુઓ" if V else "જવાબ અંદર",1)])),(10.05,AL+1,C("જુઓ પૂરો અહેવાલ",[("ફતેપુરાનો ",0),("આખો મામલો",1)]))]
A=lambda h,p:p if V else h
SA=[(149,10.4,1,0,2.5,A((1.05,.5,.5),(1.,.5,.5))),(137,20.3,1,2.5,5.1,A((1.02,.4,.45),(1.,.55,.5))),(153,7.2,1,5.1,7.95,A((1.02,.5,.5),(1.,.6,.5))),("CM0",0,1,7.95,QE if V else 10.0)]+([] if V else [(118,6.0,1,10.0,AL,(1.02,.5,.5))])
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
def ticks(title,items,w=1180):
    out=[];rh,hh=84,96;h=hh+rh*len(items)+22;fT,fI=F(54),F(48,0)
    for k in range(len(items)+1):
        im,d,p=base(w,h);d.rounded_rectangle((p,p,p+w,p+hh),22,fill=RED);d.rectangle((p,p+hh-24,p+w,p+hh),fill=RED);d.text((p+w/2,p+hh/2+4),title,font=fT,fill="white",anchor="mm")
        for i,(e,tx) in enumerate(items):
            y=p+hh+12+i*rh+rh/2
            if i<k: g=emoji(e,60);im.alpha_composite(g,(p+44,int(y-g.height/2)));d.text((p+130,y+4),tx,font=fI,fill=RED if i==k-1 else DK,anchor="lm")
        out.append(im)
    return out[1:]
if not V:
    ms=None;gfx.MapScene.PIN=(1255,378);ms=MapScene(T);ms.px,ms.py=ms.P+ms.K*1255,ms.P+ms.K*378
    y=np.linspace(253,226,H)[:,None,None];GB=np.broadcast_to(y,(H,W,3)).astype(np.uint8).copy()
    def txt(s,f,c,bg=None):
        w=int(tl(s,f))+44;im=Image.new("RGBA",(w,int(f.size*1.7)));d=ImageDraw.Draw(im)
        if bg: d.rounded_rectangle((0,0,w-1,im.height-1),14,fill=bg)
        d.text((w/2,im.height/2+2),s,font=f,fill=c,anchor="mm");return np.array(im)
    def mid(fr,a,x,y,o=1.): T.blit(fr,a,x-a.shape[1]//2,y-a.shape[0]//2,o)
    NAVY=(24,44,92)
    # route sketch
    RB=GB.copy();y0,y1=430,650;cv2.rectangle(RB,(300,y0-14),(1620,y1+14),(170,168,166),-1);cv2.rectangle(RB,(300,y0),(1620,y1),(205,204,202),-1)
    for x in range(300,1620,110): cv2.line(RB,(x,y0),(x,y1),(182,181,180),3)
    cv2.rectangle(RB,(150,150),(300,900),(112,108,106),-1)
    for yy in range(160,900,64): cv2.rectangle(RB,(220,yy),(230,yy+34),(245,245,245),-1)
    cv2.rectangle(RB,(0,y0),(300,y1),(112,108,106),-1)
    mid(RB,np.array(emoji("🚦",150)),390,330);mid(RB,np.array(emoji("🏫",250)),1640,320)
    mid(RB,txt("ઝાલોદ રોડ ચોકડી",F(58),"white",RED),420,760);mid(RB,txt("આઈ.કે. દેસાઈ હાઈસ્કૂલ",F(58),"white",NAVY),1500,760)
    M12=txt("12 મીટર પહોળો",F(84),RED,"white");RCC=txt("આર.સી.સી. રોડ",F(70),DK,"white")
    MT=txt("રોડનો ખર્ચ",F(84,0),DK);MS=txt("માર્ગ અને મકાન વિભાગ (સ્ટેટ)",F(56,0),GR);MN=[txt("₹%s કરોડ%s"%(x,"થી વધુ" if x==8 else ""),F(180),RED) for x in range(1,9)];NOTE=np.array(rgba("../repo/assets/graphics/rupee_notes.png",w=560))
    SN=np.array(emoji("🐌",210).transpose(Image.FLIP_LEFT_RIGHT)) if 0 else np.array(emoji("🐌",210))
    # CM quote panel
    def quote():
        w,h=1010,560;im,d,p=base(w,h);d.rounded_rectangle((p,p,p+w,p+96),22,fill=RED);d.rectangle((p,p+70,p+w,p+96),fill=RED);d.text((p+w/2,p+52),"યાદ છે, સાહેબ?",font=F(56),fill="white",anchor="mm")
        d.text((p+w/2,p+165),"ગુણવત્તાની ફરિયાદ આવશે,",font=F(62,0),fill=DK,anchor="mm");d.text((p+w/2,p+250),"એ કોન્ટ્રાક્ટર",font=F(62,0),fill=DK,anchor="mm")
        d.text((p+w/2,p+478),"માર્ગ બેઠક, 13 નવેમ્બર 2025 (નિવેદનનો સાર)",font=F(36,0),fill=GR,anchor="mm");d.text((p+w/2,p+526),"સ્ત્રોત: BuiltIndia",font=F(30,0),fill=GR,anchor="mm");return np.array(im)
    QT=quote();st=Image.new("RGBA",(860,190));d=ImageDraw.Draw(st);d.rounded_rectangle((8,8,851,181),20,fill=(255,255,255,255),outline=RED,width=12);d.text((430,98),"બ્લેકલિસ્ટ થશે!",font=F(112),fill=RED,anchor="mm");st=st.resize((740,164),Image.LANCZOS);STP=np.array(st.rotate(3,Image.BICUBIC,expand=True))
    CMN=txt("ભૂપેન્દ્રભાઈ પટેલ, મુખ્યમંત્રી",F(46,0),"white",RED)
    # leaders
    LB=blurbg(153,9,.5);P1,P2=sticker("m129_c.png",600),sticker("mp_c.png",600)
    def plate_(n,p):
        w=800;im=Image.new("RGBA",(w,170));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,169),18,fill="white");d.rounded_rectangle((0,0,w-1,92),18,fill=RED);d.rectangle((0,60,w-1,92),fill=RED);f=F(58)
        while tl(n,f)>w-50:f=F(f.size-2)
        d.text((w/2,48),n,font=f,fill="white",anchor="mm");d.text((w/2,132),p,font=F(42,0),fill=DK,anchor="mm");return np.array(im)
    N1,N2=plate_("રમેશભાઈ કટારા","ધારાસભ્ય ફતેપુરા, રાજ્યમંત્રી"),plate_("જસવંતસિંહ ભાભોર","સાંસદ, દાહોદ");LQ=txt("જોવા ક્યારે આવશો?",F(100),"white",RED)
    PHO=cv2.imread("ph.jpg")
    kp=Image.open("kishor.webp").convert("RGB").resize((330,440),Image.LANCZOS);kf=Image.new("RGBA",(350,460),"white");kf.paste(kp,(10,10));KP=np.array(kf)
    SIDE=C("બીજો પક્ષ પણ આવકાર્ય",[("કોન્ટ્રાક્ટર કે વિભાગનો જવાબ મળશે તો ",0),("રજૂ કરીશું",1)])
    K(11.5,13.1,"ફતેપુરા",[("જિલ્લો ",0),("દાહોદ",1)]);K(23.8,25.4,"ઝડપ ગોકળગાયની!",[("કામ વિભાગનું, ",0),("ગતિ ગાયબ",1)])
    L.append((BT1+.4,BT1+5.6,C("નબળું મટીરિયલ!",[("સ્થાનિક રહીશનો ",0),("આક્ષેપ",1)])));L.append((BT1+6.9,BT1+BL1-.05,C("અહીં કોઈ આવતું નથી",[("ન અધિકારી, ",0),("ન એન્જિનિયર",1)])))
    L.append((BT2+.3,BT2+2.6,C("પ્લાન વગર કામ?",[("ગ્રામજનોનો ",0),("વિરોધ",1)])));L.append((BT2+2.8,BT2+BL2-.05,C("પહેલાં ગ્રેવલ નાખો!",[("પછી જ ",0),("પી.સી.સી. કરો",1)])))
    K(37.02,37.7,"હેરાન કોણ?",[("રોજની ",0),("હાલાકી",1)]);K(37.9,41.0,"વેપારી, વિદ્યાર્થી",[("રાહદારી ",1),("અને વાહનચાલક",0)]);K(41.15,43.8,"રોજ આ જ હાલાકી!",[("રોજ ",0),("આ જ રસ્તે",1)])
    K(59.85,62.3,"આ રહી ફરિયાદ!",[("સાહેબ, ",0),("ફતેપુરાથી",1)]);K(74.95,76.05,"કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ શું?",1)])
    L.append((v(76.35),END+1,SIDE))
    S_=[States(T,ticks("ગ્રામજનોના આક્ષેપ",[("🧱","મટીરિયલ હલકી ગુણવત્તાનું"),("📏","ધારાધોરણ જળવાતાં નથી"),("👷","કામ વખતે એન્જિનિયર હાજર નહીં")]),[v(25.6),v(29.0),v(30.75)],v(33.27)),
        States(T,two("રોડ ₹8 કરોડનો","🚧","દેખરેખ ભગવાન ભરોસે?","🙏"),[v(33.45),v(35.1)],v(36.75)),
        States(T,ticks("ગ્રામજનોની માંગ",[("🧪","મટીરિયલના નમૂના તાત્કાલિક ચકાસો"),("🔍","ગુણવત્તાની તપાસ કરો"),("⚖️","જવાબદાર કોન્ટ્રાક્ટર સામે પગલાં લો")]),[v(44.05),v(47.8),v(49.25)],v(51.6)),
        States(T,two("રોડ ચોમાસે ટકશે?","🌧️","કે જવાબદારી ધોવાશે?","🌊"),[v(70.1),v(72.45)],v(74.88))]
c_=(1.02,.5,.5)
SC=[("MAP",0,1,0,v(13.2)),("ROUTE",0,1,v(13.2),v(19.05)),("MONEY",0,1,v(19.05),v(23.6)),(119,3.0,1,v(23.6),v(25.45),c_),(150,.8,1,v(25.45),v(28.95),c_),(149,9.6,1,v(28.95),v(30.7),c_),(128,1,1,v(30.7),BT1,c_),
(140,BS1[0],1,BT1,BT1+5.7,(1.0,.5,.5)),(150,6.6,1,BT1+5.7,BT1+8.2,c_),(140,BS1[0]+8.2,1,BT1+8.2,BT1+BL1+.1,(1.0,.5,.5)),(159,1.0,1,BT1+BL1+.1,BT2,c_),(137,BS2[0],1,BT2,BT2+BL2+.1,(1.0,.5,.5)),
(185,3.0,1,BT2+BL2+.1,v(37.85),c_),(139,.4,1,v(37.85),v(39.4),c_),("PH",0,1,v(39.4),v(41.1)),(117,3.2,1,v(41.1),v(43.95),c_),(156,1.2,1,v(43.95),v(47.7),c_),(152,.6,1,v(47.7),v(51.75),c_),("CM",0,1,v(51.75),v(59.7)),(118,0.3,1,v(59.7),v(62.45),c_),("LEAD",0,1,v(62.45),v(70.0)),(129,3.4,1,v(70.0),v(74.9),c_),(147,.3,1,v(74.9),v(76.2),c_),(132,2,1,v(76.2),END+.03,c_)] if not V else []
def gscene(k,t,a,b):
    u=t-a
    if k=="MAP": return ms.frame(t,a,a+1.2+.6)
    if k=="CM0":
        fr=CMB.copy();i=ease(u/.35);z=CMP;T.blit(fr,z,(W-z.shape[1])//2+int((1-i)*W*.6)+(0 if V else 40),(652 if V else 200));return fr
    if k=="PH": z=1+.05*u/(b-a);return T.fit(PHO,.5,.42,z)
    if k=="ROUTE":
        fr=RB.copy();g=ease((t-v(15.0))/1.3);x=300+int(1320*g);ov=fr.copy()
        if t>v(15.0): cv2.rectangle(ov,(300,430),(x,650),(28,14,178),-1);cv2.addWeighted(ov,.22,fr,.78,0,fr)
        if t>v(17.0):
            q=ease((t-v(17.0))/.3);cv2.arrowedLine(fr,(960,540),(960,int(540-100*q)),(28,14,178),9,cv2.LINE_AA,tipLength=.25);cv2.arrowedLine(fr,(960,540),(960,int(540+100*q)),(28,14,178),9,cv2.LINE_AA,tipLength=.25);mid(fr,M12,960,330,q)
        if t>v(18.15): mid(fr,RCC,960,880,ease((t-v(18.15))/.25))
        return fr
    if k=="MONEY":
        fr=GB.copy();i=ease(u/.3);mid(fr,MT,960,170,i);T.blit(fr,NOTE,680,650,i);w=v(19.55)
        if t>=w: m=MN[min(7,int((t-w)/.1))];mid(fr,m,960,400)
        mid(fr,MS,960,585,ease((t-v(22.0))/.3) if t>v(22.0) else 0);return fr
    if k=="CM":
        fr=CMB.copy();i=ease(u/.4);T.blit(fr,CMP,-20-int((1-i)*700),200);q=ease((u-.9)/.35) if u>.9 else 0;T.blit(fr,QT,860+int((1-q)*300),200,q)
        w=v(58.45)
        if t>=w: z=ease((t-w)/.18);s=cv2.resize(STP,None,fx=1.5-.5*z,fy=1.5-.5*z);mid(fr,s,1398,592,z)
        mid(fr,CMN,480,925,i);return fr
    if k=="LEAD":
        fr=LB.copy();i=ease(u/.35);T.blit(fr,P1,480-P1.shape[1]//2-int((1-i)*600),190);T.blit(fr,N1,80,770,i);w=v(65.2)
        if t>=w: j=ease((t-w)/.35);T.blit(fr,P2,1390-P2.shape[1]//2+int((1-j)*600),190);T.blit(fr,N2,990,770,j)
        w=v(68.75)
        if t>=w: j=ease((t-w)/.25);mid(fr,LQ,935,105,j)
        return fr
def raw(s,t):
    k=s[0];u=max(0,t-s[3])
    if isinstance(k,str): return gscene(k,t,s[3],s[4])
    f=CL[k].at(s[1]+u*s[2]);z,cx,cy=s[5];q=T.fit(f,cx,cy,z*(1+(.0 if k in(137,140) and s in SC else .05)*u/(s[4]-s[3])),0);return mutef(q) if s in SA else q
def over(fr,part,t,s):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh)
    T.logo(fr,G)
    if not isinstance(s[0],str) or s[0]=="PH": T.watermark(fr,G)
    if part=="A": T.blit(fr,HD,HX,HY)
    else:
        a=v(76.3)
        if t>=a: i=ease((t-a)/.35);T.blit(fr,KP,60-(1-i)*900,50,i);T.blit(fr,RP,420-(1-i)*900,150,i)
        elif s[0] in("ROUTE",): T.blit(fr,LG_,340,40)
        if s[0]==119:
            u=(t-s[3])/(s[4]-s[3]);T.blit(fr,SN,1250-300*u,560)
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
    if YT: QC=boxc(1000,170,40,530,"કોન્ટ્રાક્ટરનું શું થશે?",96,RED,"white",24);PL=boxc(860,118,60,1212,"જવાબ અહીં છે, દબાવો!",66,"white",RED,59)
    else: QC=boxc(1000,170,40,530,"ફતેપુરાનો પૂરો વીડિયો જુઓ",96,RED,"white",24);PL=boxc(960,124,60,1225,"YouTube પર: ભારત સેતુ ન્યૂઝ",66,"white",RED,59);BIO=boxc(760,96,160,1410,"લિંક અમારા બાયોમાં છે",54,DK,"white",20)
    exec(q[q.index("def tn():"):q.index("LG=T.ov")].replace("1_YouTube_Long_Thumbnail_Dhoraji_Kachro.jpg","1_YouTube_Long_Fatepura_Road_Thumbnail.jpg"))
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
    cv2.imwrite(f"st_{MODE}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));print(AL+IN,BT1,BT2,END,TOT);sys.exit()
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
AF="highpass=f=110,afftdn=nr=8:nf=-38,equalizer=f=3000:t=q:w=1.0:g=2,acompressor=threshold=-22dB:ratio=3:attack=8:release=150:makeup=2,loudnorm=I=-16:TP=-1.5"
if V: put(vs(0,9.8),0);put(vs(*VE),QE+.1);put(fade(bed(TOT,.05),.1,.3),0);hook();put(S["whoosh"],QE,.8);put(S["whoosh"],QE+.65,.6);put(S["ding"],QE+1.15,.9)
else:
    O=AL+IN;IR=jb.R+"assets/brand/BharatSetu_RedIntro_16x9.mp4";put(vs(0,11.18),0);put(fade(bed(AL,.05),.1,.3),0);hook();put(load(IR),AL);put(vs(B0,33.27),O)
    put(fade(load("c140.mp4",*BS1,AF),.03,.06),O+BT1);put(vs(33.42,36.75),O+v(33.42));put(fade(load("c137.mp4",*BS2,AF),.03,.06),O+BT2);put(vs(36.92,79.25),O+v(36.92))
    put(fade(bed(TOT-O,.05),.4,.6),O);put(load(jb.R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    for i,(a,_,_) in enumerate(L): put(S["whoosh"],O+a,.8);put(S["ding"],O+a+.25,.8)
    for q in S_:
        for x in q.times: put(S["whoosh"],O+x,.7);put(S["ding"],O+x+.1,.45)
    for x,n in((v(17.0),"ding"),(v(20.25),"stamp"),(v(58.5),"boom"),(v(62.5),"stamp"),(v(65.2),"stamp"),(v(68.75),"boom")): put(S[n],O+x,.9)
    for x in(v(13.2),v(19.05),v(51.75),v(52.65),v(62.45),v(76.3)): put(S["whoosh"],O+x,.7)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{MODE}.wav"],input=M.tobytes())
out={"169":"1_YouTube_Long_Fatepura_Road_16x9.mp4","yt":"2_YouTube_Short_Fatepura_Road_9x16.mp4","ig":"3_Instagram_Fatepura_Road_9x16.mp4"}[MODE]
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","3.6M" if not V else "8M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
if V:
    for q in range(int(EL*FPS)): w(endf(q/FPS))
else:
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
    for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
