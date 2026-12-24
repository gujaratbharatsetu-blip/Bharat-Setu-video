import sys
from gfx import *
import math
FMT=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=FMT=="916";T=Theme(V,"વોર્ડ નં. 1, ધોરાજી" if V else "વોર્ડ નં. 1, ધોરાજી, જિ. રાજકોટ");W,H=T.W,T.H
AL,IN=8.45,4.3;V0=9.05
def B(v): return v-V0
END=B(59.3);TOT=AL+IN+END+5.3
# shot name -> clip time vs (cx,cy,zoom) for 9:16 and 16:9
SH={"full":((.42,.62,1.12),(.5,.60,1.0)),"hole":((.30,.95,1.75),(.27,.70,1.75)),"rock":((.62,.95,1.45),(.66,.78,1.45)),"wide":((.45,.7,1.0),(.5,.42,1.0)),"door":((.25,.80,1.35),(.25,.70,1.15)),"push":((.36,.95,1.05,1.7),(.36,.68,1.0,1.7))}
def view(s,t):
    a=SH[s[0]][0 if V else 1];u=(t-s[3])/max(.1,s[4]-s[3]);e=u*u*(3-2*u);z=a[2]+((a[3]-a[2])*e if len(a)>3 else .05*u);return a[0],a[1],z
GFX=("MAP","PIPE","OFF","WATER")
SA=[("push",.1,.5,0,2.95),("rock",1.6,.5,2.95,5.1),("hole",4.2,.5,5.1,AL)]
SC=[("MAP",0,1,0,B(12.5)),("PIPE",0,1,B(12.5),B(19.45)),("hole",0,.5,B(19.45),B(21.6)),("wide",2.6,.6,B(21.6),B(24.55)),("push",.05,.55,B(24.55),B(28.3)),("OFF",0,1,B(28.3),B(30.7)),("WATER",0,1,B(30.7),B(36.9)),
("full",1.8,.6,B(36.9),B(39.8)),("hole",4.6,.5,B(39.8),B(42.85)),("rock",.4,.5,B(42.85),B(47.0)),("door",2.6,.5,B(47.0),B(51.7)),("push",5.6,.4,B(51.7),B(55.4)),("wide",.3,.7,B(55.4),END)]
C=T.card
LA=[(0,2.9,C("સીધી ખાડામાં!",[("રસ્તા પર ",0),("ચાલતી કાર",1)])),(3.05,5.1,C("નવું પાર્કિંગ?",[("ધોરાજીમાં ",0),("નવી સુવિધા!",1)])),(5.22,AL+1,C("કેટલા દિવસથી?",[("ખાડો ખુલ્લો, ",0),("જુઓ પૂરો અહેવાલ",1)]))]
LC=[(.25,B(10.95),C("ધોરાજી",[("જિલ્લો ",0),("રાજકોટ",1)])),(B(11.05),B(12.45),C("વોર્ડ નં. 1",[("ધોરાજી ",0),("શહેર",1)])),
(B(19.6),B(21.5),C("ખુલ્લા ખાડા!",[("ઊંડા ખાડા, ",0),("ખુલ્લો રસ્તો",1)])),(B(21.7),B(24.45),C("લોકો પરેશાન!",[("વાહનચાલકો અને ",0),("રાહદારીઓ",1)])),(B(26.0),B(28.2),C("કાર ફસાઈ ગઈ!",[("વોર્ડ નં. 1ના ",0),("ખુલ્લા ખાડામાં",1)])),
(B(28.5),B(30.6),C("નવું શું છે?",[("ધોરાજી માટે ",0),("આવી તકલીફ જૂની",1)])),(B(30.85),B(33.8),C("લાઈન તૂટી હતી",[("નવેમ્બર, ",1),("બસ સ્ટેન્ડ રોડ",0)])),(B(34.0),B(36.8),C("હજારો લીટર પાણી",[("રસ્તા પર ",0),("વહી ગયું",1)])),
(B(37.0),B(39.75),C("આજે કાર...",[("સ્થાનિકોને ",0),("ડર છે",1)])),(B(39.9),B(41.4),C("કાલે માણસ?",[("કોઈ પડશે ",0),("તો જવાબદાર કોણ?",1)])),(B(55.5),END+1,C("કોમેન્ટમાં લખજો",[("તમારા વિસ્તારમાં ",0),("કેટલા ખાડા?",1)]))]
def result(T):
    w,h=(980,440) if V else (1300,270);out=[];rh=(h-20)/2
    for k in range(3):
        im,d,p=base(w,h)
        for i,(e,a,r,c) in enumerate((("⛏️","ખાડો ખોદવામાં","પાસ!",(24,130,62)),("🚧","ખાડો પૂરવામાં","અધૂરું!",RED))):
            y=p+10+rh*i+rh/2;g=emoji(e,110 if V else 78);im.alpha_composite(g,(p+38,int(y-g.height/2)));d.text((p+(180 if V else 160),y+4),a,font=F(62 if V else 54),fill=DK,anchor="lm")
            if i<k: f=F(60 if V else 50);bw=tl(r,f)+56;d.rounded_rectangle((p+w-bw-30,y-rh*.32,p+w-30,y+rh*.32),16,fill=c);d.text((p+w-30-bw/2,y+4),r,font=f,fill="white",anchor="mm")
        d.line((p+30,p+h/2,p+w-30,p+h/2),fill=(222,223,228),width=3);out.append(im)
    return out
def demand(T):
    w,h=(980,440) if V else (1300,270);out=[];hh=110 if V else 80;rh=(h-hh-20)/2
    for k in range(3):
        im,d,p=base(w,h);d.rounded_rectangle((p,p,p+w,p+hh),22,fill=RED);d.rectangle((p,p+hh-24,p+w,p+hh),fill=RED);d.text((p+w/2,p+hh/2+3),"સ્થાનિક રહીશોની માંગ",font=F(58 if V else 46),fill="white",anchor="mm")
        for i,a in enumerate(("ખુલ્લા ખાડા તાત્કાલિક પૂરો","અધૂરું કામ પૂરું કરો")[:k]):
            y=p+hh+10+rh*i+rh/2;r=30 if V else 24;x=p+60;d.ellipse((x-r,y-r,x+r,y+r),fill=RED);d.text((x,y+3),str(i+1),font=F(36 if V else 30),fill="white",anchor="mm");d.text((x+r+26,y+4),a,font=F(56 if V else 50),fill=DK,anchor="lm")
        out.append(im)
    return out
def days(T):
    w,h=(980,470) if V else (1400,290);out=[]
    for k in range(12):
        im,d,p=base(w,h);hh=110 if V else 80
        if k<11: d.text((p+w/2,p+hh/2+6),"ખાડા ક્યારના ખુલ્લા? ગણો!",font=F(58 if V else 48),fill=DK,anchor="mm")
        else: d.text((p+w/2,p+hh/2+6),"પૂરા 10 દિવસથી ખુલ્લા!",font=F(66 if V else 54),fill=RED,anchor="mm")
        c=5 if V else 10;bw=(w-50)/c;bh=(h-hh-30)/(10//c)
        for i in range(10):
            x=p+25+(i%c)*bw;y=p+hh+8+(i//c)*bh;on=i<k;d.rounded_rectangle((x+7,y+7,x+bw-7,y+bh-7),16,fill=RED if on else (232,233,237));d.text((x+bw/2,y+bh*.40),str(i+1),font=F(74 if V else 66),fill="white" if on else (190,192,200),anchor="mm");d.text((x+bw/2,y+bh*.78),"દિવસ",font=F(30,0),fill="white" if on else (190,192,200),anchor="mm")
        out.append(im)
    return out
def poll(T):
    w,h=(980,460) if V else (1400,270);out=[];hh=120 if V else 86
    for k in range(3):
        im,d,p=base(w,h);d.text((p+w/2,p+hh/2+6),"પહેલાં શું થશે?",font=F(70 if V else 56),fill=DK,anchor="mm")
        for i,(e,a,c) in enumerate((("🚧","ખાડો પુરાશે?",(24,130,62)),("🚗","બીજી કાર ફસાશે?",RED))):
            if V: x0,y0,x1,y1=p+30,p+hh+i*155,p+w-30,p+hh+i*155+138
            else: x0,y0,x1,y1=p+30+i*(w-50)/2,p+hh+8,p+(w-50)/2+10+i*(w-50)/2,p+h-26
            on=i<k;d.rounded_rectangle((x0,y0,x1,y1),20,fill=c if on else (232,233,237));cy=(y0+y1)/2
            if on: g=emoji(e,92 if V else 84);im.alpha_composite(g,(int(x0+36),int(cy-g.height/2)));d.text((x0+160,cy+4),a,font=F(62 if V else 52),fill="white",anchor="lm")
        out.append(im)
    return out
ST=[States(T,result(T),[B(15.5),B(16.35),B(18.75)],B(19.4)),States(T,demand(T),[B(41.65),B(43.0),B(45.9)],B(46.95)),States(T,days(T),[B(47.25)]+[B(49.3+.1*i) for i in range(10)]+[B(50.42)],B(51.65)),States(T,poll(T),[B(51.85),B(53.0),B(54.25)],B(55.35))]
def lab(t):
    f=F(36 if V else 30,0);w=int(tl(t,f))+36;im=Image.new("RGBA",(w,62 if V else 52));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,im.height-1),10,fill=(20,20,26,180));d.text((w/2,im.height/2+2),t,font=f,fill="white",anchor="mm");return np.array(im)
LB=[(B(12.5),B(19.45),lab("પ્રતીકાત્મક ગ્રાફિક")),(B(28.3),B(30.7),lab("પ્રતીકાત્મક ગ્રાફિક")),(B(30.7),B(36.9),lab("પ્રતીકાત્મક ગ્રાફિક"))]
def crop(a,x,y,w):
    h=w*H/W;M=np.float32([[W/w,0,-(x-w/2)*W/w],[0,H/h,-(y-h/2)*H/h]]);return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
IMO=cv2.imread("off2.png");IMW=cv2.imread("puddle.jpg")
def pipe(t):
    """road cross-section: hole is dug down to a leaking pipe, the pipe is mended, the hole stays open"""
    v=t+V0;K=W/1080 if V else W/1500;gy=int(H*(.36 if V else .30));im=Image.new("RGB",(W,H),(226,236,245));d=ImageDraw.Draw(im);by=int(H*.80)
    for i,(x,h) in enumerate(((0,.18),(.17,.13),(.33,.2),(.52,.12),(.68,.17),(.86,.14))): # houses
        y=gy-int(H*h);xx=int(W*x);ww=int(W*.155);d.rectangle((xx,y,xx+ww,gy),fill=(214,206,196) if i%2 else (224,216,200))
        for q in range(2):
            for r in range(2): wx=xx+int(ww*(.18+.42*q));wy=y+int(25*K)+r*int(75*K);d.rectangle((wx,wy,wx+int(ww*.22),wy+int(42*K)),fill=(150,170,190))
    d.rectangle((0,gy,W,H),fill=(150,108,72));rng=np.random.default_rng(3)
    for _ in range(230): x,y,r=rng.integers(0,W),rng.integers(gy+60,H),rng.integers(3,12);d.ellipse((x,y,x+r*2,y+r*1.4),fill=(130,92,60) if r%2 else (170,126,86))
    d.rectangle((0,gy,W,gy+int(46*K)),fill=(72,74,80));[d.rectangle((x,gy+int(16*K),x+int(70*K),gy+int(24*K)),fill=(240,240,240)) for x in range(0,W,int(130*K))]
    cx=W//2;py=gy+int((330 if V else 235)*K);R0=int(34*K);u=ease((v-12.7)/2.2);hw=int(210*K);dep=int((py+R0*1.6-gy)*u)
    if u>0:
        L=[(cx-hw-12*K,gy-4),(cx-hw+14*K,gy+dep*.35),(cx-hw+4*K,gy+dep*.7),(cx-hw+40*K,gy+dep),(cx+hw-36*K,gy+dep),(cx+hw-6*K,gy+dep*.6),(cx+hw-20*K,gy+dep*.3),(cx+hw+10*K,gy-4)];d.polygon(L,fill=(66,46,32))
        for s_ in(-1,1): # heaps
            x=cx+s_*(hw+110*K);hh=95*K*u;d.polygon([(x-95*K,gy),(x-30*K,gy-hh),(x+25*K,gy-hh*.85),(x+95*K,gy)],fill=(139,99,65))
    vis=(gy+dep)>py-R0
    x0,x1=(cx-hw+int(30*K),cx+hw-int(26*K)) if vis else (0,0)
    if vis:
        d.rectangle((x0,py-R0,x1,py+R0),fill=(38,112,190));d.rectangle((x0,py-R0+int(9*K),x1,py-R0+int(18*K)),fill=(126,182,232))
        if v<15.2:
            for i in range(9): a=-math.pi*(.2+.075*i);s_=((v*1.7+i*.13)%1)*120*K;X=cx+math.cos(a)*s_;Y=py-R0+math.sin(a)*s_+.006*s_*s_/K;r=8*K;d.ellipse((X-r,Y-r,X+r,Y+r),fill=(90,170,240))
            d.line([(cx-20*K,py-R0),(cx-4*K,py-6*K),(cx-14*K,py+8*K),(cx+8*K,py+R0)],fill=(16,40,80),width=int(7*K))
        else: d.rounded_rectangle((cx-62*K,py-R0-9*K,cx+62*K,py+R0+9*K),10,fill=(120,126,134));[d.ellipse((cx+q*42*K-8*K,py-8*K,cx+q*42*K+8*K,py+8*K),fill=(70,74,82)) for q in(-1,1)]
    if v<15.0: # bucket arm
        k=abs(math.sin((v-12.6)*3.2));X=cx+70*K-40*K*k;Y=gy+dep-10*K-120*K*k;ex,ey=cx+330*K,gy-250*K
        d.line([(cx+520*K,gy-70*K),(ex,ey),(X+30*K,Y-90*K)],fill=(238,170,20),width=int(38*K),joint="curve");d.polygon([(X-60*K,Y-90*K),(X+60*K,Y-100*K),(X+50*K,Y-20*K),(X,Y),(X-52*K,Y-30*K)],fill=(200,138,10));d.ellipse((ex-26*K,ey-26*K,ex+26*K,ey+26*K),fill=(110,80,16))
    a=np.array(im)[...,::-1].copy()
    if v>17.2: # barrier + "still open" question
        z=ease((v-17.2)/.3);T.blit(a,QM,cx-QM.shape[1]//2,gy+int(40*K)-(1-z)*80,z)
    return a
RG=np.random.default_rng(5);DR=RG.random((260,4))
def burst(t):
    """a road-side water main bursts: fountain and a flooding road"""
    v=t+V0-30.7;K=W/1080 if V else W/1500;gy=int(H*(.50 if V else .56));im=Image.new("RGB",(W,H),(220,232,243));d=ImageDraw.Draw(im)
    for i,h in enumerate((.20,.15,.23,.14,.19,.16)):
        y=gy-int(H*h);xx=int(W*(.005+i*.168));ww=int(W*.16);d.rectangle((xx,y,xx+ww,gy),fill=((224,216,200),(206,214,222),(228,208,196))[i%3])
        d.rectangle((xx+ww*.12,gy-75*K,xx+ww*.88,gy),fill=(120,130,142));d.rectangle((xx,gy-100*K,xx+ww,gy-75*K),fill=((178,14,28),(30,60,130),(230,150,30))[i%3])
        for q in range(3): d.rectangle((xx+ww*(.12+.29*q),y+26*K,xx+ww*(.30+.29*q),y+66*K),fill=(150,170,190))
    d.rectangle((0,gy,W,H),fill=(78,80,86));d.rectangle((0,gy,W,gy+26*K),fill=(176,176,176))
    for x in range(-100,W,int(230*K)): d.polygon([(x+60*K,gy+210*K),(x+180*K,gy+210*K),(x+160*K,gy+230*K),(x+30*K,gy+230*K)],fill=(240,240,240))
    f=F(44*K if V else 46*K);tx="બસ સ્ટેન્ડ રોડ";w=tl(tx,f)+60;sx=W*(.20 if V else .16);d.rectangle((sx-7*K,gy-250*K,sx+7*K,gy+20*K),fill=(90,94,100));d.rounded_rectangle((sx-w/2,gy-330*K,sx+w/2,gy-240*K),12,fill=(20,96,60),outline="white",width=int(4*K));d.text((sx,gy-283*K),tx,font=f,fill="white",anchor="mm")
    cx,cy=W*.55,gy+120*K;g=min(1,max(0,v-.2)/.7);fl=ease(v/5.5)
    if g>0:
        lay=Image.new("RGBA",(W,H));q=ImageDraw.Draw(lay);rw=(160+1500*fl)*K;rh=(34+170*fl)*K
        q.ellipse((cx-rw,cy-rh*.45,cx+rw,cy+rh*1.5),fill=(92,164,226,205))
        for n in range(4): p=((v*.6+n/4)%1);q.ellipse((cx-rw*p,cy-rh*.45*p,cx+rw*p,cy+rh*1.2*p),outline=(220,240,252,int(190*(1-p))),width=int(6*K))
        hh=(430 if V else 330)*K*g
        for a,(r1,r2,r3,r4) in enumerate(DR):
            p=(v*(.75+.35*r1)+r2)%1;vx=(r3-.5)*2*330*K;X=cx+vx*p;Y=cy-hh*(.72+.45*r4)*4*p*(1-p);r=(5+9*r1)*K;q.ellipse((X-r,Y-r*1.3,X+r,Y+r*1.3),fill=(150,205,245,225) if a%3 else (235,247,255,235))
        q.polygon([(cx-26*K,cy),(cx-13*K,cy-hh*.8),(cx+13*K,cy-hh*.8),(cx+26*K,cy)],fill=(170,216,248,190));im.paste(lay,(0,0),lay);d=ImageDraw.Draw(im)
    d.polygon([(cx-62*K,cy-4*K),(cx-20*K,cy-20*K),(cx+24*K,cy-12*K),(cx+66*K,cy+2*K),(cx+20*K,cy+18*K),(cx-30*K,cy+15*K)],fill=(34,30,30) if g<=0 else (56,120,180))
    return np.array(im)[...,::-1].copy()
def qm():
    f=F(66 if V else 50);t="પૂરશે કોણ?";w=int(tl(t,f))+60;im,d,p=base(w,int(f.size*1.7));d.text((p+w/2,p+f.size*.88),t,font=f,fill=RED,anchor="mm");return np.array(im)
QM=qm()
MapScene.PIN=(521,716);ms=MapScene(T)
def reporter():
    a,b="અહેવાલ","ઇન્દ્રજીત સાયરીયા";fa,fb=F(40 if V else 34,0),F(62 if V else 54);w=int(tl(b,fb))+75;h=165 if V else 142;p=24
    im=shadowed(w,h,p,16,140,10);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+16,p+h),8,fill=RED);d.text((p+42,p+h*.27),a,font=fa,fill=RED,anchor="lm");d.text((p+42,p+h*.66),b,font=fb,fill=DK,anchor="lm");return np.array(im)
RP=reporter();RT=B(56.8)
def rpt(fr,t):
    if t>=RT: i=ease((t-RT)/.4);T.blit(fr,RP,16-(1-i)*560,200 if V else 24,i)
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
    if cl=="PIPE": return pipe(t)
    u=t-s[3]
    if cl=="OFF": z=1+.05*u; return crop(IMO,(213 if V else 440),375 if V else 330,(422 if V else 880)/z)
    if cl=="WATER": return burst(t)
    return T.fit(f,*view(s,t),mute)
def play(S,part,sink):
    prev=None;N=int(round(S[-1][4]*FPS));i=0
    for s in S:
        cl,ss,sp,t0,t1=s;n=int(round(t1*FPS))-i;it=frames("raw/car.mp4",ss,n,sp) if cl not in GFX else (None for _ in range(n))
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
        cl,ss,sp,t0,t1=s;tc=ss+(t-t0)*sp;f=None if cl in GFX else list(frames("raw/car.mp4",max(0,tc-.05),2))[-1];fr=raw(cl,f,tc,t,s,part=="A");draw(fr,part,t);o.append(fr)
    r=[cv2.resize(x,(W//3,H//3),interpolation=cv2.INTER_AREA) for x in o];n=6 if V else 3
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st{FMT}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));sys.exit()
# ---- sound
M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL+IN
put(vs(0,8.40),0);put(load(R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4"),AL)
put(vs(V0,59.28),O)
amb=lambda a,b,t,g:put(fade(load("src/car30.mp4",a,b,"highpass=f=120,loudnorm=I=-22:TP=-3"),.15,.4),t,g)
amb(0,7.8,0,.20);amb(0,3.7,O+B(24.55),.18);amb(3,7.8,O+B(19.5),.12);amb(0,5,O+B(36.9),.08)
put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
b=bed(AL,.05);k=int(.3*SR);b[:k]*=np.linspace(0,1,k)[:,None];put(fade(b,.01,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O)
put(S["stamp"],0,.9)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a);put(S["stamp" if i in(2,4,9) else "ding"],O+a+.28)
for j,s in enumerate(ST):
    put(S["whoosh"],O+s.times[0])
    for x in s.times[1:]: put(S["stamp"],O+x,1.);put(S["ding"],O+x,.5)
put(S["whoosh"],O+RT,.7)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix{FMT}.wav"],input=M.tobytes())
out=f"BharatSetu_Dhoraji_Khada_{'9x16' if V else '16x9'}.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix{FMT}.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(fr.tobytes())
play(SA,"A",w)
w2=subprocess.run(["ffmpeg","-v","error","-i",R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE).stdout;e.stdin.write(w2)
play(SC,"C",w)
for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
