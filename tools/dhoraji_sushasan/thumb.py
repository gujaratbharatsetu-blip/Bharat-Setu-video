from tb import *
import subprocess
N="Dhoraji_Sushasan"
AT=Image.open("atal.png").convert("RGB")
def g(c,t,o): subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",c,"-frames:v","1",o])
g("c331.mp4",1.5,"w1.png");g("c324.mp4",5,"w2.png")
def port(im,h,x,y,ang=0): p=AT.resize((int(AT.width*h/AT.height),h),Image.LANCZOS);frame(im,en(p,1.05),x,y,ang,10)
# 16:9
W,H=1920,1080;im=Image.new("RGB",(W,H),"white");im.paste(cov("w2.png",1100,H,.55,.5,1.05),(820,0));m=np.zeros((H,W),np.uint8);m[:]=np.clip((1130-np.arange(W))/260,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(m))
port(im,960,1010,40,-2);logo(im,300,-14,10);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="lm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill="white")
t(50,150,"ધોરાજી",fit(d,"ધોરાજી",185,800),RED);t(56,282,"જિ. રાજકોટ",F(60,0),DK)
s="ફૂલ તો ચડ્યાં...";t(50,415,s,fit(d,s,125,880),DK);s="એટલે શું?";t(50,805,s,fit(d,s,145,860),DK);s="સુશાસન";t(50,590,s,fit(d,s,195,900),RED);rep(d,50,905)
im.save(f"1_YouTube_Long_{N}_Thumbnail.jpg",quality=94)
# 9:16 cover
W,H=1080,1920;im=Image.new("RGB",(W,H),"white");c=cov("w1.png",W,1100,.42,.5,1.0);im.paste(c,(0,150));fd=np.zeros((H,W),np.uint8);y=np.arange(H)[:,None];fd[:]=np.maximum(np.clip((470-y)/200,0,1),np.clip((y-950)/220,0,1))*255;im.paste((255,255,255),mask=Image.fromarray(fd))
port(im,820,222,440,-2);logo(im,290,-26,200);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="mm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=12,stroke_fill="white")
t(40,280,"ધોરાજી",F(165),RED,"lm");t(46,398,"જિ. રાજકોટ",F(56,0),DK,"lm");s="ફૂલ તો ચડ્યાં...";t(W/2,1375,s,fit(d,s,110,W-110),GR);s="સુશાસન એટલે શું?";t(W/2,1520,s,fit(d,s,180,W-80),RED);rep(d,W/2,1625,1);im.save(f"2_YouTube_Short_{N}_Cover.jpg",quality=93);im.save(f"3_Instagram_{N}_Cover.jpg",quality=93)
# plate
im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);logo(im,350,365,36);p=cov("w2.png",1000,690,.55,.5,1.0,1.08);m=Image.new("L",p.size);ImageDraw.Draw(m).rounded_rectangle((0,0,p.width-1,p.height-1),26,fill=255);im.paste(p,(40,390),m);port(im,590,560,450,-2);d=ImageDraw.Draw(im);pill(d,60,352,78,"ધોરાજી, જિ. રાજકોટ",F(42,0))
s="ધોરાજીમાં સુશાસન દિવસ";d.text((W/2,1165),s,font=fit(d,s,92,W-90),fill=DK,anchor="mm");s="અટલજીને પુષ્પાંજલિ";d.text((W/2,1300),s,font=fit(d,s,150,W-90),fill=RED,anchor="mm")
for i,s in enumerate(["શહેર ભાજપ કાર્યાલય ખાતે જન્મજયંતિની ઉજવણી","દરેક મોરચાના આગેવાનો અને કાર્યકરો હાજર","સવાલ: સુશાસન તમારા ઘર સુધી પહોંચ્યું?"]):
    y=1430+i*74;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(d,s,50,W-170,0),fill=GR,anchor="lm")
rep(d,W/2,1645,1,.95);d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(d,s,50,W-80,0),fill="white",anchor="mm");im.save(f"4_WhatsApp_Plate_{N}.jpg",quality=94)
o=Image.new("RGB",(2030,700))
for n,x,s in((f"1_YouTube_Long_{N}_Thumbnail.jpg",0,(1220,686)),(f"3_Instagram_{N}_Cover.jpg",1232,(393,700)),(f"4_WhatsApp_Plate_{N}.jpg",1635,(393,700))): o.paste(Image.open(n).resize(s,Image.LANCZOS),(x,0))
o.save("tt.jpg",quality=92)
