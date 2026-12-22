import sys,json,os
from gfx import *
MODE=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=MODE!="169";SH=MODE in("yt","ig");T=Theme(V,"કુંભારીયા, તા. રાજુલા");W,H=T.W,T.H;C=T.card
q=json.load(open("cues.json"));AL,IN=q["AL"],4.3;c={k:round(v-q["b0"],3) for k,v in q["t"].items()};END=c["END"];TOT=AL+IN+END+5.3
def P2(k,a): ts=[p[0] for p in a];return lambda t,i:float(np.interp(t,ts,[p[i] for p in a]))
# lion position in the clip, 0..1
TR={"986":[(29,.660,.84),(30,.644,.79),(30.67,.660,.75),(31.33,.689,.70),(32,.748,.65),(32.67,.80,.62),(33.33,.858,.577),(34,.90,.556),(34.5,.94,.54)],
"980":[(38.4,.99,.77),(38.83,.974,.80),(39.17,.967,.82),(39.5,.958,.863),(39.83,.946,.885),(40.17,.935,.895),(40.9,.927,.93)],
"987":[(4.6,.17,.52),(5.33,.219,.51),(6,.254,.46),(6.67,.259,.468),(8,.255,.468),(10.4,.273,.50),(16,.30,.48),(21.6,.26,.452),(30,.268,.454)]}
RD={"986":.155,"980":.17,"987":.12}
S16={"983":[(0,.40,.55,1.22),(8,.40,.55,1.22),(13,.46,.52,1.28),(18,.46,.52,1.32)],"980":[(0,.42,.5,1.2),(10,.40,.56,1.25),(16,.55,.56,1.25),(37,.60,.6,1.25),(38,.75,.92,1.6),(43,.75,.95,1.6)],
"986":[(0,.45,.55,1.25),(25,.5,.55,1.2),(28.5,.60,.80,1.45),(31,.64,.80,1.6),(33,.76,.70,1.65),(34.5,.80,.66,1.65),(39,.5,.55,1.25),(50,.5,.52,1.25)],"987":[(0,.42,.55,1.3),(4.4,.40,.54,1.6),(7,.40,.52,1.9),(12,.41,.5,2.0),(36,.45,.55,1.35),(58,.52,.55,1.35)]}
S9={"983":[(0,.22,.5,1.1),(2,.42,.5,1.08),(4,.33,.5,1.08),(8,.25,.5,1.08),(11,.33,.5,1.1),(13,.45,.5,1.12),(15,.47,.5,1.15),(17,.40,.5,1.15)],"980":[(0,.33,.5,1.1),(5,.4,.5,1.1),(12.4,.16,.55,1.1),(13.2,.26,.55,1.1),(16,.80,.55,1.1),(18,.6,.5,1.1),(37,.8,.6,1.2),(38,.9,.92,1.4),(43,.9,.95,1.4)],
"986":[(0,.42,.5,1.1),(8,.35,.5,1.1),(26,.5,.5,1.1),(29,.65,.84,1.35),(31.3,.69,.80,1.38),(33,.80,.64,1.38),(34.5,.86,.58,1.38),(40,.62,.52,1.12),(46,.42,.52,1.12)],"987":[(0,.3,.5,1.2),(4.6,.24,.52,1.42),(7,.27,.5,1.6),(12,.3,.48,1.7),(36,.42,.52,1.2),(58,.55,.52,1.2)]}
def view(cl,t): k=(S9 if V else S16)[cl];ts=[a[0] for a in k];return [float(np.mean([np.interp(t+d,ts,[a[i] for a in k]) for d in(-.3,-.15,0,.15,.3)])) for i in(1,2,3)]
BT={"980":462,"986":474,"987":476,"983":474};EX=78;XB={"980":(4,846),"983":(26,846),"986":(16,828),"987":(0,846)}
def geom(cl,tc):
    cx,cy,z=view(cl,tc);h,w=478,848;ar=W/H;ch=h/z;cw=ch*ar
    if cw>w/z: cw=w/z;ch=cw/ar
    low=EX if cl in("980","986") and cy>.57 else 0
    xl,xr=XB[cl]
    return np.clip(cx*w-cw/2,xl,xr-cw) if xr-xl>cw else 0,np.clip(cy*h-ch/2,0,BT[cl]+low-ch) if BT[cl]+low>ch else 0,cw,ch
def shot(f,cl,tc,mute):
    B=BT[cl];e=cv2.GaussianBlur(cv2.resize(f[B-6:B],(848,EX),interpolation=cv2.INTER_LINEAR),(0,0),9);g=np.vstack([f[:B],e]);g[B-3:B+3]=cv2.GaussianBlur(g[B-12:B+12],(0,0),3)[9:15]
    x,y,cw,ch=geom(cl,tc);M=np.float32([[W/cw,0,-x*W/cw],[0,H/ch,-y*H/ch]]);q_=cv2.warpAffine(g,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);q_=cv2.addWeighted(q_,1.4,cv2.GaussianBlur(q_,(0,0),3),-.4,0)
    q_=cv2.convertScaleAbs(q_,alpha=1.08,beta=4)
    if mute: q_=cv2.addWeighted(q_,.55,cv2.cvtColor(cv2.cvtColor(q_,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.45,-6)
    return q_
def ring(fr,cl,tc,al):
    if cl not in TR or not TR[cl][0][0]<=tc<=TR[cl][-1][0]: return
    f=P2(0,TR[cl]);px,py=f(tc,1)*848,f(tc,2)*478;x,y,cw,ch=geom(cl,tc);k=W/cw;X,Y=int((px-x)*k),int((py-y)*k);r=int(RD[cl]*478*k*(1+.035*np.sin(tc*7)))
    o=fr.copy();cv2.circle(o,(X,Y),r,(255,255,255),13,cv2.LINE_AA);cv2.circle(o,(X,Y),r,(28,14,200),8,cv2.LINE_AA);cv2.addWeighted(o,al,fr,1-al,0,fr)
def seq(L,t0,t1):
    s=sum(w for *_,w in L);o=[];t=t0
    for cl,ss,mx,w in L: d=(t1-t0)*w/s;o.append((cl,ss,min(1.,(mx-ss)/d),t,t+d));t+=d
    return o
h=q["h"]
SA=[("986",30.6,min(1,3.7/h[0]),0,h[0])]+seq([("980",38.45,40.9,1)],h[0],h[1])+seq([("987",4.8,8.3,1)],h[1],h[2])+seq([("983",12.6,16.8,1)],h[2],AL)
SC=[("MAP",0,1,0,c["map_end"])]+seq([("983",.3,8,1)],c["map_end"],c["run"])+seq([("983",11.2,17,1)],c["run"],c["why"])+seq([("980",12.6,16.1,1)],c["why"],c["lion"])+seq([("980",38.45,40.9,1)],c["lion"],c["walk"])+seq([("986",30.5,34.6,1)],c["walk"],c["two"])+seq([("986",13,20,1)],c["two"],c["att"])+seq([("987",4.7,9,1)],c["att"],c["thief"])+seq([("986",31.2,34.6,1)],c["thief"],c["fear"])+seq([("986",40.6,46.5,1)],c["fear"],c["pride"])+seq([("986",30.5,34.6,1)],c["pride"],c["door"])+seq([("986",35.8,39.8,1)],c["door"],c["num"])+seq([("983",3.,10.,1)],c["num"],c["ask"])+seq([("987",44,52,1)],c["ask"],c["cm"])+seq([("986",30.6,34.6,1)],c["cm"],END)
LA=[(0,h[0]-.02,C("શેરીમાં સાવજ!",[("રાત્રે 2 વાગ્યે, ",1),("કુંભારીયા ગામ",0)])),(h[0]+.03,h[1]-.02,C("એક રાત, બે સિંહ!",[("ગામ ઊંઘતું હતું...",0)])),(h[1]+.03,AL+1,C("મારણ કેટલાં?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
LC=[(.95,c["map_end"]-.02,C("કુંભારીયા",[("રાજુલા તાલુકો, ",1),("અમરેલી જિલ્લો",0)])),(c["map_end"]+.15,c["run"]-.05,C("રાત્રે 2:17 વાગ્યે",[("22 ડિસેમ્બર, ",0),("CCTVનો સમય",1)])),(c["run"]+.1,c["why"]-.02,C("પશુઓની નાસભાગ!",[("કારણ? ",1),("આગળ જુઓ",0)])),(c["lion"]+.02,c["two"]-.05,C("શેરીમાં સાવજ!",[("જાણે ",0),("રાતની ડ્યૂટી પર!",1)])),
(c["two"]+.1,c["att"]-.05,C("બે સિંહ ગામમાં!",[("શિકારની ",1),("શોધમાં",0)])),(c["att"]+.1,c["thief"]-.05,C("પશુ પર હુમલો!",[("દ્રશ્યો ",0),("CCTVમાં કેદ",1)])),(c["thief"]+.1,c["fear"]-.05,C("ચોર નહીં, રાજા!",[("ગામના CCTVમાં ",0),("જંગલના રાજા",1)])),(c["fear"]+.1,c["pride"]-.05,C("ગામમાં ભય!",[("ગ્રામજનોમાં ",1),("ભયનો માહોલ",0)])),
(c["pride"]+.1,c["door"]-.05,C("સિંહ આપણું ગૌરવ!",[("પણ આંગણે આવે ",0),("ત્યારે...",1)])),(c["door"]+.05,c["num"]-.05,C("દરવાજો બંધ!",[("ગૌરવ પણ ",0),("બારણું વાસીને જોવાય",1)])),(c["ask"]+.1,c["cm"]-.05,C("રખેવાળ કોણ?",[("વન વિભાગ, ",1),("કે ફક્ત CCTV?",0)])),(c["cm"]+.05,END+1,C("કોમેન્ટમાં લખજો",[("રાત્રે ગામનું ",0),("રખેવાળ કોણ?",1)]))]
def six(n):
    w,hh=(960,430) if V else (1020,300);p=30;im=shadowed(w,hh,p,24,160,14);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+hh),24,fill="white");d.rounded_rectangle((p,p,p+20,p+hh),9,fill=RED)
    cw=emoji("🐄",118 if V else 100);cf=emoji("🐂",100 if V else 84);s=(w-90)/6;y0=p+(30 if V else 18)
    for i in range(6):
        e=(cf if i==5 else cw).copy()
        if i>=n: e.putalpha(e.getchannel("A").point(lambda z:int(z*.13)))
        im.alpha_composite(e,(int(p+55+s*i+(s-e.width)/2),int(y0+(120 if V else 100)-e.height)))
    y=p+(265 if V else 190);t="6 પશુઓનું મારણ!" if n>=6 else "મારણનો આંકડો...";f=F(108 if V else 88)
    while tl(t,f)>w-100: f=F(f.size-4)
    d.text((p+w/2+8,y),t,font=f,fill=RED if n>=6 else GR,anchor="mm");d.text((p+w/2+8,p+hh-(62 if V else 42)),"વાછરડા સહિત, એકસાથે",font=F(54 if V else 44,0),fill=GR,anchor="mm");return im
e0,e1=c["num"]+.6,c["six"];CT=[c["num"]+.1]+[e0+(e1-e0)*i/5 for i in range(5)]+[e1]
ST=[States(T,[six(i) for i in range(7)],CT,c["ask"]-.03)]
def reporter():
    a,b="અહેવાલ","ઇમરાન શેખ";fa,fb=F(40 if V else 34,0),F(62 if V else 54);w=int(max(tl(b,fb),tl(a,fa)))+75;hh=165 if V else 142;p=24
    im=shadowed(w,hh,p,16,140,10);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+hh),16,fill="white");d.rounded_rectangle((p,p,p+16,p+hh),8,fill=RED);d.text((p+42,p+hh*.27),a,font=fa,fill=RED,anchor="lm");d.text((p+42,p+hh*.66),b,font=fb,fill=DK,anchor="lm");return np.array(im)
RP=reporter()
def cchip(on):
    f=F(40 if V else 34,0);t="CCTV";w=int(tl(t,f))+90;hh=68 if V else 58;im=Image.new("RGBA",(w,hh));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,hh-1),14,fill=(20,20,26,205));r=11;d.ellipse((24,hh/2-r,24+2*r,hh/2+r),fill=(235,30,40) if on else (110,30,36));d.text((62,hh/2+3),t,font=f,fill="white",anchor="lm");return np.array(im)
CP=[cchip(0),cchip(1)]
ms=MapScene(T)
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((760,580) if V else (560,425),Image.LANCZOS)
    y=360 if V else 50;e.paste(L,((W-L.width)//2,y),L);y+=L.height+(90 if V else 45);d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(56 if V else 52,0),fill=GR,anchor="mm");y+=130 if V else 105
    f=F(64 if V else 58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=170 if V else 125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(46 if V else 42,0),fill=GR,anchor="mm");y+=80 if V else 68;d.text((W/2,y),"9326358974",font=F(76 if V else 64,0),fill=RED,anchor="mm")
    d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
# highlight ("Short") ending
EL=3.3;qE=h[2]+q["hx"]
def shape(w,h_,fn):
    k=3;im=Image.new("RGBA",(w*k,h_*k));fn(ImageDraw.Draw(im),k);return np.array(im.resize((w,h_),Image.LANCZOS))
if SH:
    def mk():
        im=Image.new("RGBA",(W,H));d=ImageDraw.Draw(im);d.text((W/2,530),"પૂરો વીડિયો જુઓ",font=F(128),fill=RED,anchor="mm",stroke_width=12,stroke_fill="white")
        w,h_=960,540;x,y=60,640;im.alpha_composite(shadowed(w+16,h_+16,40,24,170,18),(x-48,y-48));d=ImageDraw.Draw(im);d.rounded_rectangle((x-8,y-8,x+w+8,y+h_+8),24,fill="white")
        t=Image.open("BharatSetu_Kumbhariya_Lion_thumbnail_16x9.jpg").convert("RGB").resize((w,h_),Image.LANCZOS);m=Image.new("L",(w,h_));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h_-1),18,fill=255);im.paste(t,(x,y),m);return np.array(im)
    EN=mk();f_=F(62,0);t_="નીચે આપેલી લિંક પર ક્લિક કરો" if MODE=="yt" else "YouTube પર, લિંક બાયોમાં છે";w_=int(tl(t_,f_))+100;im=shadowed(w_,124,30,62,130,12);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w_,154),62,fill=RED);d.text((30+w_/2,94),t_,font=f_,fill="white",anchor="mm");PL=np.array(im)
    pb=lambda r:shape(2*r+8,2*r+8,lambda d,k:(d.ellipse((0,0,(2*r+8)*k-1,(2*r+8)*k-1),fill="white"),d.ellipse((6*k,6*k,(2*r+2)*k,(2*r+2)*k),fill=RED),d.polygon([((r+4-r*.28)*k,(r+4-r*.48)*k),((r+4-r*.28)*k,(r+4+r*.48)*k),((r+4+r*.52)*k,(r+4)*k)],fill="white")))
    PB=[pb(r) for r in range(68,81)];CH=shape(150,80,lambda d,k:(d.line([(14*k,14*k),(75*k,62*k),(136*k,14*k)],fill="white",width=30*k,joint="curve"),d.line([(18*k,16*k),(75*k,60*k),(132*k,16*k)],fill=RED,width=17*k,joint="curve")))
    f0=list(frames("raw/986.mp4",31,1))[0];k_=cv2.resize(T.fit(f0,.6,.5,1.1),(135,240),interpolation=cv2.INTER_AREA);BG=cv2.addWeighted(cv2.resize(cv2.GaussianBlur(k_,(0,0),5),(W,H),interpolation=cv2.INTER_CUBIC),.3,np.full((H,W,3),255,np.uint8),.7,0)
def endf(t):
    fr=BG.copy();T.blit(fr,T.ov,0,0);i=ease(t/.35);T.blit(fr,EN,0,(1-i)*160,i);r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,540-r.shape[1]//2,910-r.shape[0]//2,ease((t-.25)/.25))
    j=ease((t-.3)/.3);T.blit(fr,PL,(W-PL.shape[1])//2,1235+(1-j)*60,j)
    if t>.6:
        for n in(0,1): T.blit(fr,CH,(W-150)//2,1400+n*58+14*np.sin(t*2*np.pi*1.4),ease((t-.6)/.2)*(.55+.45*np.sin(t*2*np.pi*1.4-n*1.1)))
    return fr
RT=(h[1] if SH else 1e9,c["ask"])
def draw(fr,part,t,cl,tc,t0):
    if cl!="MAP": ring(fr,cl,tc,.92*ease((t-t0-.1)/.25))
    T.blit(fr,T.ov,0,0);G=t if part=="A" else AL+IN+t;rt=RT[part=="C"]
    if cl!="MAP": T.watermark(fr,G)
    if cl!="MAP" and t<rt: T.blit(fr,CP[int(G*2)%2],40,212 if V else 40)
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
    for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a);put(S["boom" if i in(3,5,6) else "stamp" if i in(9,10) else "ding"],O+a+.28,.9)
    put(S["whoosh"],O+CT[0])
    for x in CT[1:-1]: put(S["ding"],O+x,.55)
    put(S["boom"],O+CT[-1],1.2);put(S["ding"],O+CT[-1]+.05,.8);put(S["whoosh"],O+c["ask"],.7);put(S["stamp"],O+.75,.7)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix{MODE}.wav"],input=M.tobytes())
out="BharatSetu_Kumbhariya_Lion_"+{"916":"9x16","169":"16x9","yt":"10sec_YouTube","ig":"10sec_Instagram"}[MODE]+".mp4"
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
