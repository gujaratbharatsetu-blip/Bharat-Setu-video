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
    n,p="નયન રાવરાણી","રાજકોટ";f,g,k=F(44*z,0),F(48*z),F(34*z,0);a=d.textlength("અહેવાલ",f)+46*z;w=a+max(d.textlength(n,g),d.textlength(p,k))+54*z;h=136*z;x=x-w/2 if c else x
    d.rounded_rectangle((x,y,x+w,y+h),14,fill="white",outline=(200,200,206),width=3);d.rounded_rectangle((x,y,x+a,y+h),14,fill=RED);d.text((x+a/2,y+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");m=x+a+(w-a)/2;d.text((m,y+h*.36),n,font=g,fill=DK,anchor="mm");d.text((m,y+h*.76),p,font=k,fill=RED,anchor="mm")

man=Image.open("man.png").convert("RGBA");man=man.crop((0,40,1400,1900));cp=Image.open("cp_cut.png").convert("RGBA");a=np.array(cp)[:,60:];A=np.clip((a[...,3].astype("f4")-110)/110,0,1);yy,xx=np.mgrid[:A.shape[0],:A.shape[1]];A[(xx<130)&(yy<700)]=0;a[...,3]=(A*255).astype("u1");cp=Image.fromarray(a[:1008])
def put(im,p,h,x,y,c=1.):
    p=p.crop((0,0,p.width,int(p.height*c)));p=p.resize((int(p.width*h/p.height),h),Image.LANCZOS);g=Image.new("L",im.size);g.paste(p.getchannel("A"),(x,y));e=g.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(1));im.paste((120,120,128),mask=g.filter(ImageFilter.GaussianBlur(24)).point(lambda v:int(v*.55)));im.paste((255,255,255),mask=e);im.paste(p,(x,y),p)
def circ(im,cx,cy,r,lab,fs):
    q=Image.new("RGB",(2*r,2*r),(214,222,234));k=2.55*r/cp.height*1.0;p=cp.resize((int(cp.width*k),int(cp.height*k)),Image.LANCZOS);q.paste(p,(r-int(p.width*.53),8),p);m=Image.new("L",(6*r,6*r));ImageDraw.Draw(m).ellipse((0,0,6*r-1,6*r-1),fill=255);m=m.resize((2*r,2*r),Image.LANCZOS);d=ImageDraw.Draw(im)
    d.ellipse((cx-r-14,cy-r-14,cx+r+14,cy+r+14),fill="white");d.ellipse((cx-r-8,cy-r-8,cx+r+8,cy+r+8),fill=RED);im.paste(q,(cx-r,cy-r),m);w=d.textlength(lab,F(fs))/2+24;d.rounded_rectangle((cx-w,cy+r-22,cx+w,cy+r+fs+8),12,fill=RED);d.text((cx,cy+r+fs/2-5),lab,font=F(fs),fill="white",anchor="mm")
def tx(d): return lambda x,y,s,f,c,an="lm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=12,stroke_fill="white")
W,H=1920,1080;SG=Image.open("sign.jpg").convert("RGB")
bg=SG.resize((W,H)).filter(ImageFilter.GaussianBlur(12));im=Image.blend(Image.new("RGB",(W,H),(250,250,251)),bg,.16)
put(im,man,1180,890,60,.86);circ(im,1705,790,175,"કમિશનર સાહેબ?",42);logo(im,330,-20,14);d=ImageDraw.Draw(im);t=tx(d)
s="આજી ડેમ";t(50,120,s,F(170),RED);t(56,238,"રાજકોટ શહેર",F(60,0),DK)
s="પોલીસ સ્ટેશન કે";t(50,405,s,fit(d,s,130,860),DK);s="સેટલમેન્ટની";t(50,570,s,fit(d,s,190,960),RED);s="દુકાન?";t(50,755,s,fit(d,s,210,960),RED);rep(d,56,905);s="યુવકનો આક્ષેપ";w=d.textlength(s,F(48))+50;d.rounded_rectangle((590,925,590+w,1015),12,fill=(20,40,120));d.text((590+w/2,972),s,font=F(48),fill="white",anchor="mm")
im.save("1_YouTube_Long_AjiDem_Thumbnail.jpg",quality=93)
W,H=1080,1920;im=Image.new("RGB",(W,H),(250,250,251));im=Image.blend(im,SG.resize((3413,1920)).crop((1160,0,2240,1920)).filter(ImageFilter.GaussianBlur(16)),.16);put(im,man,1120,60,400,.72)
fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,130)),(0,1190));ImageDraw.Draw(fd).rectangle((0,1320,W,H),fill=255);im.paste((255,255,255),mask=fd)
logo(im,290,-26,200);d=ImageDraw.Draw(im);t=tx(d);t(40,285,"આજી ડેમ",fit(d,"આજી ડેમ",170,700),RED);t(46,402,"રાજકોટ શહેર",F(60,0),DK)
s="પોલીસ સ્ટેશન કે";t(W/2,1335,s,fit(d,s,120,W-90),DK,"mm");s="સેટલમેન્ટની દુકાન?";t(W/2,1490,s,fit(d,s,160,W-70),RED,"mm");s="યુવકનો ગંભીર આક્ષેપ";t(W/2,1605,s,F(66),GR,"mm");rep(d,W/2,1675,1);im.save("cover.jpg",quality=93)
im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);p=SG.resize((1138,640)).crop((69,0,1069,640)).convert("RGB");put(p,man,590,-10,60,.68);circ(p,790,250,170,"કમિશનર સાહેબ?",40)
m=Image.new("L",p.size);ImageDraw.Draw(m).rounded_rectangle((0,0,p.width-1,p.height-1),26,fill=255);im.paste(p,(40,390),m);logo(im,350,365,36);d=ImageDraw.Draw(im);pill(d,60,352,78,"આજી ડેમ પોલીસ સ્ટેશન, રાજકોટ",F(42,0))
s="પોલીસ સ્ટેશન કે";d.text((W/2,1120),s,font=fit(d,s,110,W-90),fill=DK,anchor="mm");s="સેટલમેન્ટની દુકાન?";d.text((W/2,1255),s,font=fit(d,s,150,W-80),fill=RED,anchor="mm")
for i,s in enumerate(["યુવકનો આક્ષેપ: કેસ ન કરવા ₹70,000નું સેટલમેન્ટ","ગાડી અને iPhone X પણ લઈ લેવાયાનો દાવો","આક્ષેપની સત્તાવાર પુષ્ટિ હજી બાકી"]):
    y=1395+i*80;d.ellipse((66,y-11,88,y+11),fill=RED);d.text((110,y+3),s,font=fit(d,s,52,W-160,0),fill=GR,anchor="lm")
rep(d,W/2,1635,1,.95);d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(d,s,50,W-80,0),fill="white",anchor="mm");im.save("4_WhatsApp_Plate_AjiDem.jpg",quality=94)
o=Image.new("RGB",(2030,700))
for n,x,s in(("1_YouTube_Long_AjiDem_Thumbnail.jpg",0,(1220,686)),("cover.jpg",1232,(393,700)),("4_WhatsApp_Plate_AjiDem.jpg",1635,(393,700))): o.paste(Image.open(n).resize(s,Image.LANCZOS),(x,0))
o.save("tt.jpg",quality=92)
