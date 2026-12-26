import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]]
from gfx import *
from thumb import desk
V=MODE!="169";YT=MODE=="yt";T=Theme(V,"ધારી, અમરેલી" if V else "મોરઝર, તા. ધારી, જિ. અમરેલી");W,H=T.W,T.H;C=T.card
AL,IN,B0=10.95,4.3,14.08;END=74.05-B0
QE=9.56;VE=(11.02,13.72) if YT else (9.6,10.95);EL=3.9 if YT else 3.0
TOT=QE+EL if V else AL+IN+END+5.3
P=lambda n:cv2.imread(n)
def P_(n,m=2600):
    q=P(n);k=m/max(q.shape[:2]);return cv2.resize(q,None,fx=k,fy=k,interpolation=cv2.INTER_AREA) if k<1 else q
PH={"FACE":P_("g/lion_face_vivek_doshi.jpg"),"ROAR":P_("g/lioness_roar_vivek_doshi.jpg"),"ROAD":P_("g/lioness_road_mihir_kalyani.jpg"),"SIDE":P_("g/lioness_side_vivek_doshi.jpg"),"PORT":P_("g/lioness_portrait_vivek_doshi.jpg"),"LION":P_("/home/claude/repo/assets/stock/timbi_gauchar/asiatic_lion_rakesh_arora.jpg"),"FARM":P_("/home/claude/repo/assets/stock/timbi_gauchar/dry_farm_land_satish_dharmavarapu.jpg")}
DOG=[(14.4,.985,.427),(15,.939,.428),(15.5,.89,.423),(16,.824,.421),(16.5,.774,.416),(17,.718,.400),(17.5,.653,.395),(18,.591,.391),(19,.44,.39),(20,.323,.39)]
FAR=[(29,.982,.442),(30,.964,.439),(31,.928,.437),(32,.893,.437),(33,.86,.436),(33.5,.845,.436),(42.5,.466,.447),(43.5,.414,.449),(44.5,.359,.451),(45.5,.301,.452),(46.5,.249,.45),(47.5,.216,.448),(49,.171,.444)]
NEAR=[(30.4,.992,.468),(31,.978,.469),(32,.954,.470),(33,.933,.474),(34,.885,.474),(35,.832,.474),(36.5,.746,.472),(38,.660,.474),(39.5,.567,.477),(41,.485,.488),(42.5,.388,.513),(43.5,.332,.512),(44.5,.262,.512),(45.5,.196,.513),(46.5,.155,.519),(47.5,.105,.531),(48.5,.067,.538)]
at=lambda K,t:tuple(float(np.interp(t,[k[0] for k in K],[k[i] for k in K])) for i in(1,2))
def geom(cx,cy,z):
    w,h=1920,1080;ar=W/H;ch=h/z;cw=ch*ar
    if cw>w/z: cw=w/z;ch=cw/ar
    return np.clip(cx*w-cw/2,0,w-cw),np.clip(cy*h-ch/2,0,h-ch),cw,ch
def view(tc,k):
    if k=="wide": return (.62,.5,1.08+.01*(tc%10)) if not V else (.6,.5,1.1)
    if k=="dog": x,y=np.mean([at(DOG,tc+d) for d in(-.4,-.2,0,.2,.4)],0);z=2.1 if not V else 1.75
    else: x,y=np.mean([(np.array(at(FAR,tc+d))+np.array(at(NEAR,tc+d)))/2 for d in(-.6,-.3,0,.3,.6)],0);z={"two":2.15,"twoz":2.6}[k] if not V else 1.6
    return x,y+(.10/z if not V else .08/z),z
def mk(fr,g,x,y,rx,ry,al,n=None):
    X,Y,cw,ch=g;k=W/cw;p=(int((x*1920-X)*k),int((y*1080-Y)*k));r=(int(rx*1920*k),int(ry*1920*k));o=fr.copy();cv2.ellipse(o,p,r,0,0,360,(255,255,255),11,cv2.LINE_AA);cv2.ellipse(o,p,r,0,0,360,(28,14,200),6,cv2.LINE_AA);cv2.addWeighted(o,al,fr,1-al,0,fr)
    if n: b=BD[n-1];T.blit(fr,b,p[0]-b.shape[1]//2,p[1]-r[1]-b.shape[0]//2-6,al)
def badge(t,s=78):
    im=Image.new("RGBA",(s*3,s*3));d=ImageDraw.Draw(im);d.ellipse((0,0,s*3-1,s*3-1),fill="white");d.ellipse((15,15,s*3-16,s*3-16),fill=RED);d.text((s*1.5,s*1.5+6),t,font=F(s*1.75),fill="white",anchor="mm");return np.array(im.resize((s,s),Image.LANCZOS))
BD=[badge("1"),badge("2")];QB=badge("?",200 if V else 190)
def cc(f,tc,k,u,t0u,mute,pix):
    g=geom(*view(tc,k));X,Y,cw,ch=g
    if pix:
        f=f.copy();a,b=at(FAR,tc),at(NEAR,tc);x0=int((min(a[0],b[0])-.075)*1920);x1=int((max(a[0],b[0])+.075)*1920);x0,x1=max(0,x0),min(1920,x1);y0,y1=int(.385*1080),int(.575*1080);r=f[y0:y1,x0:x1];h,w=r.shape[:2];f[y0:y1,x0:x1]=cv2.resize(cv2.resize(r,(max(2,w//38),max(2,h//38)),interpolation=cv2.INTER_AREA),(w,h),interpolation=cv2.INTER_NEAREST)
    q=cv2.warpAffine(f,np.float32([[W/cw,0,-X*W/cw],[0,H/ch,-Y*H/ch]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);q=cv2.addWeighted(q,1.4,cv2.GaussianBlur(q,(0,0),3),-.4,0)
    if mute: q=cv2.addWeighted(q,.6,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.4,-4)
    al=.92*ease((u-.1)/.25)
    if pix:
        s=(at(FAR,tc)[0]+at(NEAR,tc)[0])/2;k_=W/cw;z=1+.08*np.sin(u*6);b=cv2.resize(QB,None,fx=z,fy=z,interpolation=cv2.INTER_AREA);T.blit(q,b,(s*1920-X)*k_-b.shape[1]/2,(.475*1080-Y)*k_-b.shape[0]/2,al)
    elif k=="dog" and tc<19.5: x,y=at(DOG,tc);mk(q,g,x,y+.004,.062,.036,al)
    elif k in("two","twoz"):
        a,b=at(FAR,tc),at(NEAR,tc);mk(q,g,*a,.047,.030,al*(1 if tc<48.8 else 0),1);mk(q,g,*b,.056,.040,al*ease((tc-30.6)/.3)*(1 if tc<48 else 0),2)
    return q
def lab(t):
    f=F(38 if V else 32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LF,LP=lab("ફાઇલ ફોટો"),lab("પ્રતીકાત્મક ફોટો")
def photo(k,u,a,b,mute=0):
    e=u*u*(3-2*u)*.5+u*.5;cx,cy,z=[a[i]+(b[i]-a[i])*e for i in range(3)];im=PH[k];h,w=im.shape[:2];ch=h/z;cw=ch*W/H
    if cw>w/z: cw=w/z;ch=cw*H/W
    x=np.clip(cx*w-cw/2,0,w-cw);y=np.clip(cy*h-ch/2,0,h-ch);s=W/cw;q=cv2.warpAffine(im,np.float32([[s,0,-x*s],[0,s,-y*s]]),(W,H),flags=cv2.INTER_AREA if s<.8 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    if k=="FACE" and mute: q=cv2.addWeighted(q,.72,np.zeros_like(q),0,-8)
    if k=="FARM":   # night with a moving torch
        X,Y=W*(.5+.2*np.sin(u*5)),H*.56;yy,xx=np.mgrid[0:H//4,0:W//4].astype(np.float32);m=np.clip(1.2-np.hypot(xx-X/4,(yy-Y/4)*1.3)/150,0,1);m=cv2.resize((.34+1.0*m*m)*200,(W,H)).clip(0,255).astype(np.uint8);q=cv2.multiply(q,cv2.merge([m,m,m]),scale=1/200);q=cv2.add(q,np.full_like(q,(16,5,3)))
    return q
v=lambda x:x-B0
SA=[("dog",0,3.45,14.45,.95,0),("two",3.45,5.75,34.2,1,1),("FACE",5.75,7.55,(.5,.38 if V else .29,1.15 if V else 1.05),(.5,.38 if V else .28,1.4),1),("two",7.55,AL if not V else QE,38.2,1,1)]
SC=[("MAP",0,v(17.1)),("wide",v(17.1),v(24.55),1.0,1,0),("dog",v(24.55),v(27.85),14.35,1,0),("dog",v(27.85),v(30.6),16.0,.55,0),("wide",v(30.6),v(33.1),28.0,.8,0),("two",v(33.1),v(36.9),35.2,1,0),("twoz",v(36.9),v(39.35),39.2,.9,0),("two",v(39.35),v(42.4),42.6,1,0),
("ROAD",v(42.4),v(45.15),(.53,.45,1.05),(.53,.42,1.45),0),("LION",v(45.15),v(51.05),(.5,.42,1.3),(.5,.40,1.05),0),("SIDE",v(51.05),v(53.35),(.6,.3,1.05),(.62,.28,1.3),0),("PORT",v(53.35),v(57.0),(.55,.4,1.1),(.55,.36,1.25),0),("ROAR",v(57.0),v(59.0),(.5,.62,1.25),(.51,.62,1.5),0),("FARM",v(59.0),v(62.7),(.5,.5,1.05),(.55,.55,1.2),0),("two",v(62.7),v(67.5),40.0,.8,0),("FACE",v(67.5),v(70.75),(.5,.30,1.05),(.5,.40,1.35),0),("two",v(70.75),END+.02,43.3,.8,0)]
if V: LA=[(0,1.35,C("રાતના 3:30!",[("CCTVમાં ",1),("કેદ",0)])),(1.45,3.5,C("કોણ ભાગ્યું?",[("એક પ્રાણી ",0),("ઉતાવળે...",1)])),(3.6,5.75,C("15 સેકન્ડ પછી...",[("એ જ ",0),("રસ્તે",1)])),(5.85,7.55,C("ઊંઘ ઊડી જશે!",[("જોઈને ",0),("ચોંકી જશો",1)])),(7.65,QE+.3,C("કેટલાં હતાં?",[("કોણ હતું, ",1),("અને કેટલાં?",0)]))]
else: LA=[(0,1.35,C("રાતના 3:30!",[("મોરઝર ગામ, ",1),("CCTVમાં કેદ",0)])),(1.45,3.5,C("કોણ ભાગ્યું?",[("એક પ્રાણી ",0),("ઉતાવળે...",1)])),(3.6,5.75,C("15 સેકન્ડ પછી...",[("એ જ ",0),("રસ્તે",1)])),(5.85,7.55,C("ઊંઘ ઊડી જશે!",[("જોઈને ",0),("ચોંકી જશો",1)])),(7.65,AL+1,C("કેટલાં હતાં?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
L=[]
def K(a,b,*x): L.append((v(a),v(b),C(*x)))
if not V:
    K(15.0,17.05,"મોરઝર",[("ધારી તાલુકો, ",1),("અમરેલી જિલ્લો",0)]);K(17.25,19.85,"25 ડિસેમ્બર",[("રાતના 3:30 ",1),("આસપાસ",0)]);K(20.0,24.5,"જાગતો ફક્ત કેમેરો!",[("ગામ ઊંઘમાં, ",0),("રસ્તો સૂમસામ",1)]);K(24.8,27.8,"ઉતાવળે કોણ?",[("કૂતરા જેવું ",1),("દેખાતું પ્રાણી",0)]);K(28.0,30.55,"ભાગો!",[("સાહેબ ",1),("આવે છે!",0)])
    K(33.3,36.85,"એક નહીં, બે સિંહ!",[("ન ઉતાવળ, ",0),("ન કોઈની બીક",1)]);K(37.0,39.3,"રસ્તાનો વેરો ભરે છે?",[("ચાલ તો ",0),("માલિક જેવી!",1)]);K(39.5,42.35,"ગામમાં કુતૂહલ",[("મોરઝરના ",1),("રસ્તા પર સિંહ",0)]);K(42.5,45.1,"સાવચેતી રાખજો!",[("રાત્રે બહાર ",0),("નીકળો ત્યારે",1)])
    K(51.2,53.3,"અમરેલી નંબર 1!",[("સૌથી વધુ સિંહ ",0),("આપણા જિલ્લામાં",1)]);K(57.15,58.95,"સિંહ વધ્યા, ગર્વ છે!",[("પણ... ",1),("સવાલ પણ છે",0)]);K(59.2,62.65,"ખેડૂતનું રક્ષણ?",[("રાતે ખેતરે ",0),("કોણ સાચવે?",1)]);K(62.95,67.45,"ઘર કોનું?",[("સિંહ ગામમાં, ",0),("કે ગામ સિંહના ઘરમાં?",1)]);K(67.7,70.7,"જવાબદાર કોણ?",[("કાલે કંઈ ",0),("અજુગતું બને તો",1)]);K(70.9,75.5,"કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ શું?",1)])
def count15(n):
    w,h=720,210;im,d,p=base(w,h);d.rounded_rectangle((p,p,p+20,p+h),9,fill=RED);d.text((p+200,p+h/2+4),str(n),font=F(170),fill=RED,anchor="mm");d.text((p+500,p+h*.36),"સેકન્ડ પછી",font=F(66),fill=DK,anchor="mm");d.text((p+500,p+h*.74),"CCTVનો સમય",font=F(40,0),fill=GR,anchor="mm");return im
def c891(n,done):
    w,h=1120,250;im,d,p=base(w,h);d.rounded_rectangle((p,p,p+20,p+h),9,fill=RED);e=emoji("🦁",165);im.alpha_composite(e,(p+55,p+42));d.text((p+440,p+h/2+4),str(n),font=F(200),fill=RED,anchor="mm");d.text((p+860,p+h*.36),"સિંહ ગુજરાતમાં",font=F(62),fill=DK,anchor="mm");d.text((p+860,p+h*.72),"2025ની ગણતરી",font=F(44,0),fill=GR,anchor="mm");return im
def split(k):
    w,h=1240,310;im,d,p=base(w,h);X0,X1=p+50,p+w-50;y=p+185;bw=X1-X0;a=int(bw*394/891*min(1,k*1.0));b=int(bw*497/891*max(0,min(1,k)))
    d.text((p+w/2,p+50),"સિંહ ક્યાં રહે છે? (2025)",font=F(46,0),fill=GR,anchor="mm");d.rounded_rectangle((X0,y-58,X1,y+58),14,fill=(232,232,236))
    if a>30: d.rounded_rectangle((X0,y-58,X0+a,y+58),14,fill=(92,94,104))
    if b>30: d.rounded_rectangle((X1-b,y-58,X1,y+58),14,fill=RED)
    if k>=1: d.text((X0+a/2,y+5),"394",font=F(92),fill="white",anchor="mm");d.text((X1-b/2,y+5),"497",font=F(92),fill="white",anchor="mm")
    d.text((X0+bw*.221,y+88),"ગીર વિસ્તારમાં",font=F(42,0),fill=GR,anchor="mm");d.text((X1-bw*.279,y+88),"ગીરની બહાર",font=F(46,0),fill=RED,anchor="mm");return im
S_=[]
if not V:
    S_.append(States(T,[count15(i) for i in range(1,16)],[v(30.75)+i*.135 for i in range(15)],v(33.1)))
    N=[int(891*(1-(1-i/24)**2)) for i in range(25)];e0=v(48.3);S_.append(States(T,[c891(n,0) for n in N],[v(46.75)]+[e0+(v(50.0)-e0)*i/24 for i in range(1,25)],v(51.0)))
    S_.append(States(T,[split(i/10) for i in range(11)],[v(53.55)+i*.07 for i in range(11)],v(56.95)));ms=MapScene(T)
def plate():
    a,b=("મોરઝર","તા. ધારી, જિ. અમરેલી");f,g=(F(165),F(54,0)) if V else (F(96),F(38,0));w=int(max(tl(a,f),tl(b,g)))+70;h=250 if V else 160;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=plate();HX,HY=(0,170) if V else (6,0)
_i=Image.new("RGBA",(1000,140));desk(ImageDraw.Draw(_i),6,6);RP=np.array(_i.crop(_i.getbbox()))
def cchip(on):
    f=F(34,0);im=Image.new("RGBA",(180,58));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,179,57),14,fill=(20,20,26,205));d.ellipse((24,18,46,40),fill=(235,30,40) if on else (110,30,36));d.text((62,32),"CCTV",font=f,fill="white",anchor="lm");return np.array(im)
CP=[cchip(0),cchip(1)];CAM=("dog","two","wide","twoz")
def raw(s,f,t,tc):
    k=s[0];u=t-s[1]
    if k=="MAP": return ms.frame(t,s[1],s[2])
    if k in CAM: return cc(f,tc,k,u,0,s in SA,s[5])
    return photo(k,u/(s[2]-s[1]),s[3],s[4],s[5])
def over(fr,part,t,s):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov,0,0);T.logo(fr,G);k=s[0]
    if k!="MAP": T.watermark(fr,G)
    top=(480 if V else 215) if part=="A" else 30
    if part=="A": T.blit(fr,HD,HX,HY)
    rt=v(71.7)
    if part=="C" and t>=rt: i=ease((t-rt)/.35);T.blit(fr,RP,30-(1-i)*800,30,i)
    elif k in CAM: T.blit(fr,CP[int(G*2)%2],36,top)
    elif k!="MAP": T.blit(fr,LP if k=="FARM" else LF,36,top)
    T.cards(fr,LA if part=="A" else L,t)
    if part=="C":
        for q in S_: q.draw(fr,t)
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        n=int(round(s[2]*FPS))-i;cam=s[0] in CAM;it=frames("raw/cc.mp4",s[3],n,s[4]) if cam else (None for _ in range(n))
        for j,f in enumerate(it):
            t=i/FPS;fr=raw(s,f,max(t,s[1]),s[3]+j/FPS*s[4] if cam else 0)
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j>=n-1: last=fr.copy()
            over(fr,part,t,s);sink(fr);i+=1
        prev=last
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);l=Image.open(R+"assets/brand/BharatSetu_Logo_MerryChristmas_SantaHat.png").convert("RGBA");l=l.crop(l.getbbox());l.thumbnail((560,440),Image.LANCZOS);y=50;e.paste(l,((W-l.width)//2,y),l);y+=l.height+50;d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=105
    f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm");y+=125;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=68;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm");d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
if V:
    src=open("/home/claude/repo/tools/dhoraji_kachro_bhag2/short.py").read()
    exec(src[src.index("def shape("):src.index("if YT: QC=")])
    if YT: QC=boxc(1000,170,40,530,"CCTVમાં કેટલાં હતાં?",96,RED,"white",24);PL=boxc(860,118,60,1212,"ગણી લો, અહીં દબાવો!",66,"white",RED,59)
    else: QC=boxc(1000,170,40,530,"મોરઝરનો પૂરો વિડિયો જુઓ",96,RED,"white",24);PL=boxc(960,124,60,1225,"YouTube પર: ભારત સેતુ ન્યૂઝ",66,"white",RED,59);BIO=boxc(760,96,160,1410,"લિંક અમારા બાયોમાં છે",54,DK,"white",20)
    exec(src[src.index("def tn():"):src.index("LG=T.ov")].replace("1_YouTube_Long_Thumbnail_Dhoraji_Kachro.jpg","1_YouTube_Long_Morzar_Sinh_Thumbnail.jpg"))
    LG=T.ov.copy();LG[H-T.bh:]=0;_f=photo("FACE",0,(.5,.42,1.3),(.5,.42,1.3));BG=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(_f,(135,240),interpolation=cv2.INTER_AREA),(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.42)
    def endf(t):
        fr=BG.copy();T.blit(fr,LG,0,0);T.logo(fr,QE+t);T.blit(fr,HD,HX,HY);T.blit(fr,QC,0,500)
        if not YT: T.blit(fr,BIO,0,1380,ease((t-.6)/.3))
        i=ease(t/.35);T.blit(fr,TN,0,680+(1-i)*140,i);r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,540-r.shape[1]//2,957-r.shape[0]//2,ease((t-.25)/.25));j=ease((t-.35)/.3);T.blit(fr,PL,0,(1182 if YT else 1195)+(1-j)*50,j)
        if YT and t>.65: arrow(fr,ease((t-.65)/.5),0 if t<1.15 else 13*np.sin((t-1.15)*2*np.pi*1.5))
        return fr
if ST:
    o=[]
    for x in ST:
        if V and x>=QE: o.append(endf(x-QE));continue
        part,t=("A",x) if x<AL else ("C",x-AL-IN);S=SA if part=="A" else SC
        if part=="C" and t>=END: o.append(endcard());continue
        s=[s for s in S if s[1]<=t<s[2]][0];cam=s[0] in CAM;tc=s[3]+(t-s[1])*s[4] if cam else 0;f=list(frames("raw/cc.mp4",tc,1))[0] if cam else None;fr=raw(s,f,t,tc);over(fr,part,t,s);o.append(fr)
    n=6 if V else 3;r=[cv2.resize(x,(330,587) if V else (640,360),interpolation=cv2.INTER_AREA) for x in o]
    while len(r)%n: r.append(np.zeros_like(r[0]))
    cv2.imwrite(f"st_{MODE}.jpg",np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]));sys.exit()
S=sfx();t_=np.arange(int(1.1*SR))/SR;S["boom"]=st2(np.sin(2*np.pi*(48*t_+14*np.exp(-t_*9)))*np.exp(-t_*4)*.42);M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
def hook():
    put(S["boom"],0)
    for i,(a,_,_) in enumerate(LA[1:]): put(S["whoosh"],a);put(S["boom" if i>1 else "ding"],a+.2,.8)
if V: put(vs(0,9.5),0);put(vs(*VE),QE+.12);put(fade(bed(TOT,.05),.1,.3),0);hook();put(S["whoosh"],QE,.8);put(S["whoosh"],QE+.65,.6);put(S["ding"],QE+1.15,.9)
else:
    O=AL+IN;IR=R+"assets/brand/BharatSetu_RedIntro_16x9.mp4";put(vs(0,10.9),0);put(fade(bed(AL,.05),.1,.3),0);hook();put(load(IR),AL);put(vs(B0,74.05),O);put(fade(bed(TOT-O,.05),.4,.6),O);put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    for i,(a,_,_) in enumerate(L): put(S["whoosh"],O+a);put(S["boom" if i in(5,13) else "stamp" if i in(6,9,12) else "ding"],O+a+.25,.9)
    for q in S_: put(S["whoosh"],O+q.times[0])
    for x in S_[0].times[::2]: put(S["ding"],O+x,.3)
    for x in S_[1].times[1::3]: put(S["ding"],O+x,.3)
    put(S["boom"],O+v(50.0));put(S["ding"],O+v(54.3),.8);put(S["whoosh"],O+v(71.7),.7);put(S["stamp"],O+.75,.7)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{MODE}.wav"],input=M.tobytes())
out={"169":"1_YouTube_Long_Morzar_Sinh_16x9.mp4","yt":"2_YouTube_Short_Morzar_Sinh_9x16.mp4","ig":"3_Instagram_Morzar_Sinh_9x16.mp4"}[MODE]
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","4.6M" if not V else "8M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
if V:
    for q in range(int(EL*FPS)): w(endf(q/FPS))
else:
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
    for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
