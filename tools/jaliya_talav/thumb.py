src=open("/home/claude/repo/tools/rajkot_zoo_dipdo/thumb.py").read()
src=src.split('DR=Image.open')[0].replace("BharatSetu_Logo_MerryChristmas_SantaHat.png","bharat_setu_logo.png")
exec(src)
MAN=Image.open("man.png").crop((320,40,1068,712))
def man(im,h,x,y):
    p=MAN.resize((int(MAN.width*h/MAN.height),h),Image.LANCZOS);a=p.getchannel("A").point(lambda v:0 if v<90 else min(255,int((v-90)*1.6)));p=Image.merge("RGBA",(*en(p.convert("RGB"),1.25).split(),a));g=Image.new("L",im.size);g.paste(a,(x,y));im.paste("white",mask=g.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(2)));im.paste(p,(x,y),p);return p.width
def small(d,x,y,s,an="lm"): d.text((x,y),s,font=F(28,0),fill="white",anchor=an,stroke_width=4,stroke_fill=(20,20,26))
L="1_YouTube_Long_Jaliya_Talav_Thumbnail.jpg"
W,H=1920,1080;im=Image.new("RGB",(W,H),"white");im.paste(cov("e2.jpg",1220,H,.60,.5,1.0),(700,0));m=np.zeros((H,W),np.uint8);m[:]=np.clip((900-np.arange(W))/170,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(m))
man(im,800,990,H-800);logo(im,330,-20,14);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="lm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill="white")
t(56,135,"જાળીયા",fit(d,"જાળીયા",172,760),RED);t(62,258,"તા. ગારિયાધાર, જિ. ભાવનગર",F(52,0),DK);t(56,425,"પરમિટ માંગી,",fit(d,"પરમિટ માંગી,",165,860),DK);t(56,655,"મળ્યો પાઇપ!",fit(d,"મળ્યો પાઇપ!",225,980),RED);s="ફરિયાદમાં ગંભીર આરોપ";t(60,825,s,fit(d,s,84,860),GR)
pill(d,60,915,96,"તળાવની માટીનો વિવાદ",F(56));small(d,60,1050,"JCB: પ્રતીકાત્મક ફોટો") if 0 else d.text((60,1050),"JCB: પ્રતીકાત્મક ફોટો",font=F(28,0),fill=GR,anchor="lm");im.save(L,quality=93)
