# BHARAT SETU, Jetpur: pollution's pind-daan (27 Dec 2026). usage: k.py 169|yt|ig [test times...]
import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]]
import jb,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter,ImageFont,ImageChops
def logo0(w):
    l=Image.open(jb.R+"assets/brand/bharat_setu_logo.png").convert("RGBA");l=l.crop(l.getbbox());w=int(w*.80);l=l.resize((w,int(l.height*w/l.width)),Image.LANCZOS)
    im=Image.new("RGBA",(l.width+30,l.height+30));s=Image.new("RGBA",im.size);s.paste((0,0,0,150),(15,18),l.getchannel("A"));im=s.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l,(15,15));return [np.array(im)]
jb.santa=logo0
from gfx import *
import gfx
from repcard import rep
V=MODE!="169";YT=MODE=="yt";T=Theme(V,"કેરાળી, જેતપુર (રાજકોટ)");W,H=T.W,T.H;C=T.card
AL,IN=10.2,4.3;B0,CUT,BI=10.55,102.92,(3.95,11.55);BT=CUT-B0+.2;AF_=BT+7.6+.2;TL=118.15;END=AF_+TL-CUT+3.25
v=lambda x:x-B0 if x<=CUT else x-CUT+AF_
VT=AF_+TL-CUT
QE=8.6;EL=4.3 if YT else 3.2;TOT=QE+EL if V else AL+IN+END+5.3
class Clip:
    def __init__(s,n): s.p,s.i,s.c=f"c{n}.mp4",-1,None
    def at(s,t):
        n=max(0,int(t*30+.01))
        if s.c is None or n<s.i or n>s.i+90: s.c=cv2.VideoCapture(s.p);s.c.set(cv2.CAP_PROP_POS_FRAMES,n);s.i=n-1
        while s.i<n:
            ok,f=s.c.read();s.i+=1
            if ok:s.f=f
            else: break
        return s.f
import glob;CL={int(p[1:4]):Clip(p[1:4]) for p in glob.glob("c???.mp4")}
bgr=lambda im:np.array(im.convert("RGB"))[...,::-1].copy()
def lab(t):
    f=F(38 if V else 32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LG_,LB_=lab("ગ્રાફિક્સ"),lab("સ્થળ પરનો અસલ અવાજ")
def head():
    a,b=("જેતપુર","કેરાળી ગામ, જિ. રાજકોટ");f,g=(F(150),F(50,0)) if V else (F(104),F(38,0));w=int(max(tl(a,f),tl(b,g)))+70;h=250 if V else 165;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head();HX,HY=(0,170) if V else (6,0);RP=np.array(rep(1.15))
LA=[(0,2.15,C("પિંડદાન થયું!",[("ભાદર નદીના ",0),("કાંઠે",1)])),(2.25,3.5,C("અસ્થિ પણ પધરાવાયાં",[("વિધિ ",0),("પૂરેપૂરી",1)])),(3.62,6.2,C("પણ એ તો જીવે છે!",[("જેનું પિંડદાન થયું, ",0),("એ હજી",1)])),(6.34,QE if V else 8.6,C("કોણ છે એ?",[("અને ",0),("અંત આવશે કેવી રીતે?",1)])),(8.7,AL+1,C("જુઓ પૂરો અહેવાલ",[("જેતપુરનો ",0),("આખો મામલો",1)]))]
A=lambda h,p:p if V else h
SA=[(588,8.4,1,0,2.2,A((1.05,.6,.5),(1.25,.53,.36)),A((1.25,.62,.55),(1.35,.55,.38))),(576,1.6,1,2.2,3.55,A((1.3,.62,.6),(1.55,.63,.9)),A((1.7,.64,.65),(1.75,.64,.88))),A((591,4.6,.8,3.55,6.25,(1.0,.5,.5),(1.2,.6,.35)),(583,5.4,1,3.55,6.25,(1.0,.56,.5),(1.08,.58,.4))),(586,1.5,1,6.25,QE if V else 8.6,A((1.0,.5,.5),(1.05,.42,.5)),A((1.25,.4,.5),(1.3,.4,.45)))]+([] if V else [(583,4.6,1,8.6,AL,(1.0,.5,.5),(1.08,.5,.4))])
L=[];S_=[]
def K(a,b,*x): L.append((v(a),v(b),C(*x)))
def txt(s,f,c,bg=None,ol=None):
    w=int(tl(s,f))+44;im=Image.new("RGBA",(w,int(f.size*1.7)));d=ImageDraw.Draw(im)
    if bg: d.rounded_rectangle((0,0,w-1,im.height-1),14,fill=bg,outline=ol,width=6 if ol else 0)
    d.text((w/2,im.height/2+2),s,font=f,fill=c,anchor="mm");return np.array(im)
def mid(fr,a,x,y,o=1.): T.blit(fr,a,x-a.shape[1]//2,y-a.shape[0]//2,o)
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
def chem():
    out=[];w,h=1180,300
    for k in(1,2):
        im,d,p=base(w,h);d.rounded_rectangle((p,p,p+w,p+84),22,fill=RED);d.rectangle((p,p+60,p+w,p+84),fill=RED);d.text((p+w/2,p+45),"સંસ્થાનો દાવો: પૂરેપૂરાં દૂર ન થાય",font=F(50),fill="white",anchor="mm")
        for i,(s,n) in enumerate((("Hg","મર્ક્યુરી"),("Pb","લેડ (સીસું)"))[:k]):
            x=p+50+i*565;c=RED if i==k-1 else DK;d.rounded_rectangle((x,p+112,x+160,p+272),16,fill=c);d.text((x+80,p+194),s,font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",78),fill="white",anchor="mm");d.text((x+190,p+196),n,font=F(62),fill=c,anchor="lm")
        out.append(im)
    return out
if not V:
    y=np.linspace(253,226,H)[:,None,None];GB=np.broadcast_to(y,(H,W,3)).astype(np.uint8).copy();NAVY=(24,44,92);RB=(28,14,178)
    MapScene.PIN=(550,711);ms=MapScene(T)
    em=lambda c,s,flip=0:np.array(emoji(c,s).transpose(Image.FLIP_LEFT_RIGHT) if flip else emoji(c,s))
    # ---- framed "deceased": the river foam inside a garlanded frame
    foam=CL[584].at(.5).copy();ph=cv2.resize(foam[0:560,120:1120],(860,482),interpolation=cv2.INTER_AREA)
    fw,fh=940,562;fm=Image.new("RGBA",(fw+160,fh+200));fm.alpha_composite(shadowed(fw,fh,40,10,170,16),(40,40));d=ImageDraw.Draw(fm);d.rectangle((80,80,80+fw,80+fh),fill=(92,56,28));d.rectangle((94,94,66+fw,66+fh),fill=(204,160,74));d.rectangle((108,108,52+fw,52+fh),fill=(92,56,28));fm.paste(Image.fromarray(ph[...,::-1]),(120,120));f1,f2=emoji("🌼",74),emoji("🏵️",74)
    N=27
    for i in range(N):
        u=i/(N-1);x=80+fw*u;yy=60+(4*u*(1-u))*250;g=(f1,f2)[i%2];fm.alpha_composite(g,(int(x-g.width/2),int(yy-g.height/2)+10))
    for sx in(80,80+fw):
        for j in range(5): g=(f2,f1)[j%2];fm.alpha_composite(g,(int(sx-g.width/2),int(70+j*62)))
    FRM=np.array(fm);DIYA=em("🪔",170);NM0=txt("મરનારનું નામ",F(62),DK,(255,255,255));NM1=txt("જેતપુરનું પ્રદૂષણ!",F(112),"white",RED)
    DB=cv2.convertScaleAbs(cv2.GaussianBlur(cv2.resize(foam,(W,H)),(0,0),22),alpha=.42)
    def frame_(x):
        fr=DB.copy();i=ease((x-25.15)/.3);z=.92+.0*x;a=cv2.resize(FRM,None,fx=.9,fy=.9,interpolation=cv2.INTER_AREA);mid(fr,a,960,370,i);fl=1+.04*np.sin(x*13);q=cv2.resize(DIYA,None,fx=fl,fy=fl);mid(fr,q,330,620,i);mid(fr,q,1590,620,i)
        if x>25.35: z=ease((x-25.35)/.18);mid(fr,cv2.resize(NM1,None,fx=1.4-.4*z,fy=1.4-.4*z),960,820,z)
        return fr
    # ---- two steps in two years
    def step(e,yr,a,b):
        im,d,p=base(680,470);d.rounded_rectangle((p,p,p+680,p+110),22,fill=RED);d.rectangle((p,p+80,p+680,p+110),fill=RED);d.text((p+340,p+58),yr,font=F(60),fill="white",anchor="mm");g=emoji(e,150);im.alpha_composite(g,(int(p+340-g.width/2),p+130));d.text((p+340,p+338),a,font=F(78),fill=DK,anchor="mm");d.text((p+340,p+422),b,font=F(48,0),fill=GR,anchor="mm");return np.array(im)
    S1,S2=step("🚶","2 વર્ષ પહેલાં","અંતિમયાત્રા","પોરબંદરમાં"),step("🪔","હવે","પિંડદાન","જેતપુરના કેરાળીમાં");STT=txt("એ જ પ્રદૂષણની વિધિ",F(76),DK);OK_=em("✅",120)
    def steps(x):
        fr=GB.copy();mid(fr,STT,830,110)
        i=ease((x-35.1)/.35);T.blit(fr,S1,120-int((1-i)*500),200,i)
        if x>39.6: mid(fr,OK_,730,255,ease((x-39.6)/.2))
        i=ease((x-40.6)/.35) if x>40.6 else 0;cv2.arrowedLine(fr,(845,460),(845+int(170*i)+1,460),RB,16,cv2.LINE_AA,tipLength=.35) if i>.1 else 0
        T.blit(fr,S2,1040+int((1-i)*500),200,i)
        if x>41.2: mid(fr,OK_,1650,255,ease((x-41.2)/.2))
        return fr
    # ---- pipe: factory, plant, sea
    def scene_base():
        im=Image.fromarray(GB[...,::-1]).convert("RGBA");d=ImageDraw.Draw(im);d.rectangle((0,520,1500,780),fill=(196,170,132));d.rectangle((0,520,1500,542),fill=(120,150,84))
        for q in range(0,1500,90): d.ellipse((q+20,600+(q*7)%120,q+34,610+(q*7)%120),fill=(176,150,112))
        return im
    pb=scene_base();d=ImageDraw.Draw(pb);d.rectangle((0,780,W,H),fill=(60,116,150));d.polygon([(1440,520),(1520,560),(1920,560),(1920,H),(0,H),(0,780),(1500,780)],fill=(38,112,164));PBS=bgr(pb)
    FAC=em("🏭",300);PLT=Image.new("RGBA",(420,250));d=ImageDraw.Draw(PLT)
    for q in(0,215): d.rounded_rectangle((q+5,50,q+195,245),18,fill=(150,160,172),outline=(96,106,120),width=6);d.ellipse((q+15,60,q+185,120),fill=(60,130,190))
    PLT=np.array(PLT);X1,X2,X3=txt("સાડી ઉદ્યોગ, જેતપુર",F(50),"white",NAVY),txt("શુદ્ધિકરણ",F(50),"white",NAVY),txt("પોરબંદરનો દરિયો",F(56),"white",RED);PT=txt("ડીપ સી ડિસ્ચાર્જ યોજના",F(76),"white",RED);BOAT=em("⛵",130)
    PATH=np.array([(420,480),(420,660),(1560,660),(1560,860)],float);sg=np.hypot(*np.diff(PATH,axis=0).T);cs=np.r_[0,np.cumsum(sg)]
    at=lambda s_:tuple(int(np.interp(s_,cs,PATH[:,k])) for k in(0,1))
    def sea(fr,x):
        for j in range(3):
            p=np.array([(q,566+j*62+int(7*np.sin(q*.03+x*2.4+j*2))) for q in range(1500 if j<1 else 1540,1921,12)],np.int32);cv2.polylines(fr,[p],False,(206,170,120),4,cv2.LINE_AA)
    def pipe(x):
        fr=PBS.copy();sea(fr,x);mid(fr,PT,1030,110,ease((x-46.9)/.3))
        i=ease((x-49.2)/.3) if x>49.2 else 0;mid(fr,FAC,300,390,i);mid(fr,X1,265,215,i)
        i=ease((x-51.4)/.3) if x>51.4 else 0
        g=min(1,max(0,(x-52.4)/1.5))
        if g>0:
            n=max(1,int(g*cs[-1]));pts=[at(q) for q in range(0,n,8)]+[at(n)];cv2.polylines(fr,[np.array(pts,np.int32)],False,(84,80,78),46,cv2.LINE_AA);cv2.polylines(fr,[np.array(pts,np.int32)],False,(168,164,160),32,cv2.LINE_AA)
            for q in range(0,n,70): s_=(q+x*260)%max(n,1);cv2.circle(fr,at(s_),10,(150,70,120),-1,cv2.LINE_AA)
        if g>.3:
            for a in(740,955): cv2.line(fr,(a,515),(a,650),(84,80,78),46,cv2.LINE_AA);cv2.line(fr,(a,515),(a,655),(168,164,160),32,cv2.LINE_AA)
        T.blit(fr,PLT,640,290,i);mid(fr,X2,850,250,i)
        i=ease((x-53.2)/.3) if x>53.2 else 0;mid(fr,X3,1640,470,i);mid(fr,BOAT,1790,570+int(5*np.sin(x*2.4)),1)
        return fr
    # ---- route map
    P0_=lambda q:(ms.P+ms.K*q[0],ms.P+ms.K*q[1]);JT,PO=P0_((550,711)),P0_((323,735));RT=np.array([JT,P0_((490,722)),P0_((420,712)),P0_((370,726)),PO])
    R1,R2=txt("જેતપુર",F(66),"white",RED),txt("પોરબંદર",F(66),"white",NAVY);NK=[txt(f"{int(114*(1-(1-i/14)**2))} કિમી",F(150),RED,(255,255,255)) for i in range(1,15)];G41=txt("41 ગામ વચ્ચેથી",F(84),"white",DK);CR=txt("યોજનાનો અંદાજિત ખર્ચ: ₹675 કરોડ",F(44,0),DK,(255,255,255));SRM=txt("આંકડા: Land Conflict Watch  |  માર્ગ પ્રતીકાત્મક",F(32,0),GR)
    def route(x):
        k=1.62+.02*(x-55);cx,cy=(JT[0]+PO[0])/2-30,JT[1]-60;M_=np.float32([[k,0,820-cx*k],[0,k,470-cy*k]]);fr=cv2.warpAffine(ms.map,M_,(W,H),flags=cv2.INTER_LINEAR,borderValue=(250,249,248));f_=lambda p:(int(820+(p[0]-cx)*k),int(470+(p[1]-cy)*k))
        q=np.array([f_(p) for p in RT],float);s_=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];g=min(1,max(0,(x-55.1)/1.6));n=[(int(np.interp(u,s_,q[:,0])),int(np.interp(u,s_,q[:,1]))) for u in np.linspace(0,s_[-1]*g,60)];cv2.polylines(fr,[np.array(n,np.int32)],False,(255,255,255),26,cv2.LINE_AA);cv2.polylines(fr,[np.array(n,np.int32)],False,RB,15,cv2.LINE_AA)
        for u in np.arange((x*90)%60,s_[-1]*g,60): cv2.circle(fr,(int(np.interp(u,s_,q[:,0])),int(np.interp(u,s_,q[:,1]))),5,(255,255,255),-1,cv2.LINE_AA)
        a,b=f_(JT),f_(PO);cv2.circle(fr,a,22,RB,-1,cv2.LINE_AA);cv2.circle(fr,a,9,(255,255,255),-1,cv2.LINE_AA);mid(fr,R1,a[0]+30,a[1]-80)
        if g>.95: cv2.circle(fr,b,22,(92,44,24),-1,cv2.LINE_AA);cv2.circle(fr,b,9,(255,255,255),-1,cv2.LINE_AA);mid(fr,R2,b[0]-40,b[1]+85)
        if x>55.2: mid(fr,NK[min(13,int((x-55.2)/.08))],860,170,ease((x-55.2)/.2))
        if x>57.0: mid(fr,G41,1130,800,ease((x-57.0)/.25))
        if x>57.7: mid(fr,CR,1130,915,ease((x-57.7)/.25))
        mid(fr,SRM,1130,985);return fr
    # ---- under the sea
    g_=np.linspace(0,1,H)[:,None,None];SEA=(np.array((196,150,60))*(1-g_)+np.array((92,52,14))*g_);SEA=np.broadcast_to(SEA,(H,W,3)).astype(np.uint8).copy();SEA[:150]=(250,238,222)
    def wshark():
        k=3;im=Image.new("RGBA",(520*k,250*k));d=ImageDraw.Draw(im);P=lambda *q:[(a*k,b*k) for a,b in q];bd,lt=(70,96,122),(206,218,228)
        d.polygon(P((400,118),(505,30),(488,120),(512,205),(405,140)),fill=bd);d.polygon(P((232,60),(290,14),(300,72)),fill=bd);d.polygon(P((170,150),(250,235),(262,150)),fill=(58,82,106));d.ellipse((14*k,52*k,300*k,184*k),fill=bd);d.polygon(P((150,53),(300,72),(430,112),(430,140),(300,168),(150,183)),fill=bd)
        m=Image.new("L",im.size);ImageDraw.Draw(m).polygon(P((16,130),(120,140),(420,134),(300,172),(150,186),(60,170)),fill=255);m=ImageChops.darker(m,im.getchannel("A"));im.paste(lt,mask=m);g=np.random.default_rng(4)
        for a in range(70,400,24):
            for b in range(66,126,18):
                x_,y_=a+g.integers(-5,5),b+g.integers(-4,4)
                if y_>58+max(0,(a-210)*.26)+6: d.ellipse(((x_-4)*k,(y_-4)*k,(x_+4)*k,(y_+4)*k),fill=(232,240,246))
        for i in range(4): d.line(P((112+i*13,104),(106+i*13,146)),fill=(48,70,92),width=3*k)
        d.line(P((16,124),(58,130)),fill=(40,56,74),width=4*k);d.ellipse((52*k,102*k,66*k,116*k),fill="white");d.ellipse((55*k,104*k,64*k,113*k),fill=(18,22,30));return np.array(im.resize((520,250),Image.LANCZOS))
    FI=[(em("🐟",110),330,95,0),(em("🐠",100),520,70,400),(em("🐟",90),700,120,900),(em("🐡",90),620,60,1300),(em("🐟",80),420,105,1600)];SHK,TUR=wshark(),em("🐢",210,1);LSH,LTU=txt("વ્હેલ શાર્ક",F(50),"white",NAVY),txt("ગ્રીન સી ટર્ટલ",F(50),"white",(16,104,62));BT_=em("⛵",190);rg=np.random.default_rng(5);BL=[(rg.integers(-260,260),rg.integers(-90,90),rg.integers(60,130),rg.random()*6) for _ in range(26)]
    def under(x):
        fr=SEA.copy();p=np.array([(q,150+int(9*np.sin(q*.02+x*2.2))) for q in range(0,1921,16)]+[(1920,190),(0,190)],np.int32);cv2.fillPoly(fr,[p],(196,150,60),cv2.LINE_AA)
        u=x-73.9;pl=np.zeros((H//4,W//4),np.uint8);r_=min(1,u/6)
        for a,b,c,e in BL: cv2.circle(pl,(int((260+(a+300)*(.4+1.9*r_)+12*np.sin(x+e))/4),int((770+b*(1+1.6*r_)-60*r_+8*np.cos(x+e))/4)),int(c*(.6+1.1*r_)/4),255,-1)
        pl=cv2.resize(cv2.GaussianBlur(pl,(0,0),11),(W,H));al=cv2.merge([pl]*3);al=cv2.convertScaleAbs(al,alpha=.62);tint=np.full_like(fr,0);tint[:]=(70,34,72);fr=cv2.add(cv2.multiply(fr,255-al,scale=1/255),cv2.multiply(tint,al,scale=1/255))
        cv2.rectangle(fr,(0,735),(230,805),(120,116,112),-1);cv2.rectangle(fr,(210,722),(250,818),(84,80,78),-1)
        for e,y_,s_,o in FI: X=int(1950-((x*s_+o)%2150));mid(fr,e,X,y_+int(8*np.sin(x*2+o)))
        i=ease((x-75.9)/.5) if x>75.9 else 0;mid(fr,SHK,1330+int((1-i)*700)-int(12*(x-76)*(i>0)),370,i);mid(fr,LSH,1330-int(12*(x-76)*(i>0)),555,i)
        i=ease((x-76.9)/.5) if x>76.9 else 0;mid(fr,TUR,760-int((1-i)*500)+int(10*(x-77)*(i>0)),430,i);mid(fr,LTU,760+int(10*(x-77)*(i>0)),565,i)
        if x>78.3: mid(fr,BT_,430+int(20*(x-78.3)),95+int(5*np.sin(x*2.2)),ease((x-78.3)/.3))
        return fr
    # ---- closed loop
    LT=txt("ઝીરો લિક્વિડ ડિસ્ચાર્જ (ZLD)",F(82),"white",(20,110,62));SNG=txt("ઉદાહરણ: સાંગાનેર, રાજસ્થાન",F(50,0),DK,(255,255,255));O1,O2=txt("શુદ્ધ કરો",F(62),"white",NAVY),txt("ફરી વાપરો",F(62),"white",(20,110,62));Y1,Y2=txt("ઉદ્યોગ",F(54),DK),txt("શુદ્ધિકરણ",F(54),DK);STZ=txt("ટીપુંય બહાર નહીં!",F(120),RED,(255,255,255),RED)
    e1=lambda t:(int(900+520*np.cos(t)),int(500-215*np.sin(t)))
    def loop_(x):
        fr=GB.copy();mid(fr,LT,820,105,ease((x-94.8)/.3))
        if x>96.4: mid(fr,SNG,820,205,ease((x-96.4)/.3))
        if x>98.4:
            g=min(1,(x-98.4)/1.2);cv2.ellipse(fr,(900,500),(520,215),0,180,180+180*g,(200,120,40),30,cv2.LINE_AA)
            g2=min(1,max(0,(x-100.1)/1.0))
            if g2>0: cv2.ellipse(fr,(900,500),(520,215),0,0,180*g2,(80,150,30),30,cv2.LINE_AA)
            for k in range(14):
                a=(k/14*2*np.pi-x*1.5)%(2*np.pi)
                if (a<np.pi and np.pi-a<np.pi*g) or (a>=np.pi and 2*np.pi-a<np.pi*g2): cv2.circle(fr,e1(a),11,(255,255,255),-1,cv2.LINE_AA)
            mid(fr,O1,900,290,ease((x-99.3)/.25) if x>99.3 else 0);mid(fr,O2,900,712,ease((x-100.6)/.25) if x>100.6 else 0)
        i=ease((x-94.9)/.35);cv2.circle(fr,(380,500),165,(255,255,255),-1,cv2.LINE_AA);cv2.circle(fr,(1420,500),205,(255,255,255),-1,cv2.LINE_AA);mid(fr,cv2.resize(FAC,None,fx=.72,fy=.72,interpolation=cv2.INTER_AREA),380,470,i);mid(fr,Y1,380,605,i);mid(fr,cv2.resize(PLT,None,fx=.8,fy=.8,interpolation=cv2.INTER_AREA),1420,470,i);mid(fr,Y2,1420,600,i)
        if x>101.45: z=ease((x-101.45)/.18);mid(fr,cv2.resize(STZ,None,fx=1.5-.5*z,fy=1.5-.5*z),900,880,z)
        return fr
    K(10.7,12.2,"જેતપુર",[("જિલ્લો ",0),("રાજકોટ",1)]);K(12.55,15.0,"કેરાળી ગામ",[("ભાદર નદીનો ",0),("કાંઠો",1)]);K(15.2,18.1,"ઘેરું પાણી, સફેદ ફીણ!",[("આ છે ",0),("ભાદર નદી",1)])
    K(18.35,19.4,"અહીં વિધિ થઈ!",[("નદીના ",0),("કાંઠે",1)]);K(19.6,21.8,"અસ્થિકુંભ આવ્યો",[("લાલ કપડામાં ",0),("બાંધેલો",1)]);K(21.95,23.9,"પિંડ અને મંત્રો",[("પૂરી ",0),("વિધિ સાથે",1)]);K(24.05,25.1,"મરનાર કોણ?",[("નામ ",0),("સાંભળો",1)])
    K(26.95,31.3,"'સેવ પોરબંદર સી'",[("પોરબંદરની સંસ્થા અને ",0),("પર્યાવરણપ્રેમીઓ",1)]);K(31.45,34.7,"પ્રતીકાત્મક પિંડદાન",[("પ્રદૂષણનું ",0),("અસ્થિ વિસર્જન પણ",1)])
    K(41.75,45.3,"મરનાર ભારે જિદ્દી!",[("જવાનું ",0),("નામ જ નથી લેતો",1)]);K(45.6,46.75,"વાંધો શેનો?",[("મૂળ ",0),("મુદ્દો",1)])
    K(58.75,60.6,"સવાલ સીધો છે!",[("વિરોધીઓનો ",0),("સવાલ",1)]);K(60.9,65.1,"ફરી કેમ નથી વાપરતા?",[("પાણી શુદ્ધ થાય છે, તો ",0),("ઉદ્યોગો પોતે",1)])
    K(74.1,78.2,"દરિયાઈ જીવો પર જોખમ!",[("સંસ્થાની ",0),("ચિંતા",1)]);K(78.4,80.2,"માછીમારોની રોજીરોટી",[("એના પર ",0),("પણ અસર?",1)]);K(80.4,82.5,"ઇકો ટુરિઝમ પર પણ!",[("પોરબંદરનું ",0),("પર્યટન",1)])
    K(82.75,86.2,"ઉદ્યોગને નુકસાન નહીં",[("વિરોધીઓની ",0),("ચોખવટ",1)]);K(86.4,88.2,"પણ નદી પણ ન બગડે!",[("બંને ",0),("સચવાય",1)]);K(88.45,90.65,"તો અંત કેવી રીતે?",[("ઉપાય ",0),("શું?",1)]);K(90.9,94.55,"સંસ્થાની માંગ",[("પ્રમુખ: નૂતનબેન ગોકાણી ",1),("અને ટીમ",0)])
    L.append((BT+.1,BT+2.2,C("કેમિકલ ક્યાં જાય?",[("વિધિમાં જ ",0),("પૂછાયો સવાલ",1)])));L.append((BT+2.5,BT+7.5,C("ZLD પ્લાન્ટમાં!",[("સૌનો ",0),("એક જ જવાબ",1)])))
    K(103.05,104.6,"પિંડદાન તો થઈ ગયું!",[("લોકોએ ",0),("કરી દીધું",1)]);K(111.15,115.0,"ઉદ્યોગ પોતે ન વાપરે",[("જે પાણી ",0),("વાપરવા તૈયાર નથી...",1)]);K(115.35,116.35,"એ દરિયામાં કેમ?",[("ગંભીર ",0),("પ્રશ્ન",1)]);K(116.6,118.1,"કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ શું?",1)])
    S_+=[States(T,two("ચોખ્ખું? રાખો ઘરે!","🏭","દરિયાને ભેટ કેમ?","🎁"),[v(65.4),v(67.1)],v(68.5)),States(T,chem(),[v(68.9),v(70.7)],v(73.8)),States(T,two("બોર્ડ વિદાય આપશે?","🏛️","કે લોકો વરસી વાળશે?","🪔"),[v(104.85),v(108.3)],v(110.95))]
c=lambda z=1.,x=.5,y=.5:(z,x,y)
SC=[("MAP",0,1,0,v(12.4)),(592,.5,1,v(12.4),v(15.15),c(),c(1.08,.45,.6)),(584,0,.45,v(15.15),v(18.3),c(),c(1.06)),(567,0,1,v(18.3),v(19.5),c(),c(1.05)),(583,3.2,1,v(19.5),v(21.9),c(1.0,.5,.4),c(1.15,.35,.6)),(588,8.6,1,v(21.9),v(22.95),c(1.1,.6,.5),c(1.2,.62,.6)),(591,4.4,1,v(22.95),v(24.0),c(),c(1.1,.6,.4)),(576,1,1,v(24.0),v(25.15),c(1.2,.6,.6),c(1.5,.64,.65)),("FRAME",0,1,v(25.15),v(26.85)),
(594,.5,1,v(26.85),v(31.4),c(),c(1.08,.45,.45)),(571,1.5,1,v(31.4),v(35.0),c(),c(1.12,.4,.6)),("STEPS",0,1,v(35.0),v(41.65)),(595,1.5,1,v(41.65),v(45.45),c(),c(1.1,.5,.6)),(581,7,1,v(45.45),v(46.85),c(),c(1.05)),("PIPE",0,1,v(46.85),v(55.0)),("ROUTE",0,1,v(55.0),v(58.7)),(570,.3,1,v(58.7),v(65.25),c(),c(1.12,.5,.4)),(590,1,1,v(65.25),v(68.65),c(),c(1.05)),(584,0,.3,v(68.65),v(73.9),c(1.1,.6,.4),c(1.3,.6,.4)),
("UNDER",0,1,v(73.9),v(82.65)),(598,1,.95,v(82.65),v(88.35),c(1.,.5,.4),c(1.1,.55,.4)),(586,4,1,v(88.35),v(90.8),c(),c(1.06)),(565,1,1,v(90.8),v(94.7),c(),c(1.05)),("LOOP",0,1,v(94.7),BT-.1),(574,BI[0],1,BT-.1,AF_-.05,c(),c(1.06,.4,.6)),(587,3,1,AF_-.05,v(104.75),c(),c(1.06,.45,.6)),(589,1,1,v(104.75),v(111.0),c(),c(1.06)),(566,7,1,v(111.0),v(116.5),c(),c(1.12,.6,.5)),(575,.3,1,v(116.5),VT-.02,c(),c(1.05)),(583,1.2,1,VT-.02,END+.03,c(),c(1.04))] if not V else []
G_=("MAP","FRAME","STEPS","PIPE","ROUTE","UNDER","LOOP")
def raw(s,t):
    k=s[0];x=t+B0
    if k=="MAP": return ms.frame(t,s[3],s[3]+1.4)
    if k in G_: return dict(FRAME=frame_,STEPS=steps,PIPE=pipe,ROUTE=route,UNDER=under,LOOP=loop_)[k](x)
    u=max(0,t-s[3]);e=min(1,u/(s[4]-s[3]));q=CL[k].at(s[1]+u*s[2]);z,cx,cy=[s[5][i]+(s[6][i]-s[5][i])*e for i in range(3)];return T.fit(q,cx,cy,z,0)
def over(fr,part,t,s):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if s[0] not in G_: T.watermark(fr,G)
    if part=="A": T.blit(fr,HD,HX,HY)
    else:
        if t>=VT: i=ease((t-VT)/.35);T.blit(fr,RP,(W-RP.shape[1])//2-(1-i)*1200,700,i)
        elif s[0] in("PIPE","UNDER","LOOP"): T.blit(fr,LG_,30,30)
        elif s[0]==574: T.blit(fr,LB_,30,30)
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
    if YT: QC=boxc(1000,170,40,530,"મરનાર કોણ છે?",96,RED,"white",24);PL=boxc(860,118,60,1212,"નામ અહીં છે, દબાવો!",66,"white",RED,59)
    else: QC=boxc(1000,170,40,530,"જેતપુરનો પૂરો વીડિયો જુઓ",96,RED,"white",24);PL=boxc(960,124,60,1225,"YouTube પર: ભારત સેતુ ન્યૂઝ",66,"white",RED,59);BIO=boxc(760,96,160,1410,"લિંક અમારા બાયોમાં છે",54,DK,"white",20)
    exec(q[q.index("def tn():"):q.index("LG=T.ov")].replace("1_YouTube_Long_Thumbnail_Dhoraji_Kachro.jpg","short_thumb.jpg"))
    _f=raw(SA[0],1.);BG=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(_f,(135,240),interpolation=cv2.INTER_AREA),(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.42)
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
        part,t=("A",x) if x<100 else ("C",x-100)   # test: 100+t = body time
        S=SA if part=="A" else SC
        if part=="C" and t>=END: o.append(endcard());continue
        s=[s for s in S if s[3]<=t<s[4]][0];fr=raw(s,t);over(fr,part,t,s);o.append(fr)
    n=5 if V else 3;r=[cv2.resize(x,(390,693) if V else (640,360),interpolation=cv2.INTER_AREA) for x in o]
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st_{MODE}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));print(BT,AF_,VT,END,TOT);sys.exit()
S=sfx();t_=np.arange(int(1.1*SR))/SR;S["boom"]=st2(np.sin(2*np.pi*(48*t_+14*np.exp(-t_*9)))*np.exp(-t_*4)*.42);M=np.zeros((int(TOT*SR),2),np.float32)
b_=np.random.default_rng(2).standard_normal(int(9*SR));b_=np.convolve(b_,np.ones(160)/160,"same")*(1+.5*np.sin(np.arange(len(b_))/SR*2.2));S["water"]=st2(b_/abs(b_).max()*.10)
bl=np.arange(int(1.8*SR))/SR;S["bell"]=st2(sum(a*np.sin(2*np.pi*f*bl)*np.exp(-bl*k) for f,a,k in((880,.10,2.4),(2140,.05,4),(3510,.025,6))))
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo,ta=load("voice.wav"),load("tail.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);vt=lambda a,b:fade(ta[int(a*SR):int(b*SR)])
def hook():
    put(S["bell"],0,1.);put(S["boom"],0)
    for i,(a,_,_) in enumerate(LA[1:]):
        if V and a>=QE: continue
        put(S["whoosh"],a);put(S["boom" if i==1 else "ding"],a+.2,.8)
AF="highpass=f=130,afftdn=nr=10:nf=-36,equalizer=f=3000:t=q:w=1.0:g=2,acompressor=threshold=-22dB:ratio=3:attack=8:release=150:makeup=2,loudnorm=I=-16:TP=-1.5"
if V:
    put(vs(0,8.5),0);put(vt(3.2,6.95) if YT else vs(8.62,10.15),QE+.1);put(fade(bed(TOT,.05),.1,.3),0);hook();put(S["whoosh"],QE,.8);put(S["whoosh"],QE+.65,.6);put(S["ding"],QE+1.15,.9)
else:
    O=AL+IN;IR=jb.R+"assets/brand/BharatSetu_RedIntro_16x9.mp4";put(vs(0,10.15),0);put(fade(bed(AL,.05),.1,.3),0);hook();put(load(IR),AL);put(vs(B0,CUT),O);put(fade(load("c574.mp4",*BI,AF),.05,.12),O+BT,.95);put(vs(CUT,TL),O+AF_);put(vt(.1,3.2),O+VT)
    put(fade(bed(TOT-O,.05),.4,.6),O);put(load(jb.R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    for a,_,_ in L: put(S["whoosh"],O+a,.8);put(S["ding"],O+a+.25,.8)
    for q in S_:
        for x in q.times: put(S["whoosh"],O+x,.7);put(S["ding"],O+x+.1,.5)
    for x,n in((15.2,"water"),(22.0,"bell"),(25.3,"boom"),(25.4,"bell"),(39.6,"ding"),(41.2,"stamp"),(46.9,"boom"),(49.2,"whoosh"),(51.4,"ding"),(52.4,"water"),(53.2,"stamp"),(55.2,"whoosh"),(56.3,"stamp"),(57.0,"stamp"),(68.7,"boom"),(73.9,"water"),(75.9,"whoosh"),(76.9,"whoosh"),(94.8,"boom"),(98.4,"whoosh"),(100.1,"whoosh"),(101.5,"stamp"),(111.0,"boom"),(118.1,"whoosh")): put(S[n],O+v(x),.9)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{MODE}.wav"],input=M.tobytes())
out={"169":"1_YouTube_Long_Jetpur_Pradushan_Pinddaan_16x9.mp4","yt":"2_YouTube_Short_Jetpur_Pradushan_Pinddaan_9x16.mp4","ig":"3_Instagram_Jetpur_Pradushan_Pinddaan_9x16.mp4"}[MODE]
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","4M" if not V else "8M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
if V:
    for q in range(int(EL*FPS)): w(endf(q/FPS))
else:
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
    for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
