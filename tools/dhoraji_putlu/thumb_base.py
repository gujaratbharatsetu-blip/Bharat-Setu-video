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
    n,p="નયન રાવરાણી","રાજકોટ જિલ્લા પત્રકાર";f,g,k=F(44*z,0),F(48*z),F(34*z,0);a=d.textlength("અહેવાલ",f)+46*z;w=a+max(d.textlength(n,g),d.textlength(p,k))+54*z;h=136*z;x=x-w/2 if c else x
    d.rounded_rectangle((x,y,x+w,y+h),14,fill="white",outline=(200,200,206),width=3);d.rounded_rectangle((x,y,x+a,y+h),14,fill=RED);d.text((x+a/2,y+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");m=x+a+(w-a)/2;d.text((m,y+h*.36),n,font=g,fill=DK,anchor="mm");d.text((m,y+h*.76),p,font=k,fill=RED,anchor="mm")

def cov(n,w,h,cx,cy,z=1.,b=1.05):
    p=Image.open(n).convert("RGB");k=max(w/p.width,h/p.height)*z;cw,ch=w/k,h/k;x=min(max(0,cx*p.width-cw/2),p.width-cw);y=min(max(0,cy*p.height-ch/2),p.height-ch);return en(p.crop((int(x),int(y),int(x+cw),int(y+ch))).resize((w,h),Image.LANCZOS),b)

DR=Image.open("dig.png");P0=Image.open("h3.png").convert("RGB").crop((440,36,594,255))
def man(im,h,x,y):
    p=DR.resize((int(DR.width*h/DR.height),h),Image.LANCZOS);a=p.getchannel("A");p=Image.merge("RGBA",(*en(p.convert("RGB"),1.08).split(),a));g=Image.new("L",im.size);g.paste(a,(x,y));im.paste("white",mask=g.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(2)));im.paste(p,(x,y),p);return p.width
def pic(im,h,x,y,ang): p=P0.resize((int(h*P0.width/P0.height),h),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,60,2));frame(im,p,x,y,ang,14)
def nm(d,cx,y,s,r,fs):
    f,g_=F(fs),F(fs*.7,0);w=max(d.textlength(s,f),d.textlength(r,g_))+46;h=fs*2.4;d.rounded_rectangle((cx-w/2,y,cx+w/2,y+h),12,fill="white",outline=(205,205,210),width=3);d.rectangle((cx-w/2,y+8,cx-w/2+9,y+h-8),fill=RED);d.text((cx+4,y+h*.34),s,font=f,fill=RED,anchor="mm");d.text((cx+4,y+h*.75),r,font=g_,fill=DK,anchor="mm")
def soft(n,w,h,cx,cy,z,a): return Image.blend(cov(n,w,h,cx,cy,z),Image.new("RGB",(w,h),"white"),a)
if __name__=="__main__":
    W,H=1920,1080;im=Image.new("RGB",(W,H),"white");im.paste(soft("bg.png",1240,H,.6,.5,1.05,.45),(680,0))
    m=np.zeros((H,W),np.uint8);m[:]=np.clip((960-np.arange(W))/260,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(m))
    pic(im,700,905,40,3);man(im,790,1240,H-790);logo(im,340,-20,14);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="lm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill="white")
    t(50,125,"ભાયાવદર",fit(d,"ભાયાવદર",190,820),RED);t(56,255,"તા. ઉપલેટા, જિ. રાજકોટ",F(58,0),DK)
    t(50,425,"દીકરી ગઈ...",fit(d,"દીકરી ગઈ...",150,820),DK);t(50,630,"જીવ બચાવે છે!",fit(d,"જીવ બચાવે છે!",190,900),RED);t(56,805,"આજેય! પણ કેવી રીતે?",fit(d,"આજેય! પણ કેવી રીતે?",92,820),GR)
    rep(d,56,910);nm(d,1090,850,"સ્વ. હેમાનીબા","10મી પુણ્યતિથિ",46);nm(d,1590,955,"રાજેન્દ્રસિંહ ચુડાસમા","DIG, જૂનાગઢ રેન્જ",42)
    im.save("1_YouTube_Long_Bhayavadar_Thumbnail.jpg",quality=93)
    W,H=1080,1920;im=Image.new("RGB",(W,H),"white");im.paste(soft("bg.png",W,1330,.62,.5,1.0,.5),(0,0));fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,160)),(0,1100));ImageDraw.Draw(fd).rectangle((0,1260,W,H),fill=255);im.paste((255,255,255),mask=fd)
    pic(im,680,30,490,3);man(im,730,470,555);fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,70)),(0,1215));ImageDraw.Draw(fd).rectangle((0,1285,W,H),fill=255);im.paste((255,255,255),mask=fd)
    logo(im,300,-26,200);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="mm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=12,stroke_fill="white")
    t(40,275,"ભાયાવદર",F(140),RED,"lm");t(46,395,"તા. ઉપલેટા, જિ. રાજકોટ",F(54,0),DK,"lm");nm(d,240,1165,"સ્વ. હેમાનીબા","10મી પુણ્યતિથિ",44);nm(d,790,1165,"રાજેન્દ્રસિંહ ચુડાસમા","DIG, જૂનાગઢ રેન્જ",42)
    t(W/2,1375,"દીકરી ગઈ...",F(110),DK);s="જીવ બચાવે છે!";t(W/2,1525,s,fit(d,s,190,W-80),RED);s="આજેય! પણ કેવી રીતે?";t(W/2,1650,s,fit(d,s,80,W-110),GR);rep(d,W/2,1725,1,.95);im.save("cover.jpg",quality=93)
    im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);logo(im,350,365,36);p=soft("bg2.png",1000,690,.45,.5,1.0,.35);pic(p,560,30,40,3);man(p,610,480,80);m=Image.new("L",p.size);ImageDraw.Draw(m).rounded_rectangle((0,0,p.width-1,p.height-1),26,fill=255);im.paste(p,(40,390),m);d=ImageDraw.Draw(im);pill(d,60,352,78,"ભાયાવદર, તા. ઉપલેટા, જિ. રાજકોટ",F(40,0))
    nm(d,270,985,"સ્વ. હેમાનીબા","10મી પુણ્યતિથિ",42);nm(d,770,985,"રાજેન્દ્રસિંહ ચુડાસમા","DIG, જૂનાગઢ રેન્જ",40)
    s="દીકરીની યાદમાં";d.text((W/2,1165),s,font=fit(d,s,92,W-90),fill=DK,anchor="mm");s="208 બોટલ રક્તદાન!";d.text((W/2,1300),s,font=fit(d,s,170,W-90),fill=RED,anchor="mm")
    for i,s in enumerate(["ક્ષત્રિય સમાજ ખાતે મહા રક્તદાન કેમ્પ","રાજકોટ અને ઉપલેટાના ડૉક્ટરોએ દર્દીઓ તપાસ્યા","લોહી પોરબંદરની શ્રી રામ બ્લડ બેન્કને અપાયું"]):
        y=1425+i*76;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(d,s,52,W-170,0),fill=GR,anchor="lm")
    rep(d,W/2,1645,1,.95);d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(d,s,50,W-80,0),fill="white",anchor="mm");im.save("4_WhatsApp_Plate_Bhayavadar.jpg",quality=94)
    o=Image.new("RGB",(2030,700))
    for n,x,s in(("1_YouTube_Long_Bhayavadar_Thumbnail.jpg",0,(1220,686)),("cover.jpg",1232,(393,700)),("4_WhatsApp_Plate_Bhayavadar.jpg",1635,(393,700))): o.paste(Image.open(n).resize(s,Image.LANCZOS),(x,0))
    o.save("tt.jpg",quality=92)
