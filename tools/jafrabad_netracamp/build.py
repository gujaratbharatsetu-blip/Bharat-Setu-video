import sys,json
from gfx import *
FMT=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=FMT=="916";T=Theme(V,"જાફરાબાદ, જિ. અમરેલી");W,H=T.W,T.H
AL,IN=6.6,4.3;V0=6.62;C1=62.3;BI=(51.85,64.75);G1=BI[1]-BI[0]+.3
def B(v): return v-V0+(G1 if v>C1+.001 else 0)
END=B(74.72);TOT=AL+IN+END+5.3;B1=B(C1)+.15
PV={"715":[(0,.58,.5,1.0),(3,.6,.5,1.0)],"654":[(0,.3,.5,1.0),(8,.72,.5,1.0),(10,.7,.5,1.0),(12,.64,.5,1.0),(14,.36,.5,1.0),(16,.45,.5,1.0),(18,.72,.5,1.0),(20,.77,.5,1.0),(22,.77,.5,1.0),(24,.35,.5,1.0),(26,.42,.5,1.0),(28,.36,.5,1.0),(33,.5,.5,1.0)],
"721":[(0,.55,.5,1.0),(8,.45,.5,1.0),(10,.5,.5,1.0),(18,.5,.5,1.0)],"705":[(0,.55,.5,1.0),(3,.45,.5,1.0),(5.5,.35,.5,1.0),(9.5,.45,.5,1.0)],"653":[(0,.45,.5,1.0),(12,.45,.5,1.0),(17,.42,.5,1.0)],"718":[(0,.5,.5,1.0),(9,.47,.5,1.0)],
"723":[(0,.63,.5,1.0),(4,.6,.5,1.0),(37,.56,.5,1.0),(50,.55,.5,1.0),(63,.6,.5,1.0),(86,.55,.5,1.0)],"702":[(0,.5,.5,1.0),(6,.5,.5,1.0)],"704":[(0,.5,.5,1.0),(3,.5,.5,1.0)],"706":[(0,.55,.5,1.0),(5,.5,.5,1.0)],"713":[(0,.33,.5,1.0),(9,.33,.5,1.0)],"714":[(0,.42,.5,1.0),(3,.42,.5,1.0)],"716":[(0,.78,.5,1.0),(3,.62,.5,1.0)]}
PH={k:[(0,.5,.5,1.0),(12,.5,.5,1.05)] for k in PV};PH["718"]=[(0,.5,.42,1.25),(9,.5,.42,1.25)];PH["713"]=[(0,.35,.36,1.35),(9,.33,.36,1.35)];PH["723"]=[(0,.5,.4,1.0),(86,.5,.4,1.0)]
for k in("715","714","716"): PH[k]=[(0,.5,.62,1.0),(3,.5,.62,1.0)]
PH["715"]=[(0,.55,.6,1.25),(3,.55,.6,1.25)]
def view(clip,tc):
    k=(PV if V else PH)[clip];ts=[a[0] for a in k];return [float(np.mean([np.interp(tc+d,ts,[a[i] for a in k]) for d in(-.3,-.15,0,.15,.3)])) for i in(1,2,3)]
GFX=("MAP","PERSON","CHART")
SA=[("715",.95,.75,0,1.95),("654",19.4,1,1.95,3.6),("721",3.4,1,3.6,5.3),("713",5.2,1,5.3,AL)]
b=B
SC=[("MAP",0,1,0,b(9.35)),("713",4.6,1,b(9.35),b(10.95)),("704",.3,1,b(10.95),b(12.74)),("705",.2,1,b(12.74),b(14.57)),("715",.8,.75,b(14.57),b(17.2)),
("713",6.4,1,b(17.2),b(18.95)),("PERSON",0,1,b(18.95),b(21.65)),("654",15.6,1,b(21.65),b(24.45)),("714",.05,1,b(24.45),b(26.42)),("718",2.4,1,b(26.42),b(27.6)),("723",.9,1,b(27.6),b(31.1)),
("705",5.6,1,b(31.1),b(34.95)),("653",11.8,1,b(34.95),b(37.1)),("654",8.2,1,b(37.1),b(41.7)),("721",.2,1,b(41.7),b(46.85)),("721",8.6,1,b(46.85),b(51.08)),
("653",3,1,b(51.08),b(52.83)),("654",25,1,b(52.83),b(56.5)),("716",0,.75,b(56.5),b(57.8)),("706",.4,1,b(57.8),b(60.78)),("723",49.9,1,b(60.78),b(C1)+.1),
("723",BI[0]-.05,1,b(C1)+.1,B1+BI[1]-BI[0]+.1),("723",76,1,B1+BI[1]-BI[0]+.1,b(64.4)),("CHART",0,1,b(64.4),b(67.85)),("702",2.6,1,b(67.85),b(71.4)),("721",13,1,b(71.4),END)]
C=T.card
LA=[(0,3.5,C("બધું જ મફત?",[("તપાસ, દવા, ",0),("નેત્રમણિ",1)])),(3.6,5.22,C("મોટું ઓપરેશન?",[("આવ્યું તો ",0),("શું થશે?",1)])),(5.32,AL+1,C("જાફરાબાદનો કેમ્પ",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
LC=[(.8,b(9.3),C("જાફરાબાદ",[("અમરેલી ",1),("જિલ્લો, ગુજરાત",0)])),(b(9.45),b(12.7),C("24 ડિસેમ્બર",[("નગરપાલિકા ",0),("ટાઉનહોલ",1)])),(b(12.8),b(14.5),C("ભાષણોનું ઘર!",[("આમ તો ",0),("અહીં એ જ ગુંજે",1)])),(b(14.7),b(17.15),C("આજે આંખો તપાસાઈ",[("ભાષણ ",0),("નહીં!",1)])),
(b(17.4),b(18.9),C("સેવાદૂત અભિયાન",[("અંતર્ગત ",0),("કેમ્પ",1)])),(b(19.15),b(21.6),C("હીરાભાઈ સોલંકી",[("ધારાસભ્ય, ",1),("રાજુલા",0)])),(b(21.8),b(26.35),C("નિઃશુલ્ક નેત્ર કેમ્પ",[("આયોજક: ",0),("ભાજપ પરિવાર",1)])),(b(26.5),b(27.55),C("હીરાભાઈ સોલંકી",[("ધારાસભ્ય, ",1),("રાજુલા",0)])),
(b(27.75),b(31.05),C("ભરતભાઈ મેર",[("ઉપપ્રમુખ, ",1),("પ્રદેશ ભાજપ બક્ષીપંચ મોરચો",0)])),(b(31.25),b(34.9),C("આગેવાનો હાજર",[("જિ. ભાજપ મહામંત્રી ",0),("ચેતનભાઈ શિયાળ",1),(" સહિત",0)])),(b(35.05),b(37.05),C("કેમ્પ ખુલ્લો મૂકાયો",[("દીપ ",0),("પ્રગટાવીને",1)])),
(b(37.25),b(41.6),C("નિષ્ણાત તબીબો",[("વિરનગર ",1),("આંખની હોસ્પિટલ",0)])),(b(47.0),b(51.0),C("દર્દીઓ ઊમટ્યા",[("જાફરાબાદ અને ",0),("આસપાસનાં ગામો",1)])),(b(51.2),b(52.78),C("નેતાઓ પણ ઓછા નહીં!",[("કમી ",0),("નહોતી",1)])),(b(52.95),b(56.4),C("નજર પર નજર!",[("દર્દી એક, ",0),("જોનારા આખું મંડળ",1)])),
(b(56.6),b(57.75),C("હવે મૂળ સવાલ!",[("સાચી ",0),("પરીક્ષા",1)])),(b(57.9),b(60.7),C("મોટું ઓપરેશન?",[("મોટી હોસ્પિટલમાં ",0),("કોણ લઈ જશે?",1)])),
(B1+.3,B1+BI[1]-BI[0],C("ભરતભાઈ મેર",[("બાઈટ: ",1),("ઉપપ્રમુખ, પ્રદેશ ભાજપ બક્ષીપંચ મોરચો",0)])),(b(62.6),b(64.35),C("કેમેરા સામે વચન!",[("ઓપરેશનની ",0),("વ્યવસ્થા કરીશું",1)])),
(b(68.0),b(71.35),C("આંખના ડૉક્ટર?",[("તમારા ગામમાં ",0),("કાયમ મળે છે?",1)])),(b(71.5),b(73.6),C("કે કેમ્પની રાહ?",[("તમારું ગામ ",0),("શું કહે છે?",1)])),(b(73.68),END+1,C("કોમેન્ટમાં લખજો",[("તમારા ગામનું ",0),("નામ સાથે",1)]))]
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
ST=[States(T,tick(T,"જરૂરિયાતમંદોને મફત",["દવાઓ","ઓપરેશન","નેત્રમણિ આરોપણ"],"👁"),[b(41.8),b(42.95),b(43.95),b(44.95)],b(46.8))]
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

HP=Image.open("hira.png");HP=HP.crop(HP.getchannel("A").point(lambda q:255 if q>40 else 0).getbbox());_h=1080 if V else 880;HP=np.array(HP.resize((int(HP.width*_h/HP.height),_h),Image.LANCZOS))[...,[0,1,2,3]]
_g=Image.new("L",(HP.shape[1]+120,HP.shape[0]+120));_g.paste(Image.fromarray(HP[...,3]),(60,60));_g=_g.filter(ImageFilter.GaussianBlur(26)).point(lambda q:int(q*.45));_z=Image.new("L",_g.size,70);HS=np.array(Image.merge("RGBA",(_z,_z,_z,_g)))
FL=txt("ફાઇલ ફોટો",34 if V else 28,"white",0,(60,62,70))
def person(t,s):
    u=t-s[3];fr=BGW.copy();e=ease(u/.45);r=int((330 if V else 400)*e*(1+.02*u));c=(W//2,900 if V else 540);cv2.circle(fr,c,int(r*1.35),(214,222,246),-1,cv2.LINE_AA);cv2.circle(fr,c,r,(28,14,178),10,cv2.LINE_AA)
    x=W//2-HP.shape[1]//2;y=(1500 if V else H-T.bh)-HP.shape[0]+int((1-e)*200)-int(u*5);T.blit(fr,HS,x-60,y-60,e);T.blit(fr,HP,x,y,e)
    if V: cv2.rectangle(fr,(0,1490),(W,H),(246,247,248),-1)
    mid(fr,FL,150 if V else 130,330 if V else 70,e);return fr
RW=[("ભા",250),("ર ત",170),("સે તુ ન",115),("જ ર  રા ખે",80),("નં બ ર  વ ગ ર ની",54)]
def chart():
    k=1.15 if V else .82;w,h=int(760*k*(1 if V else 1.25)),int(1010*k*(1 if V else 1.04));out=[]
    for q in range(6):
        im,d,p=base(w,h);d.rectangle((p+20,p+20,p+w-20,p+h-20),outline=(214,215,220),width=4);y=p+40
        for i,(t,z) in enumerate(RW): z*=k;y+=z*.72;d.text((p+w/2,y),t,font=F(z),fill=RED if i==q-1 else (30,30,36),anchor="mm");y+=z*.72
        out.append(np.array(im))
    return out
CHT=chart();OKB=txt("નજર ચોખ્ખી!",96 if V else 76,"white",1,RED)
def fchart(t,s):
    u=t-s[3];fr=BGW.copy();q=min(5,int(max(0,u-.2)/.42));e=ease(u/.35);mid(fr,CHT[q],W/2,(960 if V else 500)+(1-e)*200,e)
    a=ease((u-2.45)/.25)
    if a>0: mid(fr,sc(OKB,1+.5*(1-a)),W/2 if V else W*.82,1640 if V else 620,a)
    return fr
ms=MapScene(T);ms.__class__.PIN=(712,900);ms=MapScene(T)
NM="ઉપસ્થિત આગેવાનો:  સાગરભાઈ સરવૈયા   •   પ્રફુલભાઈ બારૈયા (નગરપાલિકા પ્રમુખ પ્રતિનિધિ)   •   મનહરભાઈ બારૈયા   •   ભગુભાઈ સોલંકી   •   કુલદીપભાઈ વરુ (તાલુકા ભાજપ પ્રમુખ)   •   કરસનભાઈ ભીલ (જિલ્લા પંચાયત સભ્ય)   •   તુષાર દાદા (સરપંચ, ટીંબી)   •   રમેશભાઈ ડાભી (જિલ્લા પંચાયત સભ્ય)   •   ધનસુખભાઈ ડાભી (તાલુકા પ્રમુખ પ્રતિનિધિ)"
TH=74 if V else 54;_f=F(46 if V else 34,0);_i=Image.new("RGB",(int(tl(NM,_f))+20,TH),"white");ImageDraw.Draw(_i).text((10,TH/2+3),NM,font=_f,fill=DK,anchor="lm");TK=np.array(_i)[...,::-1];TY=1546 if V else H-T.bh-TH
TA,TB=b(26.5),b(62.2)
def ticker(fr,t):
    if not TA<=t<TB: return
    x=int(W-(t-TA)*(W+TK.shape[1])/(TB-TA));r=fr[TY:TY+TH];r[:]=255;a,z=max(0,x),min(W,x+TK.shape[1])
    if z>a: r[:,a:z]=TK[:,a-x:z-x]
    r[:4]=(28,14,178)
_cards=T.cards
def cards(fr,L,t):
    if V or not TA<=t<TB: return _cards(fr,L,t)
    o=T.bh;T.bh=o+TH;_cards(fr,L,t);T.bh=o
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
    if part=="C": ticker(fr,t)
    cards(fr,LA if part=="A" else LC,t)
    if part=="C":
        o=T.H
        if not V: T.H=o-TH
        for s in ST: s.draw(fr,t)
        T.H=o
def raw(cl,f,tc,t,s,mute):
    if cl=="MAP": return ms.frame(t,s[3],s[4])
    if cl=="PERSON": return person(t,s)
    if cl=="CHART": return fchart(t,s)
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
put(vs(0,6.6),0);put(load(R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4"),AL)
put(vs(V0,C1),O);put(vs(C1+.02,74.75),O+B(C1+.02))
x=load("raw/723.mp4",BI[0]-1,BI[1]+1,BAF);put(fade(x[int(SR):int((BI[1]-BI[0]+1)*SR)],.03,.08),O+B1)
amb=lambda f,a,b_,t,g:put(fade(load(f"raw/{f}.mp4",a,b_,"highpass=f=120,loudnorm=I=-20:TP=-3"),.15,.4),t,g)
amb("654",8,14.6,0,.13);amb("654",8,12.6,O+b(37.1),.09);amb("721",0,5,O+b(41.7),.09);amb("702",0,6,O+b(46.85),.09)
put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
z=bed(AL,.05);k=int(.3*SR);z[:k]*=np.linspace(0,1,k)[:,None];put(fade(z,.01,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O);put(S["stamp"],0,.9)
for i,(a,_,_) in enumerate(LA):
    if a: put(S["whoosh"],a);put(S["ding"],a+.28)
for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a);put(S["stamp" if i in(3,13,14,15,16,18) else "ding"],O+a+.28)
for s in ST:
    put(S["whoosh"],O+s.times[0]);[put(S["ding"],O+x,.8) for x in s.times[1:]]
put(S["stamp"],O+.8,.8);[put(S["ding"],O+b(64.4)+.2+.42*q,.4) for q in range(1,6)];put(S["stamp"],O+b(64.4)+2.6,1)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix{FMT}.wav"],input=M.tobytes())
out=f"BharatSetu_Jafrabad_NetraCamp_{'9x16' if V else '16x9'}.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix{FMT}.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(fr.tobytes())
play(SA,"A",w)
w2=subprocess.run(["ffmpeg","-v","error","-i",R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE).stdout;e.stdin.write(w2)
play(SC,"C",w)
for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
