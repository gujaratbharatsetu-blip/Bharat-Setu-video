import sys;ARG=sys.argv[1:];sys.argv=["x","916"]
exec(open("build.py").read().replace('if __name__!="__main__": pass\nelif STILL:','if 1: pass\nelif STILL:'))
import os
_fr=framed
def framed(key,u,dur):
    q=_fr(key,u,dur);y=360;o=np.empty_like(q);o[y:]=q[:H-y];w=q[6:40].mean(0,keepdims=True).astype(np.uint8);w=cv2.GaussianBlur(w,(0,0),60);o[:y]=w
    a=np.linspace(0,1,120)[:,None,None];o[y:y+120]=(o[y:y+120]*a+w*(1-a)).astype(np.uint8);return o
QE=6.35;EV="end_ig.wav";EL=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",EV],capture_output=True,text=True).stdout)+.5 if os.path.exists(EV) else 3.2
EL=max(3.2,EL);TOT=QE+EL
SG=[("9947",.1,.95,0,1.9),("9944",.2,1,1.9,3.75),("P2",0,1,3.75,QE)]
CD=[(0,1.8,C("ત્યાં જ થંભી ગયા!",[("છાતીમાં ",0),("દુખાવો ઉપડ્યો",1)])),(1.95,3.7,C("41 વર્ષની ઉંમર!",[("રસ્તે ",0),("પસાર થતા હતા",1)])),(3.95,QE+.3,C("શું થયું અતુલભાઈને?",[("નવાગઢ, ",0),("જેતપુર",1)]))]
def head():
    im=Image.new("RGBA",(W,H));im.alpha_composite(shadowed(640,250,30),(0,170));d=ImageDraw.Draw(im);d.rounded_rectangle((30,200,670,450),22,fill="white");d.rounded_rectangle((30,200,50,450),9,fill=RED)
    d.text((360,290),"જેતપુર",font=F(165),fill=RED,anchor="mm");d.text((360,410),"નવાગઢ, જિલ્લો રાજકોટ",font=F(50,0),fill=GR,anchor="mm");return np.array(im)
HD=head()
def shape(w,h,fn):
    k=3;im=Image.new("RGBA",(w*k,h*k));fn(ImageDraw.Draw(im),k);return np.array(im.resize((w,h),Image.LANCZOS))
PB=[shape(2*r+8,2*r+8,lambda d,k:(d.ellipse((0,0,(2*r+8)*k-1,(2*r+8)*k-1),fill="white"),d.ellipse((6*k,6*k,(2*r+2)*k,(2*r+2)*k),fill=RED),d.polygon([((r+4-r*.28)*k,(r+4-r*.48)*k),((r+4-r*.28)*k,(r+4+r*.48)*k),((r+4+r*.52)*k,(r+4)*k)],fill="white"))) for r in range(62,75)]
def boxc(w,h,x,y,t,z,fg,bg,rad):
    im=Image.new("RGBA",(W,H));s=shadowed(w,h,30,rad,150,12);im.alpha_composite(s,(x-30,y-30));d=ImageDraw.Draw(im);d.rounded_rectangle((x,y,x+w,y+h),rad,fill=bg);f=F(z)
    while tl(t,f)>w-70: f=F(f.size-2)
    d.text((x+w/2,y+h/2+4),t,font=f,fill=fg,anchor="mm");return np.array(im)[y-30:y+h+40]
QC=boxc(1000,170,40,530,"જેતપુરનો પૂરો વિડિયો જુઓ",96,RED,"white",24);PL=boxc(960,124,60,1225,"YouTube પર: ભારત સેતુ ન્યૂઝ",66,"white",RED,59)
BIO=boxc(760,96,160,1410,"લિંક અમારા બાયોમાં છે",54,DK,"white",20)
def tn():
    w,h=790,445;x,y=145,735;im=Image.new("RGBA",(W,H));im.alpha_composite(shadowed(w+16,h+16,40,24,170,18),(x-48,y-48));ImageDraw.Draw(im).rounded_rectangle((x-8,y-8,x+w+8,y+h+8),22,fill="white")
    t=Image.open("1_YouTube_Long_Thumbnail_Jetpur_Atul_Gohil.jpg").convert("RGB").resize((w,h),Image.LANCZOS);m=Image.new("L",(w,h));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),16,fill=255);im.paste(t,(x,y),m);return np.array(im)[680:1240]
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
_f=T.fit(list(frames("raw/9944.mp4",1,1))[0],.45);BG=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(_f,(135,240),interpolation=cv2.INTER_AREA),(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.42)
def endf(t):
    fr=BG.copy();T.blit(fr,LG,0,0);T.blit(fr,HD,0,0);T.blit(fr,QC,0,500);T.blit(fr,BIO,0,1380,ease((t-.6)/.3));i=ease(t/.35);T.blit(fr,TN,0,680+(1-i)*140,i)
    r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,540-r.shape[1]//2,957-r.shape[0]//2,ease((t-.25)/.25));j=ease((t-.35)/.3);T.blit(fr,PL,0,1182+(1-j)*50,j)
    if 0: arrow(fr,ease((t-.65)/.5),0 if t<1.15 else 13*np.sin((t-1.15)*2*np.pi*1.5))
    return fr
def fr_at(i,cache={}):
    pass
def dr(fr,t): T.blit(fr,T.ov,0,0);T.blit(fr,HD,0,0);T.cards(fr,CD,t)
if ARG:
    o=[]
    for x in map(float,ARG):
        if x>=QE: o.append(endf(x-QE));continue
        s=[s for s in SG if s[3]<=x<s[4]][0];cl,ss,sp,t0,t1=s;f=None if cl in GFX else list(frames(f"raw/{cl}.mp4",ss+(x-t0)*sp,1))[0];fr=raw(cl,f,0,x,s,False);dr(fr,x);o.append(fr)
    cv2.imwrite("sti.jpg",np.hstack([cv2.resize(x,(405,720),interpolation=cv2.INTER_AREA) for x in o]));cv2.imwrite("endcard_ig.jpg",endf(2.));sys.exit()
M=np.zeros((int(TOT*SR),2),np.float32);S=sfx()
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
put(fade(load("voice.wav")[:int(6.3*SR)]),0);put(load(EV),QE+.12);put(fade(load("sad.wav")[int(1*SR):int((1+TOT)*SR)],.1,.4),0,.30)
put(fade(load("raw/9947.mp4",0,1.9,"highpass=f=120,loudnorm=I=-26:TP=-4"),.05,.3),0,.10)
for a,_,_ in CD[1:]: put(S["whoosh"],a,.45);put(S["ding"],a+.28,.35)
put(S["whoosh"],QE,.6);put(S["ding"],QE+1.15,.8)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mixi.wav"],input=M.tobytes())
out="3_Instagram_Jetpur_Atul_Gohil_9x16.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i","mixi.wav","-c:v","libx264","-preset","medium","-crf","19","-maxrate","8M","-bufsize","16M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
_d2=draw;draw=lambda fr,part,t:dr(fr,t)
play(SG,"C",lambda fr:e.stdin.write(fr.tobytes()))
for i in range(int(EL*FPS)): e.stdin.write(endf(i/FPS).tobytes())
e.stdin.close();e.wait();print(out,TOT)
