import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]];YT=MODE=="yt"
import jb
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,cv2,subprocess
def logo0(w):
    l=Image.open(jb.R+"assets/brand/bharat_setu_logo.png").convert("RGBA");l=l.crop(l.getbbox());w=int(w*.80);l=l.resize((w,int(l.height*w/l.width)),Image.LANCZOS)
    im=Image.new("RGBA",(l.width+30,l.height+30));s=Image.new("RGBA",im.size);s.paste((0,0,0,150),(15,18),l.getchannel("A"));im=s.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l,(15,15));return [np.array(im)]
jb.santa=logo0
from jb import *
D=jb.R+"videos/2026-12-27-jafrabad-medical-camp/"
SH=D+"2_YouTube_Short_Jafrabad_Medical_Camp_9x16.mp4";LO=D+"1_YouTube_Long_Jafrabad_Medical_Camp_16x9.mp4"
T=Theme(1,"જાફરાબાદ, અમરેલી");W,H=T.W,T.H
A,CA,CL=5.7,50.52,2.42;QE=A+CL;EL=4.6 if YT else 4.95;TOT=QE+EL
def head():
    a,b="જાફરાબાદ","તા. જાફરાબાદ, જિ. અમરેલી";f,g=F(142),F(50,0);w=int(max(tl(a,f),tl(b,g)))+70;h=250;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head();q=open("short_base.py").read();exec(q[q.index("def shape("):q.index("if YT: QC=")])
QC=boxc(1000,170,40,530,"બિલ કેટલું આવ્યું?",104,RED,"white",24)
if YT: PL=boxc(860,118,60,1212,"નીચેની લિંક પર ક્લિક કરો",66,"white",RED,59)
else: PL=boxc(860,124,110,1225,"લિંક બાયોમાં છે",80,"white",RED,59);BIO=boxc(860,100,110,1390,"ક્લિક કરો અને જુઓ પૂરો અહેવાલ",50,DK,"white",20)
exec(q[q.index("def tn():"):q.index("LG=T.ov")].replace("1_YouTube_Long_Thumbnail_Dhoraji_Kachro.jpg",D+"1_YouTube_Long_Jafrabad_Medical_Camp_Thumbnail.jpg"))
LB=boxc(620,92,230,1226,"પૂરા વિડિયોની ઝલક",50,DK,"white",20)
f0=next(frames(SH,1.0,1));BG=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(f0[560:1160,120:458],(135,240),interpolation=cv2.INTER_AREA),(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.42)
def clipf(c,t):
    fr=BG.copy();T.logo(fr,t);T.blit(fr,HD,0,170);h=572;c=c.copy();c[:260,1590:]=c[:260,1585:1586]
    k=1080/1920;M=np.float32([[k,0,0],[0,k,0]]);b=cv2.warpAffine(c,M,(W,h),flags=cv2.INTER_AREA)
    fr[604:1192]=255;fr[612:612+h]=b;T.blit(fr,LB,0,1196,ease(t/.25));T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);return fr
def endf(t):
    fr=BG.copy();T.logo(fr,t);T.blit(fr,HD,0,170);T.blit(fr,QC,0,500)
    i=ease(t/.35);T.blit(fr,TN,0,680+(1-i)*140,i);r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,725-r.shape[1]//2,957-r.shape[0]//2,ease((t-.25)/.25))
    j=ease((t-1.15)/.3);T.blit(fr,PL,0,(1182 if YT else 1195)+(1-j)*50,j)
    if YT and t>1.4: arrow(fr,ease((t-1.4)/.5),0 if t<1.9 else 13*np.sin((t-1.9)*2*np.pi*1.5))
    if not YT: T.blit(fr,BIO,0,1360,ease((t-1.6)/.3))
    return fr
if ST:
    o=[endf(x-QE) if x>=QE else clipf(next(frames(LO,CA+x-A,1)),x-A) for x in ST];cv2.imwrite(f"/home/claude/ex/st_{MODE}.jpg",np.hstack([cv2.resize(x,(450,800),interpolation=cv2.INTER_AREA) for x in o]));sys.exit()
S=sfx();M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load(jb.R+"tools/jafrabad_medical_camp/voice.mp3",0,12,"highpass=f=80,equalizer=f=250:t=q:w=1:g=-2.5,equalizer=f=3200:t=q:w=1:g=3,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,loudnorm=I=-16:TP=-1.5")
if len(vo)>12.5*SR: raise SystemExit("rate?")
vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
mu=load(jb.R+"assets/music/lokdayro_instrumental_90s.mp3",8,8+EL);mu*=.035/np.sqrt((mu**2).mean())
put(fade(load(SH,0,A)),0);put(fade(load(LO,CA,CA+CL),.02,.03),A);put(S["whoosh"],A,.8)
put(fade(mu,.05,.4),QE);put(S["stamp"],QE,.9);put(vs(5.80,6.86),QE+.08);put(S["whoosh"],QE+1.15,.7);put(S["ding"],QE+1.45,.9)
if YT: put(S["ding"],QE+1.95,.6)
cta=load(jb.R+"assets/brand/"+("cta_youtube" if YT else "cta_instagram")+".wav");q0=vs(5.80,6.86);r=lambda x:np.sqrt((x**2).mean());g=r(q0)/r(cta);print("gain",g);put(cta,QE+1.2,g)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{MODE}.wav"],input=M.tobytes())
out="/home/claude/ex/"+("Namuno_YouTube_Short.mp4" if YT else "Namuno_Instagram.mp4")
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","8M","-bufsize","16M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
for f in frames(SH,0,int(A*30)): w(f)
for i,f in enumerate(frames(LO,CA,round(CL*30))): w(clipf(f,i/30))
for i in range(int(EL*30)): w(endf(i/30))
e.stdin.close();e.wait();print(out,TOT)
