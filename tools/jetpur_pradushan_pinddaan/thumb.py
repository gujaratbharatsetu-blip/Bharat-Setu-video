import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_new')
import importlib.util;sp=importlib.util.spec_from_file_location('tn','/home/claude/repo/tools/thumb_new/thumb.py');tn=importlib.util.module_from_spec(sp);sp.loader.exec_module(tn)
import cv2,numpy as np
from PIL import Image
N="Jetpur_Pradushan_Pinddaan";Th=f"1_YouTube_Long_{N}_Thumbnail.jpg"
i=cv2.imread('priest_c.png',-1);i[:,:15]=0
n,l,st,_=cv2.connectedComponentsWithStats((i[...,3]>40).astype(np.uint8));k=1+int(np.argmax(st[1:,4]));i[...,3][l!=k]=0
# fill holes inside the notebook / body
m=(i[...,3]>40).astype(np.uint8);cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);f=np.zeros_like(m);cv2.drawContours(f,cs,-1,255,-1);hole=(f>0)&(m==0);i[...,3][hole]=255;er=cv2.erode(f,np.ones((9,9),np.uint8));i[...,3][er>0]=255;i[440:,:75,3]=np.where(i[440:,:75,2].astype(int)-i[440:,:75,0]>60,i[440:,:75,3],0)
f_=i.astype(np.float32);f_[...,:3]=(f_[...,:3]/255)**.82*255;i=np.clip(f_,0,255).astype(np.uint8);i=cv2.resize(i,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4);cv2.imwrite('man.png',i)
bg=tn.frame('c584.mp4',.5,(0,0,1280,720),1.2,.95)
tn.th(bg,'man.png',985,1080,'કેરાળી, જેતપુર','પ્રદૂષણનું પિંડદાન!','મરનાર હજી જીવે છે?',Th,by=1090)
tn.th(bg,'man.png',985,1080,'કેરાળી, જેતપુર','પિંડદાન થયું!','પણ કોનું?','short_thumb.jpg',by=1090)
from tb import *
G0=Image.open('man.png');G0=G0.crop(G0.getbbox())
def man(im,w,x,by):
    h=int(G0.height*w/G0.width);p=G0.resize((w,h),Image.LANCZOS);a=p.getchannel("A");G=Image.new("L",im.size);G.paste(a,(x,by-h));im.paste("white",mask=G.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(2)));im.paste(p,(x,by-h),p)
W,H=1080,1920;im=Image.new("RGB",(W,H),"white");tn.frame('c584.mp4',.5,(150,0,950,660)).save('w2.png');im.paste(cov("w2.png",W,1000,.5,.5,1.0,1.1),(0,330));fd=np.zeros((H,W),np.uint8);y=np.arange(H)[:,None];fd[:]=np.maximum(np.clip((520-y)/160,0,1),np.clip((y-1150)/170,0,1))*255;im.paste((255,255,255),mask=Image.fromarray(fd))
man(im,600,330,1235);fd[:]=np.clip((y-1180)/60,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(fd));logo(im,290,-26,200);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="mm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=12,stroke_fill="white")
t(40,280,"જેતપુર",F(170),RED,"lm");t(46,410,"કેરાળી ગામ, જિ. રાજકોટ",F(54,0),DK,"lm");s="પિંડદાન થયું, પણ...";t(W/2,1335,s,fit(d,s,130,W-110),DK);s="મરનાર હજી જીવે છે?";t(W/2,1500,s,fit(d,s,180,W-80),RED);rep(d,W/2,1640,1);im.save(f"2_YouTube_Short_{N}_Cover.jpg",quality=93);im.save(f"3_Instagram_{N}_Cover.jpg",quality=93)
im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);logo(im,350,365,36);tn.frame('c588.mp4',10.5,(0,0,1280,720)).save('p2.png');p=cov("p2.png",1000,700,.45,.5,1.,1.0);m=Image.new("L",p.size);ImageDraw.Draw(m).rounded_rectangle((0,0,999,699),26,fill=255);im.paste(p,(40,390),m);d=ImageDraw.Draw(im);pill(d,60,352,78,"કેરાળી, તા. જેતપુર, જિ. રાજકોટ",F(42,0))
s="ભાદર નદીના કાંઠે";d.text((W/2,1155),s,font=fit(d,s,90,W-90),fill=DK,anchor="mm");s="પ્રદૂષણનું પિંડદાન!";d.text((W/2,1290),s,font=fit(d,s,150,W-90),fill=RED,anchor="mm")
for i,s in enumerate(["'સેવ પોરબંદર સી'નો પ્રતીકાત્મક વિરોધ","ડીપ સી ડિસ્ચાર્જ પાઇપલાઇન સામે સવાલ","માંગ: ઝીરો લિક્વિડ ડિસ્ચાર્જ (ZLD) લાવો"]):
    y=1425+i*74;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(d,s,50,W-170,0),fill=GR,anchor="lm")
rep(d,W/2,1645,1,.95);d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(d,s,50,W-80,0),fill="white",anchor="mm");im.save(f"4_WhatsApp_Plate_{N}.jpg",quality=94)
o=Image.new("RGB",(2030,1400))
for n,x,y,s in((Th,0,0,(1220,686)),('short_thumb.jpg',0,700,(1220,686)),(f"3_Instagram_{N}_Cover.jpg",1232,0,(393,700)),(f"4_WhatsApp_Plate_{N}.jpg",1635,0,(393,700))): o.paste(Image.open(n).resize(s,Image.LANCZOS),(x,y))
o.save("tt.jpg",quality=92)
