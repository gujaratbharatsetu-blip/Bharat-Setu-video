# Dudhala (Dhari) leopard attack, 30 Dec 2026: 16:9 long video. python3 k.py [preview seconds...]
import sys,os,math,subprocess
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,cv2
import jb
R=jb.R
jb.santa=lambda w:[np.zeros((10,10,4),np.uint8)]
from gfx import *
src=open(R+"tools/una_nilgai/k.py").read()
T=Theme(False,"દુધાળા, તા. ધારી, જિ. અમરેલી");W,H=T.W,T.H
exec(src[src.index("def _lg(w):"):src.index("AL,BE,IN,EN=")])
AL,BE,IN,EN=6.95,82.7,4.0,5.3;TOT=BE+IN+EN
exec(src[src.index("def _wm(fr,G):"):src.index("SHOT=lambda p:p")])
TG=tag("ગ્રાફિક્સ");TGs=tag("ગ્રાફિક્સ (પ્રતીકાત્મક)")
# ---- night scene ----
def night(W,H):
    g=np.linspace(0,1,H)[:,None,None];a=np.array((8,12,34),np.float32);b=np.array((28,44,78),np.float32)
    im=Image.fromarray(np.repeat((a+(b-a)*g).astype(np.uint8),W,1));d=ImageDraw.Draw(im);r=np.random.default_rng(3)
    for _ in range(160): x,y=r.integers(0,W),r.integers(0,int(H*.45));d.ellipse((x,y,x+3,y+3),fill=(200,210,235))
    d.ellipse((W*.07,H*.24,W*.07+130,H*.24+130),fill=(245,240,205));gy=int(H*.70);d.rectangle((0,gy,W,H),fill=(14,28,22))
    for x in range(-40,W+40,115): h=r.integers(90,220);d.ellipse((x,gy-h,x+170,gy+30),fill=(9,22,18))
    return im,gy
NB,GY=night(W,H)
def cot(d,x,y):
    for dx in(20,500): d.rectangle((x+dx,y,x+dx+22,y+130),fill=(120,78,40))
    d.rounded_rectangle((x,y-12,x+542,y+28),10,fill=(160,108,58))
    d.rounded_rectangle((x+40,y-70,x+470,y-8),30,fill=(70,95,150));d.ellipse((x+440,y-112,x+530,y-22),fill=(214,160,120));d.pieslice((x+440,y-116,x+530,y-26),200,350,fill=(235,235,235))
LP=emoji("🐆",330)
def NIGHT(t,a,b,mode=None):
    im=NB.copy().convert("RGBA");d=ImageDraw.Draw(im);cx,cy=1080,GY+20;cot(d,cx,cy)
    u=t-a
    if t<19.4:  # leopard creeps in from the left, then leaps
        x=-360+min(1,u/2.2)*720+ (ease((t-18.1)/.5)*420 if t>18.1 else 0);y=GY-170+ (-160*math.sin(math.pi*min(1,max(0,(t-18.1)/.6))));q=LP.transpose(Image.FLIP_LEFT_RIGHT)
        im.alpha_composite(q,(int(max(-q.width+1,x)) if x>0 else 0,int(y))) if x>-q.width else None
        d=ImageDraw.Draw(im)
        if u<2.3: txt(d,cx+420,cy-190-10*math.sin(t*3),"Zzz",80,(220,230,255))
        txt(d,960,170,"રાત્રે 10 થી 11 વાગ્યે",90,"white")
    else:       # family shouts, leopard runs away
        k=ease((t-20.6)/1.8);x=860-k*1300;q=LP
        if x+q.width>10: im.paste(q,(int(x),GY-170),q)
        d=ImageDraw.Draw(im)
        for i,(px,py) in enumerate(((1450,380),(1140,300),(1660,520))):
            if t>19.4+i*.35:
                s=1+.06*math.sin(t*18+i);d.ellipse((px-150*s,py-70*s,px+150*s,py+70*s),fill="white");txt(d,px,py,"બચાવો!",66,RED)
        txt(d,700,170,"પરિવારની બૂમાબૂમ",90,"white")
    fr=np.array(im.convert("RGB"))[...,::-1].copy();T.blit(fr,TGs,40,215);return fr
CAGE_T=38.9
def CAGE(t,a,b):
    im=NB.copy().convert("RGBA");d=ImageDraw.Draw(im);y=-520+ease((t-40.0)/.8)*520+GY-430
    for x in range(660,1261,75): d.line((x,y,x,y+430),fill=(196,200,208),width=16)
    d.rectangle((640,y-20,1280,y+14),fill=(150,154,162));d.rectangle((640,y+420,1280,y+450),fill=(150,154,162))
    txt(d,960,130,"કરમદડી રાઉન્ડમાં પાંજરું",88,"white")
    if t>42.4:
        d.rounded_rectangle((390,215,950,335),22,fill="white");txt(d,670,278,"પાણી પહેલાં પાળ",68,DK)
        if t>44.5: d.line((420,280,420+500*ease((t-44.5)/.4),280),fill=RED,width=14)
    if t>45.3:
        d.rounded_rectangle((1000,215,1690,335),22,fill=RED);txt(d,1345,278,"હુમલા પછી પાંજરું!",68,"white")
    fr=np.array(im.convert("RGB"))[...,::-1].copy();T.blit(fr,TGs,40,215);return fr
MapScene.PIN=(612,812);MS=MapScene(T)
KL=box(700,160,lambda im,d,p:(txt(d,p+350,p+58,"દુધાળા",84,RED),txt(d,p+350,p+128,"દલખાણીયા રેન્જ, ધારી ગીર પૂર્વ",42,GR,0)))
def MAP(t,a,b): fr=MS.frame(t,a-.3,b);pop(fr,KL,W/2+520,H*.46,t-a-.7);return fr
SAR=multi(hd("સરસિયા રેન્જ",RED),[(pan("🦁","સિંહણનો","યુવતી પર હુમલો",w=760),25.9)],label="ગ્રાફિક્સ")
TWO=multi(hd("એક જ દિવસમાં",DK),[(pan("🐆","દીપડો","દુધાળા",w=600),29.95),(pan("🦁","સિંહણ","સરસિયા રેન્જ",1,w=600),30.6)])
TEA=multi(hd("પણ થોભો..."),[(box(1400,480,lambda im,d,p:(im.alpha_composite(emoji("🤫",170),(p+615,p+40)),txt(d,p+700,p+340,"અસલી વાત હજી બાકી છે",120,RED,mw=1340))),47.3)])
PAST=multi(hd("આ પહેલી ઘટના નથી",RED),[(pan("🐆","નાગધ્રા, ધારી","બાળક પર · નવેમ્બર",w=570),51.6),(pan("🐆","દેવળા, ધારી","બાળકી પર · નવેમ્બર",w=570),55.0),(pan("🐆","ચતુરી, ખાંભા","વૃદ્ધ ખેડૂત · 1 ડિસે.",1,w=570),58.6)],big("સ્રોત: સમાચાર અહેવાલો",GR,46),51.6,label="ગ્રાફિક્સ")
def cnt(v): return box(820,470,lambda im,d,p:(txt(d,p+410,p+190,str(v),230,"white"),txt(d,p+410,p+385,"લોકોનાં મોત",76,"white")),1)
C11=[cnt(int(11*ease(k/20))) for k in range(21)]
STH=hd("સિંહના હુમલા: રાજ્યમાં",DK);STN=big("જાન્યુઆરીથી 11 મહિના, 2026 · સ્રોત: ગુજરાત સમાચાર, 6 ડિસેમ્બર",GR,46)
def STAT(t,a,b):
    fr=WB.copy();T.blit(fr,STH,0,0,min(1,(t-a)/.25))
    if t>63.6: pop(fr,C11[min(20,int((t-63.6)*12))],960,560,t-63.6)
    T.blit(fr,STN,0,0,ease((t-a-.4)/.3));T.blit(fr,TG,40,215);return fr
def ldr(path,name,role): return person(path,name,role,0,w=540)
P=R+"assets/people/"
ASK=multi(hd("જવાબ આપો",RED),[(ldr(P+"arjun_modhwadia_van_mantri.png","અર્જુન મોઢવાડિયા","વન અને પર્યાવરણ મંત્રી"),68.8),(ldr(P+"pravin_mali_mos_forest_cutout.png","પ્રવીણ માળી","રાજ્યકક્ષાના વન મંત્રી"),71.8),(ldr(P+"jv_kakadiya_mla_dhari_cutout.png","જે. વી. કાકડિયા","ધારાસભ્ય, ધારી"),73.4)],label="ફાઇલ ફોટા")
def SONG(lines):
    ims=[layer(lambda im,d,l=l:(d.rounded_rectangle((300,770,1620,920),30,fill=(178,14,28,235)),txt(d,960,845,l,70,"white",mw=1180))) for l,_,_ in lines];N=np.array(emoji("🎵",90))
    def f(fr,t):
        for im,(l,a,b) in zip(ims,lines):
            if a<=t<b:
                T.blit(fr,im,0,0,min(1,(t-a)/.25))
                for i,x in enumerate((170,1660)): T.blit(fr,N,x,800+28*math.sin(t*7+i*2))
    return f
SG=SONG([("દીપડો આવે રાતમાં, સિંહણ આવે દા'ડે,",32.1,35.0),("સાહેબ આવે પાંજરું લઈ, હુમલો થાય ત્યારે!",35.0,38.6)])
def wide(f):
    bg=cv2.resize(f,(W,H));bg=(cv2.GaussianBlur(bg,(0,0),30)*.45).astype(np.uint8);return bg
fn=dict(MAP=MAP,NIGHT=NIGHT,CAGE=CAGE,SAR=SAR,TWO=TWO,TEA=TEA,PAST=PAST,STAT=STAT,ASK=ASK)
IMG={}
PH={"lp1":"stock/rajkot_zoo_dipdo/leopard_gir_kmh4321.jpg","lp2":"stock/timbi_gauchar/leopard_geoff_brooks.jpg","ln1":"graphics/gir_lions/lioness_roar_vivek_doshi.jpg","ln2":"graphics/gir_lions/lioness_road_mihir_kalyani.jpg","ln3":"graphics/gir_lions/lioness_portrait_vivek_doshi.jpg","farm":"stock/timbi_gauchar/dry_farm_land_satish_dharmavarapu.jpg"}
def img(n):
    if n not in IMG:
        if n in PH:
            q=cv2.imread(R+"assets/"+PH[n]);k=max(1920/q.shape[1],1080/q.shape[0]);q=cv2.resize(q,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC);y,x=(q.shape[0]-1080)//2,(q.shape[1]-1920)//2;IMG[n]=q[y:y+1080,x:x+1920]
        else: IMG[n]=cv2.imread(n+".png")
    return IMG[n]
v=lambda a,b,c,o:("s",(c,o),a,b);i_=lambda a,b,n,cx=.5,cy=.5,z=1.:("i",(n,cx,cy,z),a,b);g=lambda n,a,b:(n,None,a,b)
SA=[v(0,1.7,"d1",10.0),i_(1.7,2.55,"lp1",.5,.5,1.12),v(2.55,4.95,"d1",6.2),v(4.95,AL,"d2",2.0)]
SB=[g("MAP",AL,11.2),v(11.2,13.6,"d2",8.0),v(13.6,15.8,"d1",12.0),g("NIGHT",15.8,18.15),i_(18.15,19.5,"lp1",.55,.5,1.15),g("NIGHT",19.5,23.0),
v(23.0,24.2,"d2",27.0),v(24.2,25.5,"d4",0.5),g("SAR",25.5,27.6),i_(27.6,29.85,"ln1",.5,.5,1.05),g("TWO",29.85,32.1),
i_(32.1,33.6,"lp2",.45,.5,1.1),i_(33.6,35.05,"ln2",.5,.5,1.15),v(35.05,36.9,"d1",1.0),i_(36.9,38.7,"ln3",.5,.45,1.05),
g("CAGE",38.7,41.6),v(41.6,42.6,"d1",15.2),g("CAGE",42.6,47.2),g("TEA",47.2,49.3),i_(49.3,51.0,"lp2",.4,.5,1.2),
g("PAST",51.0,53.6),i_(53.6,54.95,"lp1",.6,.45,1.1),g("PAST",54.95,57.4),v(57.4,58.6,"d2",45.0),g("PAST",58.6,61.4),
i_(61.4,63.55,"ln1",.55,.4,1.2),g("STAT",63.55,68.5),g("ASK",68.5,75.4),i_(75.4,77.0,"farm",.5,.5,1.05),v(77.0,78.6,"d1",13.0),v(78.6,80.3,"d2",62.0),v(80.3,BE,"d4",6.0)]
LA=[(0,2.3,C_("ઊંઘ પણ જોખમી!",[("ધારી પંથકમાં ",0),("શું બન્યું?",1)])),(2.55,4.85,C_("અડધી રાતે બૂમો!",[("ઘરના લોકો ",0),("કેમ જાગ્યા?",1)])),(5.05,AL+1,C_("જુઓ પૂરો અહેવાલ",[("અસલી વાત ",0),("અંદર છે",1)]))]
LB=[(11.3,13.3,C_("વાડીમાં સૂતા હતા",[("તુલસીશ્યામ ",0),("રોડ પર",1)])),(13.5,15.75,C_("લાખાભાઈ ગોહિલ",[("ઉંમર ",0),("65 વર્ષ",1)])),(23.05,25.45,C_("લાખાભાઈને ઈજા",[("દીપડાનો ",0),("હુમલો",1)])),
(49.4,50.95,C_("પહેલી ઘટના નથી",[("યાદી ",0),("લાંબી છે",1)])),(75.6,80.2,C_("સૂવું કે જાગવું?",[("ખેડૂત ",0),("ક્યાં જાય?",1)])),(80.4,BE+1,C_("જવાબ કોણ આપશે?",[("કોમેન્ટમાં ",0),("લખો",1)]))]
exec("def endcard():\n"+src[src.index('    e=Image.new("RGB",(W,H),"white")'):src.index("EC=endcard()")])
EC=endcard()
def clip(c,o,n): return frames(c+".mp4",o,n)
def raw(sc,f,t,mute):
    n,p,a,b=sc
    if n=="s": q=T.fit(f,.5,.5,1.0+.02*(t-a))
    elif n=="i": q=T.fit(img(p[0]),p[1],p[2],p[3]*(1+.022*(t-a)))
    else: q=fn[n](t,a,b)
    if mute: q=cv2.addWeighted(q,.8,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.2,-3)
    if sc[0]=="i" and p[0] in PH: T.blit(q,FF,40,215)
    if sc[0]=="s" and p[0]=="d4": T.blit(q,HT,40,215)
    return q
FF=tag("ફાઇલ ફોટો");HT=tag("શાંતાબા જનરલ હોસ્પિટલ, અમરેલી")
def _rp(im,d,p):
    d.rounded_rectangle((p,p,p+620,p+150),20,fill="white");d.rounded_rectangle((p,p,p+18,p+150),9,fill=RED)
    txt(d,p+325,p+40,"અહેવાલ",40,GR,0);txt(d,p+325,p+105,"પત્રકાર રસીદ સુમરા",54,RED,mw=570)
RPT=box(620,150,_rp)
def draw(fr,part,t,n):
    T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,t)
    if n=="i": T.watermark(fr,t)
    if part=="B" and 77.0<=t: T.blit(fr,RPT,40,190,min(1,(t-77.0)/.3))
    T.cards(fr,LA if part=="A" else LB,t)
    if part=="B": SG(fr,t)
def its(sc,off,n): return clip(sc[1][0],sc[1][1]+off,n) if sc[0]=="s" else (None for _ in range(n))
def play(S,part,sink):
    prev=None;i=int(round(S[0][2]*FPS))
    for sc in S:
        n=int(round(sc[3]*FPS))-i
        for j,f in enumerate(its(sc,0,n)):
            t=i/FPS;fr=raw(sc,f,max(t,sc[2]),part=="A")
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j==n-1: last=fr.copy()
            draw(fr,part,t,sc[0]);sink(fr);i+=1
        prev=last
def still(t):
    if t>=BE: return EC.copy()
    part="A" if t<AL else "B";sc=[q for q in(SA if t<AL else SB) if q[2]<=t<q[3]][0];f=next(iter(its(sc,t-sc[2],1)));fr=raw(sc,f,t,part=="A");draw(fr,part,t,sc[0]);return fr
if __name__=="__main__":
    ST=[float(x) for x in sys.argv[1:]]
    if ST:
        r=[cv2.resize(still(x),(640,360),interpolation=cv2.INTER_AREA) for x in ST]
        while len(r)%3: r.append(np.zeros_like(r[0]))
        cv2.imwrite("st.jpg",np.vstack([np.hstack(r[i:i+3]) for i in range(0,len(r),3)]));print(TOT);sys.exit()
    M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
    def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    def fade(x,a=.01,b=.04):
        x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
    put(fade(load("voice.wav",0,82.5)),0)
    put(load(R+"assets/brand/redlogo.wav")[:int(IN*SR)],BE,.55)
    put(load(R+"assets/brand/closing_voice.wav"),BE+IN,1.9);put(S["ding"],BE+IN+1.2,.6)
    for sc in SA+SB:
        if sc[0]=="s" and sc[1][0][0]=="c": put(fade(load(sc[1][0]+".mp4",sc[1][1],sc[1][1]+min(sc[3]-sc[2],3),"loudnorm=I=-28:TP=-6"),.15,.2),sc[2],.08)
    put(fade(bed(TOT),.3,.6),0,.9);put(S["stamp"],.1,.9)
    for a,_,_ in LA[1:]+LB: put(S["whoosh"],a,.8);put(S["ding"],a+.28,.7)
    for x in(1.7,27.6,32.1,33.6,36.9,49.3,53.6,61.4,75.4,15.8,18.1,25.9,29.95,30.6,40.0,45.3,47.3,51.6,55.0,58.6,63.6,68.8,71.8,73.4): put(S["whoosh"],x-.1,.5);put(S["stamp"],x+.1,.8)
    M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
    out="1_YouTube_Long_Dudhala_Dipdo_16x9.mp4"
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","21","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
    w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w);play(SB,"B",w)
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v",str(int(IN*30)),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
    for _ in range(int(EN*FPS)): w(EC)
    e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
