import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
R="/home/claude/repo/";RED=(190,14,28);GR=(75,75,82);DK=(45,45,52)
F=lambda s,b=1:ImageFont.truetype(R+"tools/fonts/"+("NotoGuj900" if b else "Hind700")+".ttf",int(s),layout_engine=ImageFont.Layout.RAQM)
en=lambda p,b=1.12:ImageEnhance.Contrast(ImageEnhance.Color(ImageEnhance.Brightness(p).enhance(b)).enhance(1.2)).enhance(1.08).filter(ImageFilter.UnsharpMask(2,80,2))
def crop(n,box,w): p=Image.open(n).convert("RGB").crop(box);return en(p.resize((w,int(w*p.height/p.width)),Image.LANCZOS))
def logo(im,mw,x,y):
    L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((mw,mw),Image.LANCZOS);x=x if x>=0 else im.width-L.width+x
    g=Image.new("L",im.size);g.paste(L.getchannel("A"),(x,y));im.paste((255,255,255),mask=g.filter(ImageFilter.GaussianBlur(9)).point(lambda q:min(255,int(q*1.6))));im.paste(L,(x,y),L)
def frame(im,p,x,y,ang,b=12):
    q=Image.new("RGBA",(p.width+2*b,p.height+2*b),"white");q.paste(p,(b,b));q=q.rotate(ang,Image.BICUBIC,expand=True);g=Image.new("L",im.size);g.paste(q.getchannel("A"),(x,y+10));im.paste((20,20,26),mask=g.filter(ImageFilter.GaussianBlur(18)).point(lambda v:int(v*.6)));im.paste(q,(x,y),q)
def fit(d,s,z,mw,b=1):
    while d.textlength(s,F(z,b))>mw: z-=2
    return F(z,b)
def pill(d,x,y,h,s,f,c=0): w=d.textlength(s,f)+54;x=x-w/2 if c else x;d.rounded_rectangle((x,y,x+w,y+h),12,fill=RED);d.text((x+w/2,y+h/2+3),s,font=f,fill="white",anchor="mm")
def rep(d,x,y,c=0,z=1.):
    n,p="અબ્બાસ રવજાણી","બગદાણા";f,g,k=F(44*z,0),F(48*z),F(34*z,0);a=d.textlength("અહેવાલ",f)+46*z;w=a+max(d.textlength(n,g),d.textlength(p,k))+54*z;h=136*z;x=x-w/2 if c else x
    d.rounded_rectangle((x,y,x+w,y+h),14,fill="white",outline=(200,200,206),width=3);d.rounded_rectangle((x,y,x+a,y+h),14,fill=RED);d.text((x+a/2,y+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");m=x+a+(w-a)/2;d.text((m,y+h*.36),n,font=g,fill=DK,anchor="mm");d.text((m,y+h*.76),p,font=k,fill=RED,anchor="mm")

def cov(n,w,h,cx,cy,z=1.,b=1.05):
    p=Image.open(n).convert("RGB");k=max(w/p.width,h/p.height)*z;cw,ch=w/k,h/k;x=min(max(0,cx*p.width-cw/2),p.width-cw);y=min(max(0,cy*p.height-ch/2),p.height-ch);return en(p.crop((int(x),int(y),int(x+cw),int(y+ch))).resize((w,h),Image.LANCZOS),b)

K0=Image.open("kanak.png");K0=K0.crop((0,0,K0.width,int(K0.height*.565)));R0=Image.open("raghav.png");R0=R0.crop((0,0,R0.width,int(R0.height*.665)))
def man(im,P,w,x,y):
    p=P.resize((w,int(P.height*w/P.width)),Image.LANCZOS);a=p.getchannel("A").filter(ImageFilter.GaussianBlur(1));p=Image.merge("RGBA",(*en(p.convert("RGB"),1.12).split(),a));g=Image.new("L",im.size);g.paste(a,(x,y));im.paste("white",mask=g.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(2)));im.paste(p,(x,y),p);return p.height
def ring(im,cx,cy,rx,ry,b=16):
    k=2;o=Image.new("RGBA",(im.width*k,im.height*k));d=ImageDraw.Draw(o)
    for c,z in(("white",b+10),(RED,b)): q=(z-b)/2;d.ellipse([(cx-rx-q)*k,(cy-ry-q)*k,(cx+rx+q)*k,(cy+ry+q)*k],outline=c,width=z*k)
    o=o.resize(im.size,Image.LANCZOS);im.paste(o,(0,0),o)
def nm(d,cx,y,s,r,fs):
    f,g_=F(fs),F(fs*.7,0);w=max(d.textlength(s,f),d.textlength(r,g_))+46;h=fs*2.4;d.rounded_rectangle((cx-w/2,y,cx+w/2,y+h),12,fill="white",outline=(205,205,210),width=3);d.rectangle((cx-w/2,y+8,cx-w/2+9,y+h-8),fill=RED);d.text((cx+4,y+h*.34),s,font=f,fill=RED,anchor="mm");d.text((cx+4,y+h*.75),r,font=g_,fill=DK,anchor="mm")
def soft(n,w,h,cx,cy,z,a): return Image.blend(cov(n,w,h,cx,cy,z),Image.new("RGB",(w,h),"white"),a)
if __name__=="__main__":
    W,H=1920,1080;im=Image.new("RGB",(W,H),"white");im.paste(soft("bg.png",1160,H,.52,.62,1.25,.0),(760,0));m=np.zeros((H,W),np.uint8);m[:]=np.clip((1000-np.arange(W))/230,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(m))
    ring(im,1330,535,300,150) if 0 else None
    h=man(im,K0,760,1130,H-90-int(K0.height*760/K0.width));logo(im,330,-20,14);d=ImageDraw.Draw(im);d.rectangle((1000,H-96,W,H),fill=RED);d.text(((1000+W)/2,H-46),"ગોહિલ કનકસિંહ, મોણપર",font=F(50),fill="white",anchor="mm")
    t=lambda x,y,s,f,c,an="lm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill="white")
    t(50,135,"બગદાણા",fit(d,"બગદાણા",215,820),RED);t(56,280,"તા. મહુવા, જિ. ભાવનગર",F(60,0),DK)
    t(50,450,"ભક્તો તૈયાર...",fit(d,"ભક્તો તૈયાર...",150,900),DK);t(50,650,"રસ્તો ક્યારે?",fit(d,"રસ્તો ક્યારે?",200,980),RED);t(56,815,"25 લાખ ભક્તોનો અંદાજ",fit(d,"25 લાખ ભક્તોનો અંદાજ",84,860),GR)
    rep(d,56,910);im.save("1_YouTube_Long_Bagdana_Thumbnail.jpg",quality=93)
    W,H=1080,1920;im=Image.new("RGB",(W,H),"white");im.paste(cov("bg.png",W,1330,.51,.6,1.0),(0,0));w8=Image.new("L",(W,H));w8.paste(Image.linear_gradient("L").rotate(180).resize((W,320)),(0,250));ImageDraw.Draw(w8).rectangle((0,0,W,250),fill=255);im.paste((255,255,255),mask=w8.point(lambda v:int(v*.9)))
    h=man(im,K0,820,210,1290-int(K0.height*820/K0.width));d=ImageDraw.Draw(im);d.rectangle((0,1285,W,H),fill="white");d.rectangle((0,1240,W,1316),fill=RED);d.text((W/2,1280),"ગોહિલ કનકસિંહ, મોણપર",font=F(44),fill="white",anchor="mm")
    logo(im,300,-26,200);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="mm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=12,stroke_fill="white")
    t(40,275,"બગદાણા",F(158),RED,"lm");t(46,405,"તા. મહુવા, જિ. ભાવનગર",F(54,0),DK,"lm")
    s="ભક્તો તૈયાર...";t(W/2,1392,s,fit(d,s,112,W-90),DK);s="રસ્તો ક્યારે?";t(W/2,1562,s,fit(d,s,190,W-80),RED);s="25 લાખ ભક્તોનો અંદાજ";t(W/2,1675,s,F(66),GR);rep(d,W/2,1735,1,.95);im.save("cover.jpg",quality=93)
    im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);logo(im,350,365,36);p=cov("bg.png",1000,720,.5,.62,1.15);man(p,K0,520,-10,640-int(K0.height*520/K0.width));man(p,R0,540,470,640-int(R0.height*540/R0.width));q=ImageDraw.Draw(p);q.rectangle((0,636,1000,720),fill=RED);q.text((250,680),"ગોહિલ કનકસિંહ",font=F(42),fill="white",anchor="mm");q.text((750,680),"શિયાળ રાઘવભાઈ",font=F(42),fill="white",anchor="mm");q.rectangle((498,650,502,706),fill="white")
    m=Image.new("L",p.size);ImageDraw.Draw(m).rounded_rectangle((0,0,p.width-1,p.height-1),26,fill=255);im.paste(p,(40,390),m);d=ImageDraw.Draw(im);pill(d,60,352,78,"બગદાણા, તા. મહુવા, જિ. ભાવનગર",F(40,0))
    s="ભક્તો તૈયાર, રસ્તો ક્યારે?";d.text((W/2,1190),s,font=fit(d,s,96,W-90),fill=DK,anchor="mm");s="પહેલાં રસ્તો બનાવો!";d.text((W/2,1315),s,font=fit(d,s,150,W-90),fill=RED,anchor="mm")
    for i,s in enumerate(["બગદાણા–રોહિશા અને બગદાણા–ડુંગરપર માર્ગ બિસ્માર","20 થી 25 જાન્યુઆરી: અર્ધશતાબ્દી મહોત્સવ","25 લાખ જેટલા ભક્તો આવવાનો અંદાજ"]):
        y=1435+i*72;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(d,s,48,W-170,0),fill=GR,anchor="lm")
    rep(d,W/2,1645,1,.95);d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(d,s,50,W-80,0),fill="white",anchor="mm");im.save("4_WhatsApp_Plate_Bagdana.jpg",quality=94)
    o=Image.new("RGB",(2030,700))
    for n,x,s in(("1_YouTube_Long_Bagdana_Thumbnail.jpg",0,(1220,686)),("cover.jpg",1232,(393,700)),("4_WhatsApp_Plate_Bagdana.jpg",1635,(393,700))): o.paste(Image.open(n).resize(s,Image.LANCZOS),(x,0))
    o.save("tt.jpg",quality=92)
