import sys
from gfx import *
from repcard import rep
VAR=sys.argv[1];ST=[float(x) for x in sys.argv[2:]];YT=VAR=="yt"
T=Theme(True,"મહુવા, જિ. ભાવનગર");W,H=T.W,T.H;C=T.card;QE=6.42;EL=3.6 if YT else 3.4;TOT=QE+EL
IMG={n:cv2.imread(n+".png") for n in("pl_hide","glass","bike")}
SG=[("glass",None,.03,.5,.5,1.02,0,1.05),("car",.95,1,.4,.0,1.25,1.05,2.05),("bik",1.2,.9,.62,.35,1.12,2.05,3.35),("car",7.7,.6,.6,.72,1.35,3.35,4.98),("pl_hide",None,.05,.55,.45,1.02,4.98,QE)]
CD=[(0,2.0,C("ડ્રાઈવર ક્યાં છે?",[("કાર અહીં છે, ",0),("ચાલક ગાયબ!",1)])),(2.12,4.9,C("18 વર્ષનો યુવાન!",[("અડફેટે લીધો ",0),("અને ભાગી ગયો",1)])),(5.02,QE+.3,C("કયા જિલ્લાની કાર?",[("નંબર પ્લેટ ",0),("શું કહે છે?",1)]))]
def head():
    im=Image.new("RGBA",(W,H));im.alpha_composite(shadowed(640,250,30),(0,170));d=ImageDraw.Draw(im);d.rounded_rectangle((30,200,670,450),22,fill="white");d.rounded_rectangle((30,200,50,450),9,fill=RED)
    d.text((360,290),"મહુવા",font=F(165),fill=RED,anchor="mm");d.text((360,412),"કરમદિયા-બગદાણા, જિ. ભાવનગર",font=F(43,0),fill=GR,anchor="mm");return np.array(im)
HD=head()
def shape(w,h,fn):
    k=3;im=Image.new("RGBA",(w*k,h*k));fn(ImageDraw.Draw(im),k);return np.array(im.resize((w,h),Image.LANCZOS))
PB=[shape(2*r+8,2*r+8,lambda d,k:(d.ellipse((0,0,(2*r+8)*k-1,(2*r+8)*k-1),fill="white"),d.ellipse((6*k,6*k,(2*r+2)*k,(2*r+2)*k),fill=RED),d.polygon([((r+4-r*.28)*k,(r+4-r*.48)*k),((r+4-r*.28)*k,(r+4+r*.48)*k),((r+4+r*.52)*k,(r+4)*k)],fill="white"))) for r in range(62,75)]
def boxc(w,h,x,y,t,z,fg,bg,rad):
    im=Image.new("RGBA",(W,H));s=shadowed(w,h,30,rad,150,12);im.alpha_composite(s,(x-30,y-30));d=ImageDraw.Draw(im);d.rounded_rectangle((x,y,x+w,y+h),rad,fill=bg);f=F(z)
    while tl(t,f)>w-70: f=F(f.size-2)
    d.text((x+w/2,y+h/2+4),t,font=f,fill=fg,anchor="mm");return np.array(im)[y-30:y+h+40]

QC=boxc(1000,170,40,530,"પ્લેટ કયા જિલ્લાની?" if YT else "મહુવાનો પૂરો વિડિયો જુઓ",100,RED,"white",24);PL=boxc(860,118,60,1212,"આ રહ્યો જવાબ, દબાવો!",66,"white",RED,59) if YT else boxc(960,124,60,1225,"YouTube પર: ભારત સેતુ ન્યૂઝ",66,"white",RED,59)
BIO=boxc(760,96,160,1410,"લિંક અમારા બાયોમાં છે",54,DK,"white",20)
def tn():
    w,h=790,445;x,y=145,735;im=Image.new("RGBA",(W,H));im.alpha_composite(shadowed(w+16,h+16,40,24,170,18),(x-48,y-48));ImageDraw.Draw(im).rounded_rectangle((x-8,y-8,x+w+8,y+h+8),22,fill="white")
    t=Image.open("1_YouTube_Long_Mahuva_Akasmat_Thumbnail.jpg").convert("RGB").resize((w,h),Image.LANCZOS);m=Image.new("L",(w,h));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),16,fill=255);im.paste(t,(x,y),m);return np.array(im)[680:1240]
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
BG=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(T.fit(IMG["glass"],.5),(135,240),interpolation=cv2.INTER_AREA),(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.42)
def endf(t):
    fr=BG.copy();T.blit(fr,LG,0,0);T.blit(fr,HD,0,0);T.blit(fr,QC,0,500);i=ease(t/.35);T.blit(fr,TN,0,680+(1-i)*140,i)
    r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,540-r.shape[1]//2,957-r.shape[0]//2,ease((t-.25)/.25));j=ease((t-.35)/.3);T.blit(fr,PL,0,(1182 if YT else 1195)+(1-j)*50,j)
    if not YT: T.blit(fr,BIO,0,1380,ease((t-.6)/.3))
    elif t>.65: arrow(fr,ease((t-.65)/.5),0 if t<1.15 else 13*np.sin((t-1.15)*2*np.pi*1.5))
    return fr
def fr_(s,f,u,t):
    n,a,sp,cx,cy,z,_,_=s;fr=T.fit(IMG[n],cx,cy,z*(1+sp*u)) if a is None else T.fit(f,cx,cy,z)
    if n=="car" and a<2:
        y=470;o=np.empty_like(fr);o[:y]=cv2.GaussianBlur(np.repeat(fr[2:12].mean(0,keepdims=True).astype(np.uint8),9,0),(0,0),50)[4:5];o[y:]=fr[:H-y];k=np.linspace(0,1,110)[:,None,None];o[y:y+110]=(o[y:y+110]*k+o[y-1:y]*(1-k)).astype(np.uint8);fr=cv2.convertScaleAbs(o,alpha=1.15)
    T.blit(fr,T.ov,0,0);T.blit(fr,HD,0,0);T.cards(fr,CD,t);return fr
if ST:
    o=[]
    for x in ST:
        if x>=QE: o.append(endf(x-QE));continue
        s=[s for s in SG if s[6]<=x<s[7]][0];f=None if s[1] is None else list(frames(f"raw/{s[0]}.mp4",s[1]+(x-s[6])*s[2],1))[0];o.append(fr_(s,f,x-s[6],x))
    cv2.imwrite(f"st_{VAR}.jpg",np.hstack([cv2.resize(x,(360,640),interpolation=cv2.INTER_AREA) for x in o]));sys.exit()
M=np.zeros((int(TOT*SR),2),np.float32);S=sfx()
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");put(fade(vo[:int(6.42*SR)]),0);a,b=(66.72,69.05) if YT else (6.6,7.62);put(fade(vo[int(a*SR):int(b*SR)]),QE+.12);put(fade(bed(TOT,.05),.1,.3),0);put(S["stamp"],0,.9)
for a,_,_ in CD[1:]: put(S["whoosh"],a,.7);put(S["ding"],a+.28,.6)
put(S["whoosh"],QE,.6);put(S["whoosh"],QE+.65,.5);put(S["ding"],QE+1.15,.8);put(S["ding"],QE+2.6,.6)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{VAR}.wav"],input=M.tobytes())
out="2_YouTube_Short_Mahuva_Akasmat.mp4" if YT else "3_Instagram_Mahuva_Akasmat.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{VAR}.wav","-c:v","libx264","-preset","veryfast","-crf","18","-maxrate","10M","-bufsize","16M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart",out],stdin=subprocess.PIPE)
w=lambda f:e.stdin.write(cv2.cvtColor(f,cv2.COLOR_BGR2RGB).tobytes());i=0
for s in SG:
    n=int(round(s[7]*30))-i
    for f in (frames(f"raw/{s[0]}.mp4",s[1],n,s[2]) if s[1] is not None else [None]*n):
        w(fr_(s,f,i/30-s[6],i/30));i+=1
for k in range(int(round(TOT*30))-i): w(endf(k/30))
e.stdin.close();e.wait();print(out,TOT)
