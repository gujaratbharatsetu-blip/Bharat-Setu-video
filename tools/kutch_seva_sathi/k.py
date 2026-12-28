# Kutch Congress Sevadal "Seva Sathi" 16:9: python3 k.py 169 [preview seconds]
import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]]
import jb,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
def logo0(w):
    l=Image.open(jb.R+"assets/brand/bharat_setu_logo.png").convert("RGBA");l=l.crop(l.getbbox());w=int(w*.80);l=l.resize((w,int(l.height*w/l.width)),Image.LANCZOS)
    im=Image.new("RGBA",(l.width+30,l.height+30));s=Image.new("RGBA",im.size);s.paste((0,0,0,150),(15,18),l.getchannel("A"));im=s.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l,(15,15));return [np.array(im)]
jb.santa=logo0
from gfx import *
import gfx
from sc import *
T=Theme(False,"કચ્છ જિલ્લો, ગુજરાત");W,H=T.W,T.H;C=T.card
AL,IN=9.3,4.3;B0,VB,VC,BE=9.8,53.62,53.95,96.35;BI=(42.42,55.97);BT=BI[1]-BI[0]
def v(x): return x-B0 if x<VB+.01 else x-VC+(VB-B0)+BT
BS=VB-B0;END=v(BE);TOT=AL+IN+END+5.3
class Clip:
    def __init__(s,p): s.p,s.i,s.c=p,-1,None
    def at(s,t):
        n=max(0,int(t*30+.01))
        if s.c is None or n<s.i or n>s.i+90: s.c=cv2.VideoCapture(s.p);s.c.set(cv2.CAP_PROP_POS_FRAMES,n);s.i=n-1
        while s.i<n:
            ok,f=s.c.read();s.i+=1
            if ok:s.f=f
        return s.f
CL={"flag":Clip("flag.mp4"),"bite":Clip("bite.mp4")}
PH={n:cv2.imread(n+".jpg") for n in("pa","pb","pc","gv")}
SH=Show(T)
def mutef(q): return cv2.addWeighted(q,.72,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
bgr=lambda im:np.array(im.convert("RGB"))[...,::-1].copy()
def tag(t):
    f=F(32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LG_=tag("ગ્રાફિક્સ")
def head():
    a,b="કચ્છ","જિલ્લા કોંગ્રેસ કાર્યાલય";f,g=F(100),F(38,0);w=int(max(tl(a,f),tl(b,g)))+70;h=160;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head()
LA=[(0,1.62,C("સફાઈ કરશે કોંગ્રેસ?",[("કચ્છમાં ",0),("મોટી ખાતરી",1)])),(1.75,3.45,C("ગરીબોની મદદ?",[("એ પણ ",0),("કોંગ્રેસ કરશે?",1)])),(3.65,5.15,C("તો સરકાર શું કરશે?",[("સવાલ ",0),("સીધો છે",1)])),(5.35,7.65,C("આ ખાતરી કોણે આપી?",[("કચ્છમાં ",0),("મોટો દાવો",1)])),(7.85,AL+1,C("જુઓ પૂરો અહેવાલ",[("જવાબ ",0),("અંદર છે",1)]))]
SA=[("flag",3.0,1,0,1.7,(1.05,.55,.5)),("pa",0,1,1.7,3.55,(1.25,.5,.72)),("gv",0,1,3.55,5.22,(1.0,.5,.4)),("BL",0,1,5.22,7.75,None),("pc",0,1,7.75,AL,(1.0,.5,.5))]
L=[]
def K(a,b,*x): L.append((v(a),v(b),C(*x)))
K(15.55,17.6,"કચ્છ જિલ્લો",[("જિલ્લા ",0),("કોંગ્રેસ કાર્યાલય",1)]);K(17.75,19.0,"ધ્વજ નીચે ભેગા!",[("નેતાઓ અને ",0),("કાર્યકરો",1)]);K(19.25,21.0,"ટોપી અને ખેસ!",[("તૈયારી ",0),("પૂરી",1)]);K(21.2,23.0,"નવી ટીમ મેદાનમાં!",[("નામ ",0),("શું છે?",1)])
K(51.15,VB,"ખાતરી શું આપી?",[("હવે ",0),("સાંભળો",1)])
K(69.3,70.6,"સવાલ તો થશે!",[("નવી ટીમને ",0),("પહેલો સવાલ",1)])
K(74.0,75.75,"સરકાર, હસતા નહીં!",[("હવે વારો ",0),("તમારો",1)]);K(76.05,78.85,"આ તો તમારું કામ!",[("સફાઈ અને ",0),("ગરીબોની મદદ",1)]);K(79.15,81.7,"વિપક્ષ ઉપાડે સાવરણો?",[("તો ",0),("સરકાર ક્યાં?",1)]);K(81.9,84.1,"તંત્ર કોની સેવામાં?",[("સવાલ ",0),("સરકારને",1)])
K(84.5,87.7,"કચ્છની સેવા કોણ કરશે?",[("તમે ",0),("જ કહો",1)]);K(91.95,93.0,"કોમેન્ટમાં લખજો!",[("તમારો ",0),("જવાબ",1)])
def two(l,le,r,re):
    w,h=1300,290;out=[]
    for k in(1,2):
        im,d,p=base(w,h);m=p+w/2;f=F(66)
        while max(tl(l,f),tl(r,f))>w/2-60: f=F(f.size-2)
        if k==2: d.rounded_rectangle((m,p,p+w,p+h),22,fill=RED);d.rectangle((m,p,m+30,p+h),fill=RED)
        else: d.line((m,p+40,m,p+h-40),fill=(214,215,220),width=4)
        e=emoji(le,130);im.alpha_composite(e,(int(p+w/4-e.width/2),p+26));d.text((p+w/4,p+h-62),l,font=f,fill=DK,anchor="mm")
        if k==2: e=emoji(re,130);im.alpha_composite(e,(int(p+w*3/4-e.width/2),p+26));d.text((p+w*3/4,p+h-62),r,font=f,fill="white",anchor="mm")
        else: d.text((p+w*3/4,p+h/2),"?",font=F(120),fill=(214,215,220),anchor="mm")
        out.append(im)
    return out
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
def who():
    R_=[("સંજયભાઈ આમરાણી","પ્રભારી, કચ્છ જિલ્લા કોંગ્રેસ"),("વી. કે. હુંબલ","પ્રમુખ, કચ્છ જિલ્લા કોંગ્રેસ"),("રાજેશ સોની","મુખ્ય સંગઠક, સેવાદળ"),("નર્મદાબેન ખોખર","મહિલા અધ્યક્ષ, કચ્છ સેવાદળ"),("મૂળજીભાઈ મહેશ્વરી","પ્રમુખ, ભુજ શહેર સેવાદળ"),("ભાઈઓ અને બહેનો","મોટી સંખ્યામાં હાજર")]
    w,h=1640,410;hh=76;out=[]
    for k in range(0,7):
        im,d,p=base(w,h);d.rounded_rectangle((p,p,p+w,p+hh+20),22,fill=RED);d.rectangle((p,p+hh,p+w,p+hh+20),fill="white");d.text((p+w/2,p+hh/2+3),"કોણ કોણ હાજર રહ્યું?",font=F(46),fill="white",anchor="mm")
        for i,(n,r) in enumerate(R_[:k]):
            hot=i==k-1;x,y=p+34+(i%2)*(w//2),p+hh+14+(i//2)*104;cx,cy,r0=x+30,y+46,30;d.ellipse((cx-r0,cy-r0,cx+r0,cy+r0),fill=RED if hot else (205,206,211));d.ellipse((cx-10,cy-17,cx+10,cy+3),fill="white");d.pieslice((cx-18,cy+3,cx+18,cy+35),180,360,fill="white")
            d.text((x+82,y+28),n,font=F(50),fill=RED if hot else DK,anchor="lm");d.text((x+82,y+76),r,font=F(36,0),fill=GR,anchor="lm")
        out.append(im)
    return out
S_=[States(T,who(),[v(x) for x in(35.45,36.9,39.1,40.85,43.45,45.75,48.6)],v(50.95)),
 States(T,two("ગલીમાં દેખાશે?","🧹","કે ખાલી ફોટામાં?","📸"),[v(70.85),v(72.5)],v(73.8)),
 States(T,tiles([("🏛️","સરકાર"),("🤝","સેવા સાથી"),("👥","જનતા જાતે")]),[v(87.95),v(88.7),v(89.6)],v(91.75))]
def lower():
    im=shadowed(1240,150,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,1270,180),22,fill="white");d.rounded_rectangle((30,30,250,180),22,fill=RED);d.rectangle((220,30,250,180),fill=RED);d.text((140,107),"બાઈટ",font=F(62),fill="white",anchor="mm");d.text((285,78),"કચ્છ જિલ્લા કોંગ્રેસ સેવાદળ",font=F(58),fill=DK,anchor="lm");d.text((285,143),"સેવાના દરેક કાર્યમાં અગ્રેસર રહેવાનો દાવો",font=F(38,0),fill=RED,anchor="lm");return np.array(im)
LW=lower()
def rep():
    a,b="એન. વિશ્વકર્મા","કચ્છ જિલ્લા પત્રકાર";w,h=900,240;im,d,p=base(w,h);d.rounded_rectangle((p,p,p+270,p+h),22,fill=RED);d.rectangle((p+240,p,p+270,p+h),fill=RED);d.text((p+135,p+h/2+3),"અહેવાલ",font=F(64),fill="white",anchor="mm");d.text((p+305,p+90),a,font=F(78),fill=DK,anchor="lm");d.text((p+305,p+180),b,font=F(48,0),fill=RED,anchor="lm");return np.array(im)
RP=rep()
gfx.MapScene.PIN=(380,387);ms=MapScene(T)
f1=(1.05,.5,.5)
SC=[("flag",0,1,0,v(11.35),f1),("DATES",0,1,v(11.35),v(15.3),None),("MAP",0,1,v(15.3),v(17.65),None),("pc",0,1,v(17.65),v(19.15),(1.0,.5,.5)),("pb",0,1,v(19.15),v(21.1),(1.35,.42,.72)),("flag",13.5,1,v(21.1),v(23.3),f1),("TITLE",0,1,v(23.3),v(25.4),None),
("GUIDE",0,1,v(25.4),v(35.4),None),
("pc",0,1,v(35.4),v(43.3),(1.0,.5,.0)),("flag",2.5,1,v(43.3),v(51.0),f1),("pa",0,1,v(51.0),BS,(1.5,.5,.72)),
("bite",BI[0],1,BS,BS+BT,(1.0,.5,.4)),
("PROV",0,1,BS+BT,v(62.75),None),("YEARS",0,1,v(62.75),v(69.15),None),("pa",0,1,v(69.15),v(73.85),(1.0,.5,.55)),
("gv",0,1,v(73.85),v(79.1),(1.0,.5,.45)),("GB",0,1,v(79.1),v(81.85),None),("gv",0,1,v(81.85),v(84.3),(1.25,.5,.4)),
("pc",0,1,v(84.3),v(87.8),(1.1,.6,.4)),("flag",6.5,1,v(87.8),v(93.0),f1),("pb",0,1,v(93.0),END+.03,(1.0,.5,.8))]
_bl=T.fit(CL["bite"].at(46),.77,.45,1.7,0);BLR=cv2.GaussianBlur(cv2.resize(_bl,(64,36),interpolation=cv2.INTER_AREA),(0,0),1.2);BLR=cv2.convertScaleAbs(cv2.resize(BLR,(W,H),interpolation=cv2.INTER_CUBIC),alpha=.8);QM=lab("?",420,RED,14)
def raw(s,t):
    k=s[0];u=max(0,t-s[3])
    if k=="BL": fr=BLR.copy();SH.c(fr,QM,960,400,SH.pop(u)*(1+.03*np.sin(u*6)));return fr
    if k=="GB": fr=T.fit(PH["gv"],.5,.4,1.1+.02*u,0);SH.broom(fr,u);return fr
    if k in PH: z,cx,cy=s[5];q=T.fit(PH[k],cx,cy,z*(1+.07*u/(s[4]-s[3])),0);return mutef(q) if s in SA and k!="gv" else q
    if k=="MAP": return ms.frame(t,s[3],s[4])
    if k=="TITLE": return SH.title(u)
    if k=="DATES": return SH.dates(u,v(13.3)-s[3])
    if k=="GUIDE": return SH.guide(u,v(28.8)-s[3],v(33.0)-s[3])
    if k=="PROV": return SH.prov(u,v(55.6)-s[3],v(56.75)-s[3],v(58.9)-s[3],v(61.35)-s[3])
    if k=="YEARS": return SH.years(u,v(66.4)-s[3])
    f=CL[k].at(s[1]+u*s[2]);z,cx,cy=s[5];q=T.fit(f,cx,cy,z*(1+.05*u/(s[4]-s[3])),0);return mutef(q) if s in SA else q
GF=("TITLE","DATES","PROV","YEARS","GB","GUIDE")
def over(fr,part,t,s):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if s[0] in GF: T.blit(fr,LG_,20,20)
    elif s[0] in("pc","gv"): T.watermark(fr,G) if s[0]=="gv" else None
    if part=="A": T.blit(fr,HD,6,0)
    if s[0]=="bite":
        u=t-s[3];i=ease(u/.35);T.blit(fr,LW,310+(1-i)*700,H-T.bh-222,i)
    if part=="C" and t>=v(93.3): u=t-v(93.3);i=ease(u/.35);T.blit(fr,RP,480+(1-i)*700,H-T.bh-316,i)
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
if ST:
    o=[]
    for x in ST:
        part,t=("A",x) if x<AL else ("C",x-AL-IN);S=SA if part=="A" else SC
        if part=="C" and t>=END: o.append(endcard());continue
        s=[s for s in S if s[3]<=t<s[4]][0];fr=raw(s,t);over(fr,part,t,s);o.append(fr)
    n=4;r=[cv2.resize(x,(480,270),interpolation=cv2.INTER_AREA) for x in o]
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite("st_169.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));print(AL+IN,BS,END,TOT);sys.exit()
S=sfx();t_=np.arange(int(1.1*SR))/SR;S["boom"]=st2(np.sin(2*np.pi*(48*t_+14*np.exp(-t_*9)))*np.exp(-t_*4)*.42)
t_=np.arange(int(.7*SR))/SR;S["boing"]=st2(np.sin(2*np.pi*(170*t_+(9*np.sin(2*np.pi*7*t_)*np.exp(-t_*4))))*np.exp(-t_*5)*.22)
M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
O=AL+IN;IR=jb.R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"
put(vs(0,9.25),0);put(fade(bed(AL,.05),.1,.3),0);put(S["boom"],0)
for a,_,_ in LA[1:]: put(S["whoosh"],a,.8);put(S["ding"],a+.25,.7)
put(load(IR),AL);put(vs(B0,VB),O);put(fade(load("/mnt/user-data/uploads/0c45e7eb-1000314435.mp4",*BI,BITE_AF),.04,.08),O+BS);put(vs(VC,BE),O+BS+BT);put(fade(bed(TOT-O,.05),.2,.6),O)
put(load(jb.R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
for a,_,_ in L: put(S["whoosh"],O+a,.7);put(S["ding"],O+a+.25,.7)
for w_ in S_:
    for x in w_.times: put(S["whoosh"],O+x,.6);put(S["ding"],O+x+.1,.45)
for x,n in((11.5,"stamp"),(13.3,"stamp"),(23.65,"boom"),(24.0,"ding"),(25.5,"ding"),(28.8,"ding"),(33.0,"stamp"),(55.6,"ding"),(56.75,"ding"),(58.9,"boing"),(59.15,"stamp"),(61.35,"boing"),(64.45,"stamp"),(66.4,"stamp"),(79.2,"boing"),(93.3,"whoosh"),(93.6,"ding")): put(S[n],O+v(x),1.)
for i in range(12): put(S["ding"],O+v(62.8)+i*.13,.16)
put(S["whoosh"],O+BS,.6)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix_169.wav"],input=M.tobytes())
out="1_YouTube_Long_Kutch_Seva_Sathi_16x9.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix_169.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","3.6M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
