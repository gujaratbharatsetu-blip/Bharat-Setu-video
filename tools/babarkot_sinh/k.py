import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]]
from gfx import *
from thumb import desk
V=MODE!="169";YT=MODE=="yt";T=Theme(V,"જાફરાબાદ, અમરેલી" if V else "બાબરકોટ, તા. જાફરાબાદ, જિ. અમરેલી");W,H=T.W,T.H;C=T.card
AL,IN,B0=9.0,4.3,9.36;ENDV=80.3;END=ENDV-B0
QE=7.55;VE=(80.98,85.7) if YT else (7.55,8.95);EL=4.9 if YT else 3.1
TOT=QE+EL if V else AL+IN+END+5.3
P=lambda n:cv2.imread(n)
def P_(n,m=2600):
    q=P(n);k=m/max(q.shape[:2]);return cv2.resize(q,None,fx=k,fy=k,interpolation=cv2.INTER_AREA) if k<1 else q
PH={"FACE":P_("g/lion_face_vivek_doshi.jpg"),"ROAR":P_("g/lioness_roar_vivek_doshi.jpg"),"ROAD":P_("g/lioness_road_mihir_kalyani.jpg"),"SIDE":P_("g/lioness_side_vivek_doshi.jpg"),"PORT":P_("g/lioness_portrait_vivek_doshi.jpg"),"LION":P_("/home/claude/repo/assets/stock/timbi_gauchar/asiatic_lion_rakesh_arora.jpg"),"FARM":P_("/home/claude/repo/assets/stock/timbi_gauchar/dry_farm_land_satish_dharmavarapu.jpg")}
LI=[(0,207,418),(.5,214,418),(2,232,415),(2.5,248,408),(3,263,392),(3.5,273,387),(4,280,394),(4.5,281,406),(5,279,411),(5.5,276,413),(6,271,415),(6.5,261,413),(7,255,413),(7.5,252,404),(8,247,401),(8.5,257,404),(9,271,404),(9.5,283,406),(10,285,411),(10.5,268,420),(11,261,430),(11.5,254,432),(12,257,437),(12.5,260,447),(13,265,453),(13.5,288,457),(14,287,457),(14.5,293,458),(15.3,303,458)]
RX=[(0,16),(2,18),(2.5,26),(3,38),(4,42),(5,36),(6,34),(7,40),(8,60),(9,72),(10,66),(10.8,54),(13,54),(14,46),(15.3,46)]
at=lambda t:tuple(float(np.interp(t,[k[0] for k in LI],[k[i] for k in LI])) for i in(1,2))
rx=lambda t:float(np.interp(t,[k[0] for k in RX],[k[1] for k in RX]))
def geom(tc,z):
    if V: ch=848/z;cw=ch*W/H;x=np.clip(at(tc)[0]*.6+240*.4-cw/2,0,480-cw) if z>1.05 else (480-cw)/2;y=np.clip(np.mean([at(tc+d)[1] for d in(-.4,0,.4)])-ch*.47,0,848-ch);return x,y,cw,ch
    cw=480/z;ch=cw*H/W;l=np.mean([at(tc+d) for d in(-.5,-.25,0,.25,.5)],0);y1=305 if z<1.05 else l[1]-ch*.42;y2=l[1]-ch*.29;m=np.clip((tc-2)/1.2,0,1);return np.clip(l[0]-cw*.55,0,480-cw),float(y1*(1-m)+y2*m),cw,ch
def cc(f,tc,z,u,mute,ring):
    X,Y,cw,ch=geom(tc,z);k=W/cw;q=cv2.warpAffine(f,np.float32([[k,0,-X*k],[0,k,-Y*k]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);q=cv2.addWeighted(q,1.7,cv2.GaussianBlur(q,(0,0),5),-.7,0)
    if mute: q=cv2.addWeighted(q,.65,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.35,-4)
    if ring:
        x,y=at(tc);r=rx(tc)*(1+.04*np.sin(u*6));p=(int((x-X)*k),int((y-Y)*k));a=.92*ease((u-.1)/.25);o=q.copy()
        for c,w in(((255,255,255),13),((28,14,200),7)): cv2.ellipse(o,p,(int(r*k),int(r*.78*k)),0,0,360,c,w,cv2.LINE_AA)
        cv2.addWeighted(o,a,q,1-a,0,q)
    return q
def lab(t):
    f=F(38 if V else 32,0);w=int(tl(t,f))+40;l=Image.new("RGBA",(w,62));d=ImageDraw.Draw(l);d.rounded_rectangle((0,0,w-1,61),10,fill=(20,20,26,205));d.text((w/2,33),t,font=f,fill="white",anchor="mm");return np.array(l)
LF,LVV=lab("ફાઇલ ફોટો"),lab("વાયરલ વીડિયો")
def photo(k,u,a,b,mute=0):
    e=u*u*(3-2*u)*.5+u*.5;cx,cy,z=[a[i]+(b[i]-a[i])*e for i in range(3)];im=PH[k];h,w=im.shape[:2];ch=h/z;cw=ch*W/H
    if cw>w/z: cw=w/z;ch=cw*H/W
    x=np.clip(cx*w-cw/2,0,w-cw);y=np.clip(cy*h-ch/2,0,h-ch);s=W/cw;q=cv2.warpAffine(im,np.float32([[s,0,-x*s],[0,s,-y*s]]),(W,H),flags=cv2.INTER_AREA if s<.8 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    if k=="FACE" and mute: q=cv2.addWeighted(q,.72,np.zeros_like(q),0,-8)
    if k=="FARM":   # night with a moving torch
        X,Y=W*(.5+.2*np.sin(u*5)),H*.56;yy,xx=np.mgrid[0:H//4,0:W//4].astype(np.float32);m=np.clip(1.2-np.hypot(xx-X/4,(yy-Y/4)*1.3)/150,0,1);m=cv2.resize((.34+1.0*m*m)*200,(W,H)).clip(0,255).astype(np.uint8);q=cv2.multiply(q,cv2.merge([m,m,m]),scale=1/200);q=cv2.add(q,np.full_like(q,(16,5,3)))
    return q
v=lambda x:x-B0
SA=[("C",0,2.3,6.0,.8,1.25,1,1),("C",2.3,5.3,8.2,.9,1.15,1,0),("FACE",5.3,AL if not V else QE,(.5,.38 if V else .30,1.1),(.5,.40 if V else .36,1.5),1)]
SC=[("MAP",0,v(12.95)),("C",v(12.95),v(16.4),2.7,.75,1.25,0,1),("C",v(16.4),v(20.55),0,.8,1,0,0),("C",v(20.55),v(22.95),3.6,1,1.5,0,1),("C",v(22.95),v(26.2),5.7,.62,1,0,0),("C",v(26.2),v(29.0),8.1,.8,1.4,0,0),("PH",v(29.0),v(34.75),1.5,1),("LION",v(34.75),v(36.95),(.5,.42,1.3),(.5,.40,1.05),0),("C",v(36.95),v(38.45),9.2,.9,1.35,0,0),("C",v(38.45),v(41.2),10.4,.9,1,0,0),("ROAR",v(41.2),v(44.3),(.5,.62,1.2),(.51,.62,1.5),0),("C",v(44.3),v(47.0),12.0,.9,1.2,0,0),("PH",v(47.0),v(51.4),6,.9),("FACE",v(51.4),v(54.6),(.5,.30,1.05),(.5,.40,1.45),0),("PORT",v(54.6),v(61.25),(.55,.4,1.1),(.55,.36,1.3),0),("LION",v(61.25),v(64.0),(.5,.40,1.05),(.5,.42,1.4),0),("SIDE",v(64.0),v(67.65),(.6,.3,1.05),(.62,.28,1.3),0),("C",v(67.65),v(70.4),6.2,.8,1.15,0,0),("ROAR",v(70.4),v(74.95),(.51,.62,1.5),(.5,.62,1.15),0),("C",v(74.95),END+.02,12.4,.52,1.1,0,0)]
LA=[(0,2.2,C("સાવજ સામે ધોકો!",[("ધોળા દિવસે ",1),("આ હિંમત?",0)])),(2.35,5.2,C("આ બહાદુર કોણ?",[("જંગલના રાજાને ",1),("ધમકી!",0)])),(5.4,AL+1,C("અંજામ શું આવે?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
L=[]
def K(a,b,*x): L.append((v(a),v(b),C(*x)))
if not V:
    K(9.55,12.85,"બાબરકોટ",[("જાફરાબાદ તાલુકો, ",1),("અમરેલી જિલ્લો",0)]);K(13.1,16.3,"ધોળો દિવસ!",[("સામે બેઠો છે ",0),("સાવજ",1)]);K(16.55,20.45,"હાથમાં ધોકો!",[("સિંહ તરફ ચાલ્યો ",0),("એક શખ્સ",1)]);K(20.75,22.85,"સિંહ ઊભો થયો!",[("અને ",0),("સામે જોયું",1)]);K(23.1,26.1,"ધોકો ઉઠાવ્યો!",[("પાછા વળવાને ",0),("બદલે...",1)]);K(26.4,28.9,"શેરીનું વાછરડું?",[("ભાઈ, ",0),("આ સાવજ છે!",1)])
    K(29.3,32.0,"ખેલ રીલ માટે?",[("અહેવાલોમાં ",0),("આવો દાવો",1)]);K(32.25,34.65,"લાઈક માટે જીવ?",[("જીવ પણ ",0),("દાવ પર!",1)]);K(34.95,36.85,"ગુજરાતનું ગૌરવ",[("એ પણ ",0),("દાવ પર!",1)]);K(37.1,38.35,"સિંહનો સંયમ!",[("હુમલો ",0),("ન કર્યો",1)])
    K(41.4,44.2,"ભારે રોષ!",[("વન્યજીવ પ્રેમીઓમાં ",1),("નારાજગી",0)]);K(44.5,46.9,"તપાસ શરૂ",[("વનવિભાગ, ",1),("અહેવાલો મુજબ",0)]);K(47.2,51.3,"વાયરલ ન થાત તો?",[("ખબર ",0),("પડત ખરી?",1)]);K(51.7,54.5,"હવે જવાબ!",[("આવી બહાદુરીનો ",0),("અંજામ શું?",1)])
    K(61.5,63.9,"સૌથી ઊંચું રક્ષણ",[("સિંહને ",1),("કાયદાનું કવચ",0)]);K(67.85,70.3,"ક્યારે પકડાશે?",[("બાબરકોટનો ",0),("ધોકાબાજ",1)]);K(70.6,74.85,"હુમલો કર્યો હોત તો?",[("એક ",0),("ગંભીર પ્રશ્ન",1)]);K(77.0,82,"કોમેન્ટમાં લખજો",[("તમારો ",0),("જવાબ શું?",1)])
def versus(q1,a,ea,b,eb):
    w,h=1240,300;out=[];f=F(66)
    for k in(1,2):
        im,d,p=base(w,h);m=p+w/2
        if k==2: d.rounded_rectangle((m,p,p+w,p+h),22,fill=RED);d.rectangle((m,p,m+30,p+h),fill=RED)
        else: d.line((m,p+40,m,p+h-40),fill=(214,215,220),width=4)
        e=emoji(ea,130);im.alpha_composite(e,(int(p+w/4-e.width/2),p+28));d.text((p+w/4,p+h-68),a,font=f,fill=DK,anchor="mm")
        if k==2: e=emoji(eb,130);im.alpha_composite(e,(int(p+w*3/4-e.width/2),p+28));d.text((p+w*3/4,p+h-68),b,font=f,fill="white",anchor="mm")
        d.ellipse((m-44,p+h/2-44,m+44,p+h/2+44),fill="white",outline=RED,width=5);d.text((m,p+h/2+4),q1,font=F(44),fill=RED,anchor="mm");out.append(im)
    return out
def steps(k):
    w,h=1500,330;im,d,p=base(w,h);d.text((p+w/2,p+46),"ગીર ગઢડાનો કેસ, ડિસેમ્બર 2026",font=F(44,0),fill=GR,anchor="mm");cw=(w-80)/3
    for i,(e,a,b) in enumerate([("🐾","સિંહબાળ","હાથમાં લીધાં"),("📱","વીડિયો","વાયરલ થયો"),("⚖️","બે આરોપી","વનવિભાગની કસ્ટડીમાં")]):
        if i>=k: continue
        x=p+20+i*(cw+20);hot=i==2;d.rounded_rectangle((x,p+86,x+cw,p+h-20),18,fill=RED if hot else (240,240,243));q=emoji(e,88);im.alpha_composite(q,(int(x+18),p+126));c="white" if hot else DK;tx=x+118;mw=cw-134
        g=F(58)
        while tl(a,g)>mw: g=F(g.size-2)
        r=F(42,0)
        while tl(b,r)>mw: r=F(r.size-2,0)
        d.text((tx,p+155),a,font=g,fill=c,anchor="lm");d.text((tx,p+232),b,font=r,fill=c,anchor="lm")
    return im
def years(n):
    w,h=1180,300;im,d,p=base(w,h);d.rounded_rectangle((p,p,p+20,p+h),9,fill=RED);d.text((p+w/2,p+52),"ગુનો સાબિત થાય તો",font=F(50,0),fill=GR,anchor="mm")
    bw=140
    for i in range(7):
        x=p+60+i*(bw+13);on=i<n;d.rounded_rectangle((x,p+92,x+bw,p+190),14,fill=(RED if i>=3 else (92,94,104)) if on else (232,232,236));d.text((x+bw/2,p+145),str(i+1),font=F(66),fill="white" if on else (200,200,206),anchor="mm")
    d.text((p+w/2,p+245),"3 થી 7 વર્ષની જેલ થઈ શકે" if n==7 else "કેટલાં વર્ષની જેલ?",font=F(58),fill=RED,anchor="mm");return im
S_=[]
if not V:
    S_.append(States(T,versus("કે","ધોકાવાળો","🧍","સાવજ","🦁"),[v(38.6),v(39.4)],v(41.1)));S_.append(States(T,[steps(i) for i in(1,2,3)],[v(54.8),v(57.1),v(58.4)],v(61.2)))
    S_.append(States(T,[years(i) for i in range(8)],[v(64.2)]+[v(65.35)+i*.17 for i in range(7)],v(67.55)));S_.append(States(T,versus("કે","ધોકાવાળો","🧍","સાવજ","🦁"),[v(75.15),v(75.8)],v(76.85)));ms=MapScene(T)
HE=[np.array(emoji("❤️",z)) for z in(46,62,80)]
PHW,PHH=486,858
def phone(f,u):
    b=cv2.GaussianBlur(cv2.resize(f[300:570],(480,270)),(0,0),9);q=cv2.convertScaleAbs(cv2.resize(b,(W,H),interpolation=cv2.INTER_CUBIC),alpha=.5);X,Y=W//2-PHW//2,22
    cv2.rectangle(q,(X-16,Y-8),(X+PHW+16,H),(24,22,20),-1,cv2.LINE_AA);g=cv2.resize(f,(PHW,PHH),interpolation=cv2.INTER_CUBIC);q[Y+10:Y+10+PHH,X:X+PHW]=cv2.addWeighted(g,1.4,cv2.GaussianBlur(g,(0,0),2),-.4,0)
    if int(u*2)%2==0: cv2.circle(q,(X+36,Y+50),13,(40,30,235),-1,cv2.LINE_AA)
    T.blit(q,RECT,X+58,Y+24)
    for i in range(11):
        t=u*1.1-i*.38
        if t>0: t%=3.2;h=HE[i%3];x=(X+PHW+60 if i%2 else X-150)+40*np.sin(t*3+i)+(i*37%130)*(1 if i%2 else -1);T.blit(q,h,x,H-160-t*300,min(1,(3.2-t)))
    return q
_r=Image.new("RGBA",(150,54));ImageDraw.Draw(_r).text((4,28),"REC",font=F(40,0),fill="white",anchor="lm");RECT=np.array(_r)
def plate():
    a,b=("બાબરકોટ","તા. જાફરાબાદ, જિ. અમરેલી");f,g=(F(138),F(50,0)) if V else (F(96),F(38,0));w=int(max(tl(a,f),tl(b,g)))+70;h=250 if V else 160;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=plate();HX,HY=(0,170) if V else (6,0)
_i=Image.new("RGBA",(1000,160));desk(ImageDraw.Draw(_i),6,6);RP=np.array(_i.crop(_i.getbbox()))
CAM=("C","PH")
def raw(s,f,t,tc):
    k=s[0];u=t-s[1]
    if k=="MAP": return ms.frame(t,s[1],s[2])
    if k=="C": return cc(f,tc,s[5]*(1+.02*u),u,s[6],s[7])
    if k=="PH": return phone(f,u)
    return photo(k,u/(s[2]-s[1]),s[3],s[4],s[5])
def over(fr,part,t,s):
    G=t if part=="A" else AL+IN+t;T.blit(fr,T.ov,0,0);T.logo(fr,G);k=s[0]
    if k!="MAP": T.watermark(fr,G)
    top=(480 if V else 215) if part=="A" else 30
    if part=="A": T.blit(fr,HD,HX,HY)
    rt=v(77.85)
    if part=="C" and t>=rt: i=ease((t-rt)/.35);T.blit(fr,RP,30-(1-i)*800,30,i)
    elif k in CAM: T.blit(fr,LVV,36,top)
    elif k!="MAP": T.blit(fr,LF,36,top)
    if V and 2.6<=t<5.3: i=ease((t-2.6)/.35);T.blit(fr,RP,36-(1-i)*800,560,i)
    T.cards(fr,LA if part=="A" else L,t)
    if part=="C":
        for q in S_: q.draw(fr,t)
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        n=int(round(s[2]*FPS))-i;cam=s[0] in CAM;it=frames("raw/c60.mp4",s[3],n,s[4]) if cam else (None for _ in range(n))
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
    if YT: QC=boxc(1000,170,40,530,"અંજામ શું આવે?",96,RED,"white",24);PL=boxc(860,118,60,1212,"જવાબ અહીં છે, દબાવો!",66,"white",RED,59)
    else: QC=boxc(1000,170,40,530,"બાબરકોટનો પૂરો વિડિયો જુઓ",96,RED,"white",24);PL=boxc(960,124,60,1225,"YouTube પર: ભારત સેતુ ન્યૂઝ",66,"white",RED,59);BIO=boxc(760,96,160,1410,"લિંક અમારા બાયોમાં છે",54,DK,"white",20)
    exec(src[src.index("def tn():"):src.index("LG=T.ov")].replace("1_YouTube_Long_Thumbnail_Dhoraji_Kachro.jpg","1_YouTube_Long_Babarkot_Sinh_Thumbnail.jpg"))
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
        s=[s for s in S if s[1]<=t<s[2]][0];cam=s[0] in CAM;tc=s[3]+(t-s[1])*s[4] if cam else 0;f=list(frames("raw/c60.mp4",tc,1))[0] if cam else None;fr=raw(s,f,t,tc);over(fr,part,t,s);o.append(fr)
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
if V: put(vs(0,7.55),0);put(vs(*VE),QE+.12);put(fade(bed(TOT,.05),.1,.3),0);hook();put(S["whoosh"],QE,.8);put(S["whoosh"],QE+.65,.6);put(S["ding"],QE+1.15,.9)
else:
    O=AL+IN;IR=R+"assets/brand/BharatSetu_RedIntro_16x9.mp4";put(vs(0,8.95),0);put(fade(bed(AL,.05),.1,.3),0);hook();put(load(IR),AL);put(vs(B0,80.25),O);put(fade(bed(TOT-O,.05),.4,.6),O);put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    for i,(a,_,_) in enumerate(L): put(S["whoosh"],O+a);put(S["boom" if i in(4,14,16) else "stamp" if i in(2,5,9,11) else "ding"],O+a+.25,.9)
    for q in S_: put(S["whoosh"],O+q.times[0])
    for q in S_:
        for x in q.times[1:]: put(S["ding"],O+x,.45)
    put(S["boom"],O+v(66.4));put(S["whoosh"],O+v(77.85),.7);put(S["stamp"],O+.75,.7)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{MODE}.wav"],input=M.tobytes())
out={"169":"1_YouTube_Long_Babarkot_Sinh_16x9.mp4","yt":"2_YouTube_Short_Babarkot_Sinh_9x16.mp4","ig":"3_Instagram_Babarkot_Sinh_9x16.mp4"}[MODE]
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","4.6M" if not V else "8M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SA,"A",w)
if V:
    for q in range(int(EL*FPS)): w(endf(q/FPS))
else:
    e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",IR,"-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout);play(SC,"C",w);E_=endcard()
    for _ in range(int(5.3*FPS)): w(E_)
e.stdin.close();e.wait();subprocess.run(["mv","tmp_"+out,out]);print(out,round(TOT,2))
