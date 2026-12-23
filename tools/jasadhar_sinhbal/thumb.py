from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
import cv2,numpy as np
from jb import R,F,GR,DK
RED=(190,14,28)
P=Image.open("man_cut.png").convert("RGBA");P=ImageEnhance.Color(P).enhance(1.12);P=ImageEnhance.Contrast(P).enhance(1.05)
BG=Image.open("raw/L2.jpg").convert("L").convert("RGB")
def mk(W,H,name):
  v=H>W;r=max(W/BG.width,H/BG.height)*1.05;b=BG.resize((int(BG.width*r),int(BG.height*r)))
  im=Image.blend(b.crop(((b.width-W)//2,60,(b.width-W)//2+W,60+H)).filter(ImageFilter.GaussianBlur(12)),Image.new("RGB",(W,H),"white"),.84)
  w=1010 if v else 1000;h=int(P.height*w/P.width);p=P.resize((w,h),Image.LANCZOS);x=(W-w)//2-20 if v else W-w-150;y=400 if v else 30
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
    s="જસાધાર, ગીર સોમનાથ";f=F(fs,0);w=d.textlength(s,f)+50;d.rounded_rectangle((x,y,x+w,y+h),12,fill=RED);d.text((x+w/2,y+h/2+3),s,font=f,fill="white",anchor="mm")
  def rp(x,y,h=100):
    f=F(46);n="રસીદ સુમરા";w=d.textlength(n,f)+50;d.rounded_rectangle((x,y,x+150+w,y+h),14,fill="white",outline=(205,205,210),width=3);d.rounded_rectangle((x,y,x+150,y+h),14,fill=RED);d.text((x+75,y+h/2+3),"અહેવાલ",font=F(38,0),fill="white",anchor="mm");d.text((x+150+w/2,y+h/2+2),n,font=f,fill=DK,anchor="mm")
  a,b_,c="ખોળામાં","સિંહબાળ!","પછી આવ્યું તેડું..."
  if v:
    tag(50,250,84,44);t(W/2,1415,a+" "+b_,fit(a+" "+b_,170,W-70),RED,"mm");t(W/2,1560,c,fit(c,92,W-110),GR,"mm");w=200+d.textlength("રસીદ સુમરા",F(46));rp((W-w)/2,1650)
  else:
    tag(56,54,88,50);t(56,310,a,fit(a,215,760),RED,"lm");t(56,540,b_,fit(b_,225,790),RED,"lm");t(60,745,c,fit(c,92,740),GR,"lm");rp(60,885)
  im.save(name,quality=93)
mk(1920,1080,"thumb_16x9.jpg");mk(1080,1920,"cover_9x16.jpg")
a=Image.open("thumb_16x9.jpg").resize((1244,700));b=Image.open("cover_9x16.jpg").resize((394,700));o=Image.new("RGB",(1650,700));o.paste(a,(0,0));o.paste(b,(1256,0));o.save("tt.jpg",quality=92)
