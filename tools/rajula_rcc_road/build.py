import sys,json
from gfx import *
FMT=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=FMT=="916";T=Theme(V,"રાજુલા, જિ. અમરેલી");W,H=T.W,T.H
_m=json.load(open("map.json"));m=lambda x:float(np.interp(x,[a for a,_ in _m],[b for _,b in _m]))
AL=round(m(7.3)+.15,2);IN=4.3;V0=m(7.92);BA=round(m(43.45)-V0+.1,2);B0,B1=14.5,22.7;BZ=BA+B1-B0;V1=m(43.9)
c=lambda v:m(v)-V0 if v<43.6 else m(v)-V1+BZ+.08
END=round(c(73.35)+.15,2);TOT=AL+IN+END+5.3
PV={"493":[(0,.36,.5,1),(3.1,.40,.5,1)],"494":[(0,.52,.5,1),(4,.55,.5,1.0),(7.9,.50,.5,1)],"495":[(0,.50,.55,1.1),(8,.48,.5,1)],"496":[(0,.45,.5,1),(3.5,.40,.5,1),(5.6,.27,.5,1),(7.5,.32,.5,1)],
"498":[(0,.42,.5,1),(4,.47,.5,1),(8.9,.45,.5,1)],"499":[(0,.45,.45,1),(7.6,.50,.5,1.05)],"501":[(14,.55,.55,1),(23,.56,.55,1.06)],"502":[(0,.72,.55,1),(3,.62,.5,1),(10,.4,.5,1)],"503":[(0,.40,.5,1),(5.3,.36,.5,1.05)],
"507":[(0,.22,.5,1),(4,.35,.5,1)],"508":[(0,.42,.5,1),(4,.35,.5,1),(7.7,.25,.5,1)],"510":[(0,.55,.55,1),(4,.55,.55,1)],"512":[(0,.72,.5,1),(9.2,.68,.5,1)]}
PH={k:[(0,.5,.5,1.0),(9,.5,.5,1.07)] for k in PV};PH["501"]=[(14,.52,.55,1.04),(23,.53,.56,1.12)]
def view(clip,tc):
    k=(PV if V else PH)[clip];ts=[a[0] for a in k];return [float(np.mean([np.interp(tc+d,ts,[a[i] for a in k]) for d in(-.3,-.15,0,.15,.3)])) for i in(1,2,3)]
def cuts(L,end):
    o=[]
    for i,(cl,ss,sp,t) in enumerate(L): o.append((cl,ss,sp,t,L[i+1][3] if i+1<len(L) else end))
    return o
SA=cuts([("512",2.9,1,0),("510",.2,1,m(3.05)),("507",0,1,m(4.6)),("503",0,1,m(6.0))],AL)
ME=c(9.72)
SC=cuts([("MAP",0,1,0),("499",0,.98,ME),("508",0,1,c(17.4)),("512",2.6,1,c(22.75)),("493",0,1,c(26.75)),("496",4.2,1,c(28.95)),("507",.4,1,c(32.3)),("503",0,1,c(34.0)),("494",.4,1,c(38.9)),("501",B0,1,BA),
("498",0,1,BZ),("495",0,1,c(47.7)),("502",0,1,c(54.0)),("496",0,1,c(58.4)),("498",3.9,1,c(61.6)),("512",6,1,c(66.2)),("510",0,1,c(69.2))],END)
C=T.card
LA=[(0,m(4.55),C("₹80 લાખનો રસ્તો!",[("રિબન કપાઈ, ",0),("ફોટા પડ્યા!",1)])),(m(4.62),AL+1,C("કામ પૂરું થયું?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
LC=[(.6,ME-.02,C("રાજુલા",[("અમરેલી ",1),("જિલ્લો, ગુજરાત",0)])),(c(22.9),c(26.6),C("નવો RCC રોડ",[("ડબલ પટ્ટી, ",1),("હવે ખુલ્લો!",0)])),
(c(29.7),c(32.15),C("હીરાભાઈ સોલંકી",[("ધારાસભ્યની ",0),("હાજરીમાં લોકાર્પણ",1)])),(c(32.4),c(33.9),C("જગ્યા રેલવેની",[("રસ્તો ",0),("નગરપાલિકાનો",1)])),
(c(40.4),BA-.05,C("જગ્યા મળી!",[("રેલવેએ આપી, ",0),("પાલિકાએ રસ્તો બનાવ્યો",1)])),(BA+.3,BZ-.1,C("હીરાભાઈ સોલંકી",[("ધારાસભ્ય, ",1),("રાજુલા",0)])),
(BZ+.1,c(47.6),C("કામ પૂરું?",[("ના, ",1),("હજી યાદી લાંબી છે!",0)])),(c(58.5),c(61.6),C("ખાતમુહૂર્ત ક્યારે?",[("જવાબ: ",0),("ટૂંક સમયમાં!",1)])),(c(61.75),c(66.1),C("ટૂંક સમય?",[("કેટલો લાંબો? ",0),("જનતા જ જાણે!",1)])),
(c(67.45),c(70.5),C("જામ છૂટશે?",[("કે ખાલી ",0),("જગ્યા બદલશે?",1)])),(c(70.65),END+1,C("કોમેન્ટમાં લખજો",[("તમને ",0),("શું લાગે છે?",1)]))]
def tick(T,title,items,e,done=True):
    V=T.V;w=960 if V else 1240;rh=98 if V else 76;hh=120 if V else 92;h=hh+rh*len(items)+20;out=[]
    for k in range(len(items)+1):
        im,d,p=base(w,h);d.rounded_rectangle((p,p,p+w,p+hh),22,fill=RED);d.rectangle((p,p+hh-24,p+w,p+hh),fill=RED);d.text((p+36,p+hh/2+4),title,font=F(62 if V else 50),fill="white",anchor="lm");g=emoji(e,78 if V else 60);im.alpha_composite(g,(p+w-g.width-30,p+int(hh/2-g.height/2)))
        for i,t in enumerate(items[:k]):
            y=p+hh+10+i*rh+rh/2;hot=i==k-1;r=26 if V else 21;x=p+62
            if done: d.ellipse((x-r,y-r,x+r,y+r),fill=RED if hot else (150,152,160));d.line([(x-r*.45,y),(x-r*.08,y+r*.4),(x+r*.5,y-r*.38)],fill="white",width=6,joint="curve")
            else: d.rounded_rectangle((x-r,y-r,x+r,y+r),9,outline=RED if hot else (150,152,160),width=6)
            f=F(52 if V else 43,0)
            while tl(t,f)>w-150: f=F(f.size-1,0)
            d.text((x+r+24,y+4),t,font=f,fill=RED if hot else DK,anchor="lm")
        out.append(im)
    return out
class Panel:
    def __init__(s,t0,t1,times,wh): s.t0,s.t1,s.times,s.wh=t0,t1,times,wh
    def draw(s,fr,t):
        if not s.t0<=t<s.t1: return
        im=np.array(s.make(t));i=ease((t-s.t0)/.35);o=ease((t-s.t1+.25)/.25) if t>s.t1-.25 else 0
        X=(W-im.shape[1])//2+(1-i)*W*.5-o*W*.4;Y=(1530-im.shape[0]) if V else H-T.bh-im.shape[0]-16;T.blit(fr,im,X,Y,min(i,1-o))
class Jam(Panel):
    """vehicles roll in one by one and end up bumper to bumper"""
    ES=["🚌","🚛","🚗","🚚","🛵","🚌"]
    def __init__(s,*a): super().__init__(*a);s.z=[(lambda g:(g,g.resize((g.width,g.height))))(emoji(e,130 if V else 116))[0] for e in s.ES]
    def make(s,t):
        w,h=s.wh;im,d,p=base(w,h);rt=p+h-(210 if V else 165);d.rectangle((p,rt,p+w,p+h-24),fill=(82,84,92))
        for x in range(p+20,p+w-60,110): d.rectangle((x,(rt+p+h-24)//2+46,x+60,(rt+p+h-24)//2+53),fill="white")
        jam=t>=s.times[1];q=s.times[1]-s.t0;x=p+16
        for i,g in enumerate(s.z):
            u=ease((t-s.t0-.1-i*q/7)/(q*.3));X=x+(1-u)*(w+40);sh=int(3*np.sin(t*38+i)) if jam else 0
            if X<p+w-g.width-6: im.alpha_composite(g,(int(X),rt+(18 if V else 8)+(130-g.height)//2+sh))
            x+=g.width+(18 if V else 60)
        z=1+.35*max(0,1-(t-s.times[1])/.18) if jam else 1
        if jam: d.text((p+w/2,p+(rt-p)*.40),"જામ!",font=F((140 if V else 96)*z),fill=RED,anchor="mm");d.text((p+w/2,p+(rt-p)*.86),"એ પણ વર્ષોથી" if t>=s.times[2] else "",font=F(50 if V else 38,0),fill=GR,anchor="mm")
        else: d.text((p+w/2,p+(rt-p)*.5),"બધા એક જ જગ્યાએ...",font=F(84 if V else 70),fill=GR,anchor="mm")
        return im
class Count(Panel):
    def make(s,t):
        w,h=s.wh;im,d,p=base(w,h);n=int(round(80*ease((t-s.t0-.1)/.9)));g=emoji("🛣️",150 if V else 130);im.alpha_composite(g,(p+44,p+int(h/2-g.height/2)));cx=(p+60+g.width+p+w)/2
        d.text((cx,p+h*.38),f"₹{n} લાખ",font=F(140 if V else 104),fill=RED,anchor="mm");d.text((cx,p+h*.79),"રસ્તાનો ખર્ચ",font=F(50 if V else 40,0),fill=GR,anchor="mm");return im
ST=[States(T,tick(T,"રોજ અહીંથી કોણ જાય?",["એસ.ટી. બસો","ભારે વાહનો","માર્કેટિંગ યાર્ડનો માલ","પીપાવાવ પોર્ટ તરફ જતા લોકો"],"🚦"),[c(9.95),c(11.95),c(13.05),c(14.1),c(15.25)],c(17.25)),
Jam(c(17.45),c(22.7),[c(17.45),c(20.5),c(21.4)],(1000,500) if V else (1160,330)),Count(c(26.8),c(28.95),[c(26.8),c(27.6)],(980,330) if V else (900,230)),
States(T,names(T,"રજૂઆત કોણે કરી?",[("હીરાભાઈ સોલંકી","ધારાસભ્ય"),("રવુભાઈ ખુમાણ","રાજુલા નગરપાલિકાના પૂર્વ પ્રમુખ"),("જીગ્નેશભાઈ પટેલ","ચેરમેન, માર્કેટિંગ યાર્ડ")]),[c(33.95),c(34.05),c(34.8),c(37.3)],c(40.25)),
States(T,tick(T,"હજી આટલું બાકી!",["બંને બાજુ 3 ફૂટ ઊંચા બ્લોક","મોટું સર્કલ","બગીચો","મહાનુભાવોની પ્રતિમાઓ","રાજુલા-ભેરાઈ રોડ ફોરલેન"],"⏳",False),[c(47.7),c(47.95),c(50.2),c(51.25),c(52.1),c(54.2)],c(58.35))]
# strip with the names of those present, runs once above the bottom bar
NM="આ પ્રસંગે ઉપસ્થિત:  ઘનશ્યામભાઈ વાઘ (ઉપપ્રમુખ, રાજુલા નગરપાલિકા)  •  હેમલભાઈ વસોયા (કારોબારી ચેરમેન)  •  અરજણભાઈ વાઘ (કારોબારી ચેરમેન, અમરેલી જિલ્લા પંચાયત)  •  બકુલભાઈ વોરા (વેપારી મંડળ)  •  હરિનંદન સ્વામી  •  સનાતન દાસ બાપુ  •  મુકેશભાઈ ગુજરીયા  •  ભરતભાઈ જોશી  •  દિલીપભાઈ જોશી  •  કાળુભાઈ બારૈયા  •  વિજયભાઈ વાઘ  •  સાગરભાઈ સરવૈયા  •  રણછોડભાઈ મકવાણા  •  કૈલાશભાઈ શિયાળ  •  સંદીપભાઈ પ્રજાપતિ  •  પરેશભાઈ ગોહિલ  •  મહેશભાઈ ટાંક  •  અજયભાઈ ગોહિલ  •  આસિફભાઈ મુન્ની  •  અક્ષયભાઈ ધાખડા"
sh_=66 if V else 52;_f=F(40 if V else 32,0);_w=int(tl(NM,_f))+20;_i=Image.new("RGB",(_w,sh_),"white");ImageDraw.Draw(_i).text((10,sh_/2+2),NM,font=_f,fill=DK,anchor="lm");NS=np.array(_i)[...,::-1];N0,N1=c(22.75),c(66.1);NY=H-T.bh-sh_
def strip(fr,t):
    if not N0<=t<N1: return
    a=min(ease((t-N0)/.4),ease((N1-t)/.3));b=np.full((sh_,W,3),255,np.uint8);x=int(W*.55-(t-N0)*(_w-W*.35)/(N1-N0));s0,s1=max(0,-x),min(_w,W-x)
    if s1>s0: b[:,x+s0:x+s1]=NS[:,s0:s1]
    b[:4]=RED[::-1];fr[NY:NY+sh_]=cv2.addWeighted(b,a,fr[NY:NY+sh_],1-a,0)
if not V: T.bh+=sh_
def reporter():
    a,b="અહેવાલ","રસીદ સુમરા";fa,fb=F(40 if V else 34,0),F(62 if V else 54);w=int(tl(b,fb))+75;h=165 if V else 142;p=24
    im=shadowed(w,h,p,16,140,10);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+h),16,fill="white");d.rounded_rectangle((p,p,p+16,p+h),8,fill=RED);d.text((p+42,p+h*.27),a,font=fa,fill=RED,anchor="lm");d.text((p+42,p+h*.66),b,font=fb,fill=DK,anchor="lm");return np.array(im)
RP=reporter();RT=c(66.3)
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
    if not(part=="C" and t<ME): T.watermark(fr,G)
    if part=="C": strip(fr,t)
    T.cards(fr,LA if part=="A" else LC,t)
    if part=="C":
        for s in ST: s.draw(fr,t)
        rpt(fr,t)
HAZE={"501":(1.45,-75),"502":(1.25,-45),"507":(1.4,-70)}
def raw(cl,f,tc,t,s,mute):
    if cl=="MAP": return ms.frame(t,s[3],s[4])
    if cl in HAZE: f=cv2.convertScaleAbs(np.maximum(f,int(-HAZE[cl][1]/HAZE[cl][0])+1),alpha=HAZE[cl][0],beta=HAZE[cl][1])
    return T.fit(f,*view(cl,tc),mute)
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        cl,ss,sp,t0,t1=s;n=int(round(t1*FPS))-i;it=frames(f"raw/{cl}.mp4",ss,n,sp) if cl!="MAP" else (None for _ in range(n))
        for j,f in enumerate(it):
            t=i/FPS;fr=raw(cl,f,ss+j/FPS*sp,t,s,part=="A")
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            keep=fr.copy() if j>=n-1 else None;draw(fr,part,t);sink(fr);i+=1
            if keep is not None: last=keep
        prev=last
if __name__=="__main__" and not STILL: print("AL",AL,"BA",BA,"BZ",BZ,"END",END,"TOT",TOT,[(s[0],round(s[4]-s[3],2)) for s in SC])
if STILL:
    o=[]
    for x in STILL:
        part,t=("A",x) if x<AL else ("C",x-AL-IN)
        if part=="C" and t>=END: o.append(EC);continue
        for s in(SA if part=="A" else SC):
            if s[3]<=t<s[4]: break
        cl,ss,sp,t0,t1=s;tc=ss+(t-t0)*sp;f=None if cl=="MAP" else list(frames(f"raw/{cl}.mp4",max(0,tc-.05),2))[-1];fr=raw(cl,f,tc,t,s,part=="A");draw(fr,part,t);o.append(fr)
    r=[cv2.resize(x,(W//3,H//3),interpolation=cv2.INTER_AREA) for x in o];n=6 if V else 3
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st{FMT}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));sys.exit()
# ---- sound
M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice2.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL+IN
put(vs(0,m(7.3)),0);put(load(R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4"),AL)
put(vs(V0,m(43.45)),O);put(vs(V1-.05,len(vo)/SR),O+BZ+.03)
put(fade(load("raw/501.mp4",B0,B1,BITE_AF),.06,.12),O+BA,.95)
amb=lambda f,a,b,t,g:put(fade(load(f"raw/{f}.mp4",a,b,"highpass=f=120,loudnorm=I=-20:TP=-3"),.15,.4),t,g)
amb("512",2.9,9.1,0,.15);amb("499",0,7,O+ME,.10);amb("508",0,5,O+c(17.4),.10);amb("512",2.6,6.6,O+c(22.75),.14);amb("498",0,3.5,O+BZ,.09);amb("495",0,6,O+c(47.7),.08)
put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
b=bed(AL,.05);k=int(.3*SR);b[:k]*=np.linspace(0,1,k)[:,None];put(fade(b,.01,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O)
put(S["stamp"],0,.9)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a);put(S["stamp" if i in(1,6,8) else "ding"],O+a+.28)
for s in ST:
    put(S["whoosh"],O+s.times[0])
    for x in s.times[1:]: put(S["stamp" if isinstance(s,Jam) else "ding"],O+x,.8)
put(S["whoosh"],O+RT,.7);put(S["stamp"],O+.75,.7)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix{FMT}.wav"],input=M.tobytes())
out=f"BharatSetu_Rajula_RCC_Road_{'9x16' if V else '16x9'}.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix{FMT}.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","4M","-bufsize","8M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(fr.tobytes())
play(SA,"A",w)
w2=subprocess.run(["ffmpeg","-v","error","-i",R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE).stdout;e.stdin.write(w2)
play(SC,"C",w)
for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
