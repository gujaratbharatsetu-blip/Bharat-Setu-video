import sys;MODE=sys.argv[1];ST=sys.argv[2:]
from gfx import *
T=Theme(1,"ગોંડલ, જિ. રાજકોટ");W,H=T.W,T.H;C=T.card;YT=MODE=="yt"
from repcard import rep
G1=cv2.VideoCapture("raw/g1.mp4").read()[1]
GA,GB=(.5,.66,1.46),(.45,.67,1.62)
CB=(np.linspace(1.02,.84,H)[:,None,None]*np.array((250,226,200),np.float32)[None,None]).clip(0,255).astype(np.uint8).repeat(W,1)
def phone(w=350,h=650):
    im=Image.new("RGBA",(w+60,h+60));im.alpha_composite(shadowed(w,h,30,50,170,14));d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),50,fill=(24,24,30));d.rounded_rectangle((44,44,16+w,16+h),38,fill=(38,52,92));c=30+w/2
    d.text((c,120),"ઇનકમિંગ કોલ",font=F(36,0),fill=(200,210,235),anchor="mm");d.ellipse((c-85,165,c+85,335),fill="white");e=emoji("🏫",116);im.alpha_composite(e,(int(c-e.width/2),250-e.height//2));d.text((c,400),"સ્કૂલ",font=F(84),fill="white",anchor="mm")
    for x,cl in((c-80,(214,40,50)),(c+80,(32,160,84))): d.ellipse((x-52,520,x+52,624),fill=cl);d.arc((x-27,556,x+27,610),200,340,fill="white",width=14)
    return im
PH=phone();PHR=[np.array(PH.rotate(a,Image.BICUBIC)) for a in(-5,-2,0,2,5)]
def PHS(t):
    fr=CB.copy();r=(t%1.55)<1.1;k=int(2+2*np.sin(t*2*np.pi*9)) if r else 2
    if r:
        for j in range(3): cv2.circle(fr,(540,835),int(260+((t*1.6+j/3)%1)*280),(28,14,178),6,cv2.LINE_AA)
    T.blit(fr,PHR[k],335,480);return fr
def FAS(f,u):
    z=1.7778*(1+.06*u);M=np.float32([[z,0,540-304*z],[0,z,370-40*u]]);return cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=(255,255,255))
QE=9.45;VE=(63.75,67.8) if YT else (11.75,12.98);EL=4.3 if YT else 3.2;TOT=QE+EL
SG=[("PH",0,3.7),("g1",3.7,5.85,(0,1),GA,GB),("fa",5.85,QE,(35.0,1))]
CD=[(0,1.42,C("સ્કૂલનો ફોન!",[("ગોંડલના ",0),("વાલીને",1)])),(1.5,2.95,C("દીકરી ખૂબ રડે છે!",[("સ્કૂલ કહે: ",0),("તેડી જાઓ",1)])),(3.02,3.68,C("તેડી જાઓ!",[("બસ, ",0),("આટલું જ?",1)])),(3.85,5.8,C("વાલી પહોંચ્યા સ્કૂલે",[("ફોન આવતાં જ ",0),("તાત્કાલિક",1)])),(5.95,7.25,C("દીકરીએ કારણ કહ્યું",[("અને ",0),("વાલી સીધા...",1)])),(7.35,QE+.3,C("આચાર્યની ઓફિસે!",[("એવું તે ",0),("શું થયું?",1)]))]
def head():
    im=Image.new("RGBA",(W,H));im.alpha_composite(shadowed(640,250,30),(0,170));d=ImageDraw.Draw(im);d.rounded_rectangle((30,200,670,450),22,fill="white");d.rounded_rectangle((30,200,50,450),9,fill=RED)
    d.text((360,290),"ગોંડલ",font=F(165),fill=RED,anchor="mm");d.text((360,410),"જિલ્લો રાજકોટ",font=F(54,0),fill=GR,anchor="mm");return np.array(im)
HD=head()
def shape(w,h,fn):
    k=3;im=Image.new("RGBA",(w*k,h*k));fn(ImageDraw.Draw(im),k);return np.array(im.resize((w,h),Image.LANCZOS))
PB=[shape(2*r+8,2*r+8,lambda d,k:(d.ellipse((0,0,(2*r+8)*k-1,(2*r+8)*k-1),fill="white"),d.ellipse((6*k,6*k,(2*r+2)*k,(2*r+2)*k),fill=RED),d.polygon([((r+4-r*.28)*k,(r+4-r*.48)*k),((r+4-r*.28)*k,(r+4+r*.48)*k),((r+4+r*.52)*k,(r+4)*k)],fill="white"))) for r in range(62,75)]
def boxc(w,h,x,y,t,z,fg,bg,rad):
    im=Image.new("RGBA",(W,H));s=shadowed(w,h,30,rad,150,12);im.alpha_composite(s,(x-30,y-30));d=ImageDraw.Draw(im);d.rounded_rectangle((x,y,x+w,y+h),rad,fill=bg);f=F(z)
    while tl(t,f)>w-70: f=F(f.size-2)
    d.text((x+w/2,y+h/2+4),t,font=f,fill=fg,anchor="mm");return np.array(im)[y-30:y+h+40]

if YT: QC=boxc(1000,170,40,530,"દીકરીએ પપ્પાને શું કહ્યું?",96,RED,"white",24);PL=boxc(860,118,60,1212,"જવાબ અહીં છે, દબાવો!",66,"white",RED,59)
else: QC=boxc(1000,170,40,530,"ગોંડલનો પૂરો વિડિયો જુઓ",96,RED,"white",24);PL=boxc(960,124,60,1225,"YouTube પર: ભારત સેતુ ન્યૂઝ",66,"white",RED,59);BIO=boxc(760,96,160,1410,"લિંક અમારા બાયોમાં છે",54,DK,"white",20)
def tn():
    w,h=790,445;x,y=145,735;im=Image.new("RGBA",(W,H));im.alpha_composite(shadowed(w+16,h+16,40,24,170,18),(x-48,y-48));ImageDraw.Draw(im).rounded_rectangle((x-8,y-8,x+w+8,y+h+8),22,fill="white")
    t=Image.open("1_YouTube_Long_Thumbnail_Gondal_School_Thandi.jpg").convert("RGB").resize((w,h),Image.LANCZOS);m=Image.new("L",(w,h));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),16,fill=255);im.paste(t,(x,y),m);return np.array(im)[680:1240]
TN=tn()
P0,P1,P2,P3=map(np.array,((925,1271),(1075,1290),(1060,1590),(690,1597)))
u=np.linspace(0,1,200)[:,None];CV=(1-u)**3*P0+3*u*(1-u)**2*P1+3*u*u*(1-u)*P2+u**3*P3
def arrow(fr,g,dx):
    n=max(2,int(200*g));p=CV[:n].copy();o=np.zeros((480,460,4),np.uint8);X0,Y0=580,1230;q=((p-(X0,Y0))*16).astype(np.int32)
    a=p[-1]-p[max(0,n-8)];a=a/np.hypot(*a);b=np.array((-a[1],a[0]));tip=p[-1]+a*88
    def tri(e): return (((np.array([tip+a*e*1.7,p[-1]-a*e+b*(58+e*1.3),p[-1]-a*e-b*(58+e*1.3)]))-(X0,Y0))*16).astype(np.int32)
    for col,wd,e in(((255,255,255,255),50,11),((28,14,178,255),29,0)): cv2.polylines(o,[q],False,col,wd,cv2.LINE_AA,4);cv2.fillPoly(o,[tri(e)],col,cv2.LINE_AA,4)
    al=o[...,3:].astype(np.float32)/255;x=int(X0+dx);h=min(480,H-Y0);w=min(460,W-x);t=fr[Y0:Y0+h,x:x+w];t[:]=(t*(1-al[:h,:w])+o[:h,:w,:3]*al[:h,:w]).astype(np.uint8)

LG=T.ov.copy();LG[H-T.bh:]=0
_f=T.fit(G1,*GA);BG=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(_f,(135,240),interpolation=cv2.INTER_AREA),(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.42)
def endf(t):
    fr=BG.copy();T.blit(fr,LG,0,0);T.logo(fr,QE+t);T.blit(fr,HD,0,0);T.blit(fr,QC,0,500)
    if not YT: T.blit(fr,BIO,0,1380,ease((t-.6)/.3))
    i=ease(t/.35);T.blit(fr,TN,0,680+(1-i)*140,i);r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,540-r.shape[1]//2,957-r.shape[0]//2,ease((t-.25)/.25));j=ease((t-.35)/.3);T.blit(fr,PL,0,(1182 if YT else 1195)+(1-j)*50,j)
    if YT and t>.65: arrow(fr,ease((t-.65)/.5),0 if t<1.15 else 13*np.sin((t-1.15)*2*np.pi*1.5))
    return fr
def raw(s,f,t):
    u=(t-s[1])/(s[2]-s[1])
    if s[0]=="PH": return PHS(t)
    if s[0]=="fa": return FAS(f,u)
    a,b=s[4],s[5];return T.fit(f,*[a[i]+(b[i]-a[i])*u for i in range(3)])
RP=np.array(rep(.85))
def dr(fr,t):
    T.blit(fr,T.ov,0,0);T.logo(fr,t);T.blit(fr,HD,0,0);T.watermark(fr,t);T.cards(fr,CD,t)
    if t>5.9: T.blit(fr,RP,8,1545,ease((t-5.9)/.3))
if ST:
    o=[]
    for x in map(float,ST):
        if x>=QE: o.append(endf(x-QE));continue
        s=[s for s in SG if s[1]<=x<s[2]][0];f=None if s[0]=="PH" else list(frames(f"raw/{s[0]}.mp4",s[3][0]+x-s[1],1))[0];fr=raw(s,f,x);dr(fr,x);o.append(fr)
    cv2.imwrite(f"st_{MODE}.jpg",np.hstack([cv2.resize(x,(405,720),interpolation=cv2.INTER_AREA) for x in o]));sys.exit()
S=sfx();M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");put(fade(vo[:int(9.4*SR)]),0);put(fade(vo[int(VE[0]*SR):int(VE[1]*SR)]),QE+.12);put(fade(bed(TOT,.05),.1,.3),0);put(S["stamp"],0,.9)
for a,_,_ in CD[1:]: put(S["whoosh"],a);put(S["ding"],a+.28,.7)
_t=np.arange(int(1.1*SR))/SR;_r=fade(st2((np.sin(2*np.pi*1050*_t)+np.sin(2*np.pi*1320*_t))*(np.sin(2*np.pi*11*_t)>0)*.05),.02,.1)
for x in(0,1.55): put(_r,x,.5)
put(S["whoosh"],QE,.8);put(S["whoosh"],QE+.65,.6);put(S["ding"],QE+1.15,.9)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{MODE}.wav"],input=M.tobytes())
out="2_YouTube_Short_Gondal_School_Thandi_9x16.mp4" if YT else "3_Instagram_Gondal_School_Thandi_9x16.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","medium","-crf","19","-maxrate","8M","-bufsize","16M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());i=0
for s in SG:
    n=int(round(s[2]*FPS))-i
    for f in (frames(f"raw/{s[0]}.mp4",s[3][0],n) if s[0]!="PH" else (None for _ in range(n))): t=i/FPS;fr=raw(s,f,max(t,s[1]));dr(fr,t);w(fr);i+=1
for q in range(int(EL*FPS)): w(endf(q/FPS))
e.stdin.close();e.wait();print(out,TOT)
