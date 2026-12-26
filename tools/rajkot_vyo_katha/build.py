import sys,os,math
from gfx import *
from repcard import rep
FMT=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=FMT=="916";T=Theme(V,"રાજકોટ" if V else "VYO ભાગવત કથા, રાજકોટ");W,H=T.W,T.H
AL,IN=12.3,4.3;V0=12.65;B=lambda v:v-V0
END=B(81.2);TOT=AL+IN+END+5.3
CL={"a":"a.mp4","b":"b.mp4"};GFX=("MAP","OXY","CHAIR")
# clip,start,speed,t0,t1,zoom,cx,cy
SA=[("b",66.7,1,0,2.1,1.25,.55,.35),("a",84.6,1,2.1,4.35,1.0,.5,.4),("a",24.7,1,4.35,6.6,1.0,.5,.5),("a",90.0,1,6.6,8.85,1.0,.5,.4),("b",67.4,.9,8.85,10.75,1.45,.56,.3),("a",92.7,1,10.75,AL,1.0,.5,.5)]
_=[("MAP",0,1,12.65,15.0),("b",45.0,.95,15.0,17.85),("b",83.8,.95,17.85,21.45),("b",3.9,.95,21.45,24.95),("b",95.2,.95,24.95,27.4),("a",26.8,1,27.4,30.7),("a",1.3,1,30.7,34.05),("a",11.1,1,34.05,37.15,1.1),
("a",52.7,1,37.15,39.2),("a",56.2,1,39.2,42.05),("a",100.5,1,42.05,45.15),("a",84.6,1,45.15,46.8),("b",66.7,.95,46.8,49.75,1.2,.55,.35),("OXY",0,1,49.75,53.5),("b",73.9,.95,53.5,56.5),("a",92.7,1,56.5,60.4),("b",38.0,.95,60.4,62.3),("b",77.6,.8,62.3,64.4),
("b",101.0,.9,64.4,67.1),("a",80.8,1,67.1,69.9),("b",70.0,.95,69.9,72.0),("CHAIR",0,1,72.0,74.0),("b",56.1,.95,74.0,76.6),("a",20.5,1,76.6,78.2),("a",36.8,1,78.2,79.5),("b",88.0,.95,79.5,81.2)]
SC=[(*s[:3],B(s[3]),B(s[4]),*(s[5:] or (1.,)),*((.5,.45) if len(s)<8 else ())) for s in _]
C_=T.card
def cardsB(L): return [(B(a),B(b),C_(x,y)) for a,b,x,y in L]
LA=[(0,1.95,C_("ચૂંટણીનો મંચ નહીં!",[("આ હતો ",0),("કથાનો મંચ",1)])),(2.15,4.2,C_("સાચું બોલી ગયા!",[("નેતાજી ",0),("કથામાં",1)])),(4.55,6.5,C_("હજારોની મેદની!",[("રાજકોટમાં ",0),("કથા મહોત્સવ",1)])),(6.7,8.7,C_("હર્ષ સંઘવી",[("નાયબ મુખ્યમંત્રી, ",1),("ગુજરાત",0)])),(8.95,10.7,C_("ખુરશી વિશે શું કહ્યું?",[("જવાબ ",0),("વિચારતા કરી દેશે",1)])),(10.9,AL+1,C_("પૂરો અહેવાલ",[("જવાબ માટે ",0),("જુઓ",1)]))]
LC=cardsB([(12.8,14.9,"રાજકોટ",[("વલ્લભ યુથ ઓર્ગેનાઈઝેશન ",0),("(VYO)",1)]),(15.15,17.75,"પ્રેરણા મહોત્સવ",[("સૌરાષ્ટ્ર ",0),("હિન્દુ વૈષ્ણવ",1)]),(18.0,21.3,"વ્રજરાજકુમારજી",[("પૂજ્યપાદ ગોસ્વામી 108, ",0),("વ્યાસાસને",1)]),(21.6,24.8,"1008 પોથીજી",[("શ્રીમદ્ ",0),("ભાગવત કથા",1)]),(25.1,27.3,"માત્ર 5 દિવસમાં...",[("અહેવાલો ",0),("મુજબ",1)]),
(30.95,33.9,"હર્ષ સંઘવી પહોંચ્યા",[("મહોત્સવનો ",0),("છઠ્ઠો દિવસ",1)]),(34.3,37.0,"જયેશ રાદડીયા",[("મુખ્ય ",0),("મનોરથી",1)]),(37.3,39.1,"માથું નમાવ્યું",[("વ્યાસપીઠ ",0),("સામે",1)]),(39.4,41.95,"આશીર્વાદ લીધા",[("વ્રજરાજકુમારજી ",0),("મહોદયના",1)]),
(42.35,45.0,"VYO World એપ",[("કથાના મંચ પરથી ",0),("લોન્ચ",1)]),(45.3,46.7,"યાદ કરાવ્યું...",[("કોરોનાના ",0),("એ દિવસો",1)]),(47.0,49.65,"ઓક્સિજન માટે તડપ!",[("કોરોનાકાળની ",0),("વાત",1)]),(51.15,53.4,"29 ઓક્સિજન પ્લાન્ટ",[("VYOએ ",0),("ઊભા કર્યા હતા",1)]),
(53.75,56.4,"હવે એ વાત...",[("જેની તમે ",0),("રાહ જુઓ છો",1)]),(57.9,60.3,"હોદ્દો કામચલાઉ!",[("સત્તા અને હોદ્દા વિશે ",0),("સંઘવી",1)]),(60.55,62.2,"કાયમી તો સત્સંગ!",[("કથાના ",0),("મંચ પરથી",1)]),(62.55,64.3,"વાત સોના જેવી!",[("વાહ ",0),("નેતાજી!",1)]),
(70.45,71.9,"ગંભીર પ્રશ્ન",[("હવે ",0),("તમને",1)]),(72.25,73.9,"ખુરશી કામચલાઉ!",[("નેતાઓને ",0),("ક્યારે યાદ આવે?",1)]),(78.45,79.45,"કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ શું?",1)])])
def crowd(T):
    w,h=1240,250;out=[]
    for n in("1 લાખ","2 લાખ","3 લાખ","4 લાખ","5 લાખ","5.5 લાખ+"):
        im,d,p=base(w,h);e=emoji("🙏",150);im.alpha_composite(e,(p+60,p+int(h/2-e.height/2)));cx=p+w*.6
        d.text((cx,p+h*.38),n,font=F(122),fill=RED,anchor="mm");d.text((cx,p+h*.80),"વૈષ્ણવોએ લાભ લીધો (અહેવાલો મુજબ)",font=F(40,0),fill=DK,anchor="mm");out.append(im)
    return out
def two(l,le,r,re,q=0):
    w,h=1240,270;out=[];f=F(50)
    for k in(1,2):
        im,d,p=base(w,h);m=p+w/2
        if k==2: d.rounded_rectangle((m,p,p+w,p+h),22,fill=RED);d.rectangle((m,p,m+30,p+h),fill=RED)
        else: d.line((m,p+40,m,p+h-40),fill=(214,215,220),width=4)
        a=emoji(le,120);im.alpha_composite(a,(int(p+w/4-a.width/2),p+28));y=p+h-56;d.text((p+w/4,y),l,font=f,fill=GR,anchor="mm")
        if k==2: b=emoji(re,120);im.alpha_composite(b,(int(p+w*3/4-b.width/2),p+28));d.text((p+w*3/4,y),r,font=f,fill="white",anchor="mm")
        else: d.text((p+w*3/4,p+h/2),"?",font=F(110),fill=(214,215,220),anchor="mm")
        out.append(im)
    return out
ST=[States(T,crowd(T),[B(x) for x in(27.6,27.85,28.1,28.3,28.5,28.7)],B(30.6)),States(T,two("કથાના મંડપમાં જ્ઞાન","🪔","સચિવાલય પહોંચશે?","🏛️"),[B(65.1),B(67.0)],B(69.8)),States(T,two("કથામાં યાદ આવે","🙏","કામ વખતે યાદ આવે?","💼"),[B(74.2),B(76.75)],B(78.15))] if not V else []
MapScene.PIN=(594,586);ms=MapScene(T) if not V else None
def lab(t):
    f=F(30,0);w=int(tl(t,f))+36;im=Image.new("RGBA",(w,52));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,51),10,fill=(20,20,26,180));d.text((w/2,28),t,font=f,fill="white",anchor="mm");return np.array(im)
LB=lab("ગ્રાફિક્સ")
def cyl():
    k=3;im=Image.new("RGBA",(110*k,190*k));d=ImageDraw.Draw(im);d.rounded_rectangle((40*k,4*k,70*k,34*k),6*k,fill=(120,124,132));d.rounded_rectangle((28*k,10*k,82*k,20*k),4*k,fill=(150,154,162));d.rounded_rectangle((14*k,30*k,96*k,186*k),34*k,fill=(24,104,66));d.rounded_rectangle((24*k,44*k,38*k,170*k),7*k,fill=(96,176,132));d.rectangle((14*k,92*k,96*k,142*k),fill="white");d.text((55*k,118*k),"O₂"[:1]+"2",font=F(34*k),fill=(24,104,66),anchor="mm");return np.array(im.resize((110,190),Image.LANCZOS))
CY=cyl();CHR=emoji("🪑",430);HG=np.array(emoji("⏳",250))
def gb(): y=np.linspace(252,226,H)[:,None,None];return np.broadcast_to(y,(H,W,3)).astype(np.uint8).copy()
GB=gb()
def scene(n,t,a,b):
    if n=="MAP": return ms.frame(t,a,b)
    fr=GB.copy();u=t-a
    if n=="OXY":
        for i in range(29):
            q=ease((u-.12-i*.045)/.22)
            if q>0: r,c=divmod(i,10);x0=170+(70 if r==2 else 0);T.blit(fr,CY,x0+c*140,60+r*215+(1-q)*60,q)
    else:
        im=np.array(CHR.rotate(9*math.sin(u*7)*math.exp(-u*.35),Image.BICUBIC,expand=True));cx,by=760,690;T.blit(fr,im,cx-im.shape[1]//2,by-im.shape[0])
        T.blit(fr,HG,1130,300+12*math.sin(u*5));cv2.ellipse(fr,(cx,695),(230,16),0,0,360,(205,205,205),-1,cv2.LINE_AA)
    T.blit(fr,LB,36,36);return fr
RP=np.array(rep(.9))
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((620,460),Image.LANCZOS)
    y=50;e.paste(L,((W-L.width)//2,y),L);y=555;d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=110
    f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=130;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=72;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm")
    d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
EC=endcard() if not V else None
def draw(fr,part,t):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G);T.watermark(fr,G);T.cards(fr,LA if part=="A" else LC,t)
    if part=="C":
        for s in ST: s.draw(fr,t)
        a=B(78.9)
        if t>=a: i=ease((t-a)/.35);T.blit(fr,RP,20-(1-i)*900,130,i)
def raw(cl,f,tc,t,s,mute):
    if cl in GFX: q=scene(cl,t,s[3],s[4])
    else: q=T.fit(f,s[6],s[7],s[5]*(1+.05*(t-s[3])/(s[4]-s[3])),0)
    if mute: q=cv2.addWeighted(q,.72,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.28,-3)
    return q
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        cl,ss,sp,t0,t1=s[:5];n=int(round(t1*FPS))-i;it=frames(CL[cl],ss,n,sp) if cl in CL else (None for _ in range(n))
        for j,f in enumerate(it):
            t=i/FPS;fr=raw(cl,f,ss+j/FPS*sp,t,s,part=="A")
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            keep=fr.copy() if j>=n-1 else None;draw(fr,part,t);sink(fr);i+=1
            if keep is not None: last=keep
        prev=last
if STILL:
    o=[]
    for x in STILL:
        part,t=("A",x) if x<AL else ("C",x-V0)
        if part=="C" and t>=END: o.append(EC);continue
        for s in(SA if part=="A" else SC):
            if s[3]<=t<s[4]: break
        cl,ss,sp,t0=s[:4];tc=ss+(t-t0)*sp;f=None if cl in GFX else list(frames(CL[cl],tc,1))[-1];fr=raw(cl,f,tc,t,s,part=="A");draw(fr,part,t);o.append(fr)
    r=[cv2.resize(x,(480,270),interpolation=cv2.INTER_AREA) for x in o]
    while len(r)%4: r.append(np.zeros_like(r[0]))
    cv2.imwrite("st.jpg",np.vstack([np.hstack(r[i:i+4]) for i in range(0,len(r),4)]));sys.exit()
M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL+IN
put(vs(0,12.25),0);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL);put(vs(V0,81.2),O)
put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
b=bed(AL,.05);k=int(.3*SR);b[:k]*=np.linspace(0,1,k)[:,None];put(fade(b,.01,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O);put(S["stamp"],0,.9)
for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a,.9);put(S["stamp" if i in(12,14,18) else "ding"],O+a+.28,.9)
for s in ST:
    put(S["whoosh"],O+s.times[0],.9)
    for x in s.times[1:]: put(S["ding"],O+x,.5)
    put(S["stamp"],O+s.times[-1],.8)
put(S["whoosh"],O+B(78.9))
M=M[:int(TOT*SR)];subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix.wav"],input=M.tobytes())
out="1_YouTube_Long_Rajkot_VYO_Katha_16x9.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
play(SA,"A",w)
e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
play(SC,"C",w)
for _ in range(int(5.3*FPS)): w(EC)
e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
