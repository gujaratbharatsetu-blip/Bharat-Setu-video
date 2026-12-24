src=open("/home/claude/repo/tools/timbi_gauchar/k.py").read()
def cut(a,b): i=src.index(a);return src[i:src.index(b,i)]
fn=cut("def rowcard","DR=[(")+cut("def reporter","RP=reporter()").replace("ભારત સેતુ ન્યૂઝ ડેસ્ક","ઇન્દ્રજીત સાયરીયા")+cut("def chip","CH={")+cut("def endcard","EC=endcard()").replace('if s["k"]=="m": return ms.frame(t,s["t0"],s["t1"])','if s["k"]=="m": return ms.frame(t,s["t0"],s["t1"])\n    if s["k"]=="r": return route(t-s["t0"],s["t1"]-s["t0"])').replace('if s["k"]!="m": T.watermark','if s["k"] not in "mr": T.watermark')
HEAD_=0
head='''import sys
from gfx import *
MODE=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=MODE!="169";T=Theme(V,"સોખડા, રાજકોટ");W,H=T.W,T.H;C=T.card
IN=4.3;AL=8.75;V0=9.27;END=79.5-V0;TOT=AL+IN+END+5.3;O=AL+IN
c=lambda v:v-V0
ST_={k:cv2.imread(f"src/{k}.jpg") for k in "bone jcb bull cows skull face rmc rmcf".split()}
PF="પ્રતીકાત્મક ફોટો";FF="ફાઇલ ફોટો";LAB={k:PF for k in "bone jcb bull cows skull face".split()};LAB.update(rmc=FF,rmcf=FF)
def P(n,a,b,t0,t1): return dict(k="p",n=n,a=a,b=b,t0=t0,t1=t1)
def Q(ss,a,b,t0,t1): return dict(k="v",n="me",ss=ss,a=a,b=b,t0=t0,t1=t1)
MapScene.PIN=(594,586)
FV=(.42,.46,1.12) if V else (.5,.52,1.1)
SA=[P("face",(.55,.55,1.0),(.48,.55,1.3),0,2.05),Q(9.0,(.45,.26,1.1),(.45,.26,1.2),2.05,3.5),Q(16.6,(.35,.28,1.25),(.35,.28,1.35),3.5,4.85),P("bone",(.5,.5,1.7),(.5,.5,1.05),4.85,7.6),Q(26.2,(.55,.52,1.2),(.6,.52,1.3),7.6,AL)]
SC=[dict(k="m",t0=0,t1=c(11.9)),Q(0,(.5,.45,1.0),(.5,.42,1.2),c(11.9),c(14.0)),P("jcb",(.55,.55,1.0),(.62,.58,1.35),c(14.0),c(17.85)),
Q(20,(.5,.45,1.0),(.5,.45,1.12),c(17.85),c(19.2)),Q(9.0,(.45,.26,1.05),(.45,.26,1.15),c(19.2),c(20.6)),Q(5.2,(.58,.48,1.1),(.55,.44,1.2),c(20.6),c(21.85)),Q(14.6,(.45,.32,1.15),(.45,.32,1.2),c(21.85),c(23.65)),
P("bone",(.35,.5,1.5),(.6,.5,1.2),c(23.65),c(26.75)),Q(6.2,(.55,.45,1.2),(.55,.40,1.35),c(26.75),c(28.1)),Q(24.6,(.48,.55,1.1),(.52,.52,1.15),c(28.1),c(29.8)),
dict(k="r",t0=c(29.8),t1=c(34.3)),P("skull",(.5,.52,1.0),(.52,.6,1.35),c(34.3),c(37.4)),Q(23.5,(.45,.54,1.05),(.55,.50,1.2),c(37.4),c(42.95)),
P("rmcf",(.52,.40,1.0),(.52,.30,1.4),c(42.95),c(48.05)),Q(29.8,(.45,.26,1.1),(.55,.24,1.2),c(48.05),c(50.9)),P("rmc",(.50,.25,1.0),(.46,.20,1.2),c(50.9),c(52.75)),
Q(5.0,(.58,.48,1.1),(.55,.42,1.2),c(52.75),c(55.65)),P("rmc",(.48,.22,1.15),(.48,.30,1.0),c(55.65),c(58.95)),P("bone",(.5,.5,1.0),(.5,.5,1.6),c(58.95),c(64.5)),P("cows",(.5,.45,1.0),(.55,.40,1.35),c(64.5),c(68.1)),P("face",(.55,.58,1.0),(.48,.52,1.25),c(68.1),c(70.35)),
P("bull",(.60,.62,1.0),(.58,.66,1.3),c(70.35),c(75.7)),Q(30.0,(.45,.28,1.1),(.5,.28,1.2),c(75.7),END)]
LA=[(0,2.0,C("શાંતિ નહીં!",[("મર્યા પછી પણ ",1),("ગાયને",0)])),(2.1,4.8,C("ખોદી કોણ ગયું?",[("દાટે ",0),("મનપા",1)])),(4.9,7.55,C("ભાવ કેટલો?",[("સાંભળશો તો ",0),("ચોંકી જશો!",1)])),(7.62,AL+1,C("હાડકાંનો વેપાર?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
LC=[(.5,c(11.85),C("સોખડા",[("રાજકોટ ",1),("મહાનગરપાલિકાની સાઇટ",0)])),(c(11.95),c(13.95),C("અહીં દટાય છે",[("મૃત ",0),("ગૌવંશ",1)])),(c(14.15),c(17.8),C("દાટેલું ટકતું નથી?",[("ગંભીર ",0),("આક્ષેપ",1)])),
(c(17.95),c(19.15),C("જુઓ આ દૃશ્યો",[("સોખડા ",1),("સાઇટનો વીડિયો",0)])),(c(19.3),c(20.55),C("જેસીબી",[("મેદાનની ",0),("વચ્ચે",1)])),(c(20.7),c(21.8),C("રિક્ષા",[("બાજુમાં ",0),("ઊભી છે",1)])),(c(21.95),c(23.6),C("ફરતા માણસો",[("વીડિયોમાં ",0),("દેખાય છે",1)])),
(c(23.8),c(26.7),C("હાડકાં બહાર!",[("આરોપ: દાટેલા પશુઓનાં ",0),("હાડકાં કઢાય છે",1)])),(c(26.85),c(28.05),C("કોથળામાં ભર્યાં",[("એવો ",0),("આરોપ",1)])),(c(28.2),c(29.75),C("રિક્ષામાં રવાના",[("એવો ",0),("આરોપ",1)])),
(c(30.0),c(34.2),C("સફર લાંબી છે!",[("રાજકોટથી ",0),("સુરેન્દ્રનગર",1)])),(c(34.4),c(37.35),C("બોનમીલ સુધી?",[("માલ પહોંચતો હોવાની ",0),("આશંકા",1)])),
(c(43.2),c(46.4),C("કમિશનરને જાણ કરાઈ",[("એવો ",0),("આક્ષેપ",1)])),(c(46.5),c(48.0),C("કાર્યવાહી નહીં?",[("એવો ",0),("આક્ષેપ",1)])),(c(48.2),c(50.85),C("જેસીબીનો અવાજ",[("આખા ",0),("મેદાને સાંભળ્યો",1)])),(c(51.0),c(52.7),C("કચેરીએ નહીં?",[("અવાજ ",0),("ક્યાં અટક્યો?",1)])),
(c(52.9),c(55.6),C("વીડિયો વાયરલ!",[("હવે ",0),("તંત્ર જાગ્યું",1)])),(c(59.05),c(60.6),C("હવે સાંભળો ભાવ!",[("જવાબ ",0),("આ રહ્યો",1)])),
(c(64.7),c(68.05),C("જીવતી ગાય રઝળે",[("કોઈ ",0),("ભાવ પૂછતું નથી",1)])),(c(68.25),c(70.25),C("કિલોના ભાવે!",[("મર્યા પછી ",0),("વેચાય",1)])),(c(75.85),END+1,C("કોમેન્ટમાં લખજો",[("તમને ",0),("શું લાગે છે?",1)]))]
'''
mid='''
def rowst(title,rows,foot,times,t1): return States(T,[rowcard(title,rows,foot,980 if V else 1180,180 if V else 150,110 if V else 88,k,130 if V else 108) for k in range(len(rows)+1)],times,t1)
def price(k):
    w,h=(980,470) if V else (1200,330);im,d,p=base(w,h);hh=100 if V else 78;d.rounded_rectangle((p,p,p+w,p+hh+20),22,fill=RED);d.rectangle((p,p+hh,p+w,p+hh+20),fill="white");d.text((p+w/2,p+hh/2+3),"1 કિલો હાડકાંનો ભાવ",font=F(62 if V else 50),fill="white",anchor="mm")
    y=p+hh+(h-hh)*.40;d.text((p+w/2,y),"₹600 થી ₹800" if k else "₹ ?",font=F(150 if V else 128),fill=RED,anchor="mm");d.text((p+w/2,p+h-(52 if V else 36)),"આક્ષેપ મુજબ, સત્તાવાર પુષ્ટિ બાકી",font=F(46 if V else 38,0),fill=GR,anchor="mm");return im
def stamp():
    f=F(120 if V else 104);t="તપાસના આદેશ";w=int(tl(t,f))+110;h=int(f.size*2.35);im=Image.new("RGBA",(w+60,h+60));d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),24,fill=(255,255,255,240),outline=RED,width=12);d.rounded_rectangle((50,50,10+w,10+h),14,outline=RED,width=4);d.text((30+w/2,30+h*.42),t,font=f,fill=RED,anchor="mm");d.text((30+w/2,30+h*.80),"અહેવાલો મુજબ, મનપા તરફથી",font=F(44 if V else 38,0),fill=GR,anchor="mm");return im.rotate(4,Image.BICUBIC,expand=True)
T1=[c(38.0),c(38.3),c(40.95)];T2=[c(70.5),c(71.7),c(73.6)];TP=[c(60.75),c(62.45)];TS=[c(57.2)]
ST=[rowst("રાજકોટનું ટાઇમટેબલ",[("🚌","સિટી બસ","ક્યારેક મળે, ક્યારેક નહીં"),("🛺","હાડકાંની સવારી","એકદમ સમયસર!")],"કટાક્ષ",T1,c(42.9)),rowst("તપાસનું શું થશે?",[("🔍","મૂળ સુધી પહોંચશે?","જવાબદારો સામે આવશે"),("🚜","કે દાટી દેવાશે?","સોખડાની જમીનમાં જ")],"તમે શું કહો છો?",T2,c(75.65)),States(T,[price(0),price(1)],TP,c(64.4)),States(T,[stamp()],TS,c(58.9))]
RP=reporter();RT=c(76.95);CH={t:chip(t) for t in(PF,FF)};ms=MapScene(T)
def lab(t,hot):
    f=F(54 if V else 48,0);w=int(tl(t,f))+44;h=86 if V else 76;im=shadowed(w,h,16,14,110,7);d=ImageDraw.Draw(im);d.rounded_rectangle((16,16,16+w,16+h),14,fill=RED if hot else "white");d.text((16+w/2,16+h/2+3),t,font=f,fill="white" if hot else DK,anchor="mm");return np.array(im)
L1,L2=lab("રાજકોટ",0),lab("સુરેન્દ્રનગર",1);RK=emoji("🛺",96 if V else 84);RK=np.array(RK.transpose(Image.FLIP_LEFT_RIGHT))
def route(t,D):
    K,Pd=ms.K,ms.P;A=np.array((Pd+K*594,Pd+K*586),float);B=np.array((Pd+K*769,Pd+K*488),float);m=(A+B)/2;k=(1.75 if V else 1.9)*(1+.05*t/D);ax,ay=(W*.5,H*.42) if V else (W*.5,H*.36)
    fr=cv2.warpAffine(ms.map,np.float32([[k,0,ax-m[0]*k],[0,k,ay-m[1]*k]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(250,249,248))
    g=lambda q:np.array((ax+(q[0]-m[0])*k,ay+(q[1]-m[1])*k));a,b=g(A),g(B);n=np.array((0,-90.));bz=lambda u:(1-u)**2*a+2*u*(1-u)*((a+b)/2+n*1.6)+u*u*b
    u=min(1,max(0,(t-.6)/2.7));u=u*u*(3-2*u)
    for i in range(26):
        if i/26<u: x0,x1=bz(i/26),bz(min(u,(i+.58)/26));cv2.line(fr,tuple(int(z) for z in x0),tuple(int(z) for z in x1),(28,14,178),13,cv2.LINE_AA)
    for q,s in((a,1),(b,ease((u-.9)/.1))):
        if s>0: cv2.circle(fr,(int(q[0]),int(q[1])),int(20*s),(28,14,178),-1,cv2.LINE_AA);cv2.circle(fr,(int(q[0]),int(q[1])),int(9*s),(255,255,255),-1,cv2.LINE_AA)
    T.blit(fr,L1,a[0]-L1.shape[1]/2,a[1]+26,ease(t/.3));T.blit(fr,L2,b[0]-L2.shape[1]/2,b[1]+26,ease((u-.85)/.15))
    q=bz(u);T.blit(fr,RK,q[0]-RK.shape[1]/2,q[1]-RK.shape[0]-8,1);return fr
'''
sh=open("/home/claude/repo/tools/timbi_gauchar/short.py").read();sh=sh[sh.index("SH=True;"):].split("\n")
sh=[l for l in sh if not l.startswith(("SA=[","LA=["))];sh="\n".join(sh).replace('ST_["letq"]=cv2.imread("src/letq9.png")','SA=[q for q in SA if q["t0"]<7.5];SA[-1]=dict(SA[-1],t1=qE);LA=LA[:3]\nVF={id(s):list(frames("raw/me.mp4",s["ss"],int((s["t1"]-s["t0"])*30)+3)) for s in SA if s["k"]=="v"}').replace('ST_["scrub"]','ST_["rmc"]').replace("raw(s,None,t,True)",'raw(s,VF[id(s)][min(len(VF[id(s)])-1,int((t-s["t0"])*30))] if s["k"]=="v" else None,t,True)').replace("vs(7.5,8.72)","vs(7.72,8.74)").replace("Timbi_Gauchar","Rajkot_Hadka").replace("t>=2.65","t>=5.0").replace("(t-2.65)","(t-5.0)")
tail='\nif MODE in("yt","ig"):\n'+"\n".join("    "+l for l in sh.split("\n"))+'\n    sys.exit()\nEC=endcard()\n'
fn=fn.replace("return fit(ST_[s['n']] if","").replace('return fit(ST_[s["n"]] if s["k"]=="p" else f,v,mute)','return fit(ST_[s["n"]] if s["k"]=="p" else cv2.convertScaleAbs(f,alpha=1.38,beta=-72),v,mute)')
rest=src[src.index("if STILL or len"):]
a=rest.index("vo=load(");b=rest.index("put(load(R+\"assets/brand/closing_voice.wav\")")
rest=rest[:a]+'vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);RI=R+f"assets/brand/BharatSetu_RedIntro_{\'9x16\' if V else \'16x9\'}.mp4"\nput(vs(0,AL-.02),0);put(load(RI),AL);put(vs(V0,79.5),O)\n'+rest[b:]
rest=rest.replace('"stamp" if i in(4,10,21,22)','"stamp" if i in(7,13,15,19)').replace("i in(2,20)","i in(2,17)").replace("for tt in(TD,TV):","for tt in(T1,T2,TP):")
rest=rest.replace('put(S["whoosh"],O+RT,.7)','put(S["whoosh"],O+RT,.7);put(S["stamp"],O+TS[0],1.6);put(S["boom"],O+TP[1],1);put(S["ding"],O+c(33.0),.8)').replace('"bites",round(O+BA,2),round(O+BB,2),','').replace("Timbi_Gauchar","Rajkot_Hadka").replace("frames(f\"raw/{s['n']}.mp4\",s[\"ss\"]+t-s[\"t0\"],1)","frames(f\"raw/{s['n']}.mp4\",s[\"ss\"]+t-s[\"t0\"],1)")
open("k.py","w").write(head+fn+mid+tail+rest)
