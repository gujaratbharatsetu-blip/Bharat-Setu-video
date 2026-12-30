# 16:9 long video. python3 k.py [preview seconds...]
from com import *
T=theme(False);W,H=T.W,T.H
AL,BE,IN,EN=6.75,102.6,4.0,5.3;TOT=BE+IN+EN
PL=place(T);FILE=tag("ફાઇલ ફોટો");GR_=tag("ગ્રાફિક્સ")
I={n:ph(n) for n in ["rickshaw_back","rickshaw_front","rickshaw_side","tins_labels_1","tins_labels_2"]}
I["apmc"]=cv2.imread(R+"assets/places/dahod/apmc_dahod_building.jpg");I["sadan"]=cv2.imread(R+"assets/places/dahod/jilla_seva_sadan_dahod_wide.jpg")
def kb(n,t,a,cx=.5,cy=.5,z=1.04,dz=.018): return T.fit(I[n],cx,cy,z+dz*(t-a))
def dim(fr,k=.45): return (cv2.GaussianBlur(fr,(0,0),9)*k).astype(np.uint8)
def white(): return np.dstack([np.repeat(np.linspace(255,228,H)[:,None],W,1).astype(np.uint8)]*3)
def pop(fr,a,cx,cy,u):
    if u<=0:return
    q=cv2.resize(a,None,fx=max(.05,ease(u/.3)),fy=max(.05,ease(u/.3))) if u<.3 else a;T.blit(fr,q,cx-q.shape[1]/2,cy-q.shape[0]/2,min(1,u/.15))
def box(w,h,fn,fill="white"):
    im=shadowed(w,h);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),24,fill=fill);fn(im,d,30);return np.array(im)
def head(s,sub,c=RED):
    return box(1200,200,lambda im,d,p:(txt(d,p+600,p+78,s,92,c,mw=1140),txt(d,p+600,p+164,sub,44,GR,0,mw=1140)))
# label close-up + warning
lab=cv2.cvtColor(I["tins_labels_2"],cv2.COLOR_BGR2RGB);LB=Image.fromarray(lab[180:760,470:750]).resize((390,808),Image.LANCZOS)
lw=Image.new("RGBA",(470,888));lw.alpha_composite(shadowed(410,828),(0,0));ImageDraw.Draw(lw).rounded_rectangle((30,30,440,858),18,fill="white");lw.paste(LB,(40,40));LW=np.array(lw)
WARN=box(1010,560,lambda im,d,p:(d.rounded_rectangle((p,p,p+1010,p+130),24,fill=RED),txt(d,p+505,p+68,"લેબલ પરની ચેતવણી",70,"white"),txt(d,p+505,p+235,"આ તેલ આંગણવાડી",80,DK),txt(d,p+505,p+340,"યોજના માટે છે",80,DK),txt(d,p+505,p+475,"બીજે વેચવું કે વાપરવું ગુનો!",70,RED,mw=960)))
PRICE=box(1200,500,lambda im,d,p:(txt(d,p+600,p+90,"15 કિલો સિંગતેલનો 1 ડબો",72,DK),txt(d,p+600,p+260,"₹3,000+",220,RED),txt(d,p+600,p+440,"આશરે બજાર ભાવ · ગણતરી તમે કરી લો!",50,GR,0)))
def person(path,name,role,top=.0):
    def f(im,d,p):
        q=Image.open(path).convert("RGB");s=max(480/q.width,470/q.height);q=q.resize((int(q.width*s)+1,int(q.height*s)+1),Image.LANCZOS);o=(q.width-480)//2;t=int((q.height-470)*top);im.paste(q.crop((o,t,o+480,t+470)),(p+20,p+20))
        d.rectangle((p+20,p+490,p+500,p+500),fill=RED);txt(d,p+260,p+550,name,52,RED,mw=490);txt(d,p+260,p+620,role,34,GR,0,mw=495)
    return box(520,660,f)
PP=R+"assets/people/"
M1=person(R+"website/neta/m141.webp","ડૉ. મનીષા વકીલ","મહિલા અને બાળ વિકાસ મંત્રી")
M2=person(PP+"surabhi_gautam_collector_dahod_portrait.jpg","સુરભી ગૌતમ","કલેક્ટર, દાહોદ",.1)
M3=person(PP+"ravirajsinh_jadeja_sp_dahod_office.jpg","રવિરાજસિંહ જાડેજા","એસ.પી., દાહોદ",.5)
ASKH=head("હવે સીધા સવાલ!","તપાસ કોણ કરશે, અને ક્યારે?")
def ASK(t,a):
    fr=white();pop(fr,ASKH,740,135,t-a)
    for m,x,t0 in ((M1,330,52.36),(M2,960,57.56),(M3,1590,60.44)): pop(fr,m,x,650,t-t0)
    T.blit(fr,FILE,40,260);return fr
J1=box(1400,560,lambda im,d,p:(txt(d,p+700,p+80,"જૂનાગઢ: સરકારી અનાજનો કેસ",74,DK),txt(d,p+370,p+290,"₹30 લાખ",150,RED),txt(d,p+370,p+420,"નો જથ્થો પકડાયો",54,GR,0),d.line((p+750,p+170,p+750,p+470),fill=(210,210,215),width=5),txt(d,p+1070,p+290,"6",200,RED),txt(d,p+1070,p+420,"ઝડપાયા",54,GR,0),txt(d,p+700,p+525,"સ્રોત: સમાચાર અહેવાલ",32,GR,0)))
J2=box(1400,170,lambda im,d,p:txt(d,p+700,p+90,"તો દાહોદમાં હાથ કેમ ન ઉપડે?",82,"white"),RED)
def JUN(t,a):
    fr=white();pop(fr,J1,W/2-20,560,t-a-.1);pop(fr,J2,W/2-20,945,t-71.8);T.blit(fr,GR_,40,215);return fr
K1=box(1400,520,lambda im,d,p:(im.alpha_composite(emoji("🛢️",190),(p+605,p+20)),txt(d,p+700,p+280,"કહેવત: \"ઘીના ઠામમાં ઘી\"",80,GR),txt(d,p+700,p+430,"અહીં: આંગણવાડીનું તેલ, યાર્ડના ઠામમાં!",76,RED,mw=1330)))
def KAH(t,a): fr=white();pop(fr,K1,W/2,600,t-a);T.blit(fr,GR_,40,215);return fr
NOTE=tag("વીડિયો ઉતારનાર વિશે: જાણવા મળ્યા મુજબ")
VID=head("હસુભાઈ બિલવાળ","દાહોદ તાલુકા આમ આદમી પાર્ટી પ્રમુખ · વીડિયો તેમણે ઉતાર્યાનું જાણવા મળ્યું",DK)
DEM=head("તપાસની માગ","કલેક્ટર અને આંગણવાડી (આઈ.સી.ડી.એસ.) વિભાગ પાસે",RED)
C=T.card
CARDS=[(0,2.65,C("વેચવું ગુનો!",[("ડબા પર ",0),("ચોખ્ખું લખ્યું છે",1)])),(2.75,5.2,C("તો રેંકડો યાર્ડમાં?",[("દાહોદ એ.પી.એમ.સી.માં ",0),("શું કરે છે?",1)])),(5.25,6.75,C("જુઓ પૂરો અહેવાલ",[("સવાલ ",0),("મોટો છે",1)])),
 (7.0,9.3,C("દાહોદ માર્કેટયાર્ડ",[("એ.પી.એમ.સી.માં ",0),("રેંકડો",1)])),(9.45,12.3,C("સિંગતેલના ડબા",[("રેંકડામાં ",0),("ઢગલો",1)])),(12.5,16.9,C("છાપ કોની?",[("ગુજરાત સરકાર, ",0),("આંગણવાડી યોજના",1)])),
 (24.45,26.95,C("અહીં ફરવા આવ્યા?",[("સરકારી તેલના ",0),("ડબા",1)])),(87.1,91.1,C("ભરેલા કે ખાલી?",[("એ પણ ",0),("તપાસમાં આવે",1)])),(91.25,94.2,C("હકીકત બાકી",[("સત્તાવાર ",0),("તપાસ પછી જ",1)])),
 (95.9,100.05,C("બાળકોનો હક?",[("યાર્ડ સુધી ",0),("કોણે પહોંચાડ્યો?",1)])),(100.2,102.6,C("કિશોર ડબગર",[("રિપોર્ટ: ",1),("દાહોદ",0)]))]
def song(a,lines):
    ims=[box(1300,140,lambda im,d,p,l=l:txt(d,p+650,p+74,l,72,"white",mw=1100),RED) for l,_,_ in lines];N=emoji("🎵",90);N=np.array(N)
    def f(fr,t):
        for im,(l,x,y) in zip(ims,lines):
            if x<=t<y:
                T.blit(fr,im,(W-im.shape[1])//2,790,min(1,(t-x)/.25))
                for i,px in enumerate((150,1680)): T.blit(fr,N,px,800+28*math.sin(t*7+i*2))
    return f
S1=song(27,[("ડબલો ચાલ્યો બજારમાં, બાળક જુએ વાટ,",27.0,30.3),("સાહેબ બેઠા ખુરશીમાં, કોણ પૂછે વાત!",30.3,33.6)])
S2=song(79,[("તપાસ આવશે, તપાસ આવશે, ફાઈલ ફરશે ગોળ,",79.35,83.14),("ત્યાં સુધીમાં તેલ પીવાશે, રહી જશે બસ ઝોળ!",83.14,86.95)])
def LABEL(t,a):
    fr=dim(kb("tins_labels_2",t,a));pop(fr,LW,330,610,t-a);pop(fr,WARN,1190,620,t-19.13);T.blit(fr,GR_,40,215);return fr
def PR(t,a): fr=dim(kb("tins_labels_1",t,a));pop(fr,PRICE,W/2,620,t-a-.3);T.blit(fr,GR_,40,215);return fr
def AAP(t,a): fr=kb("apmc",t,a);pop(fr,VID,W/2,860,t-a-.3);T.blit(fr,NOTE,40,215);return fr
def DM(t,a): fr=kb("sadan",t,a);pop(fr,DEM,W/2,860,t-a-.3);return fr
def ph_(n,cx=.5,cy=.5,z=1.04): return lambda t,a:kb(n,t,a,cx,cy,z)
SC=[(0,2.7,ph_("tins_labels_1",.5,.45,1.15)),(2.7,AL,ph_("rickshaw_back",.45,.6,1.02)),(AL,9.4,ph_("rickshaw_back",.5,.55)),(9.4,12.4,ph_("rickshaw_side",.55,.45)),
(12.4,16.97,ph_("tins_labels_1",.5,.55)),(16.97,24.4,LABEL),(24.4,27.0,ph_("rickshaw_front",.5,.6)),(27.0,30.3,ph_("rickshaw_back",.3,.55,1.3)),(30.3,33.6,ph_("rickshaw_front",.55,.6,1.25)),
(33.6,40.33,PR),(40.33,46.8,AAP),(46.8,50.8,DM),(50.8,65.75,ASK),(65.75,74.0,JUN),(74.0,79.35,KAH),(79.35,83.14,ph_("rickshaw_side",.4,.4,1.2)),(83.14,86.95,ph_("tins_labels_2",.4,.5,1.2)),
(86.95,91.15,ph_("tins_labels_1",.6,.4,1.3)),(91.15,95.85,ph_("sadan")),(95.85,100.1,ph_("rickshaw_back",.45,.55)),(100.1,BE,ph_("rickshaw_side",.5,.5))]
GRAPH={LABEL,PR,ASK,JUN,KAH}
def scene(t):
    for i,(a,b,f) in enumerate(SC):
        if a<=t<b: return i,a,f
    return len(SC)-1,SC[-1][0],SC[-1][2]
def still(t):
    i,a,f=scene(t);fr=f(t,a)
    if i and t-a<.2 and abs(t-AL)>.3: p=SC[i-1];q=p[2](t,p[0]);k=(t-a)/.2;fr=cv2.addWeighted(fr,k,q,1-k,0)
    if t<AL: fr=cv2.addWeighted(fr,.7,cv2.cvtColor(cv2.cvtColor(fr,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.3,-4)
    T.blit(fr,T.ov[H-T.bh:],0,H-T.bh)
    if f not in GRAPH: T.blit(fr,PL,0,0);T.watermark(fr,t) if not (27<=t<33.6 or 79.35<=t<86.95 or 40.3<=t<50.8) else None
    else:
        if f is not ASK: T.blit(fr,PL,0,0)
    T.logo(fr,t);T.cards(fr,CARDS,t);S1(fr,t);S2(fr,t);return fr
def wm(fr,G):
    w=T.wm.shape[1];Q=[(60,330),(W-w-60,520),(60,560),(W-w-60,380)];k=G%5;x,y=Q[int(G//5)%4];T.blit(fr,T.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
T.watermark=wm
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/newyear_2027/Final_Logo_ByeBye2026.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((760,470),Image.LANCZOS);e.paste(L,((W-L.width)//2,40),L);y=40+L.height+60
    d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=110;f=F(58,0);s="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(s,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),s,font=f,fill="white",anchor="mm")
    y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=72;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
if __name__=="__main__":
    EC=endcard()
    ST=[float(x) for x in sys.argv[1:]]
    if ST:
        r=[cv2.resize(EC if x>=BE else still(x),(640,360),interpolation=cv2.INTER_AREA) for x in ST]
        while len(r)%3: r.append(np.zeros_like(r[0]))
        cv2.imwrite("st.jpg",np.vstack([np.hstack(r[i:i+3]) for i in range(0,len(r),3)]));sys.exit()
    M=np.zeros((int(TOT*SR)+SR,2),np.float32);S=sfx()
    def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    put(load("voice.wav"),0)
    put(fade(bed(BE),.3,.6),0,.8);put(tune(6.6),27.0,.8);put(tune(7.6,3),79.35,.8)
    put(load(R+"assets/brand/redlogo.wav")[:int(IN*SR)],BE,.55)
    put(load(R+"assets/brand/closing_voice.wav"),BE+IN,1.9);put(S["ding"],BE+IN+1.2,.6);put(fade(bed(EN),.3,.6),BE+IN,.6)
    put(S["stamp"],.05,.9)
    for a,_,_ in CARDS[1:]: put(S["whoosh"],a,.7);put(S["ding"],a+.28,.5)
    for x in(16.97,19.13,33.9,40.6,47.1,50.8,52.36,57.56,60.44,65.85,71.8,74.0): put(S["whoosh"],x-.1,.5);put(S["stamp"],x+.1,.6)
    M=M[:int(TOT*SR)];mixdown(M,"mix.wav")
    out="1_YouTube_Long_Dahod_Tel_16x9.mp4";e=writer("tmp_"+out,W,H,"mix.wav");w=lambda fr:e.stdin.write(fr.tobytes())
    for i in range(int(BE*30)): w(still(i/30))
    q=subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H},tpad=stop_mode=clone:stop_duration=1","-frames:v",str(int(IN*30)),"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE).stdout;e.stdin.write(q)
    for _ in range(int(EN*30)): w(EC)
    e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
