import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
src=open('/home/claude/repo/tools/bagdana_rasta/thumb.py').read().split("def cov(")[0].replace('"બગદાણા"','"મહુવા તાલુકા રિપોર્ટર"');exec(src)
W,H=1920,1080;im=Image.new("RGB",(W,H),"white")
g=Image.open("glass.png").convert("RGB").crop((0,150,478,640));bg=en(g.resize((1180,int(1180*g.height/g.width)),Image.LANCZOS),1.15);im.paste(bg.crop((0,60,1180,min(bg.height,1140))),(740,0))
m=np.zeros((H,W),np.uint8);m[:]=np.clip((1010-np.arange(W))/200,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(m))
P=Image.open("/home/claude/repo/assets/people/police_officer_back_symbolic_cutout.png").convert("RGBA");P=P.crop(P.getchannel("A").point(lambda v:255*(v>90)).getbbox());w=470;p=P.resize((w,int(P.height*w/P.width)),Image.LANCZOS);x,y=1420,270
q=Image.new("L",(W,H));q.paste(p.getchannel("A"),(x,y));im.paste("white",mask=q.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(2)));im.paste(p,(x,y),p)
logo(im,300,-16,8);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c:d.text((x,y),s,font=f,fill=c,anchor="lm",stroke_width=10,stroke_fill="white")
t(50,125,"મહુવા",F(200),RED);s="કરમદિયા-બગદાણા માર્ગ, જિ. ભાવનગર";t(56,265,s,fit(d,s,56,900,0),DK)
s="કાર અહીં છે...";t(50,430,s,fit(d,s,150,900),DK);s="ડ્રાઈવર ક્યાં?";t(50,640,s,fit(d,s,215,1010),RED);s="અડફેટે લીધો 18 વર્ષનો યુવાન";t(56,820,s,fit(d,s,76,900),GR);rep(d,56,905)
f=F(28,0);s="પ્રતીકાત્મક ફોટો";w=d.textlength(s,f)+30;d.rounded_rectangle((W-w-20,H-60,W-20,H-14),8,fill=(30,30,36));d.text((W-20-w/2,H-35),s,font=f,fill="white",anchor="mm")
im.save("1_YouTube_Long_Mahuva_Akasmat_Thumbnail.jpg",quality=93)
