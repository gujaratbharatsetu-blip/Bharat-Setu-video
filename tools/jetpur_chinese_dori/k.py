# Jetpur Chinese kite string, 30 Dec 2026: 16:9 long video. python3 k.py [preview seconds...]
import sys,os,math,subprocess
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance
import numpy as np,cv2
import jb
def lg(w):
    q=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-c:v","libvpx-vp9","-i",jb.R+"assets/brand/newyear_2027/logo_toli_both.webm","-t","24","-vf","fps=30,scale=490:296:flags=lanczos","-f","rawvideo","-pix_fmt","rgba","-"],capture_output=True).stdout,np.uint8)
    return q.reshape(-1,296,490,4)
jb.santa=lg
from gfx import *
STILL=[float(x) for x in sys.argv[1:]]
T=Theme(False,"જેતપુર, જિ. રાજકોટ");W,H=T.W,T.H;T.SX,T.SY=1422,8
AL,V0,VE,IN=8.0,8.2,127.7,4.3
B=lambda v:v-V0            # body time
END=B(VE);TOT=AL+END+IN+5.3
def _wm(fr,G):
    w=T.wm.shape[1];P=[(50,830),(W-w-50,850),(50,880),(W-w-50,820)];k=G%5;x,y=P[int(G//5)%4];T.blit(fr,T.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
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
def line(a,w=1500,h=150,z=70,hot=0): return box(w,h,lambda im,d,p:txt(d,p+w/2,p+h/2+4,a,z,"white" if hot else DK,mw=w-70),hot)
def pan(e,a,b,hot=0,w=600): return box(w,520,lambda im,d,p:(im.alpha_composite(emoji(e,190),(int(p+w/2-95),p+40)),txt(d,p+w/2,p+340,a,76,"white" if hot else DK,mw=w-50),txt(d,p+w/2,p+445,b,52,"white" if hot else GR,0,mw=w-50)),hot)
def tag(t):
    f=F(32,0);w=int(tl(t,f))+40;im=Image.new("RGBA",(w,54));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,53),9,fill=(25,25,30,215));d.text((w/2,29),t,font=f,fill="white",anchor="mm");return np.array(im)
WB=np.dstack([np.repeat(np.linspace(255,226,H)[:,None],W,1).astype(np.uint8)]*3)
def hd(s,c=DK): return layer(lambda im,d:txt(d,715,125,s,96,c,mw=1320))
def page(head,items,note=None,bg=None):
    """items: (rgba, cx, cy, voice time)"""
    NT=tag(note) if note else None
    def f(v,a):
        fr=(WB if bg is None else bg).copy();T.blit(fr,head,0,0,min(1,(v-a)/.25))
        for im,cx,cy,at in items: pop(fr,im,cx,cy,v-at)
        if NT is not None: T.blit(fr,NT,(W-NT.shape[1])//2,948,ease((v-a-.3)/.3))
        return fr
    return f
def photo(path,dark=.45,blur=0):
    im=Image.open(R+path).convert("RGB");s=max(W/im.width,H/im.height);im=im.resize((math.ceil(im.width*s),math.ceil(im.height*s)),Image.LANCZOS);x,y=(im.width-W)//2,(im.height-H)//2;im=im.crop((x,y,x+W,y+H))
    return cv2.cvtColor(np.array(ImageEnhance.Brightness(im).enhance(dark)),cv2.COLOR_RGB2BGR)
def shade(bg,top=150):
    q=bg.astype(np.float32);al=np.clip(1-(np.arange(H)-top)/170,0,1)[:,None,None]*.93;return (q*(1-al)+255*al).astype(np.uint8)
gv=shade(photo("assets/stock/unsplash/gavel.jpg",.8));ct=shade(photo(next("assets/stock/manthan_bhakti/"+x for x in os.listdir(R+"assets/stock/manthan_bhakti") if x.startswith("court2")),.45))
# map
MapScene.PIN=(550,711);MS=MapScene(T)
KL=box(720,170,lambda im,d,p:(txt(d,p+360,p+62,"જેતપુર",96,RED),txt(d,p+360,p+136,"જિ. રાજકોટ",42,GR,0)))
def MAP(v,a): fr=MS.frame(v,a-.5,a+3);pop(fr,KL,W/2+430,H*.46-60,v-a-.4);return fr
def count(head,fmt,val,sub,note):
    N=layer(lambda im,d:(txt(d,715,160,head,92,DK,mw=1330),txt(d,960,790,sub,70,DK,mw=1700)));NT=tag(note)
    def f(v,a):
        fr=WB.copy();T.blit(fr,N,0,0,min(1,(v-a)/.25));u=ease((v-a-.2)/1.1)
        im=Image.new("RGBA",(1800,360));d=ImageDraw.Draw(im);d.text((900,190),fmt(int(round(val*u))),font=F(235),fill=RED,anchor="mm");T.blit(fr,np.array(im),60,290);T.blit(fr,NT,(W-NT.shape[1])//2,930);return fr
    return f
SRC="સ્ત્રોત: જેતપુર સિટી પોલીસની પ્રેસનોટ"
C194=count("પ્રતિબંધિત ચાઈનીઝ દોરી",lambda n:f"{n}",194,"ફિરકી કબજે",SRC)
BR=page(hd("કઈ કઈ ફિરકી?",RED),[(pan("🧵","164","મોનો સ્કાય • ₹65,600",0,760),520,560,22.9),(pan("🧵","30","જર્મન ટેકનોલોજી • ₹12,000",1,760),1400,560,25.0)],SRC)
TOTL=count("કુલ કિંમત",lambda n:f"₹{n:,}",77600,"194 ફિરકી",SRC)
def nm(i,n,age): return box(820,170,lambda im,d,p:(d.ellipse((p+28,p+35,p+128,p+135),fill=RED),txt(d,p+78,p+88,str(i),60,"white"),txt(d,p+160,p+62,n,60,DK,an="lm",mw=630),txt(d,p+160,p+128,f"ઉંમર {age} • જેતપુર",36,GR,0,"lm")))
ACC=page(hd("કોની સામે ગુનો?"),[(nm(1,"ધર્મેશ છાયા",25),520,440,35.8),(nm(2,"દર્શન ગોહેલ",25),1400,440,37.4),(nm(3,"આદિત્ય રોલેશીયા",24),520,650,38.5),(nm(4,"મીત સોરીયા",25),1400,650,39.9),(line("આરોપ સાબિત કરવાનું કામ હવે કોર્ટમાં",1300,120,56,1),960,845,40.7)],SRC)
HC=page(hd("હાઈકોર્ટે શું કહ્યું?",RED),[(line("દુકાને પહોંચે એ પહેલાં...",1300,170,82),960,470,56.9),(line("બનાવનાર અને સપ્લાયરને પકડો!",1500,200,92,1),960,700,58.6)],"ગુજરાત હાઈકોર્ટ, સપ્ટેમ્બર 2026 (સ્ત્રોત: DeshGujarat)",gv)
def person():
    p=Image.open(R+"assets/people/harsh_sanghavi_dycm_cutout.png").convert("RGBA");p=p.crop(p.getbbox());h=800;p=p.resize((int(p.width*h/p.height),h),Image.LANCZOS)
    im=Image.new("RGBA",(W,H));G=Image.new("L",(W,H));x,y=90,H-T.bh-h;G.paste(p.getchannel("A"),(x,y));d=ImageDraw.Draw(im);im.paste((178,14,28,255),mask=G.filter(ImageFilter.MaxFilter(17)));im.alpha_composite(p,(x,y))
    d=ImageDraw.Draw(im);d.rounded_rectangle((40,880,720,1000),14,fill="white",outline=RED,width=4);txt(d,380,920,"હર્ષ સંઘવી",52,RED);txt(d,380,972,"નાયબ મુખ્યમંત્રી (ગૃહ), ગુજરાત",34,DK,0);return np.array(im)
PS=person()
def q_(a,hot=0): return line(a,1050,150,62,hot)
_hs=page(hd("ગૃહ મંત્રીજી, જવાબ આપો!",RED),[(q_("આ ફિરકીઓ આકાશમાંથી ટપકી?"),1300,370,62.8),(q_("કઈ ફેક્ટરીમાં બની?"),1300,540,65.0),(q_("કોણે મોકલી?",1),1300,710,66.4),(q_("પ્રેસનોટમાં એનો એક અક્ષર નથી"),1300,880,67.6)])
def HS(v,a): fr=_hs(v,a);T.blit(fr,PS,-int((1-ease((v-a)/.45))*700),0);return fr
LAW=page(hd("કઈ કલમ લાગી?"),[(pan("📜","કલમ 223","બી.એન.એસ. 2023",0,540),360,550,70.6),(pan("👥","કલમ 54","બી.એન.એસ. 2023",0,540),960,550,72.4),(pan("⚖️","કલમ 131","જી.પી. એક્ટ",0,540),1560,550,73.6)],SRC)
P223=page(hd("કલમ 223: વધુમાં વધુ સજા",RED),[(pan("⛓️","1 વર્ષ","સુધી કેદ",0,520),380,520,81.6),(pan("💰","₹5,000","સુધી દંડ",0,520),960,520,82.9),(pan("➕","અથવા","બંને",1,520),1540,520,84.4),(line("જો લોકોના જીવને જોખમ સાબિત થાય તો",1300,120,52),960,875,78.6)],"સ્ત્રોત: ભારતીય ન્યાય સંહિતા, 2023")
P54=page(hd("કલમ 54 એટલે?"),[(pan("🤝","હાજર મદદગાર","ગુના વખતે સ્થળ પર",0,760),520,540,86.5),(pan("⚖️","એ જ સજા","મુખ્ય ગુના જેટલી",1,760),1400,540,88.6)],"સ્ત્રોત: ભારતીય ન્યાય સંહિતા, 2023")
EPA=page(hd("2023માં સરકારે શું કહ્યું?",RED),[(line("હાઈકોર્ટમાં સોગંદનામું:",1100,130,58),960,400,90.6),(line("પર્યાવરણ સંરક્ષણ કાયદો પણ લાગશે",1500,200,86,1),960,600,93.3)],"ગુજરાત સરકારનું સોગંદનામું (સ્ત્રોત: DeshGujarat, 6 જાન્યુઆરી 2023)",ct)
FINE=page(hd("એ કાયદામાં આજે દંડ?"),[(box(1400,400,lambda im,d,p:(txt(d,p+700,p+170,"₹15 લાખ",210,RED),txt(d,p+700,p+335,"સુધી (1 એપ્રિલ 2024થી)",58,GR,0))),960,540,97.2)],"પર્યાવરણ (સંરક્ષણ) અધિનિયમ, 1986, કલમ 15")
ASKP=page(hd("પોલીસ સાહેબ...",RED),[(pan("🔎","એ કાયદો","આ પ્રેસનોટમાં કેમ નથી?",1,1100),960,540,100.3)])
def warn(e,a,b,c): return box(1500,520,lambda im,d,p:(im.alpha_composite(emoji(e,150),(p+675,p+34)),txt(d,p+750,p+260,a,60,GR,0),txt(d,p+750,p+365,b,82,RED,mw=1420),txt(d,p+750,p+465,c,46,DK,0,mw=1420)))
W1=page(hd("આ મજાકની વાત નથી",RED),[(warn("⚠️","ગઈ ઉત્તરાયણ, જેતપુર","બાઈકસવારનો ચહેરો ચિરાયો","ધારદાર દોરીથી"),960,540,105.0)],"સ્ત્રોત: ETV ભારત, 14 જાન્યુઆરી 2026")
W2=page(hd("આ મજાકની વાત નથી",RED),[(warn("🕯️","બાયડ તાલુકો","એક સગીરનો જીવ ગયો","ચાઈનીઝ દોરીથી"),960,540,110.0)],"સ્ત્રોત: ગુજરાત સમાચાર")
desk=box(1100,110,lambda im,d,p:(d.rounded_rectangle((p,p,p+250,p+110),22,fill=RED),txt(d,p+125,p+58,"અહેવાલ",48,"white"),txt(d,p+675,p+58,"ભારત સેતુ ન્યુઝ ડેસ્ક, જેતપુર",52,DK,mw=800)))
ASK=page(hd("તમે શું માનો છો?",RED),[(line("મોટો સપ્લાયર પકડાશે...",1300,190,92),960,390,121.6),(line("કે દર વર્ષની જેમ ફિરકી સાથે ફોટો જ?",1600,190,82,1),960,610,123.9),(line("કોમેન્ટમાં લખજો",900,130,64),960,790,126.4),(desk,960,930,126.6)])
# footage views: clip, start, cx, cy, zoom
FULL=(.5,.5,1.0);FIR=(.39,.36,1.9);POL=(.36,.27,1.6);TAB=(.42,.45,1.35);FIR2=(.33,.36,2.3)
def S(a,b,c,st,v): return ("s",(c,st)+v,a,b)
def G(fn,a,b): return ("g",fn,a,b)
SA=[S(0,2.6,"c1",1.0,FIR),S(2.6,4.0,"c1",5.0,FIR2),S(4.0,6.9,"c3",2.0,TAB),S(6.9,8.2,"c1",9.0,FULL)]
SB=[G(MAP,8.2,9.8),S(9.8,13.6,"c1",0.5,FIR),S(13.6,17.1,"c1",4.3,FIR2),S(17.1,21.1,"c3",0.0,POL),G(C194,21.1,22.8),G(BR,22.8,26.7),G(TOTL,26.7,29.5),
S(29.5,33.6,"c3",4.0,FIR),G(ACC,33.6,43.4),S(43.4,47.5,"c1",8.0,TAB),S(47.5,51.8,"c3",6.5,FULL),S(51.8,53.6,"c1",12.5,FIR),
G(HC,53.6,61.1),G(HS,61.1,69.8),G(LAW,69.8,75.9),G(P223,75.9,85.4),G(P54,85.4,89.4),G(EPA,89.4,95.6),G(FINE,95.6,99.1),G(ASKP,99.1,102.9),
S(102.9,104.6,"c3",0.5,TAB),G(W1,104.6,109.7),G(W2,109.7,114.1),S(114.1,116.4,"c1",2.0,FIR),S(116.4,121.2,"c1",7.0,POL),G(ASK,121.2,VE)]
C=T.card
def c(a,b,l,p,q): return (a,b,C(l,[(p,0),(q,1)]))
LA=[c(0,2.6,"પતંગ પહેલાં દોરી આવી!","ગળું કાપે એવો ","દોરો બજારમાં"),c(2.7,4.0,"ગળાં કાપતી દોરી","ઉત્તરાયણ ","પહેલાં"),c(4.1,6.9,"પકડાયા ચાર...","પણ ","મોકલનાર ક્યાં?"),c(7.0,9,"જુઓ પૂરો અહેવાલ","જેતપુરની ","ચાઈનીઝ દોરી")]
LB=[c(B(9.9),B(13.5),"દિવાળીનો સ્ટોલ?","ના સાહેબ, ","ફિરકીઓનો ઢગલો"),c(B(13.8),B(17.0),"આ રમકડાં નથી!","પ્રતિબંધિત ","ચાઈનીઝ દોરી"),c(B(17.3),B(21.0),"જેતપુર સિટી પોલીસ","પી.આઈ. એ. ડી. પરમાર ","અને ટીમ"),
c(B(29.6),B(33.5),"નામ જર્મન, કામ?","વાહ રે ","ટેકનોલોજી!"),c(B(43.5),B(47.4),"ફિરકી પકડી, ફોટો પાડ્યો","ટેબલ ભર્યું ","ભરપૂર!"),c(B(47.6),B(51.7),"મોટો વેપારી પૂછે હસીને","સાહેબ, ","હું કેટલો દૂર?"),
c(B(51.9),B(53.5),"અસલી વાત હજી બાકી","હવે સાંભળો ","હાઈકોર્ટની"),c(B(103.0),B(104.5),"આ મજાક નથી","દોરી જીવ ","લે છે"),c(B(114.2),B(116.3),"પાણી પહેલાં પાળ","કહેવત ","જૂની છે"),c(B(116.5),B(121.1),"ફેક્ટરી પહેલાં ફુરસદ ક્યારે?","દરોડો તો ","પાડ્યો, પણ...")]
HDH=box(520,170,lambda im,d,p:(txt(d,p+260,p+62,"જેતપુર",86,RED,mw=480),txt(d,p+260,p+136,"જિ. રાજકોટ",40,GR,0)))
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((640,470),Image.LANCZOS);y=50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+60
    d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=110;f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=72;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
# v = voice time, g = video time
def raw(sc,f,v):
    n,p,a,b=sc
    if n=="s": return T.fit(f,p[2],p[3],p[4]*(1+.02*(v-a)))
    return p(v,a)
def draw(fr,part,v,n):
    g=v if part=="A" else AL+B(v);T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,g)
    if n=="s": _wm(fr,g);T.blit(fr,HDH,10,10)
    T.cards(fr,LA if part=="A" else LB,v if part=="A" else B(v))
def its(sc,off,n):
    if sc[0]=="s": return frames(sc[1][0]+".mp4",sc[1][1]+off,n)
    return (None for _ in range(n))
def play(SS,part,sink):
    prev=None;i=0;v0=0 if part=="A" else V0
    for sc in SS:
        n=int(round((sc[3]-v0)*FPS))-i
        for j,f in enumerate(its(sc,0,n)):
            v=v0+i/FPS;fr=raw(sc,f,max(v,sc[2]))
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j==n-1: last=fr.copy()
            draw(fr,part,v,sc[0]);sink(fr);i+=1
        prev=last
def still(x):
    if x<AL: part,v="A",x
    else: part,v="C",x-AL+V0
    if part=="C" and B(v)>=END+IN: return EC.copy()
    sc=[q for q in(SA if part=="A" else SB) if q[2]<=v<q[3]][0];f=next(iter(its(sc,v-sc[2],1)));fr=raw(sc,f,v);draw(fr,part,v,sc[0]);return fr
if __name__=="__main__":
    if STILL:
        r=[cv2.resize(still(x),(640,360),interpolation=cv2.INTER_AREA) for x in STILL]
        while len(r)%3: r.append(np.zeros_like(r[0]))
        cv2.imwrite("st.jpg",np.vstack([np.hstack(r[i:i+3]) for i in range(0,len(r),3)]));print(TOT);sys.exit()
    sys.path.insert(0,R+"tools/dahod_icds_tel")
    M=np.zeros((int(TOT*SR)+SR,2),np.float32);X=sfx()
    def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    def fade(x,a=.01,b=.04):
        x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
    def tune(dur):
        out=np.zeros(int(dur*SR),np.float32);notes=[392,494,587,494,440,523,659,523];st=.27
        for i in range(int(dur/st)):
            f=notes[i%8];t=np.arange(int(.24*SR))/SR;x=(np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t))*np.exp(-t*14)*.07;k=int(i*st*SR);out[k:k+len(x)]+=x[:max(0,len(out)-k)]
        return np.stack([out,out],1)
    vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL;g=lambda v:O+B(v)
    put(vs(0,7.8),0);put(vs(V0,VE),O)
    put(fade(bed(AL),.2,.3),0);put(fade(bed(END,.045),.4,.6),O);put(tune(8.3),g(43.4))
    put(load(R+"assets/brand/redlogo.wav"),O+END+.05,.55)
    E0=O+END+IN;cv_=load(R+"assets/brand/closing_voice.wav");rms=lambda x:np.sqrt((x**2).mean());put(cv_,E0,rms(vs(V0,60))/rms(cv_));put(X["ding"],E0+1.2,.6)
    put(X["stamp"],.1,.9)
    for a,_,_ in LA[1:]: put(X["whoosh"],a);put(X["ding"],a+.28,.6)
    for a,_,_ in LB: put(X["whoosh"],O+a,.8);put(X["ding"],O+a+.28,.5)
    for v in(22.9,25.0,35.8,37.4,38.5,39.9,40.7,56.9,58.6,62.8,65.0,66.4,67.6,70.6,72.4,73.6,81.6,82.9,84.4,86.5,88.6,90.6,93.3,97.2,100.3,121.6,123.9,126.4): put(X["whoosh"],g(v)-.1,.5);put(X["stamp"],g(v)+.1,.55)
    for a in(8.2,21.1,26.7,33.6,53.6,61.1,69.8,75.9,89.4,95.6,99.1): put(X["whoosh"],g(a),.7)
    M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
    out="1_YouTube_Long_Jetpur_Chinese_Dori_16x9.mp4"
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","21","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
    w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w);play(SB,"C",w)
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v",str(int(round(IN*30))),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
    for _ in range(int(5.3*FPS)): w(EC)
    e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
