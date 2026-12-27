from tb import *
import subprocess
N="Kajli_Somnath_Rasto"
def g(t,o): subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i","c1.mp4","-frames:v","1",o])
g(48.2,"w1.png");g(76.5,"w2.png")
MAN=Image.open("mc0.png");MAN=MAN.crop(MAN.getbbox())
def man(im,h,x,y):
    p=MAN.resize((int(MAN.width*h/MAN.height),h),Image.LANCZOS);a=p.getchannel("A");p=Image.merge("RGBA",(*en(p.convert("RGB"),1.38).split(),a));G=Image.new("L",im.size);G.paste(a,(x,y));im.paste("white",mask=G.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(2)));im.paste(p,(x,y),p)
# 16:9
W,H=1920,1080;im=Image.new("RGB",(W,H),"white");im.paste(cov("w1.png",1300,H,.42,.5,1.12),(620,0));m=np.zeros((H,W),np.uint8);m[:]=np.clip((1010-np.arange(W))/230,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(m))
man(im,800,1010,H-800);logo(im,300,-14,10);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="lm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill="white")
t(50,140,"કાજલી",fit(d,"કાજલી",200,800),RED);t(56,278,"તા. વેરાવળ, જિ. ગીર સોમનાથ",F(54,0),DK);s="સોમનાથ જવું છે?";t(50,435,s,fit(d,s,135,900),DK);s="પાછા વળો!";t(50,640,s,fit(d,s,225,960),RED);s="ભૂલ કોની?";t(54,815,s,F(92),DK);rep(d,50,905)
im.save(f"1_YouTube_Long_{N}_Thumbnail.jpg",quality=94)
# 9:16
W,H=1080,1920;im=Image.new("RGB",(W,H),"white");im.paste(cov("w1.png",W,1000,.40,.5,1.0),(0,330));fd=np.zeros((H,W),np.uint8);y=np.arange(H)[:,None];fd[:]=np.maximum(np.clip((520-y)/160,0,1),np.clip((y-1150)/170,0,1))*255;im.paste((255,255,255),mask=Image.fromarray(fd))
man(im,790,110,500);fd[:]=np.clip((y-1210)/80,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(fd));logo(im,290,-26,200);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="mm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=12,stroke_fill="white")
t(40,280,"કાજલી",F(175),RED,"lm");t(46,405,"તા. વેરાવળ, ગીર સોમનાથ",F(54,0),DK,"lm");s="સોમનાથ જવું છે?";t(W/2,1345,s,fit(d,s,120,W-110),DK);s="પાછા વળો!";t(W/2,1522,s,fit(d,s,200,W-80),RED);rep(d,W/2,1640,1);im.save(f"2_YouTube_Short_{N}_Cover.jpg",quality=93);im.save(f"3_Instagram_{N}_Cover.jpg",quality=93)
# plate
im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);logo(im,350,365,36);p=cov("w1.png",1000,700,.42,.5,1.0,1.08);man(p,600,400,100);m=Image.new("L",p.size);ImageDraw.Draw(m).rounded_rectangle((0,0,999,699),26,fill=255);im.paste(p,(40,390),m);d=ImageDraw.Draw(im);pill(d,60,352,78,"કાજલી, જિ. ગીર સોમનાથ",F(42,0))
s="સોમનાથ જવું છે?";d.text((W/2,1155),s,font=fit(d,s,100,W-90),fill=DK,anchor="mm");s="પાછા વળો!";d.text((W/2,1300),s,font=fit(d,s,155,W-90),fill=RED,anchor="mm")
for i,s in enumerate(["કાજલીથી સોમનાથ જતા જૂના હાઈવેનું કામ ચાલુ","ડાયવર્ઝન ન મુકાયાનો મુસાફરોનો આક્ષેપ","આગળ જઈને ગાડી પાછી વાળવી પડે છે"]):
    y=1430+i*74;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(d,s,50,W-170,0),fill=GR,anchor="lm")
rep(d,W/2,1645,1,.95);d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(d,s,50,W-80,0),fill="white",anchor="mm");im.save(f"4_WhatsApp_Plate_{N}.jpg",quality=94)
o=Image.new("RGB",(2030,700))
for n,x,s in((f"1_YouTube_Long_{N}_Thumbnail.jpg",0,(1220,686)),(f"3_Instagram_{N}_Cover.jpg",1232,(393,700)),(f"4_WhatsApp_Plate_{N}.jpg",1635,(393,700))): o.paste(Image.open(n).resize(s,Image.LANCZOS),(x,0))
o.save("tt.jpg",quality=92)
