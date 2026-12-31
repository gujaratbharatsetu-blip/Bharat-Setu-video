# Khangela checkpost (Dahod) story: 16:9 long video. python3 k.py [preview seconds...]
import sys,os,math,subprocess
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,cv2
import jb
LOGO=jb.R+"assets/brand/newyear_2027/logo_toli_both.webm"
def lg(w):
    q=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-c:v","libvpx-vp9","-i",LOGO,"-t","24","-vf","fps=30,scale=490:296:flags=lanczos","-f","rawvideo","-pix_fmt","rgba","-"],capture_output=True).stdout,np.uint8)
    return q.reshape(-1,296,490,4)
jb.santa=lg
from gfx import *
STILL=[float(x) for x in sys.argv[1:]];T=Theme(False,"ખંગેલા, દાહોદ");W,H=T.W,T.H;T.SX,T.SY=1422,8
NAME="Khangela"
AL,IN,V0,VE=13.3,4.3,13.3,125.0
B=lambda v:(v+14.45 if v>76.93 else v)-V0
END=110.55+14.45-V0;TOT=AL+END+IN+5.3
def _wm(fr,G):
    w=T.wm.shape[1];P=[(50,330),(W-w-50,420),(50,520),(W-w-50,620)];k=G%5;x,y=P[int(G//5)%4];T.blit(fr,T.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
T.watermark=_wm
C_=T.card;WB=np.dstack([np.repeat(np.linspace(255,226,H)[:,None],W,1).astype(np.uint8)]*3)
PH={k:cv2.imread(f"{k}.jpg") for k in()}
def tag(t):
    f=F(32,0);w=int(tl(t,f))+40;im=Image.new("RGBA",(w,54));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,53),9,fill=(25,25,30,215));d.text((w/2,29),t,font=f,fill="white",anchor="mm");return np.array(im)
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
def pan(e,a_,b_,hot=0,w=560): return box(w,560,lambda im,d,p:(im.alpha_composite(emoji(e,210),(int(p+w/2-105),p+40)),txt(d,p+w/2,p+355,a_,82,"white" if hot else DK,mw=w-50),txt(d,p+w/2,p+470,b_,58,"white" if hot else GR,0,mw=w-50)),hot)
hd=lambda s,c=DK:layer(lambda im,d:txt(d,715,120,s,100,c,mw=1320))
def multi(head,ps,note=None):
    n=len(ps);xs={1:(960,),2:(540,1380),3:(330,960,1590)}[n]
    def f(t,x,y):
        fr=WB.copy();T.blit(fr,head,0,0,min(1,(t-x)/.25))
        for (a,tt),cx in zip(ps,xs): pop(fr,a,cx,590,t-tt)
        if note is not None: T.blit(fr,note,(W-note.shape[1])//2,930,ease((t-x-.3)/.3))
        return fr
    return f

W2=lambda s,c=DK:layer(lambda im,d:txt(d,715,130,s,92,c,mw=1320))
def multi(head,ps,note=None,y=590):
    n=len(ps);xs={1:(960,),2:(540,1380),3:(330,960,1590)}[n]
    def f(t,a,b):
        fr=WB.copy();T.blit(fr,head,0,0,min(1,(t-a)/.25))
        for (im,tt),cx in zip(ps,xs): pop(fr,im,cx,y,t-tt)
        if note is not None: T.blit(fr,note,(W-note.shape[1])//2,930,ease((t-a-.3)/.3))
        return fr
    return f
def pan(e,a_,b_,hot=0,w=560,z=82): return box(w,560,lambda im,d,p:(im.alpha_composite(emoji(e,210),(int(p+w/2-105),p+40)),txt(d,p+w/2,p+355,a_,z,"white" if hot else DK,mw=w-50),txt(d,p+w/2,p+470,b_,54,"white" if hot else GR,0,mw=w-50)),hot)
def bar(s,w=1300,h=150,z=76,hot=0): return box(w,h,lambda im,d,p:txt(d,p+w/2,p+h/2+4,s,z,"white" if hot else DK,mw=w-60),hot)
MapScene.PIN=(1372,478);MS=MapScene(T)
def klbox(a,b_,w=620): return box(w,170,lambda im,d,p:(txt(d,p+w/2,p+62,a,88,RED,mw=w-50),txt(d,p+w/2,p+136,b_,40,GR,0,mw=w-50)))
KL=klbox("ખંગેલા","દાહોદ • MP સરહદ");RJ=bar("રાજસ્થાન",420,110,56);MP=bar("મધ્યપ્રદેશ",420,110,56,1)
def MAP(t,a,b):
    fr=MS.frame(t,a-.3,b);pop(fr,KL,W/2-520,H*.46-60,t-a-.6);pop(fr,RJ,W/2+80,190,t-B(14.6));pop(fr,MP,W/2+520,H*.46-20,t-B(16.0));return fr
Z1=bar("દારૂની હેરાફેરીનો ગુનો",1100,190,88);Z2=box(1100,330,lambda im,d,p:txt(d,p+550,p+175,"કોના પર???",170,"white",mw=1040),1)
def QZ(t,a,b):
    fr=WB.copy();pop(fr,Z1,830,330,t-a);pop(fr,Z2,960,700,t-a-.6);return fr
EQ=multi(W2("નાકા પર શું-શું?"),[(pan("📹","બૉડીવૉર્ન","કૅમેરા",0,520,76),B(25.8)),(pan("🎥","CCTV","સતત નજર",0,520),B(27.1)),(pan("🧰","આધુનિક","સાધનો",1,520),B(28.1))])
SAL=box(1300,620,lambda im,d,p:(im.alpha_composite(emoji("🫡",200),(p+550,p+35)),txt(d,p+650,p+300,"પી.આઈ. ઉમેશ ગાવિત",90,RED),txt(d,p+650,p+420,"ગયા વર્ષે ખંગેલામાં હુમલામાં એક આંખ ગુમાવી",52,DK,0,mw=1220),txt(d,p+650,p+530,"હિંમતને સલામ",80,DK)))
def SALUTE(t,a,b):
    fr=WB.copy();pop(fr,SAL,960,560,t-a);return fr
def cnt(title,note,big,word,emo,sub,t0,t1):
    N=layer(lambda im,d:txt(d,715,130,title,80,DK,mw=1330));NT=tag(note)
    C1=box(1300,560,lambda im,d,p:txt(d,p+650,p+410,word,64,DK,mw=1240));E=np.array(emoji(emo,190));S2=bar(sub,1300,140,72,1)
    def f(t,a,b):
        fr=WB.copy();T.blit(fr,N,0,0,min(1,(t-a)/.25));pop(fr,C1,960,530,t-a-.1)
        if t>=t0:
            u=min(1,(t-t0)/1.1);im=Image.new("RGBA",(1200,300));ImageDraw.Draw(im).text((600,160),f"{int(round(big*ease(u))):,}",font=F(230),fill=RED,anchor="mm");T.blit(fr,np.array(im),360,290)
        else: pop(fr,E,960,440,t-a-.3)
        pop(fr,S2,960,875,t-t1);T.blit(fr,NT,(W-NT.shape[1])//2,948);return fr
    return f
NUM=cnt("ઑક્ટોબર 2026, ખંગેલા ચેકપોસ્ટ","સ્ત્રોત: ETV Bharat, ગુજરાત ફર્સ્ટ",37632,"બોટલ એક ટ્રકમાંથી પકડાઈ","🚛","દારૂની કિંમત: આશરે ₹1.20 કરોડ",B(48.6),B(51.3))
NUM2=cnt("ડિસેમ્બર 2026, દાહોદ-ગોધરા હાઇવે","સ્ત્રોત: સંદેશ",14202,"બોટલ પકડી","🍾","પકડી: સ્ટેટ મોનિટરિંગ સેલે",B(56.7),B(59.4))
ASKQ=multi(W2("સંદેશના અહેવાલમાં સવાલ",RED),[(pan("🔦","સ્થાનિક ચેકિંગ","સામે સવાલ",0,720,76),B(62.5)),(pan("🚛","એ ટ્રક","ક્યાંથી સરકી આવી?",1,720,82),B(65.9))])
SG1=bar("“નાકે નાકે પોલીસ ઊભી, કૅમેરા છે ચાર,",1500,170,72);SG2=bar("તોય બાટલી કેમ કરીને પહોંચે ઘરને દ્વાર?”",1500,170,72,1)
def SONG(t,a,b):
    fr=WB.copy()
    for i,(e,x) in enumerate((("👮",330),("📹",750),("📹",1170),("🚛",1590))): pop(fr,np.array(emoji(e,230)),x,330+18*math.sin(t*7+i*1.6),t-a-i*.25)
    pop(fr,SG1,960,660,t-a-.1);pop(fr,SG2,960,870,t-B(71.6));return fr
TZ=box(1400,330,lambda im,d,p:txt(d,p+700,p+175,"અસલી વાત હજી બાકી છે!",120,"white",mw=1320),1)
def TEASE(t,a,b):
    fr=WB.copy();pop(fr,TZ,960,560,t-a);return fr
CH=multi(W2("જાન્યુઆરી 2026: ચાકલિયા પોલીસ મથક",RED),[(pan("👮","3 કર્મચારી","સામે ગુનો નોંધાયો",1,520),B(83.9)),(pan("🚗","એકની ગાડી","માં દારૂ, આરોપ",0,520),B(89.3)),(pan("🚦","બે આગળ","પાયલોટિંગમાં, આરોપ",0,520,76),B(90.9))])
CHN=tag("આરોપ • કોર્ટમાં સાબિત થવાનો બાકી • સ્ત્રોત: ETV Bharat, સંદેશ, GSTV")
KH=box(1100,170,lambda im,d,p:txt(d,p+550,p+90,"ચોકીદાર જ ખેપિયો?",100,"white",mw=1040),1)
def CH2(t,a,b):
    fr=CH(t,a,b);pop(fr,KH,960,915,t-B(92.4));T.blit(fr,CHN,(W-CHN.shape[1])//2,200);return fr
def person(path,name,who):
    p=Image.open(path).convert("RGBA");p=p.crop(p.getbbox());k=640/p.height;p=p.resize((int(p.width*k),640),Image.LANCZOS)
    if p.width>640: p=p.crop(((p.width-640)//2,0,(p.width+640)//2,640))
    def f(im,d,pd):
        d.rounded_rectangle((pd+30,pd+24,pd+670,pd+670),18,fill=(232,234,238));im.alpha_composite(p,(int(pd+350-p.width/2),pd+30))
        d.rectangle((pd+30,pd+670,pd+670,pd+676),fill=RED);txt(d,pd+350,pd+725,name,56,RED,mw=640);txt(d,pd+350,pd+795,who,40,DK,0,mw=640)
    return box(700,840,f)
def q2(a,b_): return [box(940,220,lambda im,d,p:txt(d,p+470,p+115,a,76,DK,mw=890)),box(940,220,lambda im,d,p:txt(d,p+470,p+115,b_,76,"white",mw=890),1)]
def who(card,q,t2):
    def f(t,a,b):
        fr=WB.copy();pop(fr,card,470,560,t-a);pop(fr,q[0],1350,420,t-a-.5);pop(fr,q[1],1350,700,t-t2);return fr
    return f
SPQ=who(person("sp.png","રવિરાજસિંહ જાડેજા","પોલીસ અધીક્ષક, દાહોદ"),q2("સસ્પેન્ડ કર્યા, એ બરાબર","એક કૅમેરો ખાખી પર પણ!"),B(97.6))
SNG=who(person("hs.png","હર્ષ સંઘવી","નાયબ મુખ્યમંત્રી • ગૃહ વિભાગ"),q2("ડ્રાઇવર તો પકડાય છે...","મંગાવનાર મોટાં માથાં ક્યારે?"),B(103.3))
ASK=multi(layer(lambda im,d:txt(d,715,205,"દાહોદવાળા, તમે કહો!",84,RED,mw=1320)),[(pan("⏳","31મી પૂરતી","કડકાઈ?",0,720),B(107.0)),(pan("🔒","કે કાયમી","નાકાબંધી?",1,720),B(108.6))],None,540)
CMT=bar("કોમેન્ટમાં લખજો",800,120,62,1)
def ASK2(t,a,b):
    fr=ASK(t,a,b);pop(fr,CMT,960,950,t-B(109.6));return fr
fn=dict(MAP=MAP,QZ=QZ,EQ=EQ,SALUTE=SALUTE,NUM=NUM,NUM2=NUM2,ASKQ=ASKQ,SONG=SONG,TEASE=TEASE,CH=CH2,SPQ=SPQ,SNG=SNG,ASK=ASK2)
v=lambda c,ss,a,b,sp=1.0:("v",(c,ss,sp),a,b);g=lambda n,a,b:(n,None,a,b)
V=lambda c,ss,a,b,sp=1.0:v(c,ss,B(a),B(b),sp);G=lambda n,a,b:g(n,B(a),B(b))
SA=[v("bar",0,0,3.2),v("ina",3.0,3.2,5.3),g("QZ",5.3,9.7),v("bus",1.2,9.7,11.9),v("suv",2.0,11.9,AL)]
SB=[G("MAP",13.3,18.1),V("ina",0,18.1,25.7),G("EQ",25.7,29.2),V("bus",2.0,29.2,31.1),G("SALUTE",31.1,39.0),V("bar",0,39.0,45.3,.62),
G("NUM",45.3,54.0),G("NUM2",54.0,61.2),G("ASKQ",61.2,67.7),G("SONG",67.7,74.7),G("TEASE",74.7,76.9),
V("sp",155.5,76.9,76.95),V("suv",0,76.95,80.7),G("CH",80.7,94.6),G("SPQ",94.6,99.6),G("SNG",99.6,105.4),G("ASK",105.4,110.55)]
c=lambda a,b,l,p,q:(a,b,C_(l,[(p,0),(q,1)]))
LA=[c(.05,3.2,"31મીએ નાકાબંધી!","સરહદે કૅમેરા, સામે ","ખાખી"),c(3.3,5.3,"વચ્ચે ચેકપોસ્ટ!","ખંગેલા, ","દાહોદ"),c(9.7,11.9,"ગુનો કોના પર?","જવાબ સાંભળીને ","ચોંકી જશો"),c(12.0,AL,"જુઓ પૂરો અહેવાલ","ભારત સેતુ ","ન્યૂઝ")]
cb=lambda a,b,l,p,q:c(B(a),B(b),l,p,q)
LB=[cb(18.3,25.6,"ચેકપોસ્ટનો શુભારંભ","એસ.પી. ","રવિરાજસિંહ જાડેજા"),cb(29.3,31.0,"બસમાં ચડીને ચેકિંગ","ખંગેલા ","ચેકપોસ્ટ"),cb(39.2,41.3,"સવાલ તો પૂછવા પડશે!","સાહેબ, ","સાંભળો"),cb(41.5,45.2,"બાટલી પહેલાં નાકું!","પાણી પહેલાં ","પાળ"),
(B(76.9)+.3,B(76.9)+7,C_("એસ.પી. દાહોદ",[("બાઈટ: ",1),("રવિરાજસિંહ જાડેજા",0)])),cb(77.2,80.6,"કાફલો: 1000+","સારી વાત! ","હવે સાંભળો")]
def rep():
    f,g_=F(44,0),F(48);t="ભારત સેતુ ન્યૂઝ ડેસ્ક";a=int(tl("અહેવાલ",f)+50);w=a+int(tl(t,g_)+60);h=112;p=30;im=shadowed(w,h,p,16);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+a,p+h),16,fill=RED);d.rectangle((p+a-18,p,p+a,p+h),fill=RED)
    d.text((p+a/2,p+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");d.text((p+a+(w-a)/2,p+h/2+4),t,font=g_,fill=DK,anchor="mm");return np.array(im)
RP=rep();RT=B(107.0)
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((640,470),Image.LANCZOS);y=50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+60
    d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=110;f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=72;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard()
_C={}
def raw(sc,t):
    n,p,a,b=sc
    if n=="v":
        if (p,a) not in _C: _C.clear();_C[(p,a)]=list(frames(f"clips/{p[0]}.mp4",p[1],int((b-a)*FPS)+3,p[2]))
        L=_C[(p,a)];u=min(1,max(0,(t-a)/(b-a)));return T.fit(L[max(0,min(len(L)-1,int((t-a)*FPS)))],.5,.5,1.0+(0 if p[0]=="sp" else .06*u))
    return fn[n](t,a,b)
HDH=box(420,170,lambda im,d,p:(txt(d,p+210,p+62,"ખંગેલા",84,RED),txt(d,p+210,p+136,"જિ. દાહોદ",36,GR,0,mw=380)))
def draw(fr,part,t,n):
    G_=t if part=="A" else AL+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G_)
    if n=="v":
        if not(part=="C" and B(76.9)<=t<B(76.95)): T.watermark(fr,G_)
        if part=="A" or t<RT: T.blit(fr,HDH,10,10)
    T.cards(fr,LA if part=="A" else LB,t)
    if part=="C" and t>=RT: i=ease((t-RT)/.35);T.blit(fr,RP,20-(1-i)*1300,20,i)
def play(S,part,sink):
    prev=None;i=0
    for sc in S:
        n=int(round(sc[3]*FPS))-i
        for j in range(n):
            t=i/FPS;fr=raw(sc,max(t,sc[2]))
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j==n-1: last=fr.copy()
            draw(fr,part,t,sc[0]);sink(fr);i+=1
        prev=last
def still(x):
    part,t=("A",x) if x<AL else ("C",x-AL)
    if part=="C" and t>=END+IN: return EC.copy()
    sc=[q for q in(SA if part=="A" else SB) if q[2]<=t<q[3]][0];fr=raw(sc,t);draw(fr,part,t,sc[0]);return fr
if __name__=="__main__":
    if STILL:
        r=[cv2.resize(still(x),(640,360),interpolation=cv2.INTER_AREA) for x in STILL]
        while len(r)%3: r.append(np.zeros_like(r[0]))
        cv2.imwrite("st.jpg",np.vstack([np.hstack(r[i:i+3]) for i in range(0,len(r),3)]));print(TOT);sys.exit()
    M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
    def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    def fade(x,a=.01,b=.04):
        x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
    vo=load("master.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL
    put(vs(0,AL),0);put(vs(V0,V0+END),O)
    put(load(R+"assets/brand/redlogo.wav"),O+END+.05,.55)
    E0=O+END+IN;cv_=load(R+"assets/brand/closing_voice.wav");rms=lambda x:np.sqrt((x**2).mean());assert len(cv_)/SR<5.35,len(cv_)/SR;put(cv_,E0,rms(vs(0,AL))/rms(cv_));put(S["ding"],E0+1.2,.6)
    put(fade(bed(AL),.2,.3),0);put(fade(bed(END),.4,.6),O,.8);put(S["stamp"],.1,.9)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
    for a,_,_ in LB:
        if abs(a-B(76.9))>1: put(S["whoosh"],O+a,.8);put(S["ding"],O+a+.28,.6)
    for v_ in(14.6,16.0,25.8,27.1,28.1,31.3,45.5,48.6,51.3,54.2,56.7,59.4,62.5,65.9,71.6,74.8,83.9,89.3,90.9,92.4,95.1,97.6,100.1,103.3,107.0,108.6,109.6): put(S["whoosh"],O+B(v_)-.1,.45);put(S["stamp"],O+B(v_)+.1,.45)
    put(S["whoosh"],O+RT);M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
    out=f"1_YouTube_Long_{NAME}_16x9.mp4"
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","21","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
    w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w);play(SB,"C",w)
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v",str(int(round(IN*30))),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
    for _ in range(int(5.3*FPS)): w(EC)
    e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
