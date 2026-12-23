import sys,json,os
from gfx import *
MODE=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=MODE!="169";SH=MODE in("yt","ig");T=Theme(V,"વીજપડી, સાવરકુંડલા");W,H=T.W,T.H;C=T.card
AL,IN=6.75,4.3;b0=7.0;_t=dict(map_end=10.5,bai=13.55,bike=18.15,dead=23.3,acc=25.5,sag=30.6,eet=34.65,pol=38.65,rec=42.1,knife=45.9,tola=48.4,pan=51.0,san=53.7,p112=58.35,arji=61.0,surk=65.1,dod=68.1,sav=70.2,tame=73.55,sam=74.9,cm=78.6,END=81.94)
c={k:round(v-b0,3) for k,v in _t.items()};END=c["END"];TOT=AL+IN+END+5.3;h=[1.12,2.3,5.2]
q=dict(b0=b0,a1=6.7,jo=(5.36,6.7))
TK=json.load(open("tracks.json"))
TK["756"]={"fps":30.,"i0":0,"A":[[float(np.interp(i/30,[2,6],[453,464])),float(np.interp(i/30,[2,6],[130,147])),34] for i in range(220)]}
TK["750Z"]=json.loads(json.dumps(TK["750"]))
for n,d in TK.items():
    for p in "AB":
        if p in d:
            z=np.array(d[p],float);k=np.ones(9)/9;d[p]=np.stack([np.convolve(np.pad(z[:,j],4,"edge"),k,"valid") for j in range(3)],1)
def heads(cl,tc):
    d=TK.get(cl)
    if not d:return []
    i=int(round(tc*d["fps"]))-d["i0"];return [d[p][min(max(i,0),len(d[p])-1)] for p in "AB" if p in d]
def mosaic(f,cl,tc):
    H_=heads(cl,tc)
    return f
    f=f.copy();hh,ww=f.shape[:2];m=np.zeros((hh,ww),np.uint8)
    for x,y,s in H_: cv2.ellipse(m,(int(x),int(y+s*.06)),(int(s*.60),int(s*.74)),0,0,360,255,-1)
    s=np.mean([p[2] for p in H_]);b=cv2.GaussianBlur(f,(0,0),max(5,s*.24));m=cv2.GaussianBlur(m,(0,0),2.5).astype(np.float32)[...,None]/255
    return (f*(1-m)+b*m).astype(np.uint8)
# extra framing: (clip time, cx, zoom) for 9:16 and 16:9
M9={"744":[(0,.40,1.02),(3.9,.38,1.06),(4.1,.80,1.02),(6,.81,1.02),(7.4,.80,1.02),(8.6,.95,1.02)],"766":[(0,.55,1.02),(4,.58,1.02),(6.5,.60,1.04)],"749":[(0,.40,1.02),(3.5,.45,1.02),(4.5,.5,1.),(8.5,.5,1.)],"758":[(0,.42,1.),(6,.42,1.)],"756":[(0,.50,1.02),(7,.54,1.06)],"764":[(0,.50,1.02),(12.6,.44,1.1)],"763":[(0,.60,1.02),(5,.60,1.05)]}
def view(cl,t):
    H_=heads(cl,t)
    if cl=="750Z": return float(np.mean([p[0] for p in H_]))/848,(.41 if V else .43),(1.3 if V else 1.7)
    if V and cl in M9: k=M9[cl];ts=[a[0] for a in k];return float(np.interp(t,ts,[a[1] for a in k])),.45,float(np.interp(t,ts,[a[2] for a in k]))
    if V and cl=="755" and t>6: q_=float(np.interp(t,[7.2,10.6],[0,1]));q_=q_*q_*(3-2*q_);return ((H_[0][0]+45)*(1-q_)+(H_[1][0]-45)*q_)/848,.45,1.0
    if V: return float(np.mean([p[0] for p in H_]))/848,.45,1.0
    z=1.05+.012*(t%9)
    return (.5 if not H_ else .5+.5*(float(np.mean([p[0] for p in H_]))/848-.5)),.40,z
def shot(f,cl,tc,mute):
    g=mosaic(f,cl,tc)
    if cl=="758":
        k=cv2.resize(T.fit(g,.42,.5,1.05),(W//6,H//6),interpolation=cv2.INTER_AREA);k=cv2.resize(cv2.GaussianBlur(k,(0,0),2.2 if V else 2.),(W,H),interpolation=cv2.INTER_CUBIC);n=np.full_like(k,(70,34,16));return cv2.addWeighted(k,.42,n,.58,0)
    g=cv2.LUT(g,GAM) if cl in("747","755","746","761") else g;r=T.fit(g,*view(cl,tc),mute);return cv2.convertScaleAbs(r,alpha=1.05,beta=3)
GAM=np.array([255*(i/255)**.80 for i in range(256)]).astype(np.uint8)
def ring(*a): pass
def seq(L,t0,t1):
    s=sum(w for *_,w in L);o=[];t=t0
    for cl,ss,mx,w in L: d=(t1-t0)*w/s;o.append((cl,ss,min(1.,(mx-ss)/d),t,t+d));t+=d
    return o

SA=seq([("750Z",4.0,5.2,1)],0,h[0])+seq([("747",.4,1.6,1)],h[0],h[1])+seq([("750Z",8,11,1)],h[1],h[2])+seq([("763",1.6,3.3,1)],h[2],AL)
SC=[("MAP",0,1,0,c["map_end"])]+seq([("764",0,7.7,1)],c["map_end"],c["bike"])+seq([("750",0,5.3,1)],c["bike"],c["dead"])+seq([("764",9,11.3,1)],c["dead"],c["acc"])+seq([("750Z",3.4,8.6,1)],c["acc"],c["sag"])+seq([("746",.2,4.4,1)],c["sag"],c["eet"])+seq([("747",4.6,8.8,1)],c["eet"],c["pol"])+seq([("749",0,3.5,1)],c["pol"],c["rec"])+seq([("744",0,3.9,1)],c["rec"],c["knife"])+seq([("763",1.2,3.8,1)],c["knife"],c["tola"])+seq([("756",2.6,5.3,1)],c["tola"],c["pan"])+seq([("761",5.2,8,1)],c["pan"],c["san"])+[("758",0,.4,c["san"],c["dod"])]+seq([("766",4.2,6.4,1)],c["dod"],c["sav"])+seq([("749",4.6,8.2,1)],c["sav"],c["tame"])+seq([("750",8,13.2,1)],c["tame"],c["cm"])+seq([("755",8,11.4,1)],c["cm"],END)
LA=[(0,h[0]-.02,C("રાત્રે ધમકી!",[("વીજપડી, ",1),("સાવરકુંડલા",0)])),(h[0]+.03,h[1]-.02,C("સવારે હત્યા!",[("ભાઈ-બહેનની ",0),("નજર સામે",1)])),(h[1]+.03,h[2]-.02,C("11 કલાક!",[("કોને ",0),("બધી ખબર હતી?",1)])),(h[2]+.03,AL+1,C("કોને ખબર હતી?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
def D(a,b,*r): return (c[a]+.1,c[b]-.05,C(*r))
LC=[(.95,c["map_end"]-.02,C("વીજપડી",[("સાવરકુંડલા તાલુકો, ",1),("અમરેલી જિલ્લો",0)])),D("map_end","bai","21 ડિસેમ્બર",[("સવારના આશરે ",0),("11 વાગ્યે",1)]),D("bai","bike","શિલ્પાબેન સોલંકી",[("ઉંમર 20 વર્ષ, ",1),("ખેતરમાં કામ કરતાં હતાં",0)]),D("bike","dead","બાઈક પર બે શખ્સ",[("ભાઈ-બહેનની ",0),("નજર સામે હુમલો",1)]),D("dead","acc","ઘટનાસ્થળે જ મોત",[("20 વર્ષની ",1),("દીકરીનો જીવ ગયો",0)]),
D("sag","eet","સગાઈ મંજૂર નહોતી!",[("પોલીસ ફરિયાદ ",1),("મુજબ",0)]),D("eet","pol","નિર્ણય કોનો?",[("દીકરીની જિંદગી, ",1),("દીકરીનો જ હક",0)]),D("pol","rec","બંને આરોપી ઝડપાયા",[("સાવરકુંડલા રૂરલ ",0),("પોલીસ",1)]),D("rec","knife","રિકન્સ્ટ્રક્શન",[("બંને આરોપીને ",0),("વીજપડી લઈ જવાયા",1)]),D("knife","tola","છરી કાઢી આપી",[("સંતાડેલી છરી ",1),("પોલીસના હાથમાં",0)]),D("tola","pan","ટોળાં ઊમટ્યાં",[("આરોપીઓને જોવા ",0),("લોકોની ભીડ",1)]),D("pan","san","એ 11 કલાક!",[("હવે સાંભળો ",0),("આગલી રાતની વાત",1)]),
D("dod","sav","હત્યા પછી દોડ!",[("પોલીસની ટીમો ",1),("કામે લાગી",0)]),D("sav","tame","રાત્રે કેમ નહીં?",[("આ દોડ ",0),("આગલી રાત્રે ક્યાં હતી?",1)]),D("tame","cm","તમે શું માનો છો?",[("સમયસર પગલાં લેવાયાં હોત, ",0),("તો?",1)]),(c["cm"]+.03,END+1,C("કોમેન્ટમાં લખજો",[("શિલ્પાબેન આજે ",0),("જીવતી હોત?",1)]))]
def rowcard(title,rows,foot,w,rh,hh,k,e0):
    fT,fA,fB=(F(66),F(56),F(44,0)) if V else (F(54),F(48),F(38,0));fh=66 if V else 54;ht=hh+rh*len(rows)+fh
    im,d,p=base(w,ht);d.rounded_rectangle((p,p,p+w,p+hh+20),22,fill=RED);d.rectangle((p,p+hh,p+w,p+hh+20),fill="white");d.text((p+w/2,p+hh/2+3),title,font=fT,fill="white",anchor="mm")
    for i,(e,a,b) in enumerate(rows[:k]):
        y=p+hh+i*rh+rh/2;hot=i==k-1;x=p+34
        if hot: d.rounded_rectangle((p+12,y-rh/2+7,p+w-12,y+rh/2-5),14,fill=(253,238,239))
        g=emoji(e,e0);im.alpha_composite(g,(int(x+(e0-g.width)/2),int(y-g.height/2)));d.text((x+e0+28,y-rh*.17),a,font=fA,fill=RED if hot else DK,anchor="lm");d.text((x+e0+28,y+rh*.25),b,font=fB,fill=GR,anchor="lm")
    d.line((p+30,p+ht-fh,p+w-30,p+ht-fh),fill=(222,223,228),width=2);d.text((p+w/2,p+ht-fh/2+1),foot,font=F(36 if V else 32,0),fill=GR,anchor="mm");return im
TR_=[("🌙","આગલી રાત્રે ધમકી","ઘરમાં ઘૂસીને ધમકી આપ્યાનો આરોપ"),("📞","112 પર ફોન","પરિવારે જાણ કરી, પોલીસ આવી"),("📝","મધરાતે અરજી","પોલીસ મથકે લખીને આપ્યું"),("⏰","સવારે 11 વાગ્યે હત્યા","અરજીને 11 કલાક પણ નહોતા થયા")]
TT=[c["san"]+.1,c["san"]+1.5,c["p112"]+.1,c["arji"]+.2,c["surk"]+.2]
AR=[("👤","અવેજ ઉર્ફે જેડી સુમરા","મુખ્ય આરોપી"),("👤","એજાજ ઉર્ફે અજ્જુ","સાથી આરોપી")];TA=[c["acc"]+.05,c["acc"]+.75,c["acc"]+2.75]
ST=[States(T,[rowcard("આરોપ કોના પર?",AR,"આરોપ કોર્ટમાં સાબિત થવાનો બાકી છે",960 if V else 1100,140 if V else 108,100 if V else 78,k,92 if V else 74) for k in range(3)],TA,c["sag"]-.05),States(T,[rowcard("એ 11 કલાકમાં શું થયું?",TR_,"સ્રોત: સંદેશનો અહેવાલ",980 if V else 1200,176 if V else 138,116 if V else 88,k,112 if V else 90) for k in range(5)],TT,c["dod"]-.05)]
def reporter():
    a,b="અહેવાલ","રસીદ સુમરા";fa,fb=F(40 if V else 34,0),F(62 if V else 54);w=int(max(tl(b,fb),tl(a,fa)))+75;hh=165 if V else 142;p=24
    im=shadowed(w,hh,p,16,140,10);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+hh),16,fill="white");d.rounded_rectangle((p,p,p+16,p+hh),8,fill=RED);d.text((p+42,p+hh*.27),a,font=fa,fill=RED,anchor="lm");d.text((p+42,p+hh*.66),b,font=fb,fill=DK,anchor="lm");return np.array(im)
RP=reporter()
def cchip(on):
    f=F(40 if V else 34,0);t="રિકન્સ્ટ્રક્શનનાં દ્રશ્યો";w=int(tl(t,f))+90;hh=68 if V else 58;im=Image.new("RGBA",(w,hh));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,hh-1),14,fill=(20,20,26,205));r=11;d.ellipse((24,hh/2-r,24+2*r,hh/2+r),fill=(235,30,40) if on else (110,30,36));d.text((62,hh/2+3),t,font=f,fill="white",anchor="lm");return np.array(im)
CP=[cchip(0),cchip(1)]
ms=MapScene(T)
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((760,580) if V else (560,425),Image.LANCZOS)
    y=360 if V else 50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+(90 if V else 45);d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(56 if V else 52,0),fill=GR,anchor="mm");y+=130 if V else 105
    f=F(64 if V else 58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=170 if V else 125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(46 if V else 42,0),fill=GR,anchor="mm");y+=80 if V else 68;d.text((W/2,y),"9326358974",font=F(76 if V else 64,0),fill=RED,anchor="mm")
    d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
# highlight ("Short") ending
EL=3.3;qE=h[2]
def shape(w,h_,fn):
    k=3;im=Image.new("RGBA",(w*k,h_*k));fn(ImageDraw.Draw(im),k);return np.array(im.resize((w,h_),Image.LANCZOS))
if SH:
    def mk():
        im=Image.new("RGBA",(W,H));d=ImageDraw.Draw(im);d.text((W/2,530),"પૂરો વીડિયો જુઓ",font=F(128),fill=RED,anchor="mm",stroke_width=12,stroke_fill="white")
        w,h_=960,540;x,y=60,640;im.alpha_composite(shadowed(w+16,h_+16,40,24,170,18),(x-48,y-48));d=ImageDraw.Draw(im);d.rounded_rectangle((x-8,y-8,x+w+8,y+h_+8),24,fill="white")
        t=Image.open("BharatSetu_Vijpadi_Hatya_thumbnail_16x9.jpg").convert("RGB").resize((w,h_),Image.LANCZOS);m=Image.new("L",(w,h_));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h_-1),18,fill=255);im.paste(t,(x,y),m);return np.array(im)
    EN=mk();f_=F(62,0);t_="નીચે આપેલી લિંક પર ક્લિક કરો" if MODE=="yt" else "YouTube પર, લિંક બાયોમાં છે";w_=int(tl(t_,f_))+100;im=shadowed(w_,124,30,62,130,12);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w_,154),62,fill=RED);d.text((30+w_/2,94),t_,font=f_,fill="white",anchor="mm");PL=np.array(im)
    pb=lambda r:shape(2*r+8,2*r+8,lambda d,k:(d.ellipse((0,0,(2*r+8)*k-1,(2*r+8)*k-1),fill="white"),d.ellipse((6*k,6*k,(2*r+2)*k,(2*r+2)*k),fill=RED),d.polygon([((r+4-r*.28)*k,(r+4-r*.48)*k),((r+4-r*.28)*k,(r+4+r*.48)*k),((r+4+r*.52)*k,(r+4)*k)],fill="white")))
    PB=[pb(r) for r in range(68,81)];CH=shape(150,80,lambda d,k:(d.line([(14*k,14*k),(75*k,62*k),(136*k,14*k)],fill="white",width=30*k,joint="curve"),d.line([(18*k,16*k),(75*k,60*k),(132*k,16*k)],fill=RED,width=17*k,joint="curve")))
    f0=list(frames("raw/758.mp4",1,1))[0];k_=cv2.resize(T.fit(f0,.6,.5,1.1),(135,240),interpolation=cv2.INTER_AREA);BG=cv2.addWeighted(cv2.resize(cv2.GaussianBlur(k_,(0,0),5),(W,H),interpolation=cv2.INTER_CUBIC),.3,np.full((H,W,3),255,np.uint8),.7,0)
def endf(t):
    fr=BG.copy();T.blit(fr,T.ov,0,0);i=ease(t/.35);T.blit(fr,EN,0,(1-i)*160,i);r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,540-r.shape[1]//2,910-r.shape[0]//2,ease((t-.25)/.25))
    j=ease((t-.3)/.3);T.blit(fr,PL,(W-PL.shape[1])//2,1235+(1-j)*60,j)
    if t>.6:
        for n in(0,1): T.blit(fr,CH,(W-150)//2,1400+n*58+14*np.sin(t*2*np.pi*1.4),ease((t-.6)/.2)*(.55+.45*np.sin(t*2*np.pi*1.4-n*1.1)))
    return fr
RT=(h[1] if SH else 1e9,c["tame"])
def draw(fr,part,t,cl,tc,t0):
    if cl!="MAP": ring(fr,cl,tc,.92*ease((t-t0-.1)/.25))
    T.blit(fr,T.ov,0,0);G=t if part=="A" else AL+IN+t;rt=RT[part=="C"]
    if cl!="MAP": T.watermark(fr,G)
    if cl in TK and t<rt: T.blit(fr,CP[int(G*2)%2],40,212 if V else 40)
    T.cards(fr,LA if part=="A" else LC,t)
    if part=="C":
        for s in ST: s.draw(fr,t)
    if t>=rt: i=ease((t-rt)/.4);T.blit(fr,RP,16-(1-i)*560,200 if V else 24,i)
def raw(cl,f,tc,t,s,mute): return ms.frame(t,s[3],s[4]) if cl=="MAP" else shot(f,cl,tc,mute)
def play(S,part,sink,stop=None):
    prev=None;i=0
    for s in S:
        cl,ss,sp,t0,t1=s
        if stop: t1=min(t1,stop)
        n=int(round(t1*FPS))-i
        if n<=0: continue
        it=frames(f"raw/{cl}.mp4",ss,n,sp) if cl!="MAP" else (None for _ in range(n))
        for j,f in enumerate(it):
            t=i/FPS;tc=ss+j/FPS*sp;fr=raw(cl,f,tc,t,s,part=="A")
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            keep=fr.copy() if j>=n-1 else None;draw(fr,part,t,cl,tc,t0);sink(fr);i+=1
            if keep is not None: last=keep
        prev=last
EC=endcard()
if STILL:
    o=[]
    for x in STILL:
        if SH and x>=qE: o.append(endf(x-qE));continue
        part,t=("A",x) if x<AL else ("C",x-AL-IN)
        if part=="C" and t>=END: o.append(EC);continue
        for s in(SA if part=="A" else SC):
            if s[3]<=t<s[4]: break
        cl,ss,sp,t0,t1=s;tc=ss+(t-t0)*sp;f=None if cl=="MAP" else list(frames(f"raw/{cl}.mp4",max(0,tc-.05),2))[-1];fr=raw(cl,f,tc,t,s,part=="A");draw(fr,part,t,cl,tc,t0);o.append(fr)
    r=[cv2.resize(x,(W//3,H//3),interpolation=cv2.INTER_AREA) for x in o];n=7 if V else 4
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st{MODE}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));sys.exit()
if SH: TOT=qE+EL
M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx();t_=np.arange(int(1.1*SR))/SR;S["boom"]=st2(np.sin(2*np.pi*(48*t_+14*np.exp(-t_*9)))*np.exp(-t_*4)*.42)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL+IN
def hookfx():
    put(S["boom"],0,1)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["boom"],a+.15,.8)
if SH:
    put(vs(0,qE),0);put(vs(*q["jo"]),qE+.12);put(fade(bed(TOT,.05),.1,.3),0);hookfx();put(S["whoosh"],qE);put(S["stamp"],qE+.3,.8);put(S["ding"],qE+1.5,.9);put(S["ding"],qE+2.1,.6)
else:
    put(vs(0,q["a1"]),0);put(load(R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4"),AL);put(vs(q["b0"],q["b0"]+END),O);put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    put(fade(bed(AL,.05),.3,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O);hookfx()
    for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a);put(S["boom" if i in(3,4,11) else "stamp" if i in(6,12,13) else "ding"],O+a+.28,.9)
    for tt in(TA,TT):
        put(S["whoosh"],O+tt[0])
        for x in tt[1:]: put(S["ding"],O+x,.8)
    put(S["boom"],O+TT[-1],1.1);put(S["whoosh"],O+c["tame"],.7);put(S["stamp"],O+.75,.7)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix{MODE}.wav"],input=M.tobytes())
out="BharatSetu_Vijpadi_Hatya_"+{"916":"9x16","169":"16x9","yt":"10sec_YouTube","ig":"10sec_Instagram"}[MODE]+".mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(fr.tobytes())
if SH:
    play(SA,"A",w,qE)
    for i in range(int(round(TOT*30))-int(round(qE*30))): w(endf(i/30))
else:
    play(SA,"A",w);e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE).stdout)
    play(SC,"C",w)
    for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
