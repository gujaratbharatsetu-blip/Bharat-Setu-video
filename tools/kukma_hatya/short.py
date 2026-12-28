# Kukma murder case 9:16: python3 short.py yt|ig [preview seconds]. story, clip of the long video cut before the answer, question card
import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]];YT=MODE=="yt"
import jb
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,cv2,subprocess
def logo0(w):
    l=Image.open(jb.R+"assets/brand/bharat_setu_logo.png").convert("RGBA");l=l.crop(l.getbbox());w=int(w*.88);l=l.resize((w,int(l.height*w/l.width)),Image.LANCZOS)
    im=Image.new("RGBA",(l.width+30,l.height+30));s=Image.new("RGBA",im.size);s.paste((0,0,0,150),(15,18),l.getchannel("A"));im=s.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l,(15,15));return [np.array(im)]
jb.santa=logo0
from jb import *
LO="1_YouTube_Long_Kukma_Hatya_16x9.mp4";T=Theme(1,"કુકમા, જિ. કચ્છ");W,H=T.W,T.H;C=T.card
_a=sys.argv;sys.argv=[_a[0]]
import k as L_;sys.argv=_a;QM=L_.QM
WV=cv2.addWeighted(cv2.GaussianBlur(cv2.resize(cv2.imread("bg0.png")[:,300:705],(W,H)),(0,0),18),.14,np.full((H,W,3),255,np.uint8),.86,0)
_t=L_.RD.copy();L_.onroad(_t,L_.CAR,.57,62);_c=np.clip(_t[:,640:1248],0,255).astype(np.uint8);RDV=cv2.resize(_c,(W,H),interpolation=cv2.INTER_CUBIC)
BAG=np.array(L_.emoji("💰",430));PA,PB2=L_.pan("❓","પહેલો પ્લાન","કયો?",1,760,560),L_.pan("🔪","બીજો પ્લાન","છરી",0,760,560)
L_.T=T
A,CL=8.72,3.12;V1=43.83;CA=L_.AL+L_.IN+L_.BS_+(V1-L_.BT[0]);QE=A+CL;EL=5.35 if YT else 5.85;TOT=QE+EL;QV=(10.72,12.44)
# clip,a,b,name,start,speed,z0,z1,cx,cy,question
SG=[("a.mp4",0,2.25,"H",3,.1,1,1,0,0,0),("a.mp4",2.25,4.45,"L",3,.1,1,1,0,0,0),("a.mp4",4.45,5.85,"F",1,.9,1.05,1.2,640,420,0),("a.mp4",5.85,7.6,"K",3,.1,1,1,0,0,0),("a.mp4",7.6,A,"Q",4,.3,1.15,1.25,620,360,1)]
CD=[(0,2.2,C("કારમાં જ હત્યા!",[("કુકમાની ",0),("ગોળાઈ પાસે",1)])),(2.35,4.4,C("લેવા બોલાવ્યા!",[("પોલીસના ",0),("જણાવ્યા મુજબ",1)])),(4.55,5.8,C("મળ્યા છરીના ઘા!",[("ચાર ",0),("આરોપી",1)])),(7.7,A+1,C("શું હતો એ પ્લાન?",[("જવાબ ",0),("પોલીસે આપ્યો",1)]))]
def src(sc,off,n): return frames(sc[0],sc[4]+off*sc[5],n,sc[5])
def head():
    a,b="કુકમા","તા. ભુજ, જિ. કચ્છ";f,g=F(150),F(44,0);w,h=610,250;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head();q=open("short_base.py").read();exec(q[q.index("def shape("):q.index("if YT: QC=")])
QC=boxc(1000,170,40,530,"હત્યાનો પહેલો પ્લાન શું હતો?",100,RED,"white",24)
if YT: PL=boxc(860,118,60,1212,"નીચેની લિંક પર ક્લિક કરો",66,"white",RED,59)
else: PL=boxc(860,124,110,1225,"લિંક બાયોમાં છે",80,"white",RED,59);BIO=boxc(860,100,110,1390,"ક્લિક કરો અને જુઓ પૂરો અહેવાલ",50,DK,"white",20)
exec(q[q.index("def tn():"):q.index("LG=T.ov")].replace("1_YouTube_Long_Thumbnail_Dhoraji_Kachro.jpg","1_YouTube_Long_Kukma_Hatya_Thumbnail.jpg"))
LB=boxc(620,92,230,1226,"પૂરા વિડિયોની ઝલક",50,DK,"white",20)
f0=cv2.imread("bg0.png")[:,300:705];BG=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(f0,(135,240),interpolation=cv2.INTER_AREA),(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.42)
def story(f,u,sc):
    n=sc[3]
    if n=="H":
        z=1.0+.05*u;q=cv2.warpAffine(RDV,np.float32([[z,0,540*(1-z)],[0,z,960*(1-z)]]),(W,H));e=1040;tp=np.zeros((110,W,3),np.uint8);tp[:]=(40,205,250)
        for x in range(-150,W+100,150): cv2.fillPoly(tp,[np.array([[x,110],[x+62,110],[x+124,0],[x+62,0]],np.int32)],(30,30,30),cv2.LINE_AA)
        q[e:e+86]=tp[12:98];T.blit(q,L_.GT,30,1740);return q
    if n=="L":
        q=WV.copy();T.blit(q,BAG,540-BAG.shape[1]//2,470,ease((u+.2)/.3));L_.pop(q,L_.LK,540,1050,u-.15)
        for k in range(4): ph=(u*.6+k*.27)%1;T.blit(q,L_.MN[k%2],(60,900,130,830)[k],1150-ph*700,np.sin(ph*np.pi))
        return q
    if n=="K": q=WV.copy();L_.pop(q,PB2,540,760,u+.1);L_.pop(q,PA,540,1360,u-.45);return q
    z=sc[6]+(sc[7]-sc[6])*min(1,u/(sc[2]-sc[1]));ch=720/z;cw=ch*W/H;ox=np.clip(sc[8]-cw/2,0,1280-cw);oy=np.clip(sc[9]-ch*.42,0,720-ch);k=W/cw
    if n=="Q": f=cv2.convertScaleAbs(cv2.GaussianBlur(f,(0,0),12),alpha=.6)
    q=cv2.warpAffine(f,np.float32([[k,0,-ox*k],[0,k,-oy*k]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);q=cv2.addWeighted(q,1.4,cv2.GaussianBlur(q,(0,0),3),-.4,0)
    if sc[10]: j=ease(u/.3);z=1.5;m=cv2.resize(QM,None,fx=z,fy=z);T.blit(q,m,540-m.shape[1]/2,560+10*np.sin(u*6),j)
    return q
def clipf(c,t):
    fr=BG.copy();T.logo(fr,t);T.blit(fr,HD,0,170);b=cv2.resize(c,(W,608),interpolation=cv2.INTER_AREA)[:572];fr[604:1192]=255;fr[612:1184]=b;T.blit(fr,LB,0,1196,ease(t/.25));T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);return fr
def endf(t):
    fr=BG.copy();T.logo(fr,t);T.blit(fr,HD,0,170);T.blit(fr,QC,0,500)
    i=ease(t/.35);T.blit(fr,TN,0,680+(1-i)*140,i);r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,400-r.shape[1]//2,1085-r.shape[0]//2,ease((t-.25)/.25))
    c=2.0;j=ease((t-c+.1)/.3);T.blit(fr,PL,0,(1182 if YT else 1195)+(1-j)*50,j)
    if YT and t>c+.2: arrow(fr,ease((t-c-.2)/.5),0 if t<c+.7 else 13*np.sin((t-c-.7)*2*np.pi*1.5))
    if not YT: T.blit(fr,BIO,0,1360,ease((t-c-.4)/.3))
    return fr
def sf(x,f,sc):
    fr=story(f,x-sc[1],sc);T.blit(fr,T.ov,0,0);T.logo(fr,x);T.blit(fr,HD,0,170);(T.watermark(fr,x) if sc[3]=='F' else None);T.cards(fr,CD,x);return fr
if ST:
    o=[]
    for x in ST:
        if x>=QE: o.append(endf(x-QE))
        elif x>=A: o.append(clipf(next(frames(LO,CA+x-A,1)),x-A))
        else: sc=[s for s in SG if s[1]<=x<s[2]][0];o.append(sf(x,next(src(sc,x-sc[1],1)),sc))
    cv2.imwrite(f"st_{MODE}.jpg",np.hstack([cv2.resize(x,(405,720),interpolation=cv2.INTER_AREA) for x in o]));sys.exit()
S=sfx();M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
put(vs(0,8.7),0);put(fade(load("o.mp4",V1,V1+CL,af=BITE_AF),.03,.03),A);put(vs(*QV),QE+.06);cta=load(jb.R+"assets/brand/"+("cta_youtube" if YT else "cta_instagram")+".wav");r=lambda x:np.sqrt((x**2).mean());put(cta,QE+1.95,r(vs(*QV))/r(cta))
put(fade(bed(TOT,.05),.1,.3),0);put(S["stamp"],0,.9);put(S["whoosh"],A,.8);put(S["stamp"],QE,.9);put(S["whoosh"],QE+1.9,.6);put(S["ding"],QE+2.25,.8)
for a,_,_ in CD[1:]: put(S["whoosh"],a,.8);put(S["ding"],a+.28,.7)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{MODE}.wav"],input=M.tobytes())
out="2_YouTube_Short_Kukma_Hatya_9x16.mp4" if YT else "3_Instagram_Kukma_Hatya_9x16.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","8M","-bufsize","16M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());i=0
for sc in SG:
    n=int(round(sc[2]*FPS))-i
    for f in src(sc,0,n): w(sf(max(i/FPS,sc[1]),f,sc) if i/FPS<A else sf(A-.01,f,sc));i+=1
for j,f in enumerate(frames(LO,CA,round(CL*FPS))): w(clipf(f,j/FPS));i+=1
for j in range(int(TOT*FPS)-i): w(endf(j/FPS))
e.stdin.close();e.wait();print(out,round(TOT,2),r(cta))
