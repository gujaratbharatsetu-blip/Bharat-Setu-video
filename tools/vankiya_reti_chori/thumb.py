import sys
Z=open("/home/claude/repo/tools/dwarka_sp_savaal/zoo_thumb.py").read().split("DR=Image.open")[0].replace("BharatSetu_Logo_MerryChristmas_SantaHat","bharat_setu_logo");exec(Z)
import cv2
def fr(f,t,n):
    c=cv2.VideoCapture("/mnt/user-data/uploads/"+f+".mp4");c.set(cv2.CAP_PROP_POS_MSEC,t*1000);q=c.read()[1];q=cv2.resize(q,None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4);cv2.imwrite(n,cv2.addWeighted(q,1.5,cv2.GaussianBlur(q,(0,0),4),-.5,0))
fr("ef55c7e4-1000312101",5,"bgA.png")
WM=Image.open("w4.png");WM=WM.crop((0,0,WM.width,int(WM.height*.62)));WM=WM.crop(WM.getbbox())
def man(im,h,x,y):
    p=WM.resize((int(WM.width*h/WM.height),h),Image.LANCZOS);a=p.getchannel("A").point(lambda v:max(0,min(255,int((v-60)*1.6))));p=Image.merge("RGBA",(*en(p.convert("RGB"),1.28).split(),a));g=Image.new("L",im.size);g.paste(a,(x,y));im.paste("white",mask=g.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(2)));im.paste(p,(x,y),p)
hw=lambda h:int(WM.width*h/WM.height)
def foot(im,y0,y1):
    W,H=im.size;fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,y1-y0)),(0,y0));ImageDraw.Draw(fd).rectangle((0,y1,W,H),fill=255);im.paste((255,255,255),mask=fd)
W,H=1920,1080;im=Image.new("RGB",(W,H),"white");im.paste(cov("bgA.png",1000,H,.5,.42,1.0),(920,0));m=np.zeros((H,W),np.uint8);m[:]=np.clip((1130-np.arange(W))/190,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(m))
h=1010;man(im,h,W-hw(h)-60,H-h+4);logo(im,285,-14,10);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="lm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill="white")
t(50,150,"વાંકીયા",fit(d,"વાંકીયા",185,760),RED);t(56,285,"તા. અમરેલી, જિ. અમરેલી",F(56,0),DK)
s="મોબાઈલ જોઈને";t(50,440,s,fit(d,s,150,900),DK);s="માફિયા";t(50,625,s,fit(d,s,215,900),RED);s="ભાગ્યા!";t(50,825,s,fit(d,s,215,900),RED)
pill(d,50,945,96,"મહિલા સરપંચનો દરોડો",F(54));im.save("1_YouTube_Long_Vankiya_Reti_Chori_Thumbnail.jpg",quality=94)
W,H=1080,1920;im=Image.new("RGB",(W,H),"white");im.paste(cov("bgA.png",W,1320,.5,.40,1.0),(0,0));foot(im,1130,1310)
h=900;man(im,h,W-hw(h)-10,400);foot(im,1190,1300);logo(im,300,-26,190);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="mm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=12,stroke_fill="white")
t(40,275,"વાંકીયા",F(165),RED,"lm");t(46,400,"તા. અમરેલી, જિ. અમરેલી",F(48,0),DK,"lm")
s="મોબાઈલ જોઈને";t(W/2,1330,s,fit(d,s,125,W-120),DK);s="માફિયા ભાગ્યા!";t(W/2,1500,s,fit(d,s,190,W-80),RED);pill(d,W/2,1625,92,"મહિલા સરપંચનો દરોડો",F(54),1);im.save("2_YouTube_Short_Vankiya_Reti_Chori_Cover.jpg",quality=94);im.save("3_Instagram_Vankiya_Reti_Chori_Cover.jpg",quality=94)
im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);logo(im,340,370,34)
p=cov("bgA.png",1000,740,.5,.40,1.0);h=700;man(p,h,1000-hw(h)-20,740-h+4);m=Image.new("L",p.size);ImageDraw.Draw(m).rounded_rectangle((0,0,999,739),26,fill=255);im.paste(p,(40,380),m);d=ImageDraw.Draw(im);pill(d,60,342,80,"વાંકીયા, તા. અમરેલી, જિ. અમરેલી",F(42,0))
s="સરપંચનો મોબાઈલ જોઈને";d.text((W/2,1195),s,font=fit(d,s,88,W-90),fill=DK,anchor="mm");s="માફિયા ભાગ્યા!";d.text((W/2,1325),s,font=fit(d,s,155,W-90),fill=RED,anchor="mm")
for i,s in enumerate(["સરપંચ નયનાબેન તાતેવાડિયાનો નદીના પટમાં દરોડો","ગૌચર અને સ્મશાનની બાજુમાં ખોદકામ: સરપંચ","ખાણ ખનીજ વિભાગ સામે સરપંચના ગંભીર આક્ષેપ"]):
    y=1445+i*80;d.ellipse((60,y-11,82,y+11),fill=RED);d.text((106,y+3),s,font=fit(d,s,50,W-150,0),fill=GR,anchor="lm")
s="ચોર પકડવા સરપંચ જાય, તો તંત્ર શું કરે?";d.text((W/2,1720),s,font=fit(d,s,60,W-90),fill=DK,anchor="mm")
d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(d,s,50,W-80,0),fill="white",anchor="mm");im.save("4_WhatsApp_Plate_Vankiya_Reti_Chori.jpg",quality=94)
