from tb import *
N="Kabrau_Dahej_Virodh"
import subprocess,cv2
def g(t,o):
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i","c1.mp4","-frames:v","1",o]);f=cv2.imread(o);f=cv2.fastNlMeansDenoisingColored(f,None,3,3,5,15);cv2.imwrite(o,cv2.resize(f,None,fx=2.5,fy=2.5,interpolation=cv2.INTER_LANCZOS4))
g(.4,"w1.png");g(.6,"w2.png")
W,H=1920,1080;im=Image.new("RGB",(W,H),"white");im.paste(cov("w2.png",1300,H,.53,.5,1.0,1.12),(620,0));m=np.zeros((H,W),np.uint8);m[:]=np.clip((960-np.arange(W))/260,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(m))
logo(im,300,-14,10);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="lm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill="white")
t(50,140,"કબરાઉ",F(200),RED);t(56,278,"તા. ભચાઉ, જિ. કચ્છ",F(58,0),DK);s="દીકરીએ તલવાર";t(50,440,s,fit(d,s,135,880),DK);s="કેમ ઉપાડી?";t(50,640,s,fit(d,s,215,960),RED);s="લડાઈ કોની સામે?";t(54,810,s,fit(d,s,92,860),DK);rep(d,50,905)
im.save(f"1_YouTube_Long_{N}_Thumbnail.jpg",quality=94)
W,H=1080,1920;im=Image.new("RGB",(W,H),"white");im.paste(cov("w2.png",W,1000,.55,.5,1.0,1.12),(0,330));fd=np.zeros((H,W),np.uint8);y=np.arange(H)[:,None];fd[:]=np.maximum(np.clip((470-y)/110,0,1),np.clip((y-1150)/170,0,1))*255;im.paste((255,255,255),mask=Image.fromarray(fd))
fd[:]=np.clip((y-1210)/80,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(fd));logo(im,290,-26,200);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="mm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=12,stroke_fill="white")
t(40,280,"કબરાઉ",F(175),RED,"lm");t(46,405,"તા. ભચાઉ, જિ. કચ્છ",F(58,0),DK,"lm");s="દીકરીએ તલવાર";t(W/2,1345,s,fit(d,s,130,W-110),DK);s="કેમ ઉપાડી?";t(W/2,1522,s,fit(d,s,200,W-80),RED);rep(d,W/2,1640,1);im.save(f"2_YouTube_Short_{N}_Cover.jpg",quality=93);im.save(f"3_Instagram_{N}_Cover.jpg",quality=93)
im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);logo(im,350,365,36);p=cov("w2.png",1000,700,.55,.6,1.0,1.12);m=Image.new("L",p.size);ImageDraw.Draw(m).rounded_rectangle((0,0,999,699),26,fill=255);im.paste(p,(40,390),m);d=ImageDraw.Draw(im);pill(d,60,352,78,"કબરાઉ, તા. ભચાઉ, જિ. કચ્છ",F(42,0))
s="દીકરીઓએ ઉપાડી તલવાર!";d.text((W/2,1155),s,font=fit(d,s,100,W-90),fill=DK,anchor="mm");s="દહેજ સામે જંગ";d.text((W/2,1300),s,font=fit(d,s,155,W-90),fill=RED,anchor="mm")
for i,s in enumerate(["મોગલધામ કબરાઉમાં દહેજ વિરોધી સંમેલન","દીકરીઓએ બતાવ્યા તલવારબાજીના દાવ","પૂજ્ય બાપુશ્રીના હાથે દીકરીઓનું સન્માન"]):
    y=1430+i*74;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(d,s,50,W-170,0),fill=GR,anchor="lm")
rep(d,W/2,1645,1,.95);d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(d,s,50,W-80,0),fill="white",anchor="mm");im.save(f"4_WhatsApp_Plate_{N}.jpg",quality=94)
o=Image.new("RGB",(2030,700))
for n,x,s in((f"1_YouTube_Long_{N}_Thumbnail.jpg",0,(1220,686)),(f"3_Instagram_{N}_Cover.jpg",1232,(393,700)),(f"4_WhatsApp_Plate_{N}.jpg",1635,(393,700))): o.paste(Image.open(n).resize(s,Image.LANCZOS),(x,0))
o.save("tt.jpg",quality=92)
