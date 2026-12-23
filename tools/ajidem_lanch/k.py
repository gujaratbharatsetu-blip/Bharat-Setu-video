# BHARAT SETU: Rajkot Aji Dam / ACB 5 lakh bribe story, 24 Dec 2026. python3 k.py 169|916|yt|ig [still times]
import sys,json,os
from gfx import *
MODE=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=MODE!="169";SH=MODE in("yt","ig");T=Theme(V,"આજીડેમ, રાજકોટ");W,H=T.W,T.H;C=T.card
mp=np.array(json.load(open("map.json")));m_=lambda x:float(np.interp(x,mp[:,0],mp[:,1]))
IN=4.3;AL=m_(9.85);b0=m_(10.2)
o_=dict(aahi=12.67,map=15.87,trap=21.83,afz=28.09,hit=34.25,shu=41.33,far=42.68,ar=47.70,menu=55.22,k307=58.52,pasa=60.51,combo=62.2,gst=65.41,nam=68.0,sep=70.79,asi=74.3,mon=80.01,five=81.6,mogh=83.35,ph=85.65,n1064=88.44,q=92.18,where=93.63,baki=95.19,gun=98.31,pot=101.19,cp=105.06,sav=107.08,bij=108.55,jav=111.48,com=112.89,END=116.3)
c={k:m_(v)-b0 for k,v in o_.items()};END=c["END"]+.25;TOT=AL+IN+END+5.3;O=AL+IN
h=[m_(1.8),m_(3.6),m_(5.05),m_(8.35)]
def cover(im,w,hh,cx=.5,cy=.5):
    r=max(w/im.shape[1],hh/im.shape[0]);q=cv2.resize(im,(int(np.ceil(im.shape[1]*r)),int(np.ceil(im.shape[0]*r))),interpolation=cv2.INTER_AREA if r<1 else cv2.INTER_CUBIC);x=int((q.shape[1]-w)*cx);y=int((q.shape[0]-hh)*cy);return q[y:y+hh,x:x+w].copy()
RAW={n:cv2.imread(f"src/{n}.png") for n in("sign1","sign2","chowki","check","man","post1","post2")}
A_=R+"assets/";RAW.update(cash=cv2.imread(A_+"generated/2026-12-15-junagadh/govt_office_files_cash_symbolic.jpg"),notes=cv2.imread(A_+"stock/unsplash/rupee_roll.jpg"),hand=cv2.imread(A_+"stock/unsplash/rupee_hand.jpg"))
Z=1.12;BW,BH=int(W*Z)//2*2,int(H*Z)//2*2
def soft(n,dark=.62):
    s=cover(RAW[n],BW//8,BH//8);s=cv2.resize(cv2.GaussianBlur(s,(0,0),5),(BW,BH),interpolation=cv2.INTER_CUBIC);return cv2.convertScaleAbs(s,alpha=dark)
def framed(n,mw=None,mh=None):
    im=RAW[n];mw=mw or (960 if V else 1240);mh=mh or (900 if V else 660);r=min(mw/im.shape[1],mh/im.shape[0]);w,hh=int(im.shape[1]*r),int(im.shape[0]*r);q=cv2.resize(im,(w,hh),interpolation=cv2.INTER_CUBIC if r>1 else cv2.INTER_AREA)
    if r>1.2: q=cv2.addWeighted(q,1.5,cv2.GaussianBlur(q,(0,0),2.2),-.5,0)
    b=soft(n);p=40;g=shadowed(w+20,hh+20,p,20,170,16);d=ImageDraw.Draw(g);d.rounded_rectangle((p,p,p+w+20,p+hh+20),18,fill="white");m=Image.new("L",(w,hh));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,hh-1),12,fill=255);g.paste(Image.fromarray(q[...,::-1]),(p+10,p+10),m)
    g=np.array(g);x=(BW-g.shape[1])//2;y=int(BH*(.415 if V else .385))-g.shape[0]//2;y=max(4,y);t=b[y:y+g.shape[0],x:x+g.shape[1]];g=g[:t.shape[0]];al=g[...,3:].astype(np.float32)/255;t[:]=(t*(1-al)+g[...,2::-1]*al).astype(np.uint8);return b
def officer(bg,white=False):
    b=soft(bg,.42);o=cv2.imread("src/officer.png",-1);hh=int(BH*(.80 if V else .97));w=int(o.shape[1]*hh/o.shape[0]);o=cv2.resize(o,(w,hh),interpolation=cv2.INTER_AREA if hh<1199 else cv2.INTER_CUBIC);x=(BW-w)//2 if V else int(BW*.36)-w//2;y=int(BH*.17) if V else BH-hh
    g=cv2.GaussianBlur(np.pad(o[...,3],60),(0,0),22)[60:-60,60:-60]
    t=b[y:y+hh,x:x+w];al=o[...,3:].astype(np.float32)/255;gl=g[...,None].astype(np.float32)/255*.35;t[:]=(t*(1-gl)+255*gl).astype(np.uint8);t[:]=(t*(1-al)+o[...,:3]*al).astype(np.uint8)
    im=Image.fromarray(b[...,::-1]);d=ImageDraw.Draw(im);d.text((BW*(.80 if V else .60),BH*(.33 if V else .40)),"?",font=F(420 if V else 520),fill=(235,40,50),anchor="mm",stroke_width=14,stroke_fill="white");return np.array(im)[...,::-1].copy()
IM={"sign1":framed("sign1"),"sign2":framed("sign2"),"chowki":framed("chowki"),"man":framed("man",mh=1000 if V else 790),"post1":framed("post1",mh=700),"post2":framed("post2"),"check":cover(RAW["check"],BW,BH,.62),"cash":cover(RAW["cash"],BW,BH,.55),"notes":cover(RAW["notes"],BW,BH,.55),"hand":cover(RAW["hand"],BW,BH,.5),"off":officer("sign1"),"off2":officer("check"),"cashd":cv2.convertScaleAbs(cv2.GaussianBlur(cover(RAW["cash"],BW,BH,.5),(0,0),7),alpha=.75),"signd":soft("sign2",.6),"handd":cv2.convertScaleAbs(cv2.GaussianBlur(cover(RAW["notes"],BW,BH,.5),(0,0),7),alpha=.6)}
SY="પ્રતીકાત્મક ફોટો";LAB={k:SY for k in("cash","notes","hand","off","off2")};LAB.update(man="ACBની પોસ્ટમાંનો ફોટો",post1="ACB ગુજરાતની પોસ્ટ",post2="ACB ગુજરાતની પોસ્ટ")
def chip(t):
    f=F(36 if V else 32,0);w=int(tl(t,f))+44;hh=62 if V else 54;im=Image.new("RGBA",(w,hh));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,hh-1),13,fill=(20,20,26,215));d.text((w/2,hh/2+2),t,font=f,fill="white",anchor="mm");return np.array(im)
CH={t:chip(t) for t in set(LAB.values())}
SA=[("sign1",0,h[0]),("cash",h[0],h[1]),("notes",h[1],h[2]),("off",h[2],AL+1)]
SC=[("cashd",0,c["map"]),("MAP",c["map"],c["trap"]),("post1",c["trap"],c["afz"]),("hand",c["afz"],c["afz"]+3.3),("notes",c["afz"]+3.3,c["hit"]),("post1",c["hit"],c["shu"]),("man",c["shu"],c["far"]),("sign2",c["far"],c["ar"]),("post2",c["ar"],c["ar"]+3.2),("signd",c["ar"]+3.2,c["menu"]),("cashd",c["menu"],c["nam"]),("sign1",c["nam"],c["sep"]),("chowki",c["sep"],c["mon"]),("handd",c["mon"],c["ph"]),("signd",c["ph"],c["q"]),("off",c["q"],c["baki"]),("post1",c["baki"],c["gun"]),("check",c["gun"],c["pot"]),("off2",c["pot"],c["cp"]),("sign2",c["cp"],c["com"]),("check",c["com"],END+1)]
LA=[(0,h[0]-.02,C("કલમનો ભાવ!",[("આજીડેમ, ",1),("રાજકોટ",0)])),(h[0]+.03,h[1]-.02,C("પાસાનો પણ ભાવ!",[("બચવું હોય તો ",0),("ચૂકવો!",1)])),(h[1]+.03,h[2]-.02,C("વચેટિયો ઝડપાયો",[("પણ ",0),("અસલી સવાલ બાકી",1)])),(h[2]+.03,h[3],C("પોલીસ કર્મચારી ક્યાં?",[("જેના નામે ",0),("લાંચ મંગાઈ",1)])),(h[3]+.03,AL+1,C("પૂરો અહેવાલ જુઓ",[("જવાબ ",0),("છેલ્લે મળશે",1)]))]
D=lambda a,b,*r:(a+.1,b-.05,C(*r))
LC=[D(c["map"]+.8,c["trap"],"ઉંટવડ, બાબરા",[("નંદની હોટલ, ",1),("ભાવનગર-રાજકોટ હાઈવે",0)]),D(c["trap"],c["afz"],"સાંજે 5:11 વાગ્યે",[("ભાવનગર ACB, ",1),("PI ટી.એસ. રિઝવીની ટીમ",0)]),D(c["afz"],c["afz"]+3.3,"વચેટિયો ઝડપાયો",[("અફઝલ ઉર્ફે જોન કાણીયા, ",1),("રાજકોટ",0)]),D(c["afz"]+3.3,c["hit"],"₹5,00,000 કબજે",[("લાંચની ",0),("પૂરી રકમ મળી",1)]),D(c["hit"],c["shu"],"હિતેશ પરમાર પર આરોપ",[("રાજકોટ શહેરના ",0),("પોલીસ કર્મચારી",1)]),D(c["shu"],c["far"],"પણ શેના માટે?",[("₹5 લાખમાં ",1),("શું વેચાતું હતું?",0)]),D(c["far"],c["ar"],"આજીડેમમાં ગુનો",[("ફરિયાદી સામે ",0),("દારૂબંધી અને અકસ્માત",1)]),D(c["ar"],c["ar"]+3.2,"કલમ 307 ન ઉમેરવા",[("હત્યાના ",0),("પ્રયાસની કલમ",1)]),
D(c["nam"],c["sep"],"આજીડેમ, ફરી એક વાર!",[("નામ ",0),("પહેલી વાર નથી આવ્યું",1)]),D(c["sep"],c["asi"],"20 સપ્ટેમ્બર 2026",[("આજીડેમ પોલીસ ",0),("ચોકીના ગેટ સામે",1)]),D(c["asi"],c["mon"],"₹10,000ની લાંચ!",[("આરોપમાં ",0),("ASI અને GRD જવાન ઝડપાયા",1)]),D(c["q"],c["baki"],"પોલીસ કર્મચારી ક્યાં?",[("હવે ",0),("મોટો સવાલ",1)]),D(c["baki"],c["gun"],"ધરપકડ હજી બાકી!",[("ACB ગુજરાતની ",0),("સત્તાવાર પોસ્ટ",1)]),D(c["gun"],c["pot"],"પાતાળમાંથી શોધે!",[("ગુનેગાર હોય તો ",0),("પોલીસ શોધી લાવે",1)]),D(c["pot"],c["cp"],"પોતાનો કર્મચારી?",[("એને તો ",0),("ACB શોધે છે!",1)]),D(c["cp"],c["bij"],"કમિશનર સાહેબ...",[("રાજકોટ શહેર પોલીસને ",0),("સીધો સવાલ",1)]),D(c["bij"],c["jav"],"બીજી વાર આરોપ!",[("આજીડેમના ગુનામાં ",0),("ફરી લાંચ",1)]),D(c["jav"],c["com"],"જવાબદારી કોની?",[("રાજકોટના ",0),("પોલીસ કમિશનર સાહેબ",1)]),D(c["com"],END+2,"કોમેન્ટમાં લખજો",[("તમારી પાસે ",0),("કોઈએ લાંચ માંગી છે?",1)])]
def rowcard(title,rows,foot,w,rh,hh,k,e0):
    fT,fA,fB=(F(66),F(54),F(42,0)) if V else (F(54),F(48),F(36,0));fh=66 if V else 54;ht=hh+rh*len(rows)+fh
    im,d,p=base(w,ht);d.rounded_rectangle((p,p,p+w,p+hh+20),22,fill=RED);d.rectangle((p,p+hh,p+w,p+hh+20),fill="white");d.text((p+w/2,p+hh/2+3),title,font=fT,fill="white",anchor="mm")
    for i,(e,a,b,r) in enumerate(rows[:k]):
        y=p+hh+i*rh+rh/2;hot=i==k-1;x=p+34
        if hot: d.rounded_rectangle((p+12,y-rh/2+7,p+w-12,y+rh/2-5),14,fill=(253,238,239))
        g=emoji(e,e0);im.alpha_composite(g,(int(x+(e0-g.width)/2),int(y-g.height/2)));d.text((x+e0+28,y-rh*.17),a,font=fA,fill=RED if hot else DK,anchor="lm");d.text((x+e0+28,y+rh*.25),b,font=fB,fill=GR,anchor="lm")
        if r: d.text((p+w-34,y+2),r,font=F(60 if V else 52),fill=RED,anchor="rm")
    d.line((p+30,p+ht-fh,p+w-30,p+ht-fh),fill=(222,223,228),width=2);d.text((p+w/2,p+ht-fh/2+1),foot,font=F(34 if V else 30,0),fill=GR,anchor="mm");return im
def jump(k):
    w,hh=(980,640) if V else (1300,480);im,d,p=base(w,hh);d.text((p+w/2,p+58),"ત્રણ મહિનામાં મોંઘવારી!",font=F(66 if V else 58),fill=DK,anchor="mm");by=p+hh-84
    for i,(x,bh,a,b,col) in enumerate([(.27,34,"₹10,000","સપ્ટેમ્બર",(150,152,160)),(.72,hh-300,"₹5,00,000","ડિસેમ્બર",RED)][:k]):
        X=p+w*x;d.rounded_rectangle((X-110,by-bh,X+110,by),12,fill=col);d.text((X,by-bh-42),a,font=F(76 if i else 58),fill=col if i else DK,anchor="mm");d.text((X,by+42),b,font=F(44,0),fill=GR,anchor="mm")
    d.line((p+40,by,p+w-40,by),fill=(120,122,130),width=4)
    if k==3: d.rounded_rectangle((p+w*.5-105,by-150,p+w*.5+85,by-66),16,fill=DK);d.text((p+w*.5-10,by-106),"50 ગણું!",font=F(42),fill="white",anchor="mm")
    return im
def phone(k):
    w,hh=(980,470) if V else (1240,390);im,d,p=base(w,hh);g=emoji("📞",110);im.alpha_composite(g,(p+50,p+int(hh*.40)-55));d.text((p+w/2+50,p+58),"ખેલ બગાડ્યો એક જ નંબરે",font=F(56 if V else 52),fill=DK,anchor="mm")
    for i,q in enumerate("1064"):
        x=p+(230 if V else 340)+i*(175 if V else 190);on=k>i;d.rounded_rectangle((x,p+120,x+150,p+hh-110),18,fill=RED if on else (228,229,233));d.text((x+75,p+(hh+10)/2+6),q if on else "",font=F(150),fill="white",anchor="mm")
    d.text((p+w/2,p+hh-52),"ACB ગુજરાત, ટોલ ફ્રી નંબર",font=F(46,0),fill=GR,anchor="mm");return im
SW=980 if V else 1240
MN=[("⚖️","કલમ 307 કઢાવવી","હત્યાના પ્રયાસની કલમ","✔"),("🚫","પાસાથી મુક્તિ","અટકાયત ટાળવા","✔"),("🍱","આખું કોમ્બો પેક","બંને સાથે, ફક્ત","₹5 લાખ"),("🧾","GSTનું બિલ","માંગવું નહીં!","✖")]
MN=[(a,b,x,r if r[0]=="₹" else "") for a,b,x,r in MN]
AK=[("⚖️","કલમ 307 ન ઉમેરવા","હત્યાના પ્રયાસની કલમ",""),("🚫","પાસાની કાર્યવાહી ન કરવા","અટકાયતી પગલાં","")]
HT=[("☕","ચા","લોકો આ માટે જાય",""),("🍛","નાસ્તો","આ પણ મળે",""),("💰","₹5 લાખની લાંચ!","અહીં તો આ પીરસાઈ","")];TH=[-.05,.6,1.2,c["aahi"]+.4]
TM=[c["menu"]+.1,c["k307"],c["pasa"],c["combo"],c["gst"]];TA=[c["ar"]+3.25,c["ar"]+3.6,c["ar"]+4.7];TJ=[c["mon"]+.1,c["mon"]+.8,c["five"],c["mogh"]];TP=[c["ph"]+.1]+[c["n1064"]+i*.3 for i in range(4)]
ST=[States(T,[rowcard("હોટલમાં શું મળે?",HT,"કટાક્ષ ગ્રાફિક",SW,160 if V else 130,116 if V else 90,k,104 if V else 88) for k in range(4)],TH,c["map"]-.03),States(T,[rowcard("₹5 લાખ શેના માટે?",AK,"આરોપ, સ્રોત: ACB ગુજરાત",SW,150 if V else 122,110 if V else 86,k,96 if V else 80) for k in(0,1,2)],TA,c["menu"]-.03),States(T,[rowcard("આજનું મેનુ કાર્ડ",MN,"કટાક્ષ ગ્રાફિક",SW,160 if V else 122,116 if V else 86,k,104 if V else 84) for k in range(5)],TM,c["nam"]-.03),States(T,[jump(k) for k in range(4)],TJ,c["ph"]-.03),States(T,[phone(k) for k in range(5)],TP,c["q"]-.03)]
def desk():
    a,b="અહેવાલ","ભારત સેતુ ન્યૂઝ ડેસ્ક";fa,fb=F(40 if V else 34,0),F(54 if V else 46);w=int(max(tl(b,fb),tl(a,fa)))+75;hh=165 if V else 142;p=24
    im=shadowed(w,hh,p,16,140,10);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+hh),16,fill="white");d.rounded_rectangle((p,p,p+16,p+hh),8,fill=RED);d.text((p+42,p+hh*.27),a,font=fa,fill=RED,anchor="lm");d.text((p+42,p+hh*.66),b,font=fb,fill=DK,anchor="lm");return np.array(im)
RP=desk()
def stamp():
    f=F(120 if V else 104);t="ધરપકડ બાકી";w=int(tl(t,f))+110;hh=int(f.size*1.7);im=Image.new("RGBA",(w+40,hh+40));d=ImageDraw.Draw(im);d.rounded_rectangle((20,20,20+w,20+hh),20,fill=(255,255,255,235),outline=(200,16,30),width=12);d.text((20+w/2,20+hh/2+6),t,font=f,fill=(200,16,30),anchor="mm");return np.array(im.rotate(9,Image.BICUBIC,expand=True))
SP=stamp();import gfx;gfx.MapScene.PIN=(696,688);ms=MapScene(T)
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((760,580) if V else (560,425),Image.LANCZOS)
    y=360 if V else 50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+(90 if V else 45);d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(56 if V else 52,0),fill=GR,anchor="mm");y+=130 if V else 105
    f=F(64 if V else 58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=170 if V else 125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(46 if V else 42,0),fill=GR,anchor="mm");y+=80 if V else 68;d.text((W/2,y),"9326358974",font=F(76 if V else 64,0),fill=RED,anchor="mm")
    d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EL=3.3;qE=h[3]
def shape(w,h_,fn):
    k=3;im=Image.new("RGBA",(w*k,h_*k));fn(ImageDraw.Draw(im),k);return np.array(im.resize((w,h_),Image.LANCZOS))
if SH:
    def mk():
        im=Image.new("RGBA",(W,H));d=ImageDraw.Draw(im);d.text((W/2,530),"પૂરો વીડિયો જુઓ",font=F(128),fill=RED,anchor="mm",stroke_width=12,stroke_fill="white")
        w,h_=960,540;x,y=60,640;im.alpha_composite(shadowed(w+16,h_+16,40,24,170,18),(x-48,y-48));d=ImageDraw.Draw(im);d.rounded_rectangle((x-8,y-8,x+w+8,y+h_+8),24,fill="white")
        t=Image.open("BharatSetu_Ajidem_Lanch_thumbnail_16x9.jpg").convert("RGB").resize((w,h_),Image.LANCZOS);m=Image.new("L",(w,h_));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h_-1),18,fill=255);im.paste(t,(x,y),m);return np.array(im)
    EN=mk();f_=F(62,0);t_="નીચે આપેલી લિંક પર ક્લિક કરો" if MODE=="yt" else "YouTube પર, લિંક બાયોમાં છે";w_=int(tl(t_,f_))+100;im=shadowed(w_,124,30,62,130,12);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w_,154),62,fill=RED);d.text((30+w_/2,94),t_,font=f_,fill="white",anchor="mm");PL=np.array(im)
    pb=lambda r:shape(2*r+8,2*r+8,lambda d,k:(d.ellipse((0,0,(2*r+8)*k-1,(2*r+8)*k-1),fill="white"),d.ellipse((6*k,6*k,(2*r+2)*k,(2*r+2)*k),fill=RED),d.polygon([((r+4-r*.28)*k,(r+4-r*.48)*k),((r+4-r*.28)*k,(r+4+r*.48)*k),((r+4+r*.52)*k,(r+4)*k)],fill="white")))
    PB=[pb(r) for r in range(68,81)];AR_=shape(150,80,lambda d,k:(d.line([(14*k,14*k),(75*k,62*k),(136*k,14*k)],fill="white",width=30*k,joint="curve"),d.line([(18*k,16*k),(75*k,60*k),(132*k,16*k)],fill=RED,width=17*k,joint="curve")))
    BG=cv2.addWeighted(cv2.resize(IM["signd"],(W,H)),.3,np.full((H,W,3),255,np.uint8),.7,0)
def endf(t):
    fr=BG.copy();T.blit(fr,T.ov,0,0);i=ease(t/.35);T.blit(fr,EN,0,(1-i)*160,i);r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,540-r.shape[1]//2,910-r.shape[0]//2,ease((t-.25)/.25))
    j=ease((t-.3)/.3);T.blit(fr,PL,(W-PL.shape[1])//2,1235+(1-j)*60,j)
    if t>.6:
        for n in(0,1): T.blit(fr,AR_,(W-150)//2,1400+n*58+14*np.sin(t*2*np.pi*1.4),ease((t-.6)/.2)*(.55+.45*np.sin(t*2*np.pi*1.4-n*1.1)))
    return fr
RT=c["cp"]
def raw(s,t,mute,idx):
    n,t0,t1=s
    if n=="MAP": return ms.frame(t,t0,t1)
    u=min(1,(t-t0)/max(t1-t0,.1));u=u if idx%2==0 else 1-u;z=1.0+(Z-1)*(.15+.85*u);k=W*z/BW;punch=1+.06*(1-ease((t-t0)/.35));k*=punch
    M=np.float32([[k,0,W/2-BW/2*k],[0,k,H*.42-BH*.42*k]]);x0=H*.42-BH*.42*k
    if x0>0: M[1,2]=0
    if BH*k+M[1,2]<H: M[1,2]=H-BH*k
    q=cv2.warpAffine(IM[n],M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if mute: q=cv2.addWeighted(q,.65,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.35,-4)
    return q
def draw(fr,part,t,s):
    T.blit(fr,T.ov,0,0);G=t if part=="A" else O+t
    if s[0]!="MAP": T.watermark(fr,G)
    rp=part=="C" and t>=RT;l=LAB.get(s[0])
    if l and not rp: T.blit(fr,CH[l],40,220 if V else 40)
    if part=="C" and c["baki"]+1.0<=t<c["gun"]:
        i=ease((t-c["baki"]-1.0)/.18);a=SP;z=1.7-.7*i
        if z>1.01: a=cv2.resize(SP,None,fx=z,fy=z)
        cx,cy=(W*.62,H*.245) if V else (W*.60,H*.165);T.blit(fr,a,cx-a.shape[1]/2,cy-a.shape[0]/2,i)
    T.cards(fr,LA if part=="A" else LC,t)
    if part=="C":
        for q in ST: q.draw(fr,t)
    if rp: i=ease((t-RT)/.4);T.blit(fr,RP,16-(1-i)*760,200 if V else 24,i)
def play(S,part,sink,stop):
    prev=None;i=0
    for x,s in enumerate(S):
        n=int(round(min(s[2],stop)*FPS))-i
        for j in range(n):
            t=i/FPS;fr=raw(s,t,part=="A",x)
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j>=n-1: last=fr.copy()
            draw(fr,part,t,s);sink(fr);i+=1
        if n>0: prev=last
EC=endcard()
if STILL:
    o=[]
    for x in STILL:
        if SH and x>=qE: o.append(endf(x-qE));continue
        part,t=("A",x) if x<AL else ("C",x-O)
        if t>=END: o.append(EC);continue
        S=SA if part=="A" else SC;i=[j for j,s in enumerate(S) if s[1]<=t<s[2]][0];fr=raw(S[i],t,part=="A",i);draw(fr,part,t,S[i]);o.append(fr)
    r=[cv2.resize(x,(W//3,H//3),interpolation=cv2.INTER_AREA) for x in o];n=6 if V else 3
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st{MODE}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));print("AL",AL,"O",O,"TOT",TOT,{k:round(v+O,1) for k,v in c.items()});sys.exit()
if SH: TOT=qE+EL
M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx();t_=np.arange(int(1.1*SR))/SR;S["boom"]=st2(np.sin(2*np.pi*(48*t_+14*np.exp(-t_*9)))*np.exp(-t_*4)*.42)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
put(S["boom"],0)
for a,_,_ in LA[1:4 if SH else 5]: put(S["whoosh"],a);put(S["boom"],a+.15,.8)
if SH: put(vs(0,qE),0);put(vs(qE,AL),qE+.12);put(fade(bed(TOT,.05),.1,.3),0);put(S["whoosh"],qE);put(S["stamp"],qE+.3,.8);put(S["ding"],qE+1.5,.9);put(S["ding"],qE+2.1,.6)
else:
    put(vs(0,AL),0);put(load(R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4"),AL);put(vs(b0,b0+END),O);put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6);put(fade(bed(AL,.05),.3,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O)
    for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+max(a,0));put(S["boom" if i in(2,8,11,14,17) else "stamp" if i in(3,4,10) else "ding"],O+max(a,0)+.28,.9)
    for tt in([0]+TH[1:],TA,TM,TJ,TP):
        put(S["whoosh"],O+tt[0])
        for x in tt[1:]: put(S["ding"],O+x,.7)
    put(S["boom"],O+c["five"],1.1);put(S["boom"],O+c["baki"]+1.1,1.2);put(S["stamp"],O+c["baki"]+1.1,1)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix{MODE}.wav"],input=M.tobytes())
out="BharatSetu_Ajidem_Lanch_"+{"916":"9x16","169":"16x9","yt":"10sec_YouTube","ig":"10sec_Instagram"}[MODE]+".mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(fr.tobytes())
if SH:
    play(SA,"A",w,qE)
    for i in range(int(round(TOT*30))-int(round(qE*30))): w(endf(i/30))
else:
    play(SA,"A",w,AL);e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE).stdout)
    play(SC,"C",w,END)
    for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
