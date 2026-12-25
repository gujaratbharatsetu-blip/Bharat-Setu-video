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
    n,p="રસીદ સુમરા","અમરેલી જિલ્લા પત્રકાર";f,g,k=F(44*z,0),F(48*z),F(34*z,0);a=d.textlength("અહેવાલ",f)+46*z;w=a+max(d.textlength(n,g),d.textlength(p,k))+54*z;h=136*z;x=x-w/2 if c else x
    d.rounded_rectangle((x,y,x+w,y+h),14,fill="white",outline=(200,200,206),width=3);d.rounded_rectangle((x,y,x+a,y+h),14,fill=RED);d.text((x+a/2,y+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");m=x+a+(w-a)/2;d.text((m,y+h*.36),n,font=g,fill=DK,anchor="mm");d.text((m,y+h*.76),p,font=k,fill=RED,anchor="mm")

import subprocess
for n,c,t in(("bg.png","729",6.6),("bg2.png","728",.6)): subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",f"raw/{c}.mp4","-frames:v","1",n])
MAN=Image.open("person.png").convert("RGBA")
def cov(n,w,h,cx,cy,z=1.,b=1.05):
    p=Image.open(n).convert("RGB");k=max(w/p.width,h/p.height)*z;cw,ch=w/k,h/k;x=min(max(0,cx*p.width-cw/2),p.width-cw);y=min(max(0,cy*p.height-ch/2),p.height-ch);return en(p.crop((int(x),int(y),int(x+cw),int(y+ch))).resize((w,h),Image.LANCZOS),b)
def soft(n,w,h,cx,cy,z,a): return Image.blend(cov(n,w,h,cx,cy,z),Image.new("RGB",(w,h),"white"),a)
def put(im,h,x,y,c=1.):
    p=MAN.crop((0,0,MAN.width,int(MAN.height*c)));p=p.resize((int(p.width*h/p.height),h),Image.LANCZOS);a=p.getchannel("A");p=Image.merge("RGBA",(*en(p.convert("RGB"),1.16).split(),a));g=Image.new("L",im.size);g.paste(a,(x,y));im.paste((30,30,36),mask=g.filter(ImageFilter.GaussianBlur(24)).point(lambda v:int(v*.55)));im.paste("white",mask=g.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(1)));im.paste(p,(x,y),p)
def tx(d): return lambda x,y,s,f,c,an="lm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=12,stroke_fill="white")
W,H=1920,1080;im=Image.new("RGB",(W,H),"white");im.paste(soft("bg2.png",1300,H,.42,.5,1.0,.05),(620,0));m=np.zeros((H,W),np.uint8);m[:]=np.clip((980-np.arange(W))/260,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(m))
put(im,985,1010,95,.70);logo(im,330,-20,14);d=ImageDraw.Draw(im);t=tx(d)
s="જાફરાબાદ";t(50,135,s,fit(d,s,190,900),RED);t(56,275,"જિ. અમરેલી",F(62,0),DK);s="લોકડાયરામાં";t(50,430,s,fit(d,s,130,820),DK);s="નોટોનો વરસાદ!";t(50,620,s,fit(d,s,200,960),RED);s="જલસો કોના માટે?";t(56,800,s,fit(d,s,100,860),GR);rep(d,56,905)
im.save("1_YouTube_Long_Jafrabad_Thumbnail.jpg",quality=93)
W,H=1080,1920;im=Image.new("RGB",(W,H),"white");im.paste(soft("bg2.png",W,1340,.42,.5,1.0,.05),(0,0));put(im,930,250,470,.70)
fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,110)),(0,1190));ImageDraw.Draw(fd).rectangle((0,1300,W,H),fill=255);im.paste((255,255,255),mask=fd)
logo(im,290,-26,200);d=ImageDraw.Draw(im);t=tx(d);s="જાફરાબાદ";t(40,285,s,fit(d,s,170,700),RED);t(46,415,"જિ. અમરેલી",F(60,0),DK);s="નોટોનો વરસાદ!";t(W/2,1385,s,fit(d,s,180,W-80),RED,"mm");s="જલસો કોના માટે?";t(W/2,1545,s,fit(d,s,110,W-110),DK,"mm");rep(d,W/2,1650,1);im.save("cover.jpg",quality=93)
im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);p=soft("bg2.png",1000,690,.42,.5,1.0,.03);put(p,620,440,75,.72);m=Image.new("L",p.size);ImageDraw.Draw(m).rounded_rectangle((0,0,p.width-1,p.height-1),26,fill=255);im.paste(p,(40,390),m);logo(im,350,365,36);d=ImageDraw.Draw(im);pill(d,60,352,78,"જાફરાબાદ, જિ. અમરેલી",F(44,0))
s="ભવ્ય લોકડાયરામાં";d.text((W/2,1165),s,font=fit(d,s,100,W-90),fill=DK,anchor="mm");s="નોટોનો વરસાદ!";d.text((W/2,1300),s,font=fit(d,s,165,W-90),fill=RED,anchor="mm")
for i,s in enumerate(["કોળી સમાજ સંકુલ, રાજુલાના નૂતન બિલ્ડિંગના લાભાર્થે","બ્રિજરાજ ગઢવી, ઉર્વશીબેન રાદડિયા, રાહુલ સાંખટ","માતૃશ્રી મીરામાં એજ્યુકેશન ટ્રસ્ટનું આયોજન"]):
    y=1428+i*76;d.ellipse((66,y-11,88,y+11),fill=RED);d.text((110,y+3),s,font=fit(d,s,52,W-160,0),fill=GR,anchor="lm")
rep(d,W/2,1645,1,.95);d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(d,s,50,W-80,0),fill="white",anchor="mm");im.save("4_WhatsApp_Plate_Jafrabad.jpg",quality=94)
o=Image.new("RGB",(2030,700))
for n,x,s in(("1_YouTube_Long_Jafrabad_Thumbnail.jpg",0,(1220,686)),("cover.jpg",1232,(393,700)),("4_WhatsApp_Plate_Jafrabad.jpg",1635,(393,700))): o.paste(Image.open(n).resize(s,Image.LANCZOS),(x,0))
o.save("tt.jpg",quality=92)
