import re
src=open("/home/claude/repo/tools/rajkot_zoo_dipdo/thumb.py").read()
src=src.split('DR=Image.open')[0].replace("BharatSetu_Logo_MerryChristmas_SantaHat.png","bharat_setu_logo.png").replace("ઇન્દ્રજીત સાયરીયા","રજાક નાયા").replace("રાજકોટ જિલ્લા સહયોગી પત્રકાર","ગીર સોમનાથ જિલ્લાના મુખ્ય પત્રકાર")
exec(src)
MAN=Image.open("man.png");MAN=MAN.crop(MAN.getbbox());CG="cage.png"
def man(im,h,x,y):
    p=MAN.resize((int(MAN.width*h/MAN.height),h),Image.LANCZOS);a=p.getchannel("A");p=Image.merge("RGBA",(*en(p.convert("RGB"),1.12).split(),a));g=Image.new("L",im.size);g.paste(a,(x,y));im.paste("white",mask=g.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(2)));im.paste(p,(x,y),p);return p.width
def small(d,x,y,s,an="lm"): d.text((x,y),s,font=F(28,0),fill="white",anchor=an,stroke_width=4,stroke_fill=(20,20,26))
L="1_YouTube_Long_Velakot_Dipdo_Thumbnail.jpg";Cv="2_YouTube_Short_Velakot_Dipdo_Cover.jpg";Pl="4_WhatsApp_Plate_Velakot_Dipdo.jpg"
W,H=1920,1080;im=Image.new("RGB",(W,H),"white");im.paste(cov("leo2.jpg",1180,H,.40,.42,1.12),(740,0));m=np.zeros((H,W),np.uint8);m[:]=np.clip((900-np.arange(W))/150,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(m))
man(im,650,1290,H-650);logo(im,330,-20,14);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="lm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill="white")
t(56,125,"વેળાકોટ",fit(d,"વેળાકોટ",185,760),RED);t(62,258,"તા. ગીર ગઢડા, જિ. ગીર સોમનાથ",F(50,0),DK);t(56,410,"આંગણામાં",fit(d,"આંગણામાં",165,740),DK);t(56,645,"દીપડો!",fit(d,"દીપડો!",225,800),RED);s="પાંજરું ક્યારે આવ્યું?";t(60,820,s,fit(d,s,80,740),GR);rep(d,60,905);small(d,900,1050,"દીપડો: ફાઇલ તસવીર");im.save(L,quality=93)
W,H=1080,1920;im=Image.new("RGB",(W,H),"white");c=cov("leo2.jpg",W,1060,.34,.30,1.0);im.paste(c.transpose(Image.FLIP_TOP_BOTTOM).crop((0,860,W,1060)).filter(ImageFilter.GaussianBlur(6)),(0,0));im.paste(c,(0,200));fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,200)),(0,1050));ImageDraw.Draw(fd).rectangle((0,1250,W,H),fill=255);im.paste((255,255,255),mask=fd)
man(im,560,500,750);fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,90)),(0,1220));ImageDraw.Draw(fd).rectangle((0,1310,W,H),fill=255);im.paste((255,255,255),mask=fd)
logo(im,290,-26,200);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="mm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=12,stroke_fill="white")
t(40,275,"વેળાકોટ",F(145),RED,"lm");t(46,395,"તા. ગીર ગઢડા, જિ. ગીર સોમનાથ",F(44,0),DK,"lm");small(d,40,1190,"દીપડો: ફાઇલ તસવીર");s="આંગણામાં દીપડો!";t(W/2,1420,s,fit(d,s,180,W-80),RED);s="પાંજરું ક્યારે આવ્યું?";t(W/2,1560,s,fit(d,s,92,W-110),GR);rep(d,W/2,1665,1);im.save(Cv,quality=93)
im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);logo(im,350,365,36);p=cov("leo2.jpg",1000,690,.42,.42,1.08);man(p,440,500,250);m=Image.new("L",p.size);ImageDraw.Draw(m).rounded_rectangle((0,0,p.width-1,p.height-1),26,fill=255);im.paste(p,(40,390),m);d=ImageDraw.Draw(im);pill(d,60,352,78,"વેળાકોટ, ગીર ગઢડા, ગીર સોમનાથ",F(42,0));small(d,70,1050,"દીપડો: ફાઇલ તસવીર")
s="ઘરના આંગણામાં";d.text((W/2,1165),s,font=fit(d,s,92,W-90),fill=DK,anchor="mm");s="દીપડાનો હુમલો!";d.text((W/2,1300),s,font=fit(d,s,170,W-90),fill=RED,anchor="mm")
for i,s in enumerate(["સાડા ત્રણ વર્ષની ક્રિષ્ના ઈજાગ્રસ્ત, ઉના હોસ્પિટલમાં સારવાર","પરિવારની બૂમાબૂમથી દીપડો દીકરીને છોડી ભાગ્યો","હુમલા પછી વન વિભાગે પાંજરાં ગોઠવ્યાં"]):
    y=1425+i*76;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(d,s,52,W-170,0),fill=GR,anchor="lm")
rep(d,W/2,1645,1,.95);d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(d,s,50,W-80,0),fill="white",anchor="mm");im.save(Pl,quality=94)
o=Image.new("RGB",(2030,700))
for n,x,s in((L,0,(1220,686)),(Cv,1232,(393,700)),(Pl,1635,(393,700))): o.paste(Image.open(n).resize(s,Image.LANCZOS),(x,0))
o.save("tt.jpg",quality=92)
