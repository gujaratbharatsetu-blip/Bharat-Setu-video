from tb import *
import subprocess
N="Lathi_Thandi_Bhavani_Garden"
def g(n,t,o): subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",f"c{n}.mp4","-frames:v","1",o])
g(1,3.6,"w1.png");g(5,3,"w5.png");g(8,4,"w8.png")
MAN=Image.open("man.png");MAN=MAN.crop(MAN.getbbox())
def man(im,h,x,y,b=1.12):
    p=MAN.resize((int(MAN.width*h/MAN.height),h),Image.LANCZOS);a=p.getchannel("A");p=Image.merge("RGBA",(*en(p.convert("RGB"),b).split(),a));G=Image.new("L",im.size);G.paste(a,(x,y));im.paste("white",mask=G.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(2)));im.paste(p,(x,y),p)
# 16:9
W,H=1920,1080;im=Image.new("RGB",(W,H),"white");im.paste(cov("w1.png",1200,H,.55,.5,1.0),(720,0));m=np.zeros((H,W),np.uint8);m[:]=np.clip((1080-np.arange(W))/230,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(m))
frame(im,cov("w5.png",560,400,.55,.5,1.0,1.15),1000,250,-4);man(im,800,1180,H-800);logo(im,300,-14,10);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="lm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill="white")
t(50,150,"લાઠી",F(230),RED);t(56,310,"જિલ્લો અમરેલી",F(62,0),DK);s="ગાર્ડન ખાલી,";t(50,480,s,fit(d,s,150,860),DK);s="તાપણાં ફુલ!";t(50,680,s,fit(d,s,200,880),RED);s="50-60 સામે આજે કેટલા?";t(54,880,s,fit(d,s,92,860),DK)
im.save(f"1_YouTube_Long_{N}_Thumbnail.jpg",quality=94)
# 9:16
W,H=1080,1920;im=Image.new("RGB",(W,H),"white");im.paste(cov("w1.png",W,1000,.52,.5,1.0),(0,330));fd=np.zeros((H,W),np.uint8);y=np.arange(H)[:,None];fd[:]=np.maximum(np.clip((520-y)/160,0,1),np.clip((y-1150)/170,0,1))*255;im.paste((255,255,255),mask=Image.fromarray(fd))
frame(im,cov("w5.png",520,400,.55,.5,1.0,1.15),30,560,5);man(im,760,230,520);fd[:]=np.clip((y-1200)/80,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(fd));logo(im,290,-26,200);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="mm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=12,stroke_fill="white")
t(40,280,"લાઠી",F(190),RED,"lm");t(46,415,"જિલ્લો અમરેલી",F(58,0),DK,"lm");s="ગાર્ડન ખાલી,";t(W/2,1340,s,fit(d,s,130,W-110),DK);s="તાપણાં ફુલ!";t(W/2,1505,s,fit(d,s,190,W-80),RED);s="50-60 સામે આજે કેટલા?";t(W/2,1700,s,fit(d,s,84,W-110),DK)
im.save(f"2_YouTube_Short_{N}_Cover.jpg",quality=93);im.save(f"3_Instagram_{N}_Cover.jpg",quality=93)
# plate
im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);logo(im,350,365,36);p=cov("w1.png",1000,700,.52,.5,1.0,1.05);frame(p,cov("w5.png",430,330,.55,.5,1.0,1.15),20,120,5);man(p,590,270,110);m=Image.new("L",p.size);ImageDraw.Draw(m).rounded_rectangle((0,0,999,699),26,fill=255);im.paste(p,(40,390),m);d=ImageDraw.Draw(im);pill(d,60,352,78,"લાઠી, જિ. અમરેલી",F(42,0))
s="ગાર્ડન ખાલી,";d.text((W/2,1165),s,font=fit(d,s,110,W-90),fill=DK,anchor="mm");s="તાપણાં ફુલ!";d.text((W/2,1310),s,font=fit(d,s,165,W-90),fill=RED,anchor="mm")
for i,s in enumerate(["ભવાની ગાર્ડનમાં રોજ 50થી 60, આજે માત્ર 8થી 10 લોકો","વિવિધ વિસ્તારોમાં લોકો તાપણાંના સહારે","આગામી 3થી 4 દિવસ ઠંડી યથાવત રહેવાની શક્યતા"]):
    y=1475+i*90;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(d,s,52,W-170,0),fill=GR,anchor="lm")
d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(d,s,50,W-80,0),fill="white",anchor="mm");im.save(f"4_WhatsApp_Plate_{N}.jpg",quality=94)
o=Image.new("RGB",(2030,700))
for n,x,s in((f"1_YouTube_Long_{N}_Thumbnail.jpg",0,(1220,686)),(f"3_Instagram_{N}_Cover.jpg",1232,(393,700)),(f"4_WhatsApp_Plate_{N}.jpg",1635,(393,700))): o.paste(Image.open(n).resize(s,Image.LANCZOS),(x,0))
o.save("tt.jpg",quality=92)
