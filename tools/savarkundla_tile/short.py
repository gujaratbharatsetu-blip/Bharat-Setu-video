import sys,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageOps
# reuse helpers from build.py (everything above the 16:9 part)
exec(open('build.py').read().split('# ---------- 16:9')[0])
W,H=1080,1920;LG=lg(290)
def box(lines,w,fill=WH,bar=True): return card(lines,w=w,fill=fill,center=True)
BIG=box([('સાવરકુંડલા',140,RED),('તા. સાવરકુંડલા  •  જિ. અમરેલી',52,DK)],1000)
SM=box([('સાવરકુંડલા',68,RED),('જિ. અમરેલી',38,DK)],560)
C1=box([('ધંધો ટાઇલ્સનો...',80,DK)],900)
C2=box([('ધંધો ટાઇલ્સનો,',66,DK),('આરોપ માથું ફોડવાનો!',80,RED)],940)
C3=box([('પણ આમાંથી એક સામે',66,DK),('તો પહેલેથી જ...',86,RED)],940)
REP=card([('અહેવાલ: અસ્લમ ગાહા',40,NAVY),('અમરેલી સહયોગી પત્રકાર',30,RED)],w=560)
def full(im,z):
    return ImageOps.fit(zoom(im,z),(W,H),Image.LANCZOS)
def bottom(fr):
    d=ImageDraw.Draw(fr);d.rectangle((0,H-120,560,H),fill=WH);d.rectangle((560,H-120,W,H),fill=RED)
    d.text((280,H-60),'ભારત સેતુ ન્યૂઝ',font=F(50),fill=RED,anchor='mm');d.text((820,H-60),'સાવરકુંડલા, અમરેલી',font=F(42),fill=WH,anchor='mm')
S1,S2=3.95,7.0
A=vid(3.0,S1+.2);B=vid(16.2,S2-S1+.3)
TH=Image.open('1_YouTube_Long_Thumbnail_Savarkundla.jpg').convert('RGBA').resize((800,450),Image.LANCZOS)
def cover():
    im=Image.new('RGB',(W,H),(251,250,247));f=vid(36.0,.1)[0]
    ph=ImageOps.fit(f.crop((0,300,704,1060)),(1080,1100),Image.LANCZOS);m=Image.new('L',(1080,1100),255);dm=ImageDraw.Draw(m)
    for y in range(160): dm.line((0,y,1080,y),fill=int(255*y/160))
    im.paste(ph,(0,700),m);d=ImageDraw.Draw(im)
    d.text((50,300),'સાવરકુંડલા',font=F(160),fill=RED,anchor='lm');d.text((56,420),'તા. સાવરકુંડલા  •  જિ. અમરેલી',font=F(48),fill=DK,anchor='lm')
    d.text((56,540),'ધંધો ટાઇલ્સનો,',font=F(100),fill=DK,anchor='lm');d.text((50,680),'ઘા માથાનો!',font=F(150),fill=RED,anchor='lm')
    d.rectangle((0,1800,W,1920),fill=NAVY);d.text((540,1860),'અહેવાલ: અસ્લમ ગાહા, અમરેલી સહયોગી પત્રકાર',font=F(40),fill=WH,anchor='mm')
    put(im,lg(290),750,40);im.save('2_YouTube_Short_Cover_Savarkundla.jpg',quality=94)
cover()
V0=load('short_clean.wav')
hook=V0[:int(3.9*SR)];sus=V0[int(4.15*SR):]
bgE=blurbg(A[0],W,H,.4)
for VAR in ('YouTube','Instagram'):
    YT=VAR=='YouTube';cta=load(R+f'assets/brand/cta_{VAR.lower()}.wav');cta*=rms(V0)/rms(cta)
    QE=S2;TOT=QE+len(cta)/SR+.5
    M=np.zeros((int(TOT*SR),2),np.float32)
    add(M,ding(660,.7),0,1.2);add(M,hook,0);add(M,sus,S1+.1);add(M,cta,QE+.1)
    for a in (S1,QE): add(M,whoosh(),a-.1);add(M,ding(),a+.05)
    wav('mix.wav',bed(M))
    out=f'2_YouTube_Short_Savarkundla_9x16.mp4' if YT else '3_Instagram_Savarkundla_9x16.mp4'
    e=enc(out,W,H,'mix.wav')
    for i in range(int(TOT*30)):
        t=i/30
        if t<QE:
            if t<S1: fr=full(A[min(i,len(A)-1)],1.0+.05*t/S1)
            else: fr=full(B[min(int((t-S1)*30),len(B)-1)],1.02+.08*(t-S1)/(S2-S1))
            put(fr,LG,750,190)
            if t<2.0: put(fr,BIG,40,430)
            else: put(fr,SM,30,200)
            c=C1 if t<1.7 else C2 if t<S1 else C3
            put(fr,c,(W-c.width)/2-(1-ease((t-S1)/.3))*900*(t>=S1),1285-c.height)
            if 2.2<t<S1+3: put(fr,REP,30,420,ease((t-2.2)/.3))
            bottom(fr)
        else:
            u=t-QE;fr=bgE.copy();put(fr,LG,750,190);put(fr,SM,30,200)
            put(fr,C3,(W-C3.width)/2,480)
            put(fr,TH,140,735+(1-ease(u/.35))*120,ease(u/.35))
            d=ImageDraw.Draw(fr);r=62+int(7*np.sin(u*7));cx,cy=540,960
            d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=RED,outline=WH,width=6);d.polygon([(cx-18,cy-30),(cx-18,cy+30),(cx+32,cy)],fill=WH)
            p=card([('નીચેની લિંક પર ક્લિક કરો' if YT else 'લિંક બાયોમાં છે',62,WH)],w=880,fill=RED,center=True);put(fr,p,100,1212,ease((u-.2)/.3))
            if YT and u>.5:
                o=13*np.sin(u*9);pts=[(960,1270),(1040,1340),(1030,1470),(910,1550),(720,1585)]
                pts=[(x,y+o*.6) for x,y in pts];tip=[(600,1600+o*.6),(735,1535+o*.6),(742,1645+o*.6)]
                d.line(pts,fill=WH,width=52,joint='curve');d.polygon(tip,fill=RED,outline=WH,width=9);d.line(pts,fill=RED,width=34,joint='curve')
            if not YT: put(fr,card([('પૂરો અહેવાલ YouTube પર',52,DK)],w=880,center=True),100,1390,ease((u-.6)/.3))
        e.stdin.write(fr.tobytes())
    e.stdin.close();e.wait();print(out,TOT)
