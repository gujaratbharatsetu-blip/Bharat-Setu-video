# 9:16: python3 short.py yt|ig [preview seconds]
import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]];YT=MODE=="yt"
import jb
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,cv2,subprocess
def logo0(w):
    q=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-c:v","libvpx-vp9","-i",jb.R+"assets/brand/newyear_2027/logo_toli_both.webm","-t","24","-vf","fps=30,scale=510:308:flags=lanczos","-f","rawvideo","-pix_fmt","rgba","-"],capture_output=True).stdout,np.uint8)
    return list(q.reshape(-1,308,510,4))
jb.santa=logo0
from jb import *
def _wm(fr,G):
    w=T.wm.shape[1];P=[(W-w-40,1100),(40,1130),(W-w-40,1150),(40,1080)];k=G%5;x,y=P[int(G//5)%4];T.blit(fr,T.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
NM="Rajkot_SpeedBreaker";LO=f"1_YouTube_Long_{NM}_16x9.mp4";T=Theme(1,"લક્ષ્મીનગર, રાજકોટ");W,H=T.W,T.H;C=T.card;T.watermark=_wm;T.SX,T.SY=560,195
A=10.4;CA,CL=10.4+59.65-10.62,2.45;QE=A+CL;QV=(112.2,114.98);EL=6.4 if YT else 6.8;TOT=QE+EL
PH={k:cv2.imread(f"{k}.jpg") for k in("r3","r6","r7","r9")}
SG=[(0,3.2,"r6",(.45,1.0),(.55,1.12)),(3.2,6.9,"r9",(.62,1.0),(.68,1.18)),(6.9,8.9,"r3",(.78,1.15),(.83,1.4)),(8.9,A,"r7",(.45,1.0),(.52,1.15))]
CD=[(0,3.3,C("રસ્તો નવો... ખતરો?",[("લક્ષ્મીનગર, ",0),("રાજકોટ",1)])),(3.45,6.85,C("“જીવ જઈ શકે!”",[("અરજદારની ",0),("ચેતવણી",1)])),(7.0,8.85,C("તંત્ર ક્યાં છે?",[("કોની રાહ ",0),("જુએ છે?",1)])),(9.0,A+1,C("પૂરો અહેવાલ",[("જુઓ ",0),("ભારત સેતુ પર",1)]))]
def head():
    w,h=500,250;f=F(150);im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),"રાજકોટ",font=f,fill=RED,anchor="mm");d.text((x,30+h*.82),"લક્ષ્મીનગર અંડરબ્રિજ",font=F(34,0),fill=DK,anchor="mm");return np.array(im)
HD=head()
def boxc(w,h,x,y,t,z,fg,bg,rad):
    im=Image.new("RGBA",(W,H));s=shadowed(w,h,30,rad,150,12);im.alpha_composite(s,(x-30,y-30));d=ImageDraw.Draw(im);d.rounded_rectangle((x,y,x+w,y+h),rad,fill=bg);f=F(z)
    while tl(t,f)>w-70: f=F(f.size-2)
    d.text((x+w/2,y+h/2+4),t,font=f,fill=fg,anchor="mm");return np.array(im)[y-30:y+h+40]
def shape(w,h,fn):
    k=3;im=Image.new("RGBA",(w*k,h*k));fn(ImageDraw.Draw(im),k);return np.array(im.resize((w,h),Image.LANCZOS))
PB=[shape(2*r+8,2*r+8,lambda d,k:(d.ellipse((0,0,(2*r+8)*k-1,(2*r+8)*k-1),fill="white"),d.ellipse((6*k,6*k,(2*r+2)*k,(2*r+2)*k),fill=RED),d.polygon([((r+4-r*.28)*k,(r+4-r*.48)*k),((r+4-r*.28)*k,(r+4+r*.48)*k),((r+4+r*.52)*k,(r+4)*k)],fill="white"))) for r in range(62,75)]
QC=boxc(1000,170,40,530,"બમ્પ ક્યારે પહોંચશે?",112,RED,"white",24)
if YT: PL=boxc(860,118,60,1212,"નીચેની લિંક પર ક્લિક કરો",66,"white",RED,59)
else: PL=boxc(860,124,110,1225,"લિંક બાયોમાં છે",80,"white",RED,59);BIO=boxc(860,100,110,1390,"ક્લિક કરો અને જુઓ પૂરો અહેવાલ",50,DK,"white",20)
def tn():
    w,h=790,445;x,y=145,735;im=Image.new("RGBA",(W,H));im.alpha_composite(shadowed(w+16,h+16,40,24,170,18),(x-48,y-48));ImageDraw.Draw(im).rounded_rectangle((x-8,y-8,x+w+8,y+h+8),22,fill="white")
    t=Image.open(f"1_YouTube_Long_{NM}_Thumbnail.jpg").convert("RGB").resize((w,h),Image.LANCZOS);m=Image.new("L",(w,h));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),16,fill=255);im.paste(t,(x,y),m);return np.array(im)[680:1240]
TN=tn()
P0,P1,P2,P3=map(np.array,((925,1271),(1075,1290),(1060,1590),(690,1597)))
u=np.linspace(0,1,200)[:,None];CV=(1-u)**3*P0+3*u*(1-u)**2*P1+3*u*u*(1-u)*P2+u**3*P3
def arrow(fr,g,dx):
    n=max(2,int(200*g));p=CV[:n].copy();o=np.zeros((480,460,4),np.uint8);X0,Y0=580,1230;q=((p-(X0,Y0))*16).astype(np.int32)
    a=p[-1]-p[max(0,n-8)];a=a/np.hypot(*a);b=np.array((-a[1],a[0]));tip=p[-1]+a*88
    def tri(e): return (((np.array([tip+a*e*1.7,p[-1]-a*e+b*(58+e*1.3),p[-1]-a*e-b*(58+e*1.3)]))-(X0,Y0))*16).astype(np.int32)
    for col,wd,e in(((255,255,255,255),50,11),((28,14,178,255),29,0)): cv2.polylines(o,[q],False,col,wd,cv2.LINE_AA,4);cv2.fillPoly(o,[tri(e)],col,cv2.LINE_AA,4)
    al=o[...,3:].astype(np.float32)/255;x=int(X0+dx);h=min(480,H-Y0);w=min(460,W-x);t=fr[Y0:Y0+h,x:x+w];t[:]=(t*(1-al[:h,:w])+o[:h,:w,:3]*al[:h,:w]).astype(np.uint8)
def blur_bg(src,al):
    h,w=src.shape[:2];cw=int(h*9/16);c=src[:,(w-cw)//2:(w+cw)//2];s=cv2.GaussianBlur(cv2.resize(c,(135,240),interpolation=cv2.INTER_AREA),(0,0),4);return cv2.convertScaleAbs(cv2.resize(s,(W,H),interpolation=cv2.INTER_CUBIC),alpha=al)
BGS={k:blur_bg(v,.5) for k,v in PH.items()};BG=blur_bg(PH["r9"],.42)
def photo(k,cx,z,pw=1080,ph=900):
    src=PH[k];h,w=src.shape[:2];ch=h/z;cw=ch*pw/ph;x=np.clip(cx*w-cw/2,0,w-cw);y=(h-ch)/2
    M=np.float32([[pw/cw,0,-x*pw/cw],[0,ph/ch,-y*ph/ch]]);q=cv2.warpAffine(src,M,(pw,ph),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);return cv2.addWeighted(q,1.45,cv2.GaussianBlur(q,(0,0),3),-.45,0)
def sf(t):
    s=[s for s in SG if s[0]<=t<s[1]][0];u=(t-s[0])/(s[1]-s[0]);fr=BGS[s[2]].copy()
    q=photo(s[2],s[3][0]+(s[4][0]-s[3][0])*u,s[3][1]+(s[4][1]-s[3][1])*u);fr[500:506]=255;fr[506:1406]=q;fr[1406:1412]=255
    T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,t);T.blit(fr,HD,0,170);T.watermark(fr,t);T.cards(fr,CD,t);return fr
LB=boxc(620,92,230,1226,"પૂરા વિડિયોની ઝલક",50,DK,"white",20)
def clipf(c,t):
    fr=BG.copy();T.logo(fr,A+t);T.blit(fr,HD,0,170);b=cv2.resize(c,(W,608),interpolation=cv2.INTER_AREA)[:572];fr[604:1192]=255;fr[612:1184]=b;T.blit(fr,LB,0,1196,ease(t/.25));T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);return fr
def endf(t):
    fr=BG.copy();T.logo(fr,QE+t);T.blit(fr,HD,0,170);T.blit(fr,QC,0,500)
    i=ease(t/.35);T.blit(fr,TN,0,680+(1-i)*140,i);r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,540-r.shape[1]//2,957-r.shape[0]//2,ease((t-.25)/.25))
    c=2.9;j=ease((t-c+.1)/.3);T.blit(fr,PL,0,(1182 if YT else 1195)+(1-j)*50,j)
    if YT and t>c+.2: arrow(fr,ease((t-c-.2)/.5),0 if t<c+.7 else 13*np.sin((t-c-.7)*2*np.pi*1.5))
    if not YT: T.blit(fr,BIO,0,1360,ease((t-c-.4)/.3))
    return fr
if ST:
    o=[]
    for x in ST:
        o.append(endf(x-QE) if x>=QE else clipf(next(frames(LO,CA+x-A,1)),x-A) if x>=A else sf(x))
    cv2.imwrite(f"st_{MODE}.jpg",np.hstack([cv2.resize(x,(405,720),interpolation=cv2.INTER_AREA) for x in o]));sys.exit()
S=sfx();M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);r=lambda x:np.sqrt((x**2).mean())
put(vs(0,A),0);put(vs(59.65,59.65+CL),A);put(vs(*QV),QE+.05);cta=load(jb.R+"assets/brand/"+("cta_youtube" if YT else "cta_instagram")+".wav");put(cta,QE+2.95,r(vs(*QV))/r(cta))
TOT2=max(TOT,QE+2.95+len(cta)/SR+.3)
assert TOT2<=TOT+.01,("cta too long",TOT2,TOT)
put(fade(bed(TOT,.05),.1,.3),0);put(S["stamp"],0,.9);put(S["whoosh"],A,.8);put(S["stamp"],QE,.9);put(S["whoosh"],QE+2.8,.6);put(S["ding"],QE+3.15,.8)
for a,_,_ in CD[1:]: put(S["whoosh"],a,.8);put(S["ding"],a+.28,.7)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{MODE}.wav"],input=M.tobytes())
out=f"2_YouTube_Short_{NM}_9x16.mp4" if YT else f"3_Instagram_{NM}_9x16.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","8M","-bufsize","16M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());i=0
for i in range(round(A*FPS)): w(sf(i/FPS))
i=round(A*FPS)
for j,f in enumerate(frames(LO,CA,round(CL*FPS))): w(clipf(f,j/FPS));i+=1
for j in range(int(TOT*FPS)-i): w(endf(j/FPS))
e.stdin.close();e.wait();print(out,round(TOT,2))
