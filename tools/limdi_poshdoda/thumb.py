import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_new')
import importlib.util;sp=importlib.util.spec_from_file_location('tn','/home/claude/repo/tools/thumb_new/thumb.py');tn=importlib.util.module_from_spec(sp);sp.loader.exec_module(tn)
N="Limdi_Poshdoda";Th=f"1_YouTube_Long_{N}_Thumbnail.jpg"
from PIL import Image
bg=tn.frame('a.mp4',.6,(20,0,868-20,466),1.2,.95)
import cv2,numpy as np
i=cv2.imread('acc_c.png',-1);n,l,st,_=cv2.connectedComponentsWithStats((i[...,3]>40).astype(np.uint8));k=[j for j in range(1,n) if st[j,4]>6000];i[...,3][~np.isin(l,k)]=0
b=i[...,:3].astype(np.float32);i[...,:3]=np.clip((b/255)**.8*255*1.05,0,255);cv2.imwrite('acc2.png',i)
tn.th(bg,'acc2.png',650,975,'લીમડી, જિ. દાહોદ','ગાડી મૂકીને દોડ્યા!','થેલામાં શું હતું?',Th,by=1100)
from tb import *
G0=Image.open('acc2.png');G0=G0.crop(G0.getbbox())
fr=tn.frame('a.mp4',5.4,(0,0,848,478));fr.save('w1.png')
Image.open('62be7ab3.jpg').convert("RGB").save('p2.png')
def man(im,w,x,by):
    h=int(G0.height*w/G0.width);p=G0.resize((w,h),Image.LANCZOS);a=p.getchannel("A");p=Image.merge("RGBA",(*en(p.convert("RGB"),1.08).split(),a));G=Image.new("L",im.size);G.paste(a,(x,by-h));im.paste("white",mask=G.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(2)));im.paste(p,(x,by-h),p)
W,H=1080,1920;im=Image.new("RGB",(W,H),"white");tn.frame('a.mp4',1.6,(150,20,710,480)).resize((1217,1000)).save('w2.png');im.paste(cov("w2.png",W,1000,.5,.5,1.0,1.3),(0,330));fd=np.zeros((H,W),np.uint8);y=np.arange(H)[:,None];fd[:]=np.maximum(np.clip((520-y)/160,0,1),np.clip((y-1150)/170,0,1))*255;im.paste((255,255,255),mask=Image.fromarray(fd))
man(im,1000,40,1230);fd[:]=np.clip((y-1180)/60,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(fd));logo(im,290,-26,200);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="mm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=12,stroke_fill="white")
t(40,280,"લીમડી",F(170),RED,"lm");t(46,410,"જિ. દાહોદ",F(58,0),DK,"lm");s="ગાડી મૂકીને દોડ્યા!";t(W/2,1335,s,fit(d,s,125,W-110),DK);s="થેલામાં શું હતું?";t(W/2,1500,s,fit(d,s,180,W-80),RED);rep(d,W/2,1640,1);im.save(f"2_YouTube_Short_{N}_Cover.jpg",quality=93);im.save(f"3_Instagram_{N}_Cover.jpg",quality=93)
im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);logo(im,350,365,36);p=cov("p2.png",1000,700,.5,.62,1.1,1.08);m=Image.new("L",p.size);ImageDraw.Draw(m).rounded_rectangle((0,0,999,699),26,fill=255);im.paste(p,(40,390),m);d=ImageDraw.Draw(im);pill(d,60,352,78,"લીમડી, જિ. દાહોદ",F(42,0))
s="ગાડી મૂકીને દોડ્યા, પણ...";d.text((W/2,1155),s,font=fit(d,s,90,W-90),fill=DK,anchor="mm");s="44 કિલો પોષડોડા!";d.text((W/2,1290),s,font=fit(d,s,150,W-90),fill=RED,anchor="mm")
for i,s in enumerate(["દિલ્હી-મુંબઈ એક્સપ્રેસ હાઈવે, ડગેરીયા ગામ","કુલ ₹9,74,875 નો મુદ્દામાલ જપ્ત","મધ્યપ્રદેશના બે આરોપી ઝડપાયા: લીમડી પોલીસ"]):
    y=1425+i*74;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(d,s,50,W-170,0),fill=GR,anchor="lm")
rep(d,W/2,1645,1,.95);d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(d,s,50,W-80,0),fill="white",anchor="mm");im.save(f"4_WhatsApp_Plate_{N}.jpg",quality=94)
o=Image.new("RGB",(2030,700))
for n,x,s in((Th,0,(1220,686)),(f"3_Instagram_{N}_Cover.jpg",1232,(393,700)),(f"4_WhatsApp_Plate_{N}.jpg",1635,(393,700))): o.paste(Image.open(n).resize(s,Image.LANCZOS),(x,0))
o.save("tt.jpg",quality=92)
