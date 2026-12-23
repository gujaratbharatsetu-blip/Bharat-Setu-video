import sys,json
from gfx import *
FMT=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=FMT=="916";T=Theme(V,"છતડીયા, ધારી, અમરેલી" if V else "છતડીયા, તા. ધારી, જિ. અમરેલી");W,H=T.W,T.H
AL,IN=9.7,4.3;V0=9.7;C1=37.17;C2=56.2;G1=9.4;G2=11.0
def B(v): return v-V0+(G1 if v>C1+.001 else 0)+(G2 if v>C2+.001 else 0)
END=B(100.8);TOT=AL+IN+END+5.3
B1=B(C1)+.15;B2=B(C2)+.15   # bites start (body time)
PV={"956":[(0,.53,.5,1.0),(90,.53,.5,1.0)],"956w":[(0,.60,.5,1.0),(90,.60,.5,1.0)],"960":[(0,.36,.5,1.0),(9.7,.40,.5,1.0)],"961":[(0,.62,.5,1.0),(5,.70,.5,1.0),(10,.66,.5,1.0)],"962":[(0,.80,.5,1.0),(80,.80,.5,1.0)],"962c":[(0,.42,.5,1.0),(80,.56,.5,1.0)],"958":[(0,.24,.5,1.0),(18,.24,.5,1.0)],"965":[(0,.55,.5,1.0),(8,.58,.5,1.0),(15.6,.50,.5,1.0)],"966":[(0,.60,.5,1.0),(7,.62,.5,1.0)],"967":[(0,.42,.5,1.0),(8.2,.60,.5,1.0)]}
PH={k:[(0,.5,.5,1.0),(12,.5,.5,1.07)] for k in PV};PH["962"]=[(0,.55,.45,1.0),(80,.55,.45,1.0)];PH["962c"]=[(0,.5,.45,1.05),(80,.5,.45,1.05)]
def view(clip,tc):
    k=(PV if V else PH)[clip];ts=[a[0] for a in k];return [float(np.mean([np.interp(tc+d,ts,[a[i] for a in k]) for d in(-.3,-.15,0,.15,.3)])) for i in(1,2,3)]
GFX=("MAP","PHONE","FIR","PLOT")
SA=[("966",2.2,1,0,2.9),("960",.5,.9,2.9,6.5),("962c",64,1,6.5,AL)]
SC=[("MAP",0,1,0,B(13.25)),("965",8.6,1,B(13.25),B(17.2)),("961",.2,1,B(17.2),B(21.32)),("PHONE",0,1,B(21.32),B(30.62)),("967",0,1,B(30.62),B(C1)+.07),
("956",11.57,1,B(C1)+.07,B1+9.18),("PHONE",0,1,B1+9.18,B(44)),("960",.6,1,B(44),B(52.1)),("FIR",0,1,B(52.1),B(C2)+.07),("962",44.42,1,B(C2)+.07,B2+4.65),("962",60.1,1,B2+4.65,B2+10.78),
("965",5.5,1,B2+10.78,B(62.35)),("PLOT",0,1,B(62.35),B(75.45)),("956w",46,1,B(75.45),B(82.35)),("958",3,1,B(82.35),B(88.85)),("967",3.5,1,B(88.85),B(91.88)),("962c",8,1,B(91.88),B(94.1)),("PHONE",0,1,B(94.1),B(97.35)),("966",0,1,B(97.35),END)]
C=T.card
LA=[(0,2.85,C("આખું ગામ દોડ્યું!",[("રાત્રે સીધું ",0),("પોલીસ સ્ટેશન",1)])),(2.95,6.42,C("ઝઘડો પ્લોટનો!",[("વીડિયોમાં ",0),("આખેઆખો સમાજ",1)])),(6.55,AL+1,C("ઝઘડો કોની વચ્ચે?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
LC=[(.8,B(13.2),C("છતડીયા",[("ધારી ",1),("તાલુકો, અમરેલી જિલ્લો",0)])),(B(13.4),B(17.15),C("100થી વધુ લોકો",[("એકસાથે ",0),("ધારી પોલીસ સ્ટેશને",1)])),
(B(17.35),B(21.25),C("આગેવાનો પણ!",[("જિ. પંચાયત સદસ્ય, ",0),("સરપંચ પ્રતિનિધિ",1)])),(B(21.9),B(25.25),C("વીડિયો પર વીડિયો!",[("સોશિયલ મીડિયામાં ",0),("વાયરલ",1)])),
(B(25.4),B(30.55),C("ગ્રામજનોનો આક્ષેપ",[("હેતુ: ",0),("બે સમાજને સામસામે લાવવા",1)])),(B(30.75),B(35.1),C("વાહ રે ડિજિટલ!",[("એકતા બનતાં ",0),("પેઢીઓ લાગે",1)])),(B(35.2),B(C1),C("મોબાઈલ પૂરતો!",[("એકતા ",0),("તોડવા માટે",1)])),
(B1+.3,B1+9.1,C("ગામ આખું ભેગું!",[("બાઈટ: ",1),("ગ્રામજન, છતડીયા",0)])),
(B(37.5),B(41.8),C("3 દિવસથી...",[("ધમકીભર્યા શબ્દો: ",0),("ગ્રામજનો",1)])),(B(41.9),B(43.95),C("ગામમાં પણ આવ્યા!",[("ગ્રામજનોનું ",0),("કહેવું છે",1)])),
(B(50.6),B(52.05),C("મામલો શાંત",[("પોલીસ ",0),("બંદોબસ્ત વચ્ચે",1)])),
(B2+.3,B2+4.6,C("કાયદો હાથમાં ન લેતા!",[("બાઈટ: ",1),("પોલીસ અધિકારી, ધારી",0)])),(B2+4.75,B2+10.7,C("તમને ન્યાય મળશે",[("બાઈટ: ",1),("પોલીસ અધિકારી, ધારી",0)])),
(B(56.45),B(60.75),C("હવે મૂળ સવાલ!",[("ઝઘડો હતો ",0),("કોની વચ્ચે?",1)])),(B(60.88),B(62.3),C("બે સમાજ વચ્ચે? ના!",[("ગ્રામજનોના ",0),("કહેવા મુજબ",1)])),
(B(75.7),B(79.2),C("160+ પરિવાર",[("કોળી સમાજના, ",0),("ગામમાં વસે છે",1)])),(B(79.35),B(82.3),C("આક્ષેપો નકાર્યા!",[("ગ્રામજનો કહે છે: ",0),("પાયાવિહોણા",1)])),
(B(88.98),B(91.8),C("સામો પક્ષ?",[("જવાબ મળશે, ",0),("તો એ પણ બતાવીશું",1)])),(B(92),B(94.05),C("પ્લોટનો ફેંસલો?",[("એ તો ",0),("કાયદો કરશે",1)])),(B(94.15),B(97.3),C("વીડિયોનો ફેંસલો?",[("ઝેર ઘોળે એનો ",0),("હિસાબ કોણ કરશે?",1)])),(B(97.45),END+1,C("કોમેન્ટમાં લખજો",[("તમારો મત ",0),("શું છે?",1)]))]
def tick(T,title,items,e):
    V=T.V;w=960 if V else 1240;rh=98 if V else 76;hh=120 if V else 92;h=hh+rh*len(items)+20;out=[]
    for k in range(len(items)+1):
        im,d,p=base(w,h);d.rounded_rectangle((p,p,p+w,p+hh),22,fill=RED);d.rectangle((p,p+hh-24,p+w,p+hh),fill=RED);d.text((p+36,p+hh/2+4),title,font=F(62 if V else 50),fill="white",anchor="lm");g=emoji(e,78 if V else 60);im.alpha_composite(g,(p+w-g.width-30,p+int(hh/2-g.height/2)))
        for i,t in enumerate(items[:k]):
            y=p+hh+10+i*rh+rh/2;hot=i==k-1;r=26 if V else 21;x=p+62;d.ellipse((x-r,y-r,x+r,y+r),fill=RED if hot else (150,152,160));d.line([(x-r*.45,y),(x-r*.08,y+r*.4),(x+r*.5,y-r*.38)],fill="white",width=6,joint="curve")
            f=F(52 if V else 43,0)
            while tl(t,f)>w-150: f=F(f.size-1,0)
            d.text((x+r+24,y+4),t,font=f,fill=RED if hot else DK,anchor="lm")
        out.append(im)
    return out
def officers(T):
    w=980 if T.V else 1240;rows=[("કે.બી. જાડેજા","પી.આઈ., ધારી: માર્ગદર્શન"),("આર.વી. રાઠોડ","પી.એસ.આઈ.: બંદોબસ્ત")];out=[]
    hh,rh=(110,150) if T.V else (84,112)
    for k in range(3):
        im,d,p=base(w,hh+2*rh+20);d.rounded_rectangle((p,p,p+w,p+hh),22,fill=RED);d.rectangle((p,p+hh-24,p+w,p+hh),fill=RED);d.text((p+36,p+hh/2+4),"પોલીસ પહોંચી",font=F(58 if T.V else 46),fill="white",anchor="lm");g=emoji("🚓",80 if T.V else 62);im.alpha_composite(g,(p+w-g.width-34,p+int(hh/2-g.height/2)))
        for i,(a,b) in enumerate(rows[:k]):
            y=p+hh+10+i*rh;d.text((p+44,y+rh*.33),a,font=F(62 if T.V else 48),fill=RED if i==k-1 else DK,anchor="lm");d.text((p+44,y+rh*.74),b,font=F(44 if T.V else 36,0),fill=GR,anchor="lm")
        out.append(im)
    return out
ST=[States(T,officers(T),[B(44.1),B(44.95),B(47.0)],B(50.5)),States(T,tick(T,"ગામની માંગ",["કાયદેસર કાર્યવાહી કરો","ગામમાં આવીને માફી માંગો"],"📢"),[B(82.45),B(84.4),B(85.9)],B(88.8))]
BGW=np.full((H,W,3),(248,247,246),np.uint8)
for q in range(-H,W,64): cv2.line(BGW,(q,H),(q+H,0),(241,240,238),18,cv2.LINE_AA)
def pc(w,h,fn,k=2):
    im=Image.new("RGBA",(int(w*k),int(h*k)));fn(ImageDraw.Draw(im),k,im);return np.array(im.resize((int(w),int(h)),Image.LANCZOS))
def txt(t,z,c,b=1,bg=None):
    f=F(z,b);w=int(tl(t,f))+(60 if bg else 30);im=Image.new("RGBA",(w,int(z*1.7)));d=ImageDraw.Draw(im)
    if bg: d.rounded_rectangle((0,0,w-1,im.height-1),16,fill=bg)
    d.text((w/2,im.height/2+3),t,font=f,fill=c,anchor="mm");return np.array(im)
def mid(fr,a,x,y,op=1.): T.blit(fr,a,x-a.shape[1]/2,y-a.shape[0]/2,op)
def pop(u): u=min(1,max(0,u));return 1+.0*u if u>=1 else max(.01,1-(1-u)**3)
def sc(a,k): return a if abs(k-1)<.01 else cv2.resize(a,(max(2,int(a.shape[1]*k)),max(2,int(a.shape[0]*k))),interpolation=cv2.INTER_AREA)
# ---- phone scene
pw,ph_=(430,800) if V else (300,560)
def phone(col):
    def f(d,k,im):
        d.rounded_rectangle((0,0,pw*k-1,ph_*k-1),54*k,fill=(28,28,34));m=16*k;d.rounded_rectangle((m,m,pw*k-m,ph_*k-m),42*k,fill=col);d.rounded_rectangle((pw*k*.36,m+8*k,pw*k*.64,m+30*k),12*k,fill=(28,28,34))
        cx,cy=pw*k/2,ph_*k*.42;r=pw*k*.17;d.ellipse((cx-r,cy-r,cx+r,cy+r),fill="white");d.polygon([(cx-r*.3,cy-r*.5),(cx-r*.3,cy+r*.5),(cx+r*.55,cy)],fill=RED)
        for i,wd in enumerate((.62,.44)): d.rounded_rectangle((m*2.6,ph_*k*(.80+i*.055),pw*k*wd,ph_*k*(.80+i*.055)+16*k),8*k,fill=(255,255,255,190))
        d.rounded_rectangle((m*2.6,ph_*k*.93,pw*k-m*2.6,ph_*k*.93+8*k),4*k,fill=(255,255,255,120));d.rounded_rectangle((m*2.6,ph_*k*.93,pw*k*.5,ph_*k*.93+8*k),4*k,fill=(230,40,50))
    a=Image.fromarray(pc(pw,ph_,f));o=Image.new("RGBA",(pw+80,ph_+80));s_=Image.new("RGBA",o.size);s_.paste((0,0,0,130),(40,54),a.getchannel("A"));o=Image.alpha_composite(o,s_.filter(ImageFilter.GaussianBlur(16)));o.alpha_composite(a,(40,40));return o
PHS=[np.array(phone(c).rotate(r,Image.BICUBIC,expand=True)) for c,r in(((70,84,120),9),((120,60,66),-9),((44,50,66),0))]
IC=[np.array(emoji(e,96 if V else 74)) for e in("🔁","💬","📲","⚠️")]
def fphone(t,s):
    u=t-s[3];fr=BGW.copy();cx,cy=W/2,(760 if V else 400);dx=250 if V else 330
    for i,(x,dl) in enumerate(((-dx,.55),(dx,.95),(0,0))):
        e=ease((u-dl)/.5)
        if e>0: mid(fr,PHS[i],cx+x,cy+(1-e)*H*.4+(0 if i==2 else 30)+7*np.sin(t*1.6+i*2),e)
    for i,a in enumerate(IC):
        q=((u*.32+i*.25)%1);x=cx+(-1 if i%2 else 1)*((390 if V else 720)+40*np.sin(q*7+i))
        if u>1: mid(fr,a,x,cy+(420 if V else 300)-q*(820 if V else 600),min(1,q*5,(1-q)*4))
    return fr
# ---- FIR scene
def sil(on):
    r=70 if V else 66
    return pc(2*r+10,int(2.5*r),lambda d,k,im:(d.ellipse((r*.6*k,0,(r*1.4+10)*k,r*.9*k),fill=on),d.pieslice((5*k,r*1.0*k,(2*r+5)*k,r*3.6*k),180,360,fill=on)))
S0,S1=sil((205,206,212)),sil((95,97,108));TF=[txt("6 લોકો સામે ગુનો",128 if V else 120,RED),txt("મીડિયા અહેવાલ મુજબ",54 if V else 50,"white",0,RED),txt("આક્ષેપો સાબિત થવાના બાકી છે",50 if V else 46,GR,0)]
def ffir(t,s):
    u=t-s[3];fr=BGW.copy();n=6;gx=(300 if V else 220);x0=W/2-(gx if V else gx*2.5)
    for i in range(6):
        x,y=(x0+(i%3)*gx,560+(i//3)*250) if V else (x0+i*gx,330);mid(fr,S1 if u>.35+i*.16 else S0,x,y)
    y=1010 if V else 560;e=ease((u-.9)/.35);mid(fr,sc(TF[0],1+.5*(1-e)),W/2,y,e);mid(fr,TF[1],W/2,y+(150 if V else 140),ease(u/.4));mid(fr,TF[2],W/2,y+(270 if V else 250),ease((u-1.6)/.4));return fr
# ---- plot scene
hw=300 if V else 340
def house(col):
    h=hw
    return pc(h,h,lambda d,k,im:(d.rectangle((h*.12*k,h*.42*k,h*.88*k,h*k),fill=(245,232,214)),d.polygon([(0,h*.46*k),(h*.5*k,h*.06*k),(h*k,h*.46*k)],fill=col),d.rectangle((h*.42*k,h*.62*k,h*.6*k,h*k),fill=(120,78,50)),d.rectangle((h*.2*k,h*.56*k,h*.34*k,h*.72*k),fill=(120,175,215)),d.rectangle((h*.68*k,h*.56*k,h*.8*k,h*.72*k),fill=(120,175,215))))
HA,HB=house((176,60,52)),house((66,92,140))
pzw,pzh=(330,190) if V else (460,200)
def plot(d,k,im):
    a=pzw*k;b=pzh*k;d.polygon([(a*.16,4*k),(a*.84,4*k),(a-4*k,b-4*k),(4*k,b-4*k)],fill=(206,178,132),outline=RED,width=8*k);d.text((a/2,b*.55),"પ્લોટ",font=F(70*k),fill=DK,anchor="mm")
PZ=pc(pzw,pzh,plot);QM=txt("?",190 if V else 170,RED)
fz=54 if V else 48;TP=[txt("વિવાદ: એક પ્લોટ",84 if V else 78,RED),txt("પરિવાર 1",fz,"white",0,(120,60,55)),txt("પરિવાર 2",fz,"white",0,(66,92,140)),txt("બંને એક જ કોળી સમાજના",72 if V else 66,"white",1,RED),txt("ગ્રામજનોના કહેવા મુજબ",42 if V else 38,GR,0)]
P2=[C("કબજાનો આક્ષેપ",[("એક પરિવારનો ",0),("બીજા સામે",1)]),C("બે સમાજનો રંગ!",[("કારણ કે સરપંચ ",0),("પાટીદાર સમાજના",1)])]
def fplot(t,s):
    fr=BGW.copy();v=lambda q:t-B(q);y=(940 if V else 520);cx=W/2;cv2.rectangle(fr,(0,y),(W,y+(230 if V else 190)),(176,214,190),-1)
    dx=370 if V else 560;e=ease(v(62.5)/.4);mid(fr,PZ,cx,y+(110 if V else 90),e);mid(fr,TP[0],cx,520 if V else 130,e);mid(fr,TP[4],cx,620 if V else 212,e)
    for im,sg,q,l in((HA,-1,64.4,TP[1]),(HB,1,64.75,TP[2])):
        e=ease(v(q)/.45);mid(fr,im,cx+sg*(dx+(1-e)*400),y-hw/2+60,e);mid(fr,l,cx+sg*dx,y+(170 if V else 135),e)
    a=v(65.6)
    if 0<a and v(66.85)<0: e=ease(a/.3);mid(fr,sc(TP[3],1+.4*(1-e)),cx,1240 if V else 830,e)
    if v(64.0)<0 or v(66.95)>0: mid(fr,QM,cx,y-90+10*np.sin(t*4),min(1,max(0,v(63))/.3) if v(64)<0 else 1)
    return fr
LC+=[(B(66.95),B(70.75),P2[0]),(B(71.0),B(75.4),P2[1])]
def lab(t):
    f=F(34 if V else 28,0);w=int(tl(t,f))+36;im=Image.new("RGBA",(w,60 if V else 50));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,im.height-1),10,fill=(20,20,26,170));d.text((w/2,im.height/2+2),t,font=f,fill="white",anchor="mm");return np.array(im)
LB=[(B(21.32),B(30.62),lab("ગ્રાફિક રજૂઆત")),(B1+9.18,B(44),lab("ગ્રાફિક રજૂઆત")),(B(94.1),B(97.35),lab("ગ્રાફિક રજૂઆત"))]
def reporter():
    a,b="અહેવાલ","રસીદ સુમરા";fa,fb=F(40 if V else 34,0),F(62 if V else 54);w=int(tl(b,fb))+75;h=165 if V else 142;p=24
    im=shadowed(w,h,p,16,140,10);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+16,p+h),8,fill=RED);d.text((p+42,p+h*.27),a,font=fa,fill=RED,anchor="lm");d.text((p+42,p+h*.66),b,font=fb,fill=DK,anchor="lm");return np.array(im)
RP=reporter();RT=B(98.45)
def rpt(fr,t):
    if t>=RT: i=ease((t-RT)/.4);T.blit(fr,RP,16-(1-i)*560,200 if V else 24,i)
ms=MapScene(T)
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((760,580) if V else (560,425),Image.LANCZOS)
    y=360 if V else 50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+(90 if V else 45);d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(56 if V else 52,0),fill=GR,anchor="mm");y+=130 if V else 105
    f=F(64 if V else 58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=170 if V else 125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(46 if V else 42,0),fill=GR,anchor="mm");y+=80 if V else 68;d.text((W/2,y),"9326358974",font=F(76 if V else 64,0),fill=RED,anchor="mm")
    d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def draw(fr,part,t):
    T.blit(fr,T.ov,0,0);G=t if part=="A" else AL+IN+t
    if not(part=="C" and any(x[0] in GFX and x[3]<=t<x[4] for x in SC)): T.watermark(fr,G)
    T.cards(fr,LA if part=="A" else LC,t)
    if part=="C":
        for s in ST: s.draw(fr,t)
        rpt(fr,t)
        for a,b,im in LB:
            if a<=t<b: T.blit(fr,im,24,200 if V else 28,min(1,(t-a)/.3))
def raw(cl,f,tc,t,s,mute):
    if cl=="MAP": return ms.frame(t,s[3],s[4])
    if cl=="PHONE": return fphone(t,s)
    if cl=="FIR": return ffir(t,s)
    if cl=="PLOT": return fplot(t,s)
    return T.fit(f,*view(cl,tc),mute)
def play(S,part,sink):
    prev=None;N=int(round(S[-1][4]*FPS));i=0
    for s in S:
        cl,ss,sp,t0,t1=s;n=int(round(t1*FPS))-i;it=frames(f"raw/{cl[:3]}.mp4",ss,n,sp) if cl not in GFX else (None for _ in range(n))
        for j,f in enumerate(it):
            t=i/FPS;fr=raw(cl,f,ss+j/FPS*sp,t,s,part=="A")
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            keep=fr.copy() if j>=n-1 else None;draw(fr,part,t);sink(fr);i+=1
            if keep is not None: last=keep
        prev=last
if STILL:
    o=[]
    for x in STILL:
        part,t=("A",x) if x<AL else ("C",x-AL-IN)
        if part=="C" and t>=END: o.append(EC);continue
        for s in(SA if part=="A" else SC):
            if s[3]<=t<s[4]: break
        cl,ss,sp,t0,t1=s;tc=ss+(t-t0)*sp;f=None if cl in GFX else list(frames(f"raw/{cl[:3]}.mp4",max(0,tc-.05),2))[-1];fr=raw(cl,f,tc,t,s,part=="A");draw(fr,part,t);o.append(fr)
    r=[cv2.resize(x,(W//3,H//3),interpolation=cv2.INTER_AREA) for x in o];n=6 if V else 3
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st{FMT}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));sys.exit()
# ---- sound
M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL+IN
BAF="highpass=f=110,afftdn=nr=8:nf=-38,equalizer=f=3000:t=q:w=1.0:g=2,acompressor=threshold=-22dB:ratio=3:attack=8:release=150:makeup=2,loudnorm=I=-16:TP=-1.5"
put(vs(0,9.65),0);put(load(R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4"),AL)
put(vs(V0,C1),O);put(vs(C1,C2),O+B(C1+.01)-.01);put(vs(C2,100.8),O+B(C2+.01)-.01)
def bite(f,a,b,t): x=load(f"raw/{f}.mp4",a-1,b+1,BAF);put(fade(x[int(SR):int((b-a+1)*SR)],.03,.06),O+t,1.0)
bite("956",11.65,20.72,B1);bite("962",44.5,49.12,B2);bite("962",60.1,66.12,B2+4.65)
amb=lambda f,a,b,t,g:put(fade(load(f"raw/{f}.mp4",a,b,"highpass=f=120,loudnorm=I=-20:TP=-3"),.15,.4),t,g)
amb("966",0,6.9,0,.16);amb("965",8.6,12.6,O+B(13.25),.12);amb("967",0,6.5,O+B(30.62),.08);amb("960",.6,8.7,O+B(44),.10);amb("966",0,3.4,O+B(97.35),.08)
put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
b=bed(AL,.05);k=int(.3*SR);b[:k]*=np.linspace(0,1,k)[:,None];put(fade(b,.01,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O)
put(S["stamp"],0,.9)
for i,(a,_,_) in enumerate(LA): 
    if a: put(S["whoosh"],a);put(S["ding"],a+.28)
hard={"સંકલ્પ","ખરી"}
for i,(a,_,_) in enumerate(LC): g=1;put(S["whoosh"],O+a,g);put(S["stamp" if i in(6,7,14,15,17,22,23) else "ding"],O+a+.28,g)
for s in ST:
    put(S["whoosh"],O+s.times[0])
    for x in s.times[1:]: put(S["ding"],O+x,.8)
put(S["whoosh"],O+RT,.7);[put(S["stamp"],O+x,.8) for x in(.8,B(53.0),B(62.5),B(65.6))];[put(S["ding"],O+B(q),.5) for q in(21.9,22.3,64.5,64.9)];[put(S["ding"],O+B(52.45+k*.16),.35) for k in range(6)]
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix{FMT}.wav"],input=M.tobytes())
out=f"BharatSetu_Chhatadiya_{'9x16' if V else '16x9'}.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix{FMT}.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(fr.tobytes())
play(SA,"A",w)
w2=subprocess.run(["ffmpeg","-v","error","-i",R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE).stdout;e.stdin.write(w2)
play(SC,"C",w)
for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
