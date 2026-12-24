# Jafrabad water story, 24 Dec 2026.  k.py 169|916 [still times]  |  k.py sh [any] (three highlight Shorts)
import sys
from jb import *
MODE=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=MODE!="169"
exec(open("lib.txt").read())
T=Theme(V,"જાફરાબાદ, અમરેલી" if V else "જાફરાબાદ, જિલ્લો અમરેલી");W,H=T.W,T.H;C=T.card;fit=fit0
IN=4.3;AL=26.7;V0=26.85;VE=94.76;END=VE-V0+.1;O=AL+IN;TOT=O+END+5.3
c=lambda v:v-V0
STOCK={"bed","pan","tap","sea"}
ST_={k:cv2.imread(f"src/{k}.jpg") for k in list(STOCK)+[f"p{i}" for i in range(1,20)]}
MapScene.PIN=(714,909);ms=MapScene(T)
def P(n,a,b,t0,t1,**k): return dict(k="p",n=n,a=a,b=b,t0=t0,t1=t1,**k)
def Q(n,ss,v,t0,t1): return dict(k="v",n=n,ss=ss,v=v,t0=t0,t1=t1)
# views per photo (cx,cy,zoom): portrait photos / landscape photos, for both shapes
VW={"p1":((.50,.5,1),(.38,.5,1.12)),"p2":((.5,.5,1),(.55,.42,1.15)),"p3":((.55,.5,1),(.57,.5,1.12)),"p4":((.52,.5,1),(.56,.5,1.12)),"p5":((.55,.5,1),(.60,.5,1.12)),"p6":((.5,.5,1),(.5,.42,1.15)),"p7":((.52,.5,1),(.58,.5,1.12)),"p8":((.5,.5,1),(.55,.45,1.15)),
"p9":((.5,.5,1),(.5,.58,1.15)),"p10":((.5,.5,1),(.62,.45,1.15)),"p11":((.5,.5,1),(.45,.4,1.15)),"p12":((.5,.5,1),(.6,.55,1.15)),"p13":((.5,.5,1),(.55,.45,1.15)),"p14":((.5,.5,1),(.5,.45,1.12)),"p15":((.5,.5,1),(.5,.42,1.15)),"p16":((.5,.5,1),(.45,.45,1.15)),"p17":((.5,.5,1),(.4,.45,1.12)),"p18":((.5,.5,1),(.6,.3,1.2)),"p19":((.5,.5,1),(.55,.45,1.15)),
"bed":((.5,.5,1),(.55,.5,1.12)),"pan":((.45,.5,1),(.6,.5,1.12)),"tap":((.5,.5,1),(.52,.45,1.15)),"sea":((.5,.5,1),(.5,.5,1.15))}
CY={"p1":.5,"p2":.33,"p3":.55,"p4":.6,"p5":.6,"p6":.38,"p7":.6,"p8":.42,"p9":.62,"p10":.42,"p11":.2,"p12":.55,"p13":.4,"p14":.42,"p15":.42,"p16":.45,"p17":.32,"p18":.24,"p19":.28,"bed":.40,"pan":.55,"tap":.42,"sea":.6}
if V: VW["pan"]=((.60,.5,1),(.66,.5,1.1))
CY["bed"]=.36
def A(n,t0,t1,r=0):
    a,b=VW[n]
    if not V: y=CY[n];a,b=(.5,y+.05,1.0),(.5,y-.03,1.06)
    return P(n,*((b,a) if r else (a,b)),t0,t1)
SA=[A("tap",0,2.0),A("sea",2.0,3.25),A("p2",3.25,5.6),A("p12",5.6,7.0),A("p19",7.0,8.2),A("tap",8.2,10.7,1),A("sea",10.7,12.0,1),A("bed",12.0,14.0),A("pan",14.0,16.35),A("p7",16.35,17.6),A("p15",17.6,18.6),A("p16",18.6,19.45),A("bed",19.45,21.3,1),A("tap",21.3,24.1),A("p18",24.1,25.25),A("p11",25.25,AL)]
SC=[dict(k="m",t0=0,t1=c(28.75)),A("p6",c(28.75),c(31.4)),A("pan",c(31.4),c(33.05)),A("bed",c(33.05),c(36.4)),A("tap",c(36.4),c(40.15)),A("p13",c(40.15),c(43.4)),A("p8",c(43.4),c(45.9)),Q("v2",.3,(.55,.45,1.0),c(45.9),c(47.7)),A("p19",c(47.7),c(49.4)),A("p2",c(49.4),c(50.75)),A("p18",c(50.75),c(52.7)),A("p12",c(52.7),c(54.4)),
A("p9",c(54.4),c(56.5)),A("p15",c(56.5),c(58.5)),A("p3",c(58.5),c(60.0)),A("p5",c(60.0),c(61.5)),A("p10",c(61.5),c(63.5)),A("p16",c(63.5),c(65.4)),A("p11",c(65.4),c(66.9),1),A("p4",c(66.9),c(68.4)),A("p14",c(68.4),c(70.5)),A("tap",c(70.5),c(72.6)),A("p7",c(72.6),c(73.95)),A("p10",c(73.95),c(76.9),1),
A("p13",c(76.9),c(79.0),1),A("p15",c(79.0),c(82.0),1),A("p8",c(82.0),c(83.75),1),A("p16",c(83.75),c(85.9),1),A("p1",c(85.9),c(88.8)),A("pan",c(88.8),c(91.4),1),A("p17",c(91.4),c(92.35)),A("p9",c(92.35),END,1)]
LA=[(0,2.05,C("15 દિવસે પાણી!",[("એ પણ ",0),("એક જ વાર",1)])),(2.25,5.55,C("દરિયાકાંઠાની વાત!",[("રણ નહીં, આ છે ",0),("જાફરાબાદ",1)])),(5.75,8.15,C("રસ્તા ખોદાયા!",[("ખર્ચ ",0),("પણ થયો",1)])),(8.35,10.65,C("પાણી કે હવા?",[("નળમાં ",0),("શું આવશે?",1)])),
(10.85,13.95,C("ઘરમાં ખાલી ડોલ!",[("સામે ",0),("આખો દરિયો",1)])),(14.12,16.3,C("15-15 દિવસની રાહ!",[("માત્ર ",0),("પાણી માટે",1)])),(16.5,18.55,C("કાયમી ઉકેલ!",[("હવે ",0),("પાલિકા કહે છે",1)])),(18.7,19.45,C("સાચે?",[("કાયમી ",0),("ઉકેલ?",1)])),
(19.58,21.3,C("માંડ બે વાર પાણી!",[("આખા ",0),("મહિનામાં",1)])),(21.42,24.1,C("વર્ષોથી ટીપુંય નહીં!",[("અમુક ",0),("વિસ્તારમાં તો",1)])),(24.25,25.2,C("શું બદલાયું?",[("તો ",0),("હવે",1)])),(25.35,AL+1,C("જુઓ પૂરો અહેવાલ",[("હવે ",0),("ભારત સેતુ પર",1)]))]
def L(a,b,h,g,r): return (c(a),c(b),C(h,[(g+" ",0),(r,1)]))
LC=[(.25,c(28.7),C("જાફરાબાદ",[("જિલ્લો ",0),("અમરેલી",1)])),L(28.95,31.35,"પાણી ક્યારે આવતું?","પીપળીકાંઠા સહિતના","વિસ્તારોમાં"),L(36.6,40.1,"વારો ક્યારે આવશે?","કેલેન્ડર તારીખ માટે નહીં,","પાણી માટે!"),L(40.35,43.35,"અઘોર વાડી","હાઈસ્કૂલ પાછળનો વાડી વિસ્તાર","અને"),L(43.5,45.85,"પાણી જ નહોતું!","ત્યાં તો","વર્ષોથી"),
L(46.05,47.65,"જેસીબી ગર્જ્યાં!","અને","આખરે"),L(47.82,50.7,"રવિનાબેન બારૈયા","પ્રમુખ,","જાફરાબાદ નગરપાલિકા"),L(50.95,54.35,"પ્રફુલભાઈ બારૈયા","પ્રમુખ પ્રતિનિધિ,","જાફરાબાદ નગરપાલિકા"),L(54.55,58.4,"1.35 કરોડનો ખર્ચ","પીપળીકાંઠામાં","નવી પાઇપલાઇન"),L(58.6,61.45,"લાઇનનું સમારકામ","રાજુલા-ધાતરવડીની","જૂની લાઇન"),
L(70.7,72.55,"પાણી કે હવા?","તો નળમાં","શું આવશે?"),L(72.75,73.95,"પાલિકાનો દાવો!","હવે","શું કહે છે?"),L(74.05,76.85,"નિયમિત પાણી મળશે!","પાલિકાનો દાવો:","પૂરતા પ્રેશરથી"),L(77.05,81.95,"પાણી પહોંચી ગયું!","વાડી વિસ્તાર, અઘોર વાડી:","પાલિકાનો દાવો"),L(82.15,83.7,"રહીશોમાં આનંદ","પાલિકાની","કામગીરીથી"),
L(83.95,86.75,"પાઇપ નવી, વાલ્વ નવા!","પણ","યાદ રહે..."),L(86.85,88.75,"બહાનાં નહીં ચાલે!","હવે","જૂનાં"),L(88.95,91.3,"કેટલા દિવસે પાણી?","તમારા","વિસ્તારમાં"),(c(91.5),END+1,C("કોમેન્ટમાં લખજો",[("વિસ્તારનું ",0),("નામ સાથે",1)]))]
def drop(d,x,y,r,col):
    d.polygon([(x,y-r*1.45),(x+r*.82,y-r*.1),(x-r*.82,y-r*.1)],fill=col);d.ellipse((x-r,y-r*.75,x+r,y+r*1.05),fill=col)
def cal(title,hot,sub):
    cols=10;w,cell,rh,hh=(980,94,132,118) if V else (1240,120,72,86);h=hh+rh*3+(86 if V else 62);im,d,p=base(w,h)
    d.rounded_rectangle((p,p,p+w,p+hh+18),22,fill=RED);d.rectangle((p,p+hh,p+w,p+hh+18),fill="white");f=F(66 if V else 52)
    while tl(title,f)>w-60: f=F(f.size-2)
    d.text((p+w/2,p+hh/2+3),title,font=f,fill="white",anchor="mm");x0=p+(w-cols*cell)/2
    for i in range(30):
        x=x0+(i%cols+.5)*cell;y=p+hh+10+(i//cols+.5)*rh;on=(i+1) in hot
        d.rounded_rectangle((x-cell/2+5,y-rh/2+5,x+cell/2-5,y+rh/2-5),10,fill=(222,238,252) if on else (240,240,243))
        if on:
            if V: drop(d,x,y-22,20,(28,110,200));d.text((x,y+38),str(i+1),font=F(38),fill=RED,anchor="mm")
            else: drop(d,x-24,y,17,(28,110,200));d.text((x+22,y+3),str(i+1),font=F(38),fill=RED,anchor="mm")
        else: d.text((x,y+3),str(i+1),font=F(36 if V else 32,0),fill=(150,152,160),anchor="mm")
    d.text((p+w/2,p+h-(42 if V else 30)),sub,font=F(46 if V else 38,0),fill=GR,anchor="mm");return im
def grid(title,items):
    out=[];cols=1 if V else 2;w=980 if V else 1300;hh=120 if V else 86;rh=92 if V else 76;n=len(items);rows=-(-n//cols);h=hh+rh*rows+22
    for k in range(n+1):
        im,d,p=base(w,h);d.rounded_rectangle((p,p,p+w,p+hh+18),22,fill=RED);d.rectangle((p,p+hh,p+w,p+hh+18),fill="white");d.text((p+w/2,p+hh/2+3),title,font=F(62 if V else 50),fill="white",anchor="mm")
        for i,a in enumerate(items):
            x=p+34+(i%cols)*(w/cols);y=p+hh+10+(i//cols+.5)*rh;on=i<k;hot=i==k-1
            if hot: d.rounded_rectangle((x-20,y-rh/2+4,x+w/cols-48,y+rh/2-4),12,fill=(253,238,239))
            r=27 if V else 23;d.ellipse((x,y-r,x+2*r,y+r),fill=(22,130,70) if on else (214,215,220))
            if on: d.line([(x+r*.5,y),(x+r*.9,y+r*.45),(x+r*1.55,y-r*.45)],fill="white",width=7,joint="curve")
            d.text((x+2*r+24,y+4),a,font=F(54 if V else 44),fill=(RED if hot else DK) if on else (190,191,198),anchor="lm")
        out.append(im)
    return out
ST=[States(T,[cal("પીપળીકાંઠા સહિતના વિસ્તાર",(),"મહિનાના 30 દિવસ"),cal("પીપળીકાંઠા સહિતના વિસ્તાર",(15,30),"15 દિવસે એક વાર પાણી"),cal("ગાયત્રી વિસ્તાર",(),"થોડો નસીબદાર!"),cal("ગાયત્રી વિસ્તાર",(10,20,30),"10 દિવસે એક વાર પાણી")],[c(31.5),c(32.1),c(33.2),c(35.35)],c(36.5)),
States(T,grid("લાઇન રિપેરિંગ + નવા વાલ્વ",["નવી બજારથી કામનાથ મંદિર","ગાયત્રી વિસ્તાર","સાંઈનાથ સોસાયટી","વૃંદાવન સોસાયટી","શિક્ષક સોસાયટી","રામ રહીમ સોસાયટી"]),[c(61.55),c(61.95),c(63.6),c(64.8),c(65.45),c(66.05),c(66.95)],c(70.55))]
CH=chip("પ્રતીકાત્મક ફોટો");RP=reporter();RT=c(92.4)
VC={}
def raw(s,t,mute):
    if s["k"]=="m": return ms.frame(t,s["t0"],s["t1"])
    if s["k"]=="v":
        key=(s["n"],s["t0"])
        if key not in VC: VC[key]=[f for f in frames(f"raw/{s['n']}.mp4",s["ss"],int((s["t1"]-s["t0"])*30)+3)]
        return fit(VC[key][min(len(VC[key])-1,int((t-s["t0"])*30))],s["v"],mute)
    u=min(1,max(0,(t-s["t0"])/(s["t1"]-s["t0"])));return fit(ST_[s["n"]],[a+(b-a)*u for a,b in zip(s["a"],s["b"])],mute)
def draw(fr,part,t,s):
    T.blit(fr,T.ov,0,0);G=t if part=="A" else O+t
    if s["k"]!="m": T.watermark(fr,G)
    if s.get("n") in STOCK: T.blit(fr,CH,40,220 if V else 40)
    T.cards(fr,LA if part=="A" else LC,t)
    if part=="C":
        for q in ST: q.draw(fr,t)
        if t>=RT: i=ease((t-RT)/.4);T.blit(fr,RP,16-(1-i)*700,200 if V else 24,i)
def at(S,t): return [q for q in S if q["t0"]<=t+1e-6<q["t1"]+(1 if q is S[-1] else 0)][0]
def play(S,part,sink,n):
    prev=cur=None;j=0
    for i in range(n):
        t=i/FPS;s=at(S,t)
        if s is not cur: prev=last if cur is not None else None;cur=s;j=0
        fr=raw(s,t,part=="A" and t<10.7)
        if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
        last=fr.copy();j+=1;draw(fr,part,t,s);sink(fr)
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
S=sfx();t_=np.arange(int(.35*SR))/SR;S["drip"]=st2(np.sin(2*np.pi*(700*t_+2600*t_**2))*np.exp(-t_*17)*.30)
t_=np.arange(int(1.1*SR))/SR;S["boom"]=st2(np.sin(2*np.pi*(48*t_+14*np.exp(-t_*9)))*np.exp(-t_*4)*.42)
class Mix:
    def __init__(s,TT): s.T=TT;s.M=np.zeros((int(TT*SR)+SR,2),np.float32)
    def put(s,x,t,g=1): i=int(t*SR);x=x[:max(0,len(s.M)-i)];s.M[i:i+len(x)]+=x*g
    def out(s,f): subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f],input=s.M[:int(s.T*SR)].tobytes())
vo=load("voice0.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
def enc(out,wav,crf="20",rate="5M"): return subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",wav,"-c:v","libx264","-preset","veryfast","-crf",crf,"-maxrate",rate,"-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
def sheet(o,name,n):
    r=[cv2.resize(x,(W//(3 if V else 4),H//(3 if V else 4)),interpolation=cv2.INTER_AREA) for x in o]
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(name,np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]))
BOOM_A=(8.35,10.85,18.7,21.42)
if MODE!="sh":
    EC=endcard()
    if STILL:
        o=[]
        for x in STILL:
            part,t=("A",x) if x<AL else ("C",x-O)
            if t>=END: o.append(EC);continue
            s=at(SA if part=="A" else SC,t);fr=raw(s,t,part=="A" and t<10.7);draw(fr,part,t,s);o.append(fr)
        sheet(o,f"/home/claude/w/st{MODE}.jpg",8 if V else 4);sys.exit()
    RI=R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4";X=Mix(TOT);put=X.put
    put(vs(0,AL-.05),0);put(load(RI),AL);put(vs(V0,VE),O);put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    put(fade(bed(AL,.05),.05,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O);put(S["boom"],0,1)
    for x in(.35,1.2,8.6,9.6,21.6,22.7): put(S["drip"],x,.8)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["boom" if a in BOOM_A else "ding"],a+.2,.9)
    jc=load("raw/v2.mp4",.3,2.3,"highpass=f=60,loudnorm=I=-24");put(fade(jc,.1,.4),O+c(45.9),.8)
    for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a);put(S["boom" if i in(4,5,8,10,16) else "ding"],O+a+.25,.8)
    for q in ST:
        put(S["whoosh"],O+q.times[0])
        for x in q.times[1:]: put(S["ding"],O+x,.7)
    for x in(c(32.1),c(35.35),c(36.8),c(70.9),c(71.7)): put(S["drip"],O+x)
    put(S["whoosh"],O+RT,.7);X.out(f"mix{MODE}.wav");out="BharatSetu_Jafrabad_Pani_"+{"916":"9x16","169":"16x9"}[MODE]+".mp4";e=enc("tmp_"+out,f"mix{MODE}.wav");w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w,int(round(AL*30)));e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",RI,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w,int(round(END*30)))
    for _ in range(159): w(EC)
    e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
