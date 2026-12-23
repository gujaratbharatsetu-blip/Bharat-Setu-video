# Rajkot Bhagvatipara bridge crash - BHARAT SETU theme. Modes: 916 169 yt ig ; extra args = still times
import sys,subprocess
from gfx import *
MODE=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=MODE!="169";SH=MODE in("yt","ig");T=Theme(V,"ભગવતીપરા પુલ, રાજકોટ");W,H=T.W,T.H;C=T.card
NAME="BharatSetu_Rajkot_Rickshaw_Creta";AL,IN,B0=9.45,4.3,9.72
v=dict(map_end=12.0,look=16.0,glass=17.12,roof=18.82,creta=19.9,crowd=22.42,horn=25.45,police=28.15,q=30.95,road=34.1,hit=38.0,drunk=39.62,but=43.35,short=46.5,rule=50.05,ask=52.62,cm=55.78,rep=57.0,END=59.68)
c={k:round(x-B0,3) for k,x in v.items()};END=c["END"];TOT=AL+IN+END+5.3
CY={"321":.42,"322":.36,"424":.55,"323":.66,"324":.55,"325":.56,"326":.5,"327":.55,"329":.62,"334":.55,"336":.5}
PAIR={"321":("324",5.),"322":("321",.2),"323":("329",0.),"324":("322",9.9),"325":("321",.2),"424":("326",0.),"326":("334",7.),"327":("325",4.),"329":("323",7.6),"334":("326",3.)}
def pane(f,w,h,cx,cy,z,mute):
    s=min(576/w,1024/h)/z;cw,ch=w*s,h*s;x=np.clip(cx*576-cw/2,0,576-cw);y=np.clip(cy*1024-ch/2,0,1024-ch)
    q=cv2.warpAffine(f,np.float32([[1/s,0,-x/s],[0,1/s,-y/s]]),(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    q=cv2.addWeighted(q,1.4,cv2.GaussianBlur(q,(0,0),3),-.4,0);q=cv2.convertScaleAbs(q,alpha=1.12,beta=6)
    if mute: q=cv2.addWeighted(q,.55,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.45,-6)
    return q
def seq(L,t0,t1):
    s=sum(w for *_,w in L);o=[];t=t0
    for cl,ss,mx,w in L: d=(t1-t0)*w/s;o.append((cl,ss,min(1.,(mx-ss)/d),t,t+d));t+=d
    return o
SA=seq([("324",8.3,9.7,1)],0,1.5)+seq([("321",0,1.9,1)],1.5,3.3)+seq([("322",10.2,13.2,1)],3.3,6.2)+seq([("325",1.6,4.9,1)],6.2,AL)
S=lambda L,a,b:seq(L,c[a],c[b])
SC=[("MAP",0,1,0,c["map_end"])]+S([("324",4,8,1)],"map_end","look")+S([("325",2.,3.2,1)],"look","glass")+S([("324",8.,9.8,1)],"glass","roof")+S([("324",11.,12.6,1)],"roof","creta")+S([("321",0,2.6,1)],"creta","crowd")+S([("323",0,1.5,1),("323",8.6,11.,1)],"crowd","horn")+S([("329",0,3.,1)],"horn","police")+S([("334",7.,8.5,1),("326",4.4,6.9,1)],"police","q")+S([("325",4.,7.4,1)],"q","road")+[("ROAD",0,1,c["road"],c["drunk"])]+S([("424",9.8,13.2,1)],"drunk","but")+S([("326",0,3.2,1)],"but","short")+S([("323",3.,6.8,1)],"short","rule")+S([("321",0,2.6,1)],"rule","ask")+S([("323",8.4,11.5,1)],"ask","cm")+S([("325",1.6,5.2,1)],"cm","END")
LA=[(0,3.25,C("કાચ ચકનાચૂર!",[("ભગવતીપરા પુલ, ",1),("રાજકોટ",0)])),(3.3,6.2,C("નિયમો જ ઊંધા!",[("પુલ પર ",0),("ધડાકો",1)])),(6.25,AL+1,C("રોંગ સાઈડમાં કોણ?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
def L_(a,b,*x): return (c[a]+.08,c[b]-.03,C(*x))
LC=[(.6,c["map_end"]-.02,C("ભગવતીપરા પુલ",[("રાજકોટ, ",1),("ગુજરાત",0)])),L_("map_end","look","જોરદાર ટક્કર!",[("રિક્ષા ",1),("અને ક્રેટા કાર વચ્ચે",0)]),L_("glass","creta","રિક્ષાના હાલ!",[("કાચ તૂટ્યો, ",0),("છત વળી ગઈ",1)]),L_("creta","crowd","ક્રેટા પણ ભાંગી!",[("આગળના ભાગને ",0),("નુકસાન",1)]),L_("crowd","horn","પુલ પર ટોળાં!",[("વાહનોની ",0),("કતાર",1)]),L_("horn","police","હોર્નનો કાર્યક્રમ!",[("પ્રવેશ ",0),("બિલકુલ મફત",1)]),L_("police","q","પોલીસ પહોંચી",[("જાણ થતાં કાફલો ",0),("સ્થળ પર",1)]),L_("q","road","રોંગ સાઈડમાં કોણ?",[("હવે ",0),("મૂળ સવાલ",1)]),
L_("drunk","but","નશાનો આક્ષેપ!",[("રિક્ષાચાલક ",1),("નશામાં હોવાનો આક્ષેપ",0)]),L_("but","short","હજી આક્ષેપ જ છે",[("નશાની વાત, ",0),("ફક્ત આક્ષેપ",1)]),L_("short","rule","ગુનો નહીં, શોર્ટકટ!",[("રોંગ સાઈડની ",0),("નવી વ્યાખ્યા",1)]),L_("rule","ask","નિયમ ક્યારે યાદ?",[("ધડાકા ",1),("પછી!",0)]),L_("ask","cm","રોંગ સાઈડ ક્યાં?",[("તમારા વિસ્તારનો ",0),("શોર્ટકટ",1)]),(c["cm"]+.05,END+1,C("કોમેન્ટમાં લખજો",[("તમારા વિસ્તારનું ",0),("નામ લખો",1)]))]
# ---- wrong-side diagram: Creta keeps left, rickshaw comes against it in the same lane
def spr(w,h,fn,rot):
    k=4;im=Image.new("RGBA",(w*k,h*k));fn(ImageDraw.Draw(im),k);im=im.resize((w,h),Image.LANCZOS)
    sh=Image.new("RGBA",(w+60,h+60));sh.paste((0,0,0,130),(34,38),im.getchannel("A"));sh=sh.filter(ImageFilter.GaussianBlur(9));sh.alpha_composite(im,(30,30));return sh.rotate(rot,expand=True)
def rr(d,k,b,r,f,o=None,w=0): d.rounded_rectangle([z*k for z in b],r*k,fill=f,outline=o,width=w*k)
def car(d,k):  # facing right
    for x in(55,235): rr(d,k,(x,2,x+55,14),5,(25,25,28));rr(d,k,(x,146,x+55,158),5,(25,25,28))
    rr(d,k,(4,8,336,152),44,(240,241,244),(150,152,160),3);rr(d,k,(70,24,270,136),26,(38,42,52));rr(d,k,(108,28,216,132),16,(228,230,234));rr(d,k,(316,20,334,52),8,(255,236,150));rr(d,k,(316,108,334,140),8,(255,236,150))
def auto(d,k):  # facing left
    rr(d,k,(0,56,34,74),8,(25,25,28));rr(d,k,(178,0,222,14),5,(25,25,28));rr(d,k,(178,116,222,130),5,(25,25,28))
    d.polygon([(z[0]*k,z[1]*k) for z in((14,48),(80,8),(238,8),(238,122),(80,122),(14,82))],fill=(250,190,20));rr(d,k,(84,12,232,118),14,(34,34,38));d.polygon([(z[0]*k,z[1]*k) for z in((34,48),(78,18),(78,112),(34,82))],fill=(120,175,190));rr(d,k,(12,52,22,78),4,(255,240,170))
if V: RW,LW=760,330
else: RW,LW=640,280
def roadbg():
    im=Image.new("RGB",(W,H),(228,231,236));d=ImageDraw.Draw(im);L=max(W,H);Wd=(W-RW)//2 if V else 150
    box=(Wd,0,Wd+RW,H) if V else (0,Wd,W,Wd+RW);d.rectangle(box,fill=(66,69,77))
    for e in(0,RW-14):
        b=(Wd+e,0,Wd+e+14,H) if V else (0,Wd+e,W,Wd+e+14);d.rectangle(b,fill=(250,250,250))
    for a in range(-40,L,150):
        b=(Wd+RW//2-6,a,Wd+RW//2+6,a+90) if V else (a,Wd+RW//2-6,a+90,Wd+RW//2+6);d.rectangle(b,fill=(255,205,40))
    for a in range(0,L,60): # bridge railing
        for e in(-44,RW+18):
            b=(Wd+e,a,Wd+e+26,a+44) if V else (a,Wd+e,a+44,Wd+e+26);d.rectangle(b,fill=(168,172,182))
    return im,Wd
def arrow(d,x,y,dx,dy,col,s=70):
    d.line((x-dx*s,y-dy*s,x+dx*s*.4,y+dy*s*.4),fill=col,width=18);px,py=-dy,dx;d.polygon([(x+dx*s,y+dy*s),(x+dx*s*.3+px*38,y+dy*s*.3+py*38),(x+dx*s*.3-px*38,y+dy*s*.3-py*38)],fill=col)
def pilltxt(t,fs,bg,fg="white"):
    f=F(fs);w=int(tl(t,f))+60;h=int(fs*1.75);im=shadowed(w,h,20,16,140,10);d=ImageDraw.Draw(im);d.rounded_rectangle((20,20,20+w,20+h),16,fill=bg);d.text((20+w/2,20+h/2+3),t,font=f,fill=fg,anchor="mm");return np.array(im)
if not SH:
    bg,WD=roadbg();d=ImageDraw.Draw(bg);l1=WD+RW//4+4;l2=WD+RW*3//4-4
    if V:
        for y in(300,760,1180): arrow(d,l2,y,0,1,(205,208,214))
    else:
        for x in(300,960,1620): arrow(d,x,l2,-1,0,(205,208,214))
    RB=np.array(bg)[...,::-1].copy();q=1.12 if V else 1.05;CA=np.array(spr(340,160,car,90 if V else 0));AU=np.array(spr(240,130,auto,90 if V else 0))
    PC=pilltxt("ક્રેટા કાર",52 if V else 46,(40,44,54));PR=pilltxt("રિક્ષા: રોંગ સાઈડ!",52 if V else 46,RED);PG=pilltxt("પ્રતીકાત્મક ગ્રાફિક",30,(90,94,104))
    def burst():
        im=Image.new("RGBA",(420,420));d=ImageDraw.Draw(im)
        for r,col in((205,RED),(165,(255,205,40)),(110,(255,255,255))):
            d.polygon([(210+(r if i%2==0 else r*.62)*np.cos(i*np.pi/12),210+(r if i%2==0 else r*.62)*np.sin(i*np.pi/12)) for i in range(24)],fill=col)
        d.text((210,214),"ટક્કર!",font=F(62),fill=RED,anchor="mm",stroke_width=5,stroke_fill="white");return np.array(im.rotate(8,Image.BICUBIC))
    BU=burst();RC=C("રિક્ષા રોંગ સાઈડમાં!",[("મળતી ",0),("માહિતી મુજબ",1)])
def road(t):
    fr=RB.copy();u=t-c["road"];h=c["hit"]-c["road"];p=max(0.,min(1,u/h))**1.25;sk=0
    if u>h and u<h+.5: sk=int(16*np.sin((u-h)*70)*(1-(u-h)/.5))
    def ctr(a,x,y,op=1): T.blit(fr,a,x-a.shape[1]/2+sk,y-a.shape[0]/2,op)
    if V:
        yc=1070-(1070-930)*p;ya=120+(610-120)*p;ctr(CA,l1,yc);ctr(AU,l1,ya)
        if u<h: ctr(PC,l1+330,yc,ease(u/.3));
        ctr(PR,l1+370,max(ya,590),ease((u-.8)/.3))
        if u>=h: b=ease((u-h)/.18);z=cv2.resize(BU,None,fx=.4+.8*b,fy=.4+.8*b);ctr(z,l1,725,b)
    else:
        xc=150+(790-150)*p;xa=1800-(1800-1098)*p;ctr(CA,xc,l1);ctr(AU,xa,l1)
        if u<h: ctr(PC,xc,l1+130,ease(u/.3))
        ctr(PR,min(max(xa,1420),1500),l1+130,ease((u-.8)/.3))
        if u>=h: b=ease((u-h)/.18);z=cv2.resize(BU,None,fx=.35+.6*b,fy=.35+.6*b);ctr(z,975,l1,b)
    return fr
MapScene.PIN=(589,593)
if not SH: ms=MapScene(T)
def reporter():
    a,b="અહેવાલ","ઇન્દ્રજીત સાયરીયા";fa,fb=F(40 if V else 34,0),F(56 if V else 50);w=int(tl(b,fb))+75;hh=165 if V else 142;p=24
    im=shadowed(w,hh,p,16,140,10);d=ImageDraw.Draw(im);d.rounded_rectangle((p,p,p+w,p+hh),16,fill="white");d.rounded_rectangle((p,p,p+16,p+hh),8,fill=RED);d.text((p+42,p+hh*.27),a,font=fa,fill=RED,anchor="lm");d.text((p+42,p+hh*.66),b,font=fb,fill=DK,anchor="lm");return np.array(im)
RP=reporter()
src=open("/home/claude/repo/tools/kumbhariya_lion/k.py").read()
exec(src[src.index("def endcard():"):src.index("# highlight (")]);EC=endcard()
qE=7.98;EL=3.0
exec(src[src.index("def shape("):src.index("RT=(")].replace("BharatSetu_Kumbhariya_Lion","BharatSetu_Rajkot_Rickshaw_Creta").replace("raw/986.mp4\",31","raw/324.mp4\",8.5"))
RT=(3.3 if SH else 1e9,c["ask"])
def draw(fr,part,t,cl):
    T.blit(fr,T.ov,0,0);G=t if part=="A" else AL+IN+t
    if cl=="ROAD": T.blit(fr,PG,20,205 if V else 20);T.cards(fr,[(c["road"]+1.,c["drunk"]-.02,RC)],t)
    elif cl!="MAP": T.watermark(fr,G)
    T.cards(fr,LA if part=="A" else LC,t);rt=RT[part=="C"]
    if t>=rt: i=ease((t-rt)/.4);T.blit(fr,RP,16-(1-i)*700,200 if V else 24,i)
def raw(cl,f,t,s,mute):
    if cl=="MAP": return ms.frame(t,s[3],s[4])
    if cl=="ROAD": return road(t)
    z=1.03+.09*(t-s[3])/(s[4]-s[3])+(.2 if cl=="322" else 0)
    if V: return pane(f[0],W,H,.5,CY[cl],z,mute)
    p=PAIR[cl][0];a=pane(f[0],957,H,.5,CY[cl],z,mute);b=pane(f[1],957,H,.5,CY[p],z,mute);return np.hstack([a,np.full((H,6,3),255,np.uint8),b])
def src_(s,n,off=0):
    cl,ss,sp=s[:3]
    if cl in("MAP","ROAD"): return (None for _ in range(n))
    A=frames(f"raw/{cl}.mp4",ss+off*sp,n,sp)
    if V: return ((a,) for a in A)
    p,ps=PAIR[cl];return zip(A,frames(f"raw/{p}.mp4",ps+off*sp,n,sp))
def play(S,part,sink,stop=None):
    prev=None;i=0
    for s in S:
        t1=min(s[4],stop) if stop else s[4];n=int(round(t1*FPS))-i
        if n<=0: continue
        for j,f in enumerate(src_(s,n)):
            t=i/FPS;fr=raw(s[0],f,t,s,part=="A")
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j>=n-1: last=fr.copy()
            draw(fr,part,t,s[0]);sink(fr);i+=1
        prev=last
if STILL:
    o=[]
    for x in STILL:
        if SH and x>=qE: o.append(endf(x-qE));continue
        part,t=("A",x) if x<AL else ("C",x-AL-IN)
        if part=="C" and t>=END: o.append(EC);continue
        s=[s for s in(SA if part=="A" else SC) if s[3]<=t<s[4]][0];f=list(src_(s,1,t-s[3]))[0];fr=raw(s[0],f,t,s,part=="A");draw(fr,part,t,s[0]);o.append(fr)
    r=[cv2.resize(x,(W//3,H//3),interpolation=cv2.INTER_AREA) for x in o];n=6 if V else 4
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st{MODE}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));sys.exit()
if SH: TOT=qE+EL
M=np.zeros((int(TOT*SR)+SR,2),np.float32);X=sfx();t_=np.arange(int(1.1*SR))/SR;X["boom"]=st2(np.sin(2*np.pi*(48*t_+14*np.exp(-t_*9)))*np.exp(-t_*4)*.42)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL+IN
nat=lambda n,a,b:fade(load(f"raw/{n}.mp4",a,b),.15,.3)
def hookfx():
    put(X["boom"],0);put(nat("324",7.9,9.4),0,.3);put(X["boom"],1.62,.8)
    for a,_,_ in LA[1:]: put(X["whoosh"],a);put(X["boom"],a+.15,.8)
if SH:
    put(vs(0,qE),0);put(vs(8.2,9.5),qE+.1);put(fade(bed(TOT,.05),.1,.3),0);hookfx();put(X["whoosh"],qE);put(X["stamp"],qE+.3,.8);put(X["ding"],qE+1.6,.9);put(X["ding"],qE+2.2,.6)
else:
    put(vs(0,9.45),0);put(load(R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4"),AL);put(vs(B0,59.7),O);put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(X["ding"],O+END+1.2,.6)
    put(fade(bed(AL,.05),.3,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O);hookfx()
    for i,(a,_,_) in enumerate(LC): put(X["whoosh"],O+a);put(X["boom" if i in(1,2,3,8) else "stamp" if i in(9,10,11) else "ding"],O+a+.28,.9)
    put(nat("323",0,4.),O+c["horn"]-1,.22);put(X["whoosh"],O+c["road"]);put(X["stamp"],O+c["road"]+1.1);put(X["boom"],O+c["hit"],1.5);put(X["stamp"],O+c["hit"]);put(X["whoosh"],O+c["ask"],.7)
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix{MODE}.wav"],input=M.tobytes())
out=NAME+"_"+{"916":"9x16","169":"16x9","yt":"10sec_YouTube","ig":"10sec_Instagram"}[MODE]+".mp4"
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
