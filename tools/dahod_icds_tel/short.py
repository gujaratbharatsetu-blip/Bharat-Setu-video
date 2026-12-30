# 9:16: python3 short.py yt|ig [preview seconds]
import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]];YT=MODE=="yt"
from com import *
import com
T=theme(True);W,H=T.W,T.H;C=T.card
def shape(w,h,fn):
    k=3;im=Image.new("RGBA",(w*k,h*k));fn(ImageDraw.Draw(im),k);return np.array(im.resize((w,h),Image.LANCZOS))
def boxc(w,h,x,y,t,z,fg,bg,rad):
    im=Image.new("RGBA",(W,H));im.alpha_composite(shadowed(w,h,30,rad,150,12),(x-30,y-30));d=ImageDraw.Draw(im);d.rounded_rectangle((x,y,x+w,y+h),rad,fill=bg);f=F(z)
    while tl(t,f)>w-70: f=F(f.size-2)
    d.text((x+w/2,y+h/2+4),t,font=f,fill=fg,anchor="mm");return np.array(im)[y-30:y+h+40]
B=open(R+"tools/upleta_king/short_base.py").read();exec(B[B.index("PB=["):B.index("def boxc(")]);exec(B[B.index("P0,P1,P2,P3"):B.index("LG=T.ov")])
QC=boxc(1000,170,40,530,"બાળકોનો હક કોણે ખાધો?" if False else "યાર્ડ સુધી કોણે પહોંચાડ્યો?",100,RED,"white",24)
if YT: PL2=boxc(860,118,60,1212,"નીચેની લિંક પર ક્લિક કરો",66,"white",RED,59)
else: PL2=boxc(860,124,110,1225,"લિંક બાયોમાં છે",80,"white",RED,59);BIO=boxc(860,100,110,1390,"ક્લિક કરો અને જુઓ પૂરો અહેવાલ",50,DK,"white",20)
def tn():
    w,h=790,445;x,y=145,735;im=Image.new("RGBA",(W,H));im.alpha_composite(shadowed(w+16,h+16,40,24,170,18),(x-48,y-48));ImageDraw.Draw(im).rounded_rectangle((x-8,y-8,x+w+8,y+h+8),22,fill="white")
    t=Image.open("1_YouTube_Long_Dahod_Tel_Thumbnail.jpg").convert("RGB").resize((w,h),Image.LANCZOS);m=Image.new("L",(w,h));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),16,fill=255);im.paste(t,(x,y),m);return np.array(im)[680:1240]
TN=tn();HD=place(T)
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
# hook, teaser from the long video, question
A0,A1=0.0,5.25; K0,K1=24.33,27.0; Q0,Q1=94.26,98.92
A=A1-A0;QE=A+(K1-K0)+.1;EL=(Q1-Q0)+(3.1 if YT else 3.55)+.6;TOT=QE+EL
I={n:ph(n) for n in ["rickshaw_back","rickshaw_front","tins_labels_1","tins_labels_2","rickshaw_side"]}
SG=[("tins_labels_1",0,1.7,.66),("tins_labels_1",1.7,2.7,.37),("rickshaw_back",2.7,A,.42),("rickshaw_front",A,QE,.42)]
CD=[(0,2.65,C("વેચવું ગુનો!",[("ડબા પર ",0),("લખ્યું છે",1)])),(2.7,A,C("તો યાર્ડમાં કેમ?",[("રેંકડો ",0),("શું કરે છે?",1)])),(A+.05,QE+.3,C("ફરવા આવ્યા?",[("સરકારી તેલના ",0),("ડબા",1)]))]
def sf(t):
    n,a,b,cx=[s for s in SG if s[1]<=t<s[2]][0];fr=T.fit(I[n],cx,.55,1.02+.04*(t-a))
    T.blit(fr,T.ov,0,0);T.logo(fr,t);T.blit(fr,HD,0,175)
    w=T.wm.shape[1];T.blit(fr,T.wm,40,880,.7);T.cards(fr,CD,t);return fr
BG=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(T.fit(I["tins_labels_2"],.5),(135,240),interpolation=cv2.INTER_AREA),(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.42)
def endf(t):
    fr=BG.copy();T.logo(fr,t+QE);T.blit(fr,HD,0,175);T.blit(fr,QC,0,500)
    i=ease(t/.35);T.blit(fr,TN,0,680+(1-i)*140,i);r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,400-r.shape[1]//2,1085-r.shape[0]//2,ease((t-.25)/.25))
    c=Q1-Q0+.1;j=ease((t-c+.1)/.3);T.blit(fr,PL2,0,(1182 if YT else 1195)+(1-j)*50,j)
    if YT and t>c+.2: arrow(fr,ease((t-c-.2)/.5),0 if t<c+.7 else 13*np.sin((t-c-.7)*2*np.pi*1.5))
    if not YT: T.blit(fr,BIO,0,1360,ease((t-c-.4)/.3))
    return fr
def still(t): return endf(t-QE) if t>=QE else sf(t)
if ST:
    cv2.imwrite(f"st_{MODE}.jpg",np.hstack([cv2.resize(still(x),(405,720),interpolation=cv2.INTER_AREA) for x in ST]));sys.exit()
S=sfx();M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
put(vs(A0,A1),0);put(vs(K0,K1),A);put(vs(Q0,Q1),QE+.1)
cta=load(R+"assets/brand/"+("cta_youtube" if YT else "cta_instagram")+".wav");r=lambda x:np.sqrt((x**2).mean());put(cta,QE+(Q1-Q0)+.25,r(vs(Q0,Q1))/r(cta))
put(fade(bed(TOT,.05),.1,.3),0);put(S["stamp"],0,.9);put(S["whoosh"],A,.8);put(S["stamp"],QE,.9);put(S["whoosh"],QE+Q1-Q0,.6);put(S["ding"],QE+Q1-Q0+.4,.8)
put(S["whoosh"],2.7,.8);put(S["ding"],2.98,.7)
mixdown(M,f"mix_{MODE}.wav")
out=("2_YouTube_Short_" if YT else "3_Instagram_")+"Dahod_Tel_9x16.mp4"
e=writer(out,W,H,f"mix_{MODE}.wav","20")
for i in range(int(TOT*30)): e.stdin.write(still(i/30).tobytes())
e.stdin.close();e.wait();print(out,round(TOT,2))
