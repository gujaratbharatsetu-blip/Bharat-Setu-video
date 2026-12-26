exec(open("zoo_thumb.py").read().split("DR=Image.open")[0].replace("BharatSetu_Logo_MerryChristmas_SantaHat","bharat_setu_logo"))
TM=R+"assets/places/dwarkadhish_mandir_dwarka_gate.jpg";RH=Image.open("rahul.png")
L_="1_YouTube_Long_Dwarka_SP_Savaal_Thumbnail.jpg"
def man(im,h,x,y):
    p=RH.resize((int(RH.width*h/RH.height),h),Image.LANCZOS);a=p.getchannel("A").point(lambda v:max(0,min(255,int((v-60)*1.6))));a=Image.fromarray((np.array(a)*np.clip(np.arange(p.width)/70,0,1)).astype(np.uint8));p=Image.merge("RGBA",(*en(p.convert("RGB"),1.12).split(),a));g=Image.new("L",im.size);g.paste(a,(x,y));im.paste("white",mask=g.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(2)));im.paste(p,(x,y),p)
W,H=1920,1080;im=Image.new("RGB",(W,H),"white");im.paste(cov(TM,900,H,.45,.45,1.0),(1020,0));m=np.zeros((H,W),np.uint8);m[:]=np.clip((1230-np.arange(W))/190,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(m))
h=1050;w=int(RH.width*h/RH.height);man(im,h,W-w+4,H-h+36);logo(im,285,-14,10);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="lm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill="white")
t(50,125,"દ્વારકા",fit(d,"દ્વારકા",210,720),RED);t(56,268,"જિ. દેવભૂમિ દ્વારકા",F(60,0),DK)
s="24 કલાકમાં FIR!";t(50,430,s,fit(d,s,150,860),DK);s="મોટા માણસ પર";t(50,605,s,fit(d,s,165,860),RED);s="કેમ નહીં?";t(50,790,s,fit(d,s,190,800),RED)
pill(d,50,925,96,"યુવકનો SPને સીધો સવાલ",F(54));im.save(L_,quality=94)
