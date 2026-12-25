import cv2,numpy as np,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
import re
src=open('/home/claude/repo/tools/navagam_khataro/thumb.py').read().split('T1=(')[0];exec(src)
if not os.path.exists('man.png'):
    from cut import cut
    f=cv2.imread('h341.png');g=f[80:720,150:640];g=cv2.resize(g,None,fx=2.4,fy=2.4,interpolation=cv2.INTER_CUBIC);m=cut(g);m=np.clip((m-.35)/.4,0,1);cv2.imwrite('man.png',np.dstack([cv2.addWeighted(g,1.5,cv2.GaussianBlur(g,(0,0),3),-.5,0),(m*255).astype('u1')]))
man=Image.open('man.png').convert('RGBA');cp=Image.open('cp_cut.png').convert('RGBA');a=np.array(cp)[60*0:,60:];A=np.clip((a[...,3].astype('f4')-110)/110,0,1);yy,xx=np.mgrid[:A.shape[0],:A.shape[1]];A[(xx<130)&(yy<700)]=0;a[...,3]=(A*255).astype('u1');cp=Image.fromarray(a[:1008])
def put(im,p,h,x,y,c=None):
    p=p.crop((0,0,p.width,int(p.height*(c or 1))));p=p.resize((int(p.width*h/p.height),h),Image.LANCZOS);g=Image.new("L",im.size);g.paste(p.getchannel("A"),(x,y));e=g.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(1));im.paste((120,120,128),mask=g.filter(ImageFilter.GaussianBlur(24)).point(lambda v:int(v*.55)));im.paste((255,255,255),mask=e);im.paste(p,(x,y),p);return p.width
if __name__=="__main__":
    W,H=1920,1080;im=Image.new("RGB",(W,H),(250,250,251));bg=Image.open('h341.png').convert('RGB').resize((W,H)).filter(ImageFilter.GaussianBlur(14));im=Image.blend(im,bg,.22)
    put(im,man,1345,735,42);d=ImageDraw.Draw(im)
    # commissioner in a round frame
    r=205;cx,cy=1660,790;q=Image.new("RGB",(2*r,2*r),(214,222,234));p=cp.resize((int(cp.width*.52),int(cp.height*.52)),Image.LANCZOS);q.paste(p,(r-int(p.width*.53),8),p);m=Image.new("L",(2*r*3,2*r*3));ImageDraw.Draw(m).ellipse((0,0,6*r-1,6*r-1),fill=255);m=m.resize((2*r,2*r),Image.LANCZOS)
    d.ellipse((cx-r-14,cy-r-14,cx+r+14,cy+r+14),fill="white");d.ellipse((cx-r-8,cy-r-8,cx+r+8,cy+r+8),fill=RED);im.paste(q,(cx-r,cy-r),m);d.rounded_rectangle((cx-235,cy+r-22,cx+235,cy+r+58),12,fill=RED);d.text((cx,cy+r+20),"કમિશનર સાહેબ?",font=F(50),fill="white",anchor="mm")
    logo(im,330,-20,14);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="lm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=12,stroke_fill="white")
    pill(d,56,46,92,"આજીડેમ ચોકડી, રાજકોટ",F(52,0));t(54,290,"સત્તા",fit(d,"સત્તા",270,900),DK);t(54,540,"કોની?",fit(d,"કોની?",290,900),RED);s="પોલીસ કે TRB જવાન?";t(58,755,s,fit(d,s,92,860),GR);rep(d,58,870)
    im.save("1_YouTube_Long_Ajidem_TRB_Thumbnail.jpg",quality=93)
    W,H=1080,1920;im=Image.new("RGB",(W,H),(250,250,251));im=Image.blend(im,bg.resize((3413,1920)).crop((500,0,1580,1920)),.2);put(im,man,1150,90,320)
    fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,130)),(0,1190));ImageDraw.Draw(fd).rectangle((0,1320,W,H),fill=255);im.paste((255,255,255),mask=fd)
    logo(im,290,-26,200);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="mm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=12,stroke_fill="white")
    t(40,270,"આજીડેમ ચોકડી",fit(d,"આજીડેમ ચોકડી",120,690),RED,"lm");t(44,372,"તાલુકો-જિલ્લો રાજકોટ",F(52,0),DK,"lm");s="સત્તા કોની?";t(W/2,1420,s,fit(d,s,210,W-80),RED);s="પોલીસ કે TRB જવાન?";t(W/2,1575,s,fit(d,s,90,W-110),GR);rep(d,W/2,1660,1);im.save("cover.jpg",quality=93)
    im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);p=Image.open('h341.png').convert('RGB').crop((0,60,1120,720));p=en(p.resize((1000,int(1000*660/1120)),Image.LANCZOS));m=Image.new("L",p.size);ImageDraw.Draw(m).rounded_rectangle((0,0,p.width-1,p.height-1),26,fill=255);im.paste(p,(40,390),m);logo(im,350,365,36);d=ImageDraw.Draw(im);pill(d,60,352,78,"આજીડેમ ચોકડી, રાજકોટ",F(42,0))
    s="પોલીસ કે TRB જવાન?";d.text((W/2,1058),s,font=fit(d,s,90,W-90),fill=DK,anchor="mm");s="સત્તા કોની?";d.text((W/2,1240),s,font=fit(d,s,200,W-90),fill=RED,anchor="mm")
    for i,s in enumerate(["નાગરિકનો દાવો: TRB જવાનનું વાહન ચેકિંગ","પોલીસનો નિયમ: TRB વાહન ચેક કરી શકે નહીં","દાવાની સત્તાવાર પુષ્ટિ હજી બાકી"]):
        y=1385+i*80;d.ellipse((66,y-11,88,y+11),fill=RED);d.text((110,y+3),s,font=fit(d,s,52,W-160,0),fill=GR,anchor="lm")
    rep(d,W/2,1635,1,.95);d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(d,s,50,W-80,0),fill="white",anchor="mm");im.save("4_WhatsApp_Plate_Ajidem_TRB.jpg",quality=94)
    o=Image.new("RGB",(2030,700))
    for n,x,s in(("1_YouTube_Long_Ajidem_TRB_Thumbnail.jpg",0,(1220,686)),("cover.jpg",1232,(393,700)),("4_WhatsApp_Plate_Ajidem_TRB.jpg",1635,(393,700))): o.paste(Image.open(n).resize(s,Image.LANCZOS),(x,0))
    o.save("tt.jpg",quality=92)
