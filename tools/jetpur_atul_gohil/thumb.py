import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
R="/home/claude/repo/";RED=(190,14,28);GR=(75,75,82);DK=(45,45,52)
F=lambda s,b=1:ImageFont.truetype(R+"tools/fonts/"+("NotoGuj900" if b else "Hind700")+".ttf",int(s),layout_engine=ImageFont.Layout.RAQM)
P=Image.open("p2cut.png").convert("RGBA").crop((425,40,1150,1010))
a=np.array(P);A=a[...,3].astype(float);A[A<110]=0;A=np.array(Image.fromarray(A.astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2)));
import cv2;n,l,st,_=cv2.connectedComponentsWithStats((A>60).astype('uint8'));A[l!=1+st[1:,4].argmax()]=0;A=(A*np.clip((np.arange(A.shape[1])-6)/150,0,1)[None]**1.3).astype("uint8");a[...,3]=A;P=Image.fromarray(a);P.save("bust.png")
def person(w):
    p=P.resize((w,int(P.height*w/P.width)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,80,2));return ImageEnhance.Brightness(p).enhance(1.06)
def rep(d,x,y,h=96):
    f=F(46);n="ચિરાગ સોલંકી, જેતપુર";w=d.textlength(n,f)+50;d.rounded_rectangle((x,y,x+190+w,y+h),14,fill="white",outline=(205,205,210),width=3);d.rounded_rectangle((x,y,x+190,y+h),14,fill=RED);d.text((x+95,y+h/2+3),"રિપોર્ટર",font=F(42,0),fill="white",anchor="mm");d.text((x+190+w/2,y+h/2+2),n,font=f,fill=DK,anchor="mm");return 190+w
def fit(d,s,z,mw,b=1):
    while d.textlength(s,F(z,b))>mw: z-=2
    return F(z,b)
def logo(im,x,y,s):
    L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail(s,Image.LANCZOS);im.paste(L,(x-L.width,y),L)
def place(im,p,x,y):
    g=Image.new("L",im.size);g.paste(p.getchannel("A"),(x,y));im.paste((90,90,98),mask=g.filter(ImageFilter.GaussianBlur(20)).point(lambda q:int(q*.45)));im.paste(p,(x,y),p)
if __name__=="__main__":
    W,H=1920,1080;im=Image.new("RGB",(W,H),(250,250,250));p=person(860);place(im,p,W-960,H-p.height+90 if p.height<H else 50);d=ImageDraw.Draw(im);logo(im,W-24,14,(300,230))
    t=lambda x,y,s,f,c:d.text((x,y),s,font=f,fill=c,anchor="lm",stroke_width=10,stroke_fill="white")
    t(50,140,"જેતપુર",F(200),RED);s="નાગબાઈ સોસાયટી, નવાગઢ, જિલ્લો રાજકોટ";t(56,290,s,fit(d,s,58,880,0),GR)
    s="ચાલતા ચાલતા";t(50,475,s,fit(d,s,150,900),GR);s="ઢળી પડ્યા!";t(50,675,s,fit(d,s,215,930),RED);s="41 વર્ષના અતુલભાઈ ગોહિલ";t(56,850,s,fit(d,s,84,900),DK);rep(d,56,945)
    im.save("1_YouTube_Long_Thumbnail_Jetpur_Atul_Gohil.jpg",quality=93)
