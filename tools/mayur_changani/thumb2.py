from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
import cv2,numpy as np
from jb import R,F,GR,DK
RED=(190,14,28)
P=Image.open("my3_cut.png").convert("RGBA");P=ImageEnhance.Color(P).enhance(1.2);P=ImageEnhance.Contrast(P).enhance(1.08)
BG=Image.open("raw/T4.jpg").convert("L").convert("RGB")
def mk(W,H,name):
  v=H>W;r=max(W/BG.width,H/BG.height)*1.0;b=BG.resize((int(BG.width*r),int(BG.height*r)));y0=min(int(b.height*.10),b.height-H)
  im=Image.blend(b.crop(((b.width-W)//2,y0,(b.width-W)//2+W,y0+H)),Image.new("RGB",(W,H),"white"),.62)
  w=1040 if v else 1000;h=int(P.height*w/P.width);p=P.resize((w,h),Image.LANCZOS);x=(W-w)//2 if v else W-w-10;y=330 if v else 60
  g=Image.new("L",(W,H));g.paste(p.getchannel("A"),(x,y));im.paste((80,80,88),mask=g.filter(ImageFilter.GaussianBlur(20)).point(lambda q:int(q*.6)));im.paste(p,(x,y),p)
  if v:
    fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,200)),(0,1170));ImageDraw.Draw(fd).rectangle((0,1370,W,H),fill=255);im.paste((255,255,255),mask=fd)
  L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((290,220),Image.LANCZOS);lx,ly=W-L.width-24,(205 if v else 16)
  g=Image.new("L",(W,H));g.paste(L.getchannel("A"),(lx,ly));im.paste((255,255,255),mask=g.filter(ImageFilter.GaussianBlur(9)).point(lambda q:min(255,int(q*1.6))));im.paste(L,(lx,ly),L)
  d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an,w=10:d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=w,stroke_fill="white")
  def fit(s,z,mw):
    while d.textlength(s,F(z))>mw: z-=2
    return F(z)
  def tag(x,y,h,fs):
    s="ભરૂચ, મહુવા";f=F(fs,0);w=d.textlength(s,f)+50;d.rounded_rectangle((x,y,x+w,y+h),12,fill=RED);d.text((x+w/2,y+h/2+3),s,font=f,fill="white",anchor="mm")
  def note(x,y):
    s="પ્રતીકાત્મક ફોટો";f=F(34,0);q=d.textlength(s,f)+36;x=(W-q)/2 if v else x;d.rounded_rectangle((x,y,x+q,y+62),10,fill=(35,35,42));d.text((x+q/2,y+33),s,font=f,fill="white",anchor="mm")
  a,b_,c="ખેડૂતપુત્રને","જામીન!","પણ ફરિયાદી હતું કોણ?"
  if v:
    tag(50,250,84,44);t(W/2,1415,a+" "+b_,fit(a+" "+b_,170,W-70),RED,"mm");t(W/2,1560,c,fit(c,92,W-110),DK,"mm");0
  else:
    tag(56,54,88,50);t(56,300,a,fit(a,215,900),RED,"lm");t(56,572,b_,fit(b_,300,900),RED,"lm");t(60,790,c,fit(c,92,960),DK,"lm");0
  im.save(name,quality=93)
mk(1920,1080,"t2_16.jpg");mk(1080,1920,"t2_9.jpg")
a=Image.open("t2_16.jpg").resize((1244,700));b=Image.open("t2_9.jpg").resize((394,700));o=Image.new("RGB",(1650,700));o.paste(a,(0,0));o.paste(b,(1256,0));o.save("tt2.jpg",quality=92)
