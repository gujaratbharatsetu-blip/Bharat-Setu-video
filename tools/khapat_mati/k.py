# Khapat soil allegation: 16:9 long video. python3 k.py [preview seconds...]  (needs voice.wav from ../voice_clean.sh, raw.mp4 = assets/photos/khapat_mati clip)
import sys,os,math,json
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
import jb
def lg(w):
    L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L=L.resize((w,int(L.height*w/L.width)),Image.LANCZOS)
    im=Image.new("RGBA",(L.width+24,L.height+24));s=Image.new("RGBA",im.size);s.paste((0,0,0,130),(12,15),L.getchannel("A"));im=Image.alpha_composite(s.filter(ImageFilter.GaussianBlur(5)),im);im.alpha_composite(L,(12,12));return [np.array(im)]
R=jb.R;jb.santa=lg
from gfx import *
STILL=[float(x) for x in sys.argv[1:]];T=Theme(False,"ખાપટ, તા. ઉના, જિ. ગીર સોમનાથ");W,H=T.W,T.H;PH=H-T.bh;C_=T.card
AL,IN,V0,VE=10.95,4.3,11.24,107.12;B=lambda v:v-V0;END=B(VE);TOT=AL+IN+END+5.3
WB=np.dstack([np.repeat(np.linspace(255,226,H)[:,None],W,1).astype(np.uint8)]*3);RAW="raw.mp4"
sharp=lambda q,a=.4:cv2.addWeighted(q,1+a,cv2.GaussianBlur(q,(0,0),2.5),-a,0)
def win(f,w,h,cx,cy,z):
    fh,fw=f.shape[:2];cw=fw/z;ch=cw*h/w
    if ch>fh: ch=fh;cw=ch*w/h
    x=np.clip(cx-cw/2,0,fw-cw);y=np.clip(cy-ch/2,0,fh-ch);k=w/cw;return sharp(cv2.warpAffine(f,np.float32([[k,0,-x*k],[0,k,-y*k]]),(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),.5),(x,y,k)
# follow the tractor in the last seconds of the clip
if not os.path.exists("track.json"):
    fr=list(frames(RAW,30.0,104));t0=fr[75][185:270,225:412];p=[]
    for f in fr: _,v,_,l=cv2.minMaxLoc(cv2.matchTemplate(f[100:420],t0,cv2.TM_CCOEFF_NORMED));p.append((l[0]+93,l[1]+142,v))
    a=np.array(p);k=np.hanning(9);k/=k.sum()
    for j in(0,1): a[:,j]=np.convolve(np.pad(a[:,j],4,"edge"),k,"valid")
    json.dump(a.tolist(),open("track.json","w"))
TR=np.array(json.load(open("track.json")))
def txt(d,x,y,s,z,c=DK,b=1,an="mm",mw=None):
    f=F(z,b)
    while mw and d.textlength(s,f)>mw: f=F(f.size-2,b)
    d.text((x,y),s,font=f,fill=c,anchor=an)
def layer(fn): im=Image.new("RGBA",(W,H));fn(im,ImageDraw.Draw(im));return np.array(im)
def pop(fr,a,cx,cy,u):
    if u<=0:return
    z=ease(u/.3)*(1+.12*math.sin(min(1,u/.3)*math.pi));q=cv2.resize(a,None,fx=max(.05,z),fy=max(.05,z),interpolation=cv2.INTER_AREA) if u<.32 else a;T.blit(fr,q,cx-q.shape[1]/2,cy-q.shape[0]/2,min(1,u/.15))
def box(w,h,fn,hot=0):
    im,d,p=base(w,h)
    if hot: d.rounded_rectangle((p,p,p+w,p+h),22,fill=RED)
    fn(im,d,p);return np.array(im)
def pan(e,a_,b_,hot=0,w=720,h=600): return box(w,h,lambda im,d,p:(im.alpha_composite(emoji(e,220),(int(p+w/2-110),p+45)),txt(d,p+w/2,p+375,a_,88,"white" if hot else DK,mw=w-50),txt(d,p+w/2,p+500,b_,72,"white" if hot else GR,0,mw=w-50)),hot)
hd=lambda s,c=DK:layer(lambda im,d:txt(d,800,110,s,110,c,mw=1400))
def tag(t):
    f=F(30,0);w=int(tl(t,f))+36;im=Image.new("RGBA",(w,50));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,49),9,fill=(25,25,30,205));d.text((w/2,27),t,font=f,fill="white",anchor="mm");return np.array(im)
def multi(head,its,note=None):
    n=len(its);X=[540,1380] if n==2 else [340,960,1580]
    def f(t,a,b):
        fr=WB.copy();T.blit(fr,head,0,0,min(1,(t-a)/.25))
        for x,(q,s) in zip(X,its): pop(fr,q,x,565,t-s)
        if note is not None: T.blit(fr,note,(W-note.shape[1])//2,935,ease((t-a-.3)/.3))
        return fr
    return f
rd=lambda p:cv2.imread(R+p)
PS=rd("assets/places/gir_somnath/una_police_station.jpg");SD=rd("assets/places/gir_somnath/jilla_seva_sadan_gir_somnath.jpg")
ST_=rd("assets/photos/khapat_mati/khapat_tractor_trolley_still.png")
MapScene.PIN=(643,911);MS=MapScene(T)
KL=box(500,150,lambda im,d,p:(txt(d,p+250,p+56,"ખાપટ",88,RED),txt(d,p+250,p+122,"તા. ઉના, જિ. ગીર સોમનાથ",38,GR,0)))
KQ=box(560,170,lambda im,d,p:(txt(d,p+280,p+62,"ખાપટ ક્યાં?",92,RED),txt(d,p+280,p+138,"સરકારી નકશામાં રસ્તો નથી?",38,GR,0)))
def MAP(t,a,b): fr=MS.frame(t,a-.4,b);pop(fr,KL,W/2+370,H*.46-30,t-a-1.0);return fr
def MAPQ(t,a,b): fr=MS.frame(t+2.2,a,b);pop(fr,KQ,W/2+400,H*.46-30,t-a-.15);return fr
# phone with the viral clip
def phone():
    im=Image.new("RGBA",(560,960));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,559,959),58,fill=(22,22,26));d.rounded_rectangle((18,18,541,941),44,fill=(0,0,0,0));d.rounded_rectangle((215,30,345,52),11,fill=(22,22,26));return np.array(im)
PF=phone();PM=Image.new("L",(524,924));ImageDraw.Draw(PM).rounded_rectangle((0,0,523,923),44,fill=255);PM=np.array(PM)
VT=box(620,330,lambda im,d,p:(im.alpha_composite(emoji("📲",130),(p+245,p+22)),txt(d,p+310,p+205,"વાયરલ વીડિયો",84,RED,mw=570),txt(d,p+310,p+285,"ખાપટ, તા. ઉના",46,GR,0)))
VC=box(620,250,lambda im,d,p:(txt(d,p+310,p+90,"માટીની",62,DK),txt(d,p+310,p+175,"કથિત ચોરી?",88,RED)))
def PHONE(t,a,b,f):
    g=cv2.resize(f,(240,427))[146:281];fr=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(g,(0,0),6),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.55)
    i=ease((t-a)/.4);y=int(28+(1-i)*500);q=np.dstack([win(f,524,924,239,425,1)[0][...,::-1],PM]);T.blit(fr,q,W//2-262-300,y+18);T.blit(fr,PF,W//2-280-300,y);pop(fr,VT,1290,330,t-a-.4);pop(fr,VC,1290,690,t-a-1.1);return fr
def mirror(e,s): return np.array(emoji(e,s))
def TROL(t,a,b):
    """the earth leaves home in a trolley"""
    fr=WB.copy();u=t-a;fr[800:PH]=(150,176,205);cv2.line(fr,(0,800),(W,800),(100,130,165),8);T.blit(fr,HO,1330,400);x=1150-ease(max(0,u-1.6)/6)*1500;bo=int(6*math.sin(u*14))
    T.blit(fr,TK,x-420,520+bo);T.blit(fr,TY,x-60,560+bo);T.blit(fr,EA,x+40,390+bo);
    if u>2.4: pop(fr,BY,x+150,300,u-2.4)
    T.blit(fr,HT,0,0,min(1,u/.25));return fr
HO=mirror("🏠",420);TK=mirror("🚜",330);EA=mirror("🌍",240)
def tray():
    im=Image.new("RGBA",(440,290));d=ImageDraw.Draw(im);d.line((0,175,60,175),fill=(60,60,66),width=14);d.polygon([(40,40),(430,40),(410,190),(60,190)],fill=RED)
    for x in range(110,400,75): d.line((x,48,x,184),fill=(130,8,20),width=8)
    d.rectangle((30,28,436,50),fill=(130,8,20))
    for x in(150,320): d.ellipse((x-50,170,x+50,270),fill=(38,38,44));d.ellipse((x-20,200,x+20,240),fill=(200,200,205))
    return np.array(im)
TY=tray();BY=box(330,120,lambda im,d,p:txt(d,p+165,p+62,"આવજો!",84,RED));HT=layer(lambda im,d:(txt(d,760,95,"આક્ષેપ સાચા હોય તો...",96,DK,mw=1300),txt(d,760,205,"ધરતી પોતે ઘર છોડી રહી છે!",80,RED,mw=1300)))
def htile(n,img=None,e=None):
    w,h=350,560;im,d,p=base(w,h)
    if img is not None:
        q=Image.fromarray(win(img,w-24,330,img.shape[1]/2,img.shape[0]/2,1)[0][...,::-1]);im.paste(q,(p+12,p+12))
    else: d.rounded_rectangle((p+12,p+12,p+w-12,p+342),14,fill=(238,239,243));q=emoji(e,200);im.alpha_composite(q,(int(p+w/2-q.width/2),p+77))
    a,b=n;txt(d,p+w/2,p+400,a,58,DK,mw=w-30);txt(d,p+w/2,p+470,b,50,GR,0,mw=w-30);d.rounded_rectangle((p+70,p+505,p+w-70,p+548),10,outline=RED,width=4);txt(d,p+w/2,p+528,"હાજર?",36,RED);return np.array(im)
HTI=[htile(("ખાણ ખનીજ","વિભાગ"),e="⛏️"),htile(("કલેક્ટર","કચેરી"),SD[215:548,120:640]),htile(("મામલતદાર","કચેરી"),e="📜"),htile(("પોલીસ","ઉના"),PS[85:300,280:960]),htile(("ગ્રામ","પંચાયત"),e="🏡")];HTT=(37.95,39.5,40.52,41.72,42.38);HH=hd("હવે હાજરી પૂરીએ!",RED)
def ROLL(t,a,b):
    fr=WB.copy();T.blit(fr,HH,0,0,min(1,(t-a)/.25))
    for i,q in enumerate(HTI): pop(fr,q,220+i*370,580,t-B(HTT[i]))
    return fr
SEAT=multi(hd("અને ટ્રેક્ટર?"),[(pan("🏢","આટલાં","ખાતાં",0,540),B(43.4)),(pan("🪑","આટલી","ખુરશીઓ",0,540),B(44.5)),(pan("🚜","કોઈને ન","દેખાયું?",1,540),B(45.8))])
PROV=multi(hd("કહેવત છે..."),[(pan("🌍","ધરતીનો","છેડો"),B(29.3)),(pan("🏠","ઘર!","ગુજરાતી કહેવત"),B(30.3))])
CATCH=multi(hd("પકડતાં તો આવડે છે!"),[(pan("🚜","3 ટ્રેક્ટર","કાજરડી, સપ્ટેમ્બર",0,560),B(65.3)),(pan("🚜","1 ટ્રેક્ટર","ખડા, નવેમ્બર",0,560),B(68.6)),(pan("❔","ખાપટ?","વારો ક્યારે?",1,560),B(72.0))],tag("સ્રોત: જયહિન્દ (30 સપ્ટેમ્બર 2026), અગ્ર ગુજરાત (28 નવેમ્બર 2026)"))
WHO=multi(hd("સૌથી મોટો સવાલ",RED),[(pan("⛏️","ખાણ ખનીજ","ખાતું"),B(78.0)),(pan("❔","કોની","પાસે છે?",1),B(79.4))])
ASK=multi(hd("તમને શું લાગે છે?",RED),[(pan("🙈","સરકાર","અજાણ છે?"),B(100.1)),(pan("🤐","જાણીજોઈને","ચૂપ છે?",1),B(101.4))])
def paper(real):
    w,h=620,800;im,d,p=base(w,h);d.rectangle((p+40,p+40,p+w-40,p+h-40),outline=(205,206,212),width=4);txt(d,p+w/2,p+120,"પરવાનગી" if real else "એક કાગળ",92,RED if real else DK,mw=500)
    for i in range(6): d.line((p+80,p+230+i*62,p+w-(80 if i%3 else 180),p+230+i*62),fill=(214,215,220),width=14)
    if real: d.rounded_rectangle((p+150,p+610,p+w-150,p+720),16,outline=RED,width=8);txt(d,p+w/2,p+668,"ક્યાં છે?",70,RED)
    else: txt(d,p+w/2,p+410,"?",430,RED)
    return np.array(im.rotate(3,Image.BICUBIC,expand=True))
P0,P1=paper(0),paper(1)
Y1=box(820,300,lambda im,d,p:(im.alpha_composite(emoji("✅",130),(p+40,p+85)),txt(d,p+495,p+95,"મંજૂરી હોય?",82,DK,mw=570),txt(d,p+495,p+210,"તો જાહેર કરો!",82,RED,mw=570)));Y2=box(820,300,lambda im,d,p:(d.rounded_rectangle((p,p,p+820,p+300),22,fill=RED),im.alpha_composite(emoji("⚠️",130),(p+40,p+85)),txt(d,p+495,p+95,"ન હોય?",82,"white",mw=570),txt(d,p+495,p+210,"કાર્યવાહી ક્યારે?",82,"white",mw=570)))
def PAPER(t,a,b):
    fr=WB.copy();q=ease((t-B(90.2))/.4);X=W/2-q*440;w=1+.02*math.sin(t*3)
    if t<B(88.75): pop(fr,P0,X,500,t-a)
    else: pop(fr,P1,X,500,t-B(88.75)+.12)
    pop(fr,Y1,1390,330,t-B(90.65));pop(fr,Y2,1390,700,t-B(92.7));return fr
def PQ(t,a,b): fr=WB.copy();pop(fr,P0,W/2,430,t-a);return fr
# leaders and reporter: framed photo on the left
def lframe(img,box_,w,h,name,role):
    p=Image.open(R+img).convert("RGB")
    if box_: p=p.crop(box_)
    p=p.resize((w,h),Image.LANCZOS);p=Image.fromarray(sharp(np.array(p),.3));b=16;sh=150;w_,h_=w+2*b,h+2*b+sh;im=shadowed(w_,h_);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w_,30+h_),20,fill="white");im.paste(p,(30+b,30+b));y=30+b+h
    d.rounded_rectangle((30,y+8,30+w_,30+h_),20,fill=RED);d.rectangle((30,y+8,30+w_,y+40),fill=RED);txt(d,30+w_/2,y+58,name,62,"white",mw=w_-40);txt(d,30+w_/2,y+122,role,38,"white",0,mw=w_-40);return np.array(im)
FH=lframe("assets/people/harsh_sanghavi_dycm_portrait.jpg",(130,40,830,840),610,697,"હર્ષભાઈ સંઘવી","નાયબ મુખ્યમંત્રી, ગૃહ ખાતું");FM=lframe("website/neta/m93.webp",None,600,600,"કાળુભાઈ રાઠોડ","ધારાસભ્ય, ઉના")
FC=lframe("assets/people/bhupendra_patel_cm_portrait.jpg",(40,20,554,554),660,686,"ભૂપેન્દ્રભાઈ પટેલ","મુખ્યમંત્રી, ખાણ ખનીજ ખાતું");FR=lframe("website/team/rajak.webp",(0,0,480,560),600,700,"રજાક નાયા","જિલ્લા પત્રકાર, ગીર સોમનાથ")
PSW=cv2.copyMakeBorder(PS[70:470,0:1010],0,0,335,0,cv2.BORDER_REFLECT)
def lead(ph,bg,cx,z=1.,blur=0):
    def f(t,a,b):
        fr=T.fit(bg,cx,.45,z+.015*(t-a))
        if blur: fr=cv2.GaussianBlur(fr,(0,0),blur)
        i=ease((t-a)/.35);T.blit(fr,ph,90-(1-i)*900,(PH-ph.shape[0])//2,i);return fr
    return f
HOME=lead(FH,PSW,.62);MLA=lead(FM,ST_[90:359],.62,1.1);CM=lead(FC,SD[120:548],.7,1.05);REP=lead(FR,ST_[90:359],.6,1.1,3)
CARDX=1290
def PSF(t,a,b): return T.fit(PS[40:524,200:1060],.5,.4,1+.02*(t-a))
def SDF(t,a,b): return T.fit(SD[137:],.5,.5,1+.02*(t-a))
fn=dict(MAP=MAP,MAPQ=MAPQ,TROL=TROL,ROLL=ROLL,SEAT=SEAT,PROV=PROV,CATCH=CATCH,WHO=WHO,ASK=ASK,PAPER=PAPER,PQ=PQ,HOME=HOME,MLA=MLA,CM=CM,REP=REP,PSF=PSF,SDF=SDF)
# ("t",(start,speed,zoom,ring,dx),a,b) tractor followed | ("s",(start1,cy1,start2,cy2,speed),a,b) two panels | ("p",start,a,b) phone | (name,None,a,b)
g=lambda n,a,b:(n,None,a,b)
SA=[("t",(30.3,.75,1.15,0,0),0,1.95),("s",(1.9,250,8.6,250,.7),1.95,3.55),("t",(31.2,.7,1.5,1,-35),3.55,5.1),g("PQ",5.1,9.62),("t",(30.3,1.,1.,0,0),9.62,AL)]
SB=[g("MAP",0,B(14.45)),("p",(1.6,.7),B(14.45),B(18.95)),("s",(1.9,250,18.6,300,.95),B(18.95),B(21.9)),("t",(30.3,.8,1.35,1,25),B(21.9),B(22.98)),("t",(31.2,.8,1.5,1,-35),B(22.98),B(24.5)),("s",(8.5,250,30.3,300,.6),B(24.5),B(28.5)),
g("PROV",B(28.5),B(31.0)),g("TROL",B(31.0),B(36.75)),g("ROLL",B(36.75),B(43.3)),g("SEAT",B(43.3),B(47.45)),g("PSF",B(47.45),B(50.75)),g("HOME",B(50.75),B(55.6)),g("MLA",B(55.6),B(61.65)),g("SDF",B(61.65),B(64.4)),g("CATCH",B(64.4),B(73.4)),g("MAPQ",B(73.4),B(76.2)),
g("WHO",B(76.2),B(80.52)),g("CM",B(80.52),B(86.85)),g("PAPER",B(86.85),B(95.0)),("t",(30.0,.85,1.1,0,0),B(95.0),B(98.85)),g("ASK",B(98.85),B(102.6)),("s",(8.6,250,30.4,300,.8),B(102.6),B(103.75)),g("REP",B(103.75),END)]
LA=[(0,1.8,C_("માટીને પૈડાં આવ્યાં!",[("ખાપટ ગામે ",0),("આ શું ચાલે છે?",1)])),(2.05,3.45,C_("ઝાડી પાછળ કેમેરો!",[("સામે ",0),("શું હતું?",1)])),(3.65,5.05,C_("ભરેલી ટ્રોલી!",[("વીડિયો ",0),("વાયરલ",1)])),(5.4,8.55,C_("આખો ખેલ ખોલી નાખે!",[("પણ એક ",0),("કાગળ એવો છે",1)])),(8.7,9.6,C_("કયો કાગળ?",[("જવાબ ",0),("અંત સુધી જુઓ",1)])),(9.75,AL+1,C_("જુઓ પૂરો અહેવાલ",[("ખાપટ, ",0),("ઉના",1)]))]
LB=[(B(19.1),B(21.8),C_("ઝાડીની આડશમાંથી",[("ઉતારેલાં ",0),("વાયરલ દૃશ્યો",1)])),(B(22.0),B(22.95),C_("સામે ટ્રેક્ટર",[("ખાપટ, ",0),("તા. ઉના",1)])),(B(23.1),B(24.4),C_("પાછળ ભરેલી ટ્રોલી",[("ખાપટ, ",0),("તા. ઉના",1)])),(B(24.7),B(28.4),C_("ખુલ્લેઆમ ખનન?",[("માટીના ખનનનો ",0),("આક્ષેપ",1)])),(B(47.7),B(50.65),C_("પોલીસ કોના હાથમાં?",[("પોલીસ સ્ટેશન, ",0),("ઉના",1)])),
(B(52.4),B(55.5),C_("ટ્રેક્ટર દેખાયું?",[("ગૃહ ખાતાને ",0),("સવાલ",1)])),(B(58.4),B(60.4),C_("માટી ક્યાંની છે?",[("તમારા જ ",0),("મતવિસ્તારની",1)])),(B(60.55),B(61.6),C_("ક્યારે બોલશો?",[("ધારાસભ્યને ",0),("સવાલ",1)])),(B(61.9),B(64.3),C_("પકડતાં નથી આવડતું?",[("જિલ્લા સેવા સદન, ",0),("ગીર સોમનાથ",1)])),
(B(80.9),B(83.2),C_("ખાતું કોની પાસે?",[("ખુદ ",0),("મુખ્યમંત્રી પાસે!",1)])),(B(84.0),B(86.7),C_("જવાબ પણ તમારો!",[("સાહેબ, ",0),("ખાતું તમારું",1)])),(B(95.2),B(98.7),C_("હિસાબ કોણ આપશે?",[("ખાપટની માટીનો, ",0),("સરકાર જવાબ આપે",1)])),(B(102.7),B(103.7),C_("કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ શું છે?",1)])),(B(103.9),B(107.1),C_("અહેવાલ",[("ખાપટ, તા. ઉના, ",0),("ગીર સોમનાથ",1)]))]
RIGHT=("HOME","MLA","CM","REP")
def head():
    a,b="ખાપટ","તા. ઉના, જિ. ગીર સોમનાથ";f,g_=F(108),F(36,0);w=int(max(tl(a,f),tl(b,g_)))+70;h=168;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g_,fill=DK,anchor="mm");return np.array(im)
HD=head()
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((640,470),Image.LANCZOS);y=50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+60
    d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=110;f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=72;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
def tractor(f,p,u,w,h,cyo=30):
    st,sp,z,ring,dx=p;k=int(np.clip((st-30+u*sp)*30,0,len(TR)-1));x,y=TR[k][:2];q,(ox,oy,s)=win(f,w,h,x+dx*(1 if z>1.2 else 0),y+cyo,z*(1+.02*u))
    if ring:
        c=(int((x+(45 if dx>0 else -45)-ox)*s),int((y-oy)*s));r=ease(u/.35);cv2.ellipse(q,c,(int(62*s*(1.4-.4*r)),int(48*s*(1.4-.4*r))),0,-90,-90+360*r,(255,255,255),18,cv2.LINE_AA);cv2.ellipse(q,c,(int(62*s*(1.4-.4*r)),int(48*s*(1.4-.4*r))),0,-90,-90+360*r,(28,14,200),10,cv2.LINE_AA)
    return q
def raw(sc,fs,t,mute):
    n,p,a,b=sc;u=t-a
    if n=="t": q=np.zeros((H,W,3),np.uint8);q[:PH]=tractor(fs[0],p,u,W,PH)
    elif n=="s":
        q=np.full((H,W,3),255,np.uint8);q[:PH,:955]=win(fs[0],955,PH,239,p[1],1+.02*u)[0];q[:PH,965:]=win(fs[1],955,PH,239,p[3],1+.02*u)[0]
    elif n=="p": q=PHONE(t,a,b,fs[0])
    else: q=fn[n](t,a,b)
    if mute and n!="PQ": q=cv2.addWeighted(q,.72,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
    return q
def draw(fr,part,t,n):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G)
    if n in("s","t"): T.watermark(fr,G)
    if part=="A": T.blit(fr,HD,6,0)
    if n in RIGHT:
        for a,b,im in LB:
            if a<=t<b: i=1 if a<B(103) and t-a>.4 else ease((t-a)/.35);T.blit(fr,im,CARDX-im.shape[1]//2+(1-i)*500,H-T.bh-im.shape[0]-60,i)
    else: T.cards(fr,LA if part=="A" else LB,t)
def its(sc,off,n):
    k,p=sc[:2]
    if k=="t": r=[frames(RAW,p[0]+off*p[1],n,p[1])]
    elif k=="s": r=[frames(RAW,p[0]+off*p[4],n,p[4]),frames(RAW,p[2]+off*p[4],n,p[4])]
    elif k=="p": r=[frames(RAW,p[0]+off*p[1],n,p[1])]
    else: return (None for _ in range(n))
    return zip(*r)
def play(S,part,sink):
    prev=None;i=0
    for sc in S:
        n=int(round(sc[3]*FPS))-i
        for j,fs in enumerate(its(sc,0,n)):
            t=i/FPS;fr=raw(sc,fs,max(t,sc[2]),part=="A")
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j==n-1: last=fr.copy()
            draw(fr,part,t,sc[0]);sink(fr);i+=1
        prev=last
def still(x):
    part,t=("A",x) if x<AL else ("C",x-AL-IN)
    if part=="C" and t>=END: return EC.copy()
    sc=[q for q in(SA if part=="A" else SB) if q[2]<=t<q[3]][0];fs=next(iter(its(sc,t-sc[2],1)));fr=raw(sc,fs,t,part=="A");draw(fr,part,t,sc[0]);return fr
if __name__=="__main__":
    if STILL:
        r=[cv2.resize(still(x),(640,360),interpolation=cv2.INTER_AREA) for x in STILL]
        while len(r)%3: r.append(np.zeros_like(r[0]))
        cv2.imwrite("st.jpg",np.vstack([np.hstack(r[i:i+3]) for i in range(0,len(r),3)]));print(TOT);sys.exit()
    M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
    def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    def fade(x,a=.01,b=.04):
        x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
    vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL+IN
    put(vs(0,10.9),0);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL);put(vs(V0,VE),O);put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    b=bed(AL);put(fade(b,.2,.3),0);put(fade(bed(TOT-O),.4,.6),O);put(S["stamp"],.1,.9)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
    for a,_,_ in LB: put(S["whoosh"],O+a,.9);put(S["ding"],O+a+.28,.8)
    for v in(12.2,14.6,29.3,30.3,33.4,*HTT,43.4,44.5,45.8,50.75,55.6,65.3,68.6,72.0,73.5,78.0,79.4,80.52,86.9,88.75,90.65,92.7,100.1,101.4,103.75): put(S["whoosh"],O+B(v)-.1,.6);put(S["stamp"],O+B(v)+.1,.9)
    M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
    out="1_YouTube_Long_Khapat_Mati_16x9.mp4"
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
    w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w)
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v",str(int(round(IN*30))),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
    play(SB,"C",w)
    for _ in range(int(5.3*FPS)): w(EC)
    e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
