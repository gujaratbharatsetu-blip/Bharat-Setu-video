import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
R="/home/claude/repo/";RED=(190,14,28);GR=(75,75,82);DK=(45,45,52)
F=lambda s,b=1:ImageFont.truetype(R+"tools/fonts/"+("NotoGuj900" if b else "Hind700")+".ttf",int(s),layout_engine=ImageFont.Layout.RAQM)
en=lambda p,b=1.12:ImageEnhance.Contrast(ImageEnhance.Color(ImageEnhance.Brightness(p).enhance(b)).enhance(1.2)).enhance(1.08).filter(ImageFilter.UnsharpMask(2,80,2))
def crop(n,box,w): p=Image.open(n).convert("RGB").crop(box);return en(p.resize((w,int(w*p.height/p.width)),Image.LANCZOS))
def logo(im,mw,x,y):
    L=Image.open(R+"assets/brand/BharatSetu_Logo_MerryChristmas_SantaHat.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((mw,mw),Image.LANCZOS);x=x if x>=0 else im.width-L.width+x
    g=Image.new("L",im.size);g.paste(L.getchannel("A"),(x,y));im.paste((255,255,255),mask=g.filter(ImageFilter.GaussianBlur(9)).point(lambda q:min(255,int(q*1.6))));im.paste(L,(x,y),L)
def frame(im,p,x,y,ang,b=12):
    q=Image.new("RGBA",(p.width+2*b,p.height+2*b),"white");q.paste(p,(b,b));q=q.rotate(ang,Image.BICUBIC,expand=True);g=Image.new("L",im.size);g.paste(q.getchannel("A"),(x,y+10));im.paste((20,20,26),mask=g.filter(ImageFilter.GaussianBlur(18)).point(lambda v:int(v*.6)));im.paste(q,(x,y),q)
def fit(d,s,z,mw,b=1):
    while d.textlength(s,F(z,b))>mw: z-=2
    return F(z,b)
def pill(d,x,y,h,s,f,c=0): w=d.textlength(s,f)+54;x=x-w/2 if c else x;d.rounded_rectangle((x,y,x+w,y+h),12,fill=RED);d.text((x+w/2,y+h/2+3),s,font=f,fill="white",anchor="mm")
def rep(d,x,y,c=0,z=1.):
    n,p="ઇન્દ્રજીત સાયરીયા","રાજકોટ જિલ્લા સહયોગી પત્રકાર";f,g,k=F(44*z,0),F(48*z),F(34*z,0);a=d.textlength("અહેવાલ",f)+46*z;w=a+max(d.textlength(n,g),d.textlength(p,k))+54*z;h=136*z;x=x-w/2 if c else x
    d.rounded_rectangle((x,y,x+w,y+h),14,fill="white",outline=(200,200,206),width=3);d.rounded_rectangle((x,y,x+a,y+h),14,fill=RED);d.text((x+a/2,y+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");m=x+a+(w-a)/2;d.text((m,y+h*.36),n,font=g,fill=DK,anchor="mm");d.text((m,y+h*.76),p,font=k,fill=RED,anchor="mm")

def cov(n,w,h,cx,cy,z=1.,b=1.05):
    p=Image.open(n).convert("RGB");k=max(w/p.width,h/p.height)*z;cw,ch=w/k,h/k;x=min(max(0,cx*p.width-cw/2),p.width-cw);y=min(max(0,cy*p.height-ch/2),p.height-ch);return en(p.crop((int(x),int(y),int(x+cw),int(y+ch))).resize((w,h),Image.LANCZOS),b)
DR=Image.open("dr_cut.png");DR=DR.crop(DR.getbbox())
def man(im,h,x,y,floor):
    p=DR.resize((int(DR.width*h/DR.height),h),Image.LANCZOS);a=p.getchannel("A");p=Image.merge("RGBA",(*en(p.convert("RGB"),1.1).split(),a));g=Image.new("L",im.size);g.paste(a,(x,y));im.paste("white",mask=g.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(2)));im.paste(p,(x,y),p)
def small(d,x,y,s,an="lm"): d.text((x,y),s,font=F(28,0),fill="white",anchor=an,stroke_width=4,stroke_fill=(20,20,26))
if __name__=="__main__":
    W,H=1920,1080;im=Image.new("RGB",(W,H),"white");im.paste(cov("leo2.jpg",1180,H,.40,.42,1.12),(740,0))
    m=np.zeros((H,W),np.uint8);m[:]=np.clip((900-np.arange(W))/150,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(m))
    man(im,640,1330,H-640,H);logo(im,330,-20,14);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="lm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill="white")
    t(56,130,"રાજકોટ",fit(d,"રાજકોટ",185,760),RED);t(62,258,"પ્રદ્યુમન પાર્ક ઝૂ",F(60,0),DK);t(56,410,"ઝૂમાં ઘૂસ્યો",fit(d,"ઝૂમાં ઘૂસ્યો",140,740),DK);t(56,655,"દીપડો!",fit(d,"દીપડો!",225,800),RED);s="બહાર કેમ નથી જતો?";t(60,825,s,fit(d,s,78,720),GR);rep(d,60,905);small(d,1040,1050,"દીપડો: ફાઇલ તસવીર")
    im.save("1_YouTube_Long_Rajkot_Zoo_Dipdo_Thumbnail.jpg",quality=93)
    W,H=1080,1920;im=Image.new("RGB",(W,H),"white");c=cov("leo2.jpg",W,1060,.34,.30,1.0);im.paste(c.transpose(Image.FLIP_TOP_BOTTOM).crop((0,860,W,1060)).filter(ImageFilter.GaussianBlur(6)),(0,0));im.paste(c,(0,200));fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,200)),(0,1050));ImageDraw.Draw(fd).rectangle((0,1250,W,H),fill=255);im.paste((255,255,255),mask=fd)
    man(im,560,560,750,0);fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,90)),(0,1220));ImageDraw.Draw(fd).rectangle((0,1310,W,H),fill=255);im.paste((255,255,255),mask=fd)
    logo(im,300,-26,200);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="mm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=12,stroke_fill="white")
    t(40,275,"રાજકોટ",F(150),RED,"lm");t(46,395,"પ્રદ્યુમન પાર્ક ઝૂ",F(56,0),DK,"lm");small(d,40,1190,"દીપડો: ફાઇલ તસવીર");s="ઝૂમાં ઘૂસ્યો દીપડો!";t(W/2,1420,s,fit(d,s,180,W-80),RED);s="બહાર કેમ નથી જતો?";t(W/2,1560,s,fit(d,s,92,W-110),GR);rep(d,W/2,1665,1);im.save("cover.jpg",quality=93)
    im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);logo(im,350,365,36);p=cov("leo2.jpg",1000,690,.42,.42,1.08);man(p,430,545,260,0);m=Image.new("L",p.size);ImageDraw.Draw(m).rounded_rectangle((0,0,p.width-1,p.height-1),26,fill=255);im.paste(p,(40,390),m);d=ImageDraw.Draw(im);pill(d,60,352,78,"પ્રદ્યુમન પાર્ક ઝૂ, રાજકોટ",F(42,0));small(d,70,1050,"દીપડો: ફાઇલ તસવીર")
    s="ટિકિટ વગરનો મહેમાન!";d.text((W/2,1165),s,font=fit(d,s,86,W-90),fill=DK,anchor="mm");s="ઝૂમાં ઘૂસ્યો દીપડો!";d.text((W/2,1300),s,font=fit(d,s,170,W-90),fill=RED,anchor="mm")
    for i,s in enumerate(["ઝૂ મુલાકાતીઓ માટે અનિશ્ચિત મુદત સુધી બંધ","પકડવા માટે 7 થી 8 પાંજરાં ગોઠવાયાં","ઝૂનાં બધાં પ્રાણી-પક્ષી સલામત: તંત્ર"]):
        y=1425+i*76;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(d,s,52,W-170,0),fill=GR,anchor="lm")
    rep(d,W/2,1645,1,.95);d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(d,s,50,W-80,0),fill="white",anchor="mm");im.save("4_WhatsApp_Plate_Rajkot_Zoo_Dipdo.jpg",quality=94)
    o=Image.new("RGB",(2030,700))
    for n,x,s in(("1_YouTube_Long_Rajkot_Zoo_Dipdo_Thumbnail.jpg",0,(1220,686)),("cover.jpg",1232,(393,700)),("4_WhatsApp_Plate_Rajkot_Zoo_Dipdo.jpg",1635,(393,700))): o.paste(Image.open(n).resize(s,Image.LANCZOS),(x,0))
    o.save("tt.jpg",quality=92)
