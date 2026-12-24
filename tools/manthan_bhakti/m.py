import sys
from jb import *
MODE=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=MODE!="169"
exec(open("lib.txt").read())
T=Theme(V,"રાજકોટ");W,H=T.W,T.H;C=T.card;fit=fit0
IN=4.3;AL=19.3;V0=19.36;CUT=74.62;GAP=5.4;VE=107.3;END=VE-V0+GAP+GAP;O=AL+IN;TOT=O+END+5.3
c=lambda v:v-V0+(GAP if v>CUT else 0)
SG=(CUT-V0,CUT-V0+GAP);SE=(VE-V0+GAP,END)
PF="પ્રતીકાત્મક ફોટો"
ST_={k:cv2.imread(f"src/{k}.jpg") for k in "hands ring rice mehn chair2 chair5 court8 court2 lady night gavel pol phone".split()};PH=set(ST_)
def comp(col0,col1,mix):
    k=1.4;w,h=int(W*k),int(H*k);ph=cv2.imread("couple.jpg");b=cv2.resize(ph[:int(1172*h/w)] if not V else ph[:, 200:200+int(1352*w/h)],(w//8,h//8));b=cv2.resize(cv2.GaussianBlur(b,(0,0),9),(w,h),interpolation=cv2.INTER_CUBIC)
    g=np.linspace(0,1,h)[:,None,None];G=(np.array(col0)*(1-g)+np.array(col1)*g)*np.ones((1,w,1));b=cv2.addWeighted(b,1-mix,G.astype(np.uint8),mix,0)
    q=cv2.imread("couple_cut.png",-1);cw=int(w*1.0) if V else int(h*.98*1172/1352);ch=int(cw*1352/1172);q=cv2.resize(q,(cw,ch),interpolation=cv2.INTER_CUBIC);x=(w-cw)//2 if V else int(w*.5-cw/2);y=int(h*.225) if V else h-ch
    a=q[...,3].astype(np.float32)/255
    if V: a*=np.clip((ch-np.arange(ch))/(ch*.16),0,1)[:,None].astype(np.float32)
    else: xx=np.arange(cw)/cw;a*=(np.clip(xx/.09,0,1)*np.clip((1-xx)/.045,0,1)).astype(np.float32)[None]
    gl=np.zeros((h,w),np.float32);gl[y:y+ch,x:x+cw]=a;gl=cv2.resize(cv2.GaussianBlur(cv2.resize(gl,(w//4,h//4)),(0,0),9),(w,h))[...,None]*.75;b=(b*(1-gl)+255*gl).astype(np.uint8)
    a=a[...,None];r=b[y:y+ch,x:x+cw];r[:]=(r*(1-a)+q[...,:3]*a).astype(np.uint8);return b
ST_["cw"]=comp((120,190,250),(60,90,200),.55);ST_["cr"]=comp((30,20,60),(20,10,140),.72);ST_["cl"]=comp((190,150,255),(110,60,220),.62)
def P(n,a,b,t0,t1): return dict(k="p",n=n,a=a,b=b,t0=t0,t1=t1)
FU=(.5,.5,1.0)
BO=((.5,.5,1.0),(.5,.46,1.1))
GI=((.36,.50,1.3),(.34,.48,1.5)) if V else ((.42,.55,1.25),(.41,.55,1.5))
BY=((.66,.42,1.3),(.68,.40,1.5)) if V else ((.57,.45,1.25),(.58,.42,1.5))
SA=[P("cw",*BO,0,2.2),P("cr",*GI,2.2,4.3),P("cr",BO[1],BO[0],4.3,5.3),P("hands",(.45,.5,1.0),(.55,.52,1.2),5.3,6.75),P("chair5",(.4,.5,1.0),(.6,.5,1.2),6.75,9.25),P("rice",(.5,.5,1.0),(.5,.5,1.25),9.25,10.15),P("cw",BO[1],BO[0],10.15,11.05),P("chair2",FU,(.5,.45,1.25),11.05,13.05),P("court8",FU,(.5,.5,1.35),13.05,14.75),P("cr",*GI,14.75,17.8),P("cl",*BO,17.8,AL)]
def SCN(k,t0,t1,**a): return dict(k=k,t0=t0,t1=t1,**a)
JU,RA,AH=(523,764),(594,586),(952,408)
SC=[SCN("m",0,c(23.3)),P("hands",(.6,.5,1.2),(.45,.5,1.0),c(23.3),c(25.4)),P("cw",*BO,c(25.4),c(28.45)),SCN("r",c(28.45),c(30.2),a=RA,b=JU,la="રાજકોટ",lb="જૂનાગઢ",z=2.4),P("phone",(.66,.5,1.0),(.66,.5,1.5),c(30.2),c(32.3)),P("cl",*BO,c(32.3),c(34.35)),P("rice",(.5,.6,1.3),(.5,.5,1.0),c(34.35),c(36.8)),
P("pol",(.5,.3,1.0),(.5,.25,1.25),c(36.8),c(39.05)),SCN("m",c(39.05)-1.4,c(41.4),v0=c(39.05)),P("cr",*BY,c(41.4),c(45.5)),P("mehn",(.5,.6,1.0),(.5,.7,1.35),c(45.5),c(49.1)),P("cr",BO[1],BO[0],c(49.1),c(50.4)),P("cr",*GI,c(50.4),c(55.6)),
P("chair5",(.6,.5,1.2),(.4,.5,1.0),c(55.6),c(57.4)),P("ring",(.45,.5,1.0),(.5,.45,1.25),c(57.4),c(59.1)),P("mehn",(.5,.75,1.4),(.5,.55,1.1),c(59.1),c(61.05)),P("chair2",(.5,.45,1.25),FU,c(61.05),c(63.2)),P("cw",*BO,c(63.2),c(65.2)),
SCN("r",c(65.2),c(67.55),a=RA,b=AH,la="રાજકોટ",lb="હાઈકોર્ટ, અમદાવાદ",z=1.3),P("court8",(.5,.5,1.35),FU,c(67.55),c(69.2)),P("court2",(.4,.5,1.0),(.6,.5,1.15),c(69.2),c(71.15)),P("cl",*GI,c(71.15),c(72.45)),P("cl",*BO,c(72.45),SG[0]),P("cl",BO[1],(.5,.47,1.22),SG[0],SG[1]),
P("gavel",(.55,.4,1.0),(.6,.4,1.3),SG[1],c(76)),P("pol",(.5,.25,1.3),(.5,.32,1.0),c(76),c(80.9)),P("lady",(.55,.45,1.0),(.6,.4,1.2),c(80.9),c(83.1)),P("gavel",(.6,.4,1.3),(.55,.42,1.0),c(83.1),c(90)),P("pol",(.5,.25,1.0),(.5,.2,1.4),c(90),c(92.95)),P("pol",(.5,.7,1.5),(.5,.6,1.2),c(92.95),c(94.95)),P("court2",(.5,.5,1.1),FU,c(94.95),c(96.75)),
P("hands",(.5,.5,1.0),(.55,.52,1.3),c(96.75),c(103.55)),P("cw",*BO,c(103.55),SE[0]),P("cl",*BO,*SE)]
LA=[(0,2.15,C("મરજીથી લગ્ન!",[("પહેલાં ",0),("કહ્યું",1)])),(2.25,4.25,C("ધમકી આપી હતી!",[("પછી ",0),("કહ્યું",1)])),(4.32,5.25,C("સાચું શું?",[("મરજી કે ",0),("ધમકી?",1)])),(5.35,6.7,C("લગ્ન બે જણનાં",[("પણ ",0),("નિર્ણય કોનો?",1)])),(6.8,9.2,C("આખું ગામ મેદાનમાં!",[("નિર્ણય લેવા ",0),("લાઈન લાગી",1)])),(9.3,10.1,C("લગ્ન થયાં",[("કોર્ટ ",0),("મેરેજ",1)])),(10.2,11.0,C("વિડિયો આવ્યો",[("સોશિયલ મીડિયા ",0),("પર",1)])),(11.1,13.0,C("છૂટાછેડાની વાતો!",[("આટલી ",0),("જલદી?",1)])),(13.15,14.7,C("હાઈકોર્ટ",[("બંધ ",0),("બારણે",1)])),(14.85,17.75,C("ભક્તિએ શું કહ્યું?",[("આખી ",0),("બાજી પલટાઈ!",1)])),(17.85,AL+1,C("જુઓ પૂરો અહેવાલ",[("હવે ",0),("ભારત સેતુ પર",1)]))]
def L(a,b,h,g,r): return (a if a<0 else c(a),c(b),C(h,[(g+" ",0),(r,1)]))
LC=[(.5,c(23.2),C("સિરિયલ પણ પાણી ભરે!",[("રાજકોટની ",0),("પ્રેમકહાની",1)])),L(23.4,25.3,"2 ડિસેમ્બર","પ્રેમકહાનીનો","પહેલો એપિસોડ"),L(25.5,28.4,"મંથન + ભક્તિ","મંથન થોરિયા અને","ભક્તિ રૈયાણી"),L(28.55,30.15,"કોર્ટ મેરેજ","જૂનાગઢમાં","થયાં લગ્ન"),L(30.35,32.2,"વિડિયો મૂક્યો","લગ્નનું સર્ટિફિકેટ","બતાવ્યું"),L(32.4,34.25,"મરજીથી કર્યાં છે!","બંનેનો","દાવો"),
L(36.95,39.0,"નિવેદન આપ્યું","પોલીસ સ્ટેશનમાં","બંને પહોંચ્યાં"),L(39.15,41.35,"કાર રોકાઈ!","પારેવડી ચોક","પાસે"),L(41.5,43.5,"મારામારી થઈ!","મંથનનો","આક્ષેપ"),L(43.6,45.45,"પત્નીને ઉઠાવી ગયા!","મંથનનો","આક્ષેપ"),L(45.65,48.95,"આવી વિદાય?","જાનૈયા જોયા હતા, આ","પહેલી વાર!"),
L(50.5,51.85,"નવો વિડિયો!","હવે ભક્તિ","કંઈક બીજું કહે છે"),L(51.95,53.85,"2 મહિના ધમકી!","વિડિયોમાં ભક્તિનો","આક્ષેપ"),L(53.95,55.5,"મા-બાપ સાથે રહેવું છે","ભક્તિએ વિડિયોમાં","કહ્યું"),L(55.7,57.3,"આગેવાનો બેઠા","સમાજની","મીટિંગ શરૂ"),L(57.45,59.05,"છૂટાછેડાની વાતો!","લગ્ન પછી","થોડા જ દિવસમાં"),L(59.2,61.0,"મહેંદી સુકાઈ નહોતી","અને","ત્યાં જ..."),L(61.15,63.1,"ખુરશીઓ ગોઠવાઈ!","સમાધાનની","તૈયારી"),
L(65.35,67.5,"મામલો હાઈકોર્ટમાં","મંથનના પરિવારની","અરજી"),L(67.65,69.15,"બંધ બારણે સુનાવણી","ગુજરાત","હાઈકોર્ટ"),L(69.3,71.05,"ન ટોળું, ન આગેવાનો!","હવે બોલશે","માત્ર ભક્તિ"),L(71.25,72.4,"ભક્તિએ કહી દીધું...","હાઈકોર્ટ","સમક્ષ"),(c(72.5),SG[0]+.05,C("મંથન સાથે જ!",[("મારે ",0),("મંથન સાથે જ રહેવું છે",1)])),
(SG[0]+.15,SG[0]+2.7,C("હાથ તારો ઝાલ્યો છે",[("ગીત: ",1),("ભારત સેતુની રજૂઆત",0)])),(SG[0]+2.8,SG[1]-.05,C("હવે છોડું નહીં",[("ગીત: ",1),("ભારત સેતુની રજૂઆત",0)])),(SG[1]+.05,c(75.95),C("ગંભીર આક્ષેપ!",[("ભક્તિએ કોર્ટમાં ",0),("શું કહ્યું?",1)])),
L(76.1,78.35,"દબાણ કોનું?","માતા-પિતા અને એક","પોલીસ અધિકારી"),L(78.45,80.85,"મરજી વિરુદ્ધ નિવેદન!","દબાણ કરાયાનો","આક્ષેપ"),L(81.0,83.0,"સાબિત થવાના બાકી","આ તમામ","આક્ષેપ છે"),L(90.1,92.9,"દબાણનો આક્ષેપ","જે ખાતાના","અધિકારી સામે"),L(93.05,94.9,"એ જ કરશે રક્ષણ!","હવે જવાબદારી","એ જ ખાતાની"),L(103.65,107.3,"કોમેન્ટમાં લખજો","તમે","શું કહો છો?"),
(SE[0]+.1,SE[0]+2.7,C("દુનિયા ભલે રોકે",[("ગીત: ",1),("ભારત સેતુની રજૂઆત",0)])),(SE[0]+2.8,END+1,C("વચન તોડું નહીં",[("ગીત: ",1),("ભારત સેતુની રજૂઆત",0)]))]
def stamp(t,sub):
    f=F(170 if V else 140);w=int(max(tl(t,f),tl(sub,F(60 if V else 50))))+110;h=int(f.size*2.1);im=Image.new("RGBA",(w+60,h+60));d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),24,fill=(255,255,255,245),outline=RED,width=14);d.rounded_rectangle((52,52,8+w,8+h),14,outline=RED,width=4);d.text((30+w/2,30+h*.39),t,font=f,fill=RED,anchor="mm");d.text((30+w/2,30+h*.79),sub,font=F(60 if V else 50),fill=DK,anchor="mm");return np.array(im.rotate(4,Image.BICUBIC,expand=True))
STP=[(c(34.5),c(36.75),stamp("ટ્વિસ્ટ 1","અસલી ડ્રામા શરૂ!")),(c(49.2),c(50.38),stamp("ટ્વિસ્ટ 2","ધડાકો!")),(c(63.3),c(65.15),stamp("ટ્વિસ્ટ 3","પિક્ચર હજી બાકી છે!")),(c(95.0),c(96.7),stamp("વાહ રે સિસ્ટમ!","વાહ!"))]
def stamps(fr,t):
    for a,b,im in STP:
        if a<=t<b:
            u=min(1,(t-a)/.18);k=1+.9*(1-u)**2
            q=im if u>=1 else cv2.resize(im,None,fx=k,fy=k)
            T.blit(fr,q,(W*.5 if V else W*.24)-q.shape[1]/2,(H*.70 if V else H*.60)-q.shape[0]/2,u)
T1=[c(83.15),c(83.5),c(85.5),c(88.3)];T2=[c(97.75),c(100.3),c(101.3),c(102.5)]
ST=[rowst("હાઈકોર્ટનો આદેશ",[("✅","સાથે રહેવાની મંજૂરી","ભક્તિની ઇચ્છા મુજબ"),("👮","પોલીસ રક્ષણ આપો","બંનેની સુરક્ષા માટે"),("🚫","હેરાન ન કરો!","પોલીસને સ્પષ્ટ સૂચના")],"મીડિયા અહેવાલો મુજબ, ગુજરાત હાઈકોર્ટ",T1,c(89.95)),rowst("નિર્ણય કોનો?",[("👧","દીકરીનો?","પોતાની જિંદગી, પોતાનો નિર્ણય"),("👪","પરિવારનો?","ઘરના વડીલો નક્કી કરે"),("🪑","સમાજની મીટિંગનો?","ખુરશીઓ તૈયાર જ છે")],"તમે શું કહો છો?",T2,c(103.5))]
RP=reporter();RT=c(104.7);CH=chip(PF);MapScene.PIN=RA;ms=MapScene(T)
HE=np.array(emoji("❤️",90 if V else 70))
def lab(t,hot):
    f=F(54 if V else 48,0);w=int(tl(t,f))+44;h=86 if V else 76;im=shadowed(w,h,16,14,110,7);d=ImageDraw.Draw(im);d.rounded_rectangle((16,16,16+w,16+h),14,fill=RED if hot else "white");d.text((16+w/2,16+h/2+3),t,font=f,fill="white" if hot else DK,anchor="mm");return np.array(im)
LB={t:lab(t,h) for t,h in(("રાજકોટ",0),("જૂનાગઢ",1),("હાઈકોર્ટ, અમદાવાદ",1))};CAR=np.array(emoji("🚗",96 if V else 84))
def route(s,t):
    D=s["t1"]-s["t0"];K,Pd=ms.K,ms.P;A,B=[np.array((Pd+K*q[0],Pd+K*q[1]),float) for q in(s["a"],s["b"])];m=(A+B)/2;k=s["z"]*(.62 if V else .42)*(1.05 if V else 1)*(1+.05*t/D);ax,ay=(W*.5,H*.40) if V else (W*.5,H*.33)
    fr=cv2.warpAffine(ms.map,np.float32([[k,0,ax-m[0]*k],[0,k,ay-m[1]*k]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(250,249,248))
    g=lambda q:np.array((ax+(q[0]-m[0])*k,ay+(q[1]-m[1])*k));a,b=g(A),g(B);n=np.array((60.,-40.));bz=lambda u:(1-u)**2*a+2*u*(1-u)*((a+b)/2+n)+u*u*b
    u=min(1,max(0,(t-.2)/(D*.65)));u=u*u*(3-2*u)
    for i in range(22):
        if i/22<u: x0,x1=bz(i/22),bz(min(u,(i+.58)/22));cv2.line(fr,tuple(int(z) for z in x0),tuple(int(z) for z in x1),(28,14,178),13,cv2.LINE_AA)
    for q,z in((a,1),(b,ease((u-.85)/.15))):
        if z>0: cv2.circle(fr,(int(q[0]),int(q[1])),int(20*z),(28,14,178),-1,cv2.LINE_AA);cv2.circle(fr,(int(q[0]),int(q[1])),int(9*z),(255,255,255),-1,cv2.LINE_AA)
    l1,l2=LB[s["la"]],LB[s["lb"]];up=b[1]<a[1]
    T.blit(fr,l1,a[0]-l1.shape[1]/2,a[1]+(26 if up else -26-l1.shape[0]),1);T.blit(fr,l2,b[0]-l2.shape[1]/2,b[1]+(-26-l2.shape[0] if up else 26),ease((u-.7)/.25))
    q=bz(u);T.blit(fr,CAR,q[0]-CAR.shape[1]/2,q[1]-CAR.shape[0]-8,1 if u<.93 else 0);return fr
def raw(s,t,mute):
    if s["k"]=="m": return ms.frame(t,s["t0"],s["t1"])
    if s["k"]=="r": return route(s,t-s["t0"])
    u=min(1,(t-s["t0"])/(s["t1"]-s["t0"]));u=1-(1-u)**1.5;v=[a+(b-a)*u for a,b in zip(s["a"],s["b"])];fr=fit(ST_[s["n"]],v,mute and s["n"] in PH)
    if t-s["t0"]<.12 and s["n"]=="cr": fr=cv2.convertScaleAbs(fr,alpha=1,beta=90*(1-(t-s["t0"])/.12))
    return fr
def draw(fr,part,t,s,hd=True):
    T.blit(fr,T.ov,0,0);G=t if part=="A" else AL+IN+t
    if s["k"]=="p" and hd: T.watermark(fr,G)
    rp=part=="C" and RT<=t<SE[0]
    if s["k"]=="p" and s["n"] in PH: T.blit(fr,CH,40,220 if V else 40)
    if part=="C":
        for a,b in(SG,SE):
            if a<=t<b:
                for i in range(9):
                    y=((t-a)*.22+i*.37)%1;T.blit(fr,HE,W*((.01+.10*((i*.618)%1)) if i%2 else (.84+.08*((i*.618)%1)))+14*np.sin(t*3+i),(H*.62)*(1-y)+60,.85*min(1,y*6,(1-y)*4)*(1 if not V or i%2 or (H*.62)*(1-y)+60<330 else 0))
    T.cards(fr,LA if part=="A" else LC,t)
    if part=="C":
        for q in ST: q.draw(fr,t)
        stamps(fr,t)
    if rp: i=ease((t-RT)/.4);T.blit(fr,RP,16-(1-i)*700,200 if V else 24,i)
def at(S,t): return [q for q in S if q.get("v0",q["t0"])<=t+1e-6<q["t1"]+(1 if q is S[-1] else 0)][0]
def play(S,part,sink,n):
    prev=None;cur=None;fr=None;j=0
    for i in range(n):
        t=i/FPS;s=at(S,t)
        if s is not cur: prev=last if cur is not None else None;cur=s;j=0
        fr=raw(s,t,part=="A")
        if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
        last=fr.copy();j+=1;draw(fr,part,t,s);sink(fr)
SO=load("song.wav")
def loopbed(D,g):
    i0,i1=int(15.8*SR),int(40.4*SR);x=SO[i0:i1];f=int(1.0*SR);n=int(D*SR);o=np.zeros((n+len(x),2),np.float32);p=0;r=np.linspace(0,1,f)[:,None]
    while p<n: y=x.copy();y[:f]*=r;y[-f:]*=1-r;o[p:p+len(y)]+=y;p+=len(x)-f
    return o[:n]*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
S=sfx();t_=np.arange(int(1.1*SR))/SR;S["boom"]=st2(np.sin(2*np.pi*(48*t_+14*np.exp(-t_*9)))*np.exp(-t_*4)*.42)
r_=np.random.default_rng(3);kn=np.sin(2*np.pi*190*t_)*np.exp(-t_*38)*.6+np.convolve(r_.standard_normal(len(t_)),np.ones(8)/8,"same")*np.exp(-t_*60)*.5;S["gavel"]=st2(kn+np.roll(kn,int(.28*SR))*(t_>.28))
rs=r_.standard_normal(len(t_));S["rise"]=st2(np.convolve(rs,np.ones(12)/12,"same")*(t_/1.1)**3*.35)
class Mix:
    def __init__(s,TT): s.T=TT;s.M=np.zeros((int(TT*SR)+SR,2),np.float32)
    def put(s,x,t,g=1): i=int(t*SR);x=x[:max(0,len(s.M)-i)];s.M[i:i+len(x)]+=x*g
    def out(s,f): subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f],input=s.M[:int(s.T*SR)].tobytes())
vo=load("voice0.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);sg=lambda a,b,x=.15,y=.3:fade(SO[int(a*SR):int(b*SR)],x,y)
def enc(out,wav,crf="20",rate="5M"): return subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",wav,"-c:v","libx264","-preset","veryfast","-crf",crf,"-maxrate",rate,"-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
def sheet(o,name,n):
    r=[cv2.resize(x,(W//(3 if V else 4),H//(3 if V else 4)),interpolation=cv2.INTER_AREA) for x in o]
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(name,np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]))
if MODE!="sh":
    EC=endcard()
    if STILL:
        o=[]
        for x in STILL:
            part,t=("A",x) if x<AL else ("C",x-O)
            if t>=END: o.append(EC);continue
            s=at(SA if part=="A" else SC,t);fr=raw(s,t,part=="A");draw(fr,part,t,s);o.append(fr)
        sheet(o,f"st{MODE}.jpg",7 if V else 4);sys.exit()
    RI=R+f"assets/brand/BharatSetu_RedIntro_{'9x16' if V else '16x9'}.mp4";X=Mix(TOT);put=X.put
    put(vs(0,AL),0);put(load(RI),AL);put(vs(V0,CUT),O);put(vs(CUT,VE),O+SG[1]);put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9)
    put(fade(loopbed(AL,.13),.05,.3),0);put(fade(loopbed(SG[0]+.2,.11),.4,.4),O);put(sg(40.95,46.45),O+SG[0],.8);put(fade(loopbed(SE[0]-SG[1]+.2,.11),.4,.4),O+SG[1]-.1);put(sg(46.2,51.7),O+SE[0],.8);put(sg(51.6,57,.3,1.),O+END,.14)
    put(S["boom"],0,1)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["boom" if a in(2.25,4.32,6.8,11.1,14.85) else "stamp"],a+.15,.9)
    put(S["rise"],16.7);put(S["gavel"],13.15)
    for i,(a,_,_) in enumerate(LC):
        if SG[0]-.1<a<SG[1]-.1 or a>SE[0]: continue
        put(S["whoosh"],O+a);put(S["boom" if i in(7,9,12,15,22,26) else "ding" if i%2 else "stamp"],O+a+.28,.9)
    for a,_,_ in STP: put(S["rise"],O+a-1.0,.8);put(S["boom"],O+a+.1,1.4);put(S["stamp"],O+a+.12,1.5)
    for tt in(T1,T2):
        put(S["whoosh"],O+tt[0])
        for x in tt[1:]: put(S["ding"],O+x,.8)
    put(S["gavel"],O+c(67.6));put(S["gavel"],O+c(83.2));put(S["gavel"],O+c(88.3),.8);put(S["whoosh"],O+RT,.7);put(S["ding"],O+END+1.2,.6)
    X.out(f"mix{MODE}.wav");out="BharatSetu_Rajkot_Manthan_Bhakti_"+{"916":"9x16","169":"16x9"}[MODE]+".mp4";e=enc("tmp_"+out,f"mix{MODE}.wav");w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w,int(round(AL*30)));e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",RI,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w,int(round(END*30)))
    for _ in range(159): w(EC)
    e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
