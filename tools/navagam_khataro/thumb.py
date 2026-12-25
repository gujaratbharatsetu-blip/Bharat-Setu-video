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
T1=("f26.png",(0,300,478,650));T2=("f5.png",(0,95,478,365))
if __name__=="__main__":
    W,H=1920,1080;im=Image.new("RGB",(W,H),"white");b=crop("f26.png",(0,215,478,705),1240);im.paste(b,(W-1240,H-b.height+190))
    m=np.zeros((H,W),np.uint8);m[:]=np.clip((1130-np.arange(W))/400,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(m))
    frame(im,crop(*T2,700),1120,610,3);logo(im,330,-20,14);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="lm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill="white")
    pill(d,60,50,92,"આણંદપર નવાગામ, રાજકોટ",F(50,0));t(56,300,"ખટારો",fit(d,"ખટારો",230,880),DK);t(56,545,"ગટરમાં!",fit(d,"ગટરમાં!",290,900),RED);s="પહેલાં કોણ પડ્યું હતું?";t(60,765,s,fit(d,s,92,960),GR);rep(d,60,880)
    im.save("1_YouTube_Long_Navagam_Khataro_Thumbnail.jpg",quality=93)
    W,H=1080,1920;im=Image.new("RGB",(W,H),"white");b=crop("f26.png",(0,130,478,700),1080);im.paste(b,(0,0));fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,220)),(0,1010));ImageDraw.Draw(fd).rectangle((0,1230,W,H),fill=255);im.paste((255,255,255),mask=fd)
    frame(im,crop(*T2,760),130,850,-3);logo(im,300,-26,200);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="mm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=12,stroke_fill="white")
    t(40,275,"નવાગામ",F(140),RED,"lm");t(46,390,"આણંદપર, રાજકોટ",F(56,0),DK,"lm");s="ખટારો ગટરમાં!";t(W/2,1435,s,fit(d,s,180,W-90),RED);s="પહેલાં કોણ પડ્યું હતું?";t(W/2,1580,s,fit(d,s,88,W-110),GR);rep(d,W/2,1665,1)
    im.save("cover.jpg",quality=93)
    # WhatsApp status plate
    im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);logo(im,350,365,36);p=crop("f26.png",(0,290,478,600),1000);m=Image.new("L",p.size);ImageDraw.Draw(m).rounded_rectangle((0,0,p.width-1,p.height-1),26,fill=255);im.paste(p,(40,390),m);frame(im,crop(*T2,440),610,790,3,9);d=ImageDraw.Draw(im);pill(d,60,352,78,"આણંદપર નવાગામ, રાજકોટ",F(42,0))
    s="પટેલ વિહાર રેસ્ટોરન્ટ નજીક";d.text((W/2,1165),s,font=fit(d,s,82,W-90),fill=DK,anchor="mm");s="ખટારો ગટરમાં!";d.text((W/2,1300),s,font=fit(d,s,170,W-90),fill=RED,anchor="mm")
    for i,s in enumerate(["ખટારો રસ્તો છોડીને ગટરમાં પલટ્યો","લોકો ખભે બોરીઓ ઊંચકીને લઈ જતા દેખાયા","કારણ અને ઈજાની સત્તાવાર માહિતી બાકી"]):
        y=1425+i*76;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(d,s,52,W-170,0),fill=GR,anchor="lm")
    rep(d,W/2,1645,1,.95);d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(d,s,50,W-80,0),fill="white",anchor="mm");im.save("4_WhatsApp_Plate_Navagam_Khataro.jpg",quality=94)
    o=Image.new("RGB",(2030,700));
    for n,x,s in(("1_YouTube_Long_Navagam_Khataro_Thumbnail.jpg",0,(1220,686)),("cover.jpg",1232,(393,700)),("4_WhatsApp_Plate_Navagam_Khataro.jpg",1635,(393,700))): o.paste(Image.open(n).resize(s,Image.LANCZOS),(x,0))
    o.save("tt.jpg",quality=92)
