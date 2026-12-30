import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]];YT=MODE=="yt"
import jb,subprocess
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
def logo0(w):
    q=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-c:v","libvpx-vp9","-i",jb.R+"assets/brand/newyear_2027/logo_toli_both.webm","-t","18","-vf","fps=30,scale=510:308:flags=lanczos","-f","rawvideo","-pix_fmt","rgba","-"],capture_output=True).stdout,np.uint8)
    return list(q.reshape(-1,308,510,4))
jb.santa=logo0
from jb import *
T=Theme(1,"જેતપુર, જિ. રાજકોટ");W,H=T.W,T.H;C=T.card;T.SX,T.SY=560,195
A=7.9;EL=5.4 if YT else 5.8;TOT=A+EL;QV=(65.28,67.2)
def head():
    im=shadowed(500,250,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,530,280),22,fill="white");d.rounded_rectangle((30,30,50,280),9,fill=RED)
    d.text((288,125),"જેતપુર",font=F(140),fill=RED,anchor="mm");d.text((288,238),"જિ. રાજકોટ",font=F(52,0),fill=DK,anchor="mm");return np.array(im)
HD=head()
q=open("/home/claude/repo/tools/syed_rajpara_gatar/short_base.py").read();exec(q[q.index("def shape("):q.index("if YT: QC=")])
QC=boxc(1000,170,40,530,"આ ફિરકીઓ મોકલી કોણે?",104,RED,"white",24)
if YT: PL=boxc(860,118,60,1212,"નીચેની લિંક પર ક્લિક કરો",66,"white",RED,59)
else: PL=boxc(860,124,110,1225,"લિંક બાયોમાં છે",80,"white",RED,59);BIO=boxc(860,100,110,1390,"ક્લિક કરો અને જુઓ પૂરો અહેવાલ",50,DK,"white",20)
exec(q[q.index("def tn():"):q.index("LG=T.ov")].replace("1_YouTube_Long_Thumbnail_Dhoraji_Kachro.jpg","1_YouTube_Long_Jetpur_Chinese_Dori_Thumbnail.jpg"))
f0=next(frames("c1.mp4",5,1));BG=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(f0,(135,240),interpolation=cv2.INTER_AREA),(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.42)
CD=[(0,2.6,C("પતંગ પહેલાં દોરી!",[("ગળું કાપે એવો ",0),("દોરો બજારમાં",1)])),(2.7,4.0,C("194 ફિરકી!",[("પ્રતિબંધિત ",0),("ચાઈનીઝ દોરી",1)])),(4.1,6.9,C("પકડાયા ચાર...",[("પણ ",0),("મોકલનાર ક્યાં?",1)])),(7.0,9,C("જુઓ પૂરો અહેવાલ",[("જેતપુરની ",0),("ચાઈનીઝ દોરી",1)]))]
# start, end, clip, source time, crop x0, y0, width
SG=[(0,2.6,"c1",1.0,205,40,330),(2.6,4.0,"c1",5.0,180,90,270),(4.0,6.9,"c3",2.0,60,20,620),(6.9,A,"c1",9.0,60,0,682)]
def sf(x,f,s):
    fr=BG.copy();_,_,_,_,cx,cy,cw=s;ch=int(cw*760/1080);z=1+.05*(x-s[0]);w,h=int(cw/z),int(ch/z);px=min(848-w,cx+(cw-w)//2);py=min(480-h,cy+(ch-h)//2)
    b=cv2.resize(f[py:py+h,px:px+w],(1080,760),interpolation=cv2.INTER_LANCZOS4);b=cv2.addWeighted(b,1.4,cv2.GaussianBlur(b,(0,0),3),-.4,0)
    fr[492:1268]=255;fr[500:1260]=b;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,x);T.blit(fr,HD,0,170);T.cards(fr,CD,x);return fr
def endf(t):
    fr=BG.copy();T.logo(fr,A+t);T.blit(fr,HD,0,170);T.blit(fr,QC,0,500)
    i=ease(t/.35);T.blit(fr,TN,0,680+(1-i)*140,i);r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,540-r.shape[1]//2,1118-r.shape[0]//2,ease((t-.25)/.25))
    c=2.2;j=ease((t-c+.1)/.3);T.blit(fr,PL,0,(1182 if YT else 1195)+(1-j)*50,j)
    if YT and t>c+.2: arrow(fr,ease((t-c-.2)/.5),0 if t<c+.7 else 13*np.sin((t-c-.7)*2*np.pi*1.5))
    if not YT: T.blit(fr,BIO,0,1360,ease((t-c-.4)/.3))
    return fr
if ST:
    o=[]
    for x in ST:
        if x>=A: o.append(endf(x-A));continue
        s=[s for s in SG if s[0]<=x<s[1]][0];o.append(sf(x,next(frames(s[2]+".mp4",s[3]+x-s[0],1)),s))
    cv2.imwrite(f"st_{MODE}.jpg",np.hstack([cv2.resize(x,(405,720),interpolation=cv2.INTER_AREA) for x in o]));sys.exit()
S=sfx();M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
put(vs(0,7.8),0);put(vs(*QV),A+.1);cta=load(jb.R+"assets/brand/"+("cta_youtube" if YT else "cta_instagram")+".wav");r=lambda x:np.sqrt((x**2).mean());put(cta,A+2.25,r(vs(*QV))/r(cta))
put(fade(bed(TOT,.05),.1,.3),0);put(S["stamp"],0,.9);put(S["stamp"],A,.9);put(S["whoosh"],A+2.1,.6);put(S["ding"],A+2.45,.8)
for a,_,_ in CD[1:]: put(S["whoosh"],a,.8);put(S["ding"],a+.28,.7)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{MODE}.wav"],input=M.tobytes())
out="2_YouTube_Short_Jetpur_Chinese_Dori_9x16.mp4" if YT else "3_Instagram_Jetpur_Chinese_Dori_9x16.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","8M","-bufsize","16M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());i=0
for s in SG:
    n=int(round(s[1]*FPS))-i
    for f in frames(s[2]+".mp4",s[3],n): w(sf(i/FPS,f,s));i+=1
for j in range(int(TOT*FPS)-i): w(endf(j/FPS))
e.stdin.close();e.wait();print(out,round(TOT,2),len(cta)/SR)
