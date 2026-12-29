# Bhavnagar (Kaliyabid) rent-car extortion story: full-screen graphics for the 16:9 long video
from jb import *
from gfx import emoji
W,H=1920,1080;BGC=(250,249,248);LG=(214,215,220)
bgr=lambda im:np.array(im.convert("RGB"))[...,::-1].copy()
def cv():
    im=Image.new("RGB",(W,H),BGC);return im,ImageDraw.Draw(im)
def box(im,x,y,w,h,fill="white",r=24,outline=None,ow=0):
    sh=shadowed(w,h,30,r,90,14);im.paste(sh,(x-30,y-30),sh);ImageDraw.Draw(im).rounded_rectangle((x,y,x+w,y+h),r,fill=fill,outline=outline,width=ow)
def tx(d,x,y,s,z,c,b=1,an="mm",mw=None):
    f=F(z,b)
    while mw and tl(s,f)>mw: f=F(f.size-2,b)
    d.text((x,y),s,font=f,fill=c,anchor=an);return f
def title(d,t,sub=None):
    tx(d,860,118,t,92,RED,1,"mm",1250);d.rounded_rectangle((560,182,1160,190),4,fill=RED)
    if sub: tx(d,860,232,sub,38,GR,0,"mm",1300)
def em(im,c,s,cx,cy):
    e=emoji(c,s);im.paste(e,(int(cx-e.width/2),int(cy-e.height/2)),e)
def stamp(im,t,cx,cy,z=84,ang=-4,w=None):
    f=F(z);w=w or int(tl(t,f))+110;h=int(z*1.75);s=Image.new("RGBA",(w+40,h+40));d=ImageDraw.Draw(s);d.rounded_rectangle((20,20,20+w,20+h),18,fill=RED,outline="white",width=6);d.text((20+w/2,20+h/2+4),t,font=f,fill="white",anchor="mm")
    s=s.rotate(ang,Image.BICUBIC,expand=True);sh=Image.new("RGBA",s.size);sh.paste((0,0,0,110),(0,10),s.getchannel("A"));sh=sh.filter(ImageFilter.GaussianBlur(10));x,y=int(cx-s.width/2),int(cy-s.height/2);im.paste(sh,(x,y),sh);im.paste(s,(x,y),s)
def inr(n):
    s=str(int(n));
    if len(s)<=3: return s
    a,b=s[:-3],s[-3:];p=[]
    while len(a)>2: p.insert(0,a[-2:]);a=a[:-2]
    if a: p.insert(0,a)
    return ",".join(p)+","+b
NX=[120,730,1340];NY,NW,NH=345,460,320
NODE=[("👨","જીગરભાઈ","ગાડીના માલિક"),("🤝","મિતરાજસિંહ","મિત્ર: ગાડી ભાડે લીધી"),("💰","રામદેવસિંહ","અકવાડા: ગાડી ગીરવે (આરોપ)")]
def flow():
    """states 0..8"""
    out=[]
    for k in range(9):
        im,d=cv();title(d,"ગાડી ગઈ ક્યાં?","ફરિયાદીના આરોપ મુજબ");n=1 if k==0 else 2 if k==1 else 3
        for i in range(n):
            x=NX[i];hot=(k in(5,) and i==0) or (k in(7,) and i==1);box(im,x,NY,NW,NH,outline=RED if hot else None,ow=12 if hot else 0);d=ImageDraw.Draw(im)
            em(im,NODE[i][0],120,x+NW/2,NY+88);tx(d,x+NW/2,NY+200,NODE[i][1],64,RED if hot else DK,1,"mm",NW-40);tx(d,x+NW/2,NY+272,NODE[i][2],34,GR,0,"mm",NW-30)
        for i in range(n-1):
            a,b=NX[i]+NW+14,NX[i+1]-14;y=NY+NH/2;d.line((a,y,b-30,y),fill=RED,width=14);d.polygon([(b-40,y-34),(b,y),(b-40,y+34)],fill=RED)
            tx(d,(a+b)/2,NY-44,("ભાડે આપી","ગીરવે મૂકી")[i],44,RED,1)
        if k>=3: cx=(NX[1]+NW+NX[2])/2;cy=NY+NH+62;d.ellipse((cx-80,cy-80,cx+80,cy+80),fill=RED,outline="white",width=6);tx(d,cx,cy-10,"20%",64,"white");tx(d,cx,cy+38,"વ્યાજ",32,"white",0)
        c=min(n-1,2);em(im,"🚗",110,NX[c]+NW-70,NY+NH-6)
        if k in(4,5): tx(d,800,815,"ગાડી કોની?",80,DK)
        if k==5: tx(d,800,935,"જીગરભાઈની!",96,RED)
        if k in(6,7): tx(d,800,815,"ગીરવે કોણે મૂકી?",80,DK)
        if k==7: tx(d,800,935,"મિત્રે!",96,RED)
        if k==8: tx(d,760,800,"વાહ ભાવનગર!",72,DK);stamp(im,"પારકી ગાડી પર પણ લોન!",760,925,78)
        out.append(bgr(im))
    return out
def proverb():
    out=[]
    for k in range(3):
        im,d=cv();title(d,"કહેવત બદલાઈ ગઈ!")
        tx(d,960,300,"જૂની કહેવત",46,GR,0);f=tx(d,960,410,"ધરમ કરતા ધાડ પડી",120,(150,151,158) if k else DK)
        if k: w=tl("ધરમ કરતા ધાડ પડી",f);d.line((960-w/2-20,415,960+w/2+20,405),fill=RED,width=12);tx(d,960,590,"ભાવનગરની નવી કહેવત",52,RED,0)
        if k==2: box(im,250,670,1420,250,fill=RED,r=30);d=ImageDraw.Draw(im);tx(d,960,795,"ભાડે આપતા ધાડ પડી!",150,"white",1,"mm",1320);em(im,"🚗",130,300,680)
        out.append(bgr(im))
    return out
def money(n=None,k=0):
    """n: number shown (None = question mark); k=1 adds the last line"""
    im,d=cv();title(d,"ગાડી પાછી જોઈએ છે?");tx(d,960,300,"જવાબ મળ્યો: પહેલા આટલા લાવો",58,GR,0)
    box(im,330,380,1260,330);d=ImageDraw.Draw(im);d.rounded_rectangle((330,380,354,710),10,fill=RED)
    tx(d,972,545,"₹ ?" if n is None else "₹"+inr(n),230,RED,1,"mm",1150)
    if n is not None: tx(d,960,770,"મૂળ + વ્યાજ (રામદેવસિંહની માંગ, આરોપ મુજબ)",42,DK,0)
    if k: stamp(im,"ગાડી પોતાની, દેવું બીજાનું!",960,910,82,-3)
    return bgr(im)
def rows(tt,sub,R,foot=None,num=False):
    """R: [(text,small,pill)]"""
    out=[];n=len(R);rh=150 if n==4 else 170;y0=262
    for k in range(n+1):
        im,d=cv();title(d,tt,sub)
        for i,(a,sm,pl) in enumerate(R[:k]):
            y=y0+i*rh;hot=i==k-1;box(im,110,y,1700,rh-22,outline=RED if hot else None,ow=6 if hot else 0);d=ImageDraw.Draw(im);x=160
            if num: d.ellipse((150,y+24,150+80,y+104),fill=RED);tx(d,190,y+66,str(i+1),50,"white");x=262
            if pl:
                f=F(58);pw=int(tl(pl,f))+70;d.rounded_rectangle((1790-pw,y+18,1790,y+rh-40),20,fill=RED);d.text((1790-pw/2,y+(rh-22)/2+3),pl,font=f,fill="white",anchor="mm");mw=1790-pw-x-30
            else: mw=1500
            if sm: tx(d,x,y+44,a,56,DK,1,"lm",mw);tx(d,x,y+100,sm,32,GR,0,"lm",mw)
            else: tx(d,x,y+(rh-22)/2+3,a,62,DK,1,"lm",mw)
        if foot: tx(d,960,y0+n*rh+34,foot,34,GR,0,"mm",1700)
        out.append(bgr(im))
    return out
def meter():
    out=[]
    for k in range(4):
        im,d=cv();title(d,"કાયદો તો કડક છે સાહેબ...")
        for i,(a,p) in enumerate((("વ્યાજ",20),("પોલીસની બીક",0))):
            if k<(1,2)[i]: continue
            y=330+i*300;tx(d,130,y+48,a,74,DK,1,"lm",470);d.rounded_rectangle((640,y,1560,y+96),48,fill=LG)
            if i==0: d.rounded_rectangle((640,y,640+184,y+96),48,fill=RED);tx(d,1700,y+52,"20%",110,RED)
            elif k==3: tx(d,1700,y+52,"0%",110,RED)
            else: tx(d,1700,y+52,"?",110,GR)
        if k==3: stamp(im,"શૂન્ય ટકા!",1090,675,96,-5)
        out.append(bgr(im))
    return out
