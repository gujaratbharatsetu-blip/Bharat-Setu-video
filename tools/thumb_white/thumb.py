"""BHARAT SETU YouTube thumbnail: THE ONLY STYLE (owner's choice, 28 Dec 2026).
White left side, real footage behind on the right, cut-out person with a white edge in front.
white(bg,person,place,sub,lines,out,rep=(name,title),h=980,x=900,by=1090)
bg: footage frame (path); person: transparent PNG; sub: "તા. X, જિ. Y"; lines: [(text,"dark"|"red",max size,centre y),...]
h/x/by: person height, left edge, bottom edge on a 1920x1080 canvas. Output is 1920x1080."""
import os,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','');W,H=1920,1080;RED,DK=(190,14,28),(42,43,51)
F=lambda s,b=1:ImageFont.truetype(R+'tools/fonts/'+('NotoGuj900.ttf' if b else 'Hind700.ttf'),s)
def fit(t,s,w):
    while F(s).getlength(t)>w:s-=2
    return F(s)
def white(bg,person,place,sub,lines,out,rep=None,h=980,x=900,by=1090,cx=.5):
    b=Image.open(bg).convert('RGB');bw=1300;s=max(bw/b.width,H/b.height);b=b.resize((round(b.width*s),round(b.height*s)),Image.LANCZOS);o=int((b.width-bw)*cx);b=b.crop((o,(b.height-H)//2,o+bw,(b.height-H)//2+H));b=ImageEnhance.Color(b).enhance(1.12)
    im=Image.new('RGB',(W,H),'white');im.paste(b,(620,0));m=np.zeros((H,W),np.uint8);m[:]=np.clip((1060-np.arange(W))/230,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(m))
    p=Image.open(person).convert('RGBA');p=p.crop(p.getbbox());p=p.resize((int(p.width*h/p.height),h),Image.LANCZOS);G=Image.new('L',(W,H));G.paste(p.getchannel('A'),(x,by-h))
    im.paste('white',mask=G.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(2)));im.paste(p,(x,by-h),p)
    l=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');l=l.crop(l.getbbox());l=l.resize((300,int(l.height*300/l.width)),Image.LANCZOS);g=Image.new('L',(W,H));g.paste(l.getchannel('A'),(W-314,12));im.paste('white',mask=g.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(4)));im.paste(l,(W-314,12),l)
    d=ImageDraw.Draw(im);t=lambda y,s,f,c:d.text((50,y),s,font=f,fill=c,anchor='lm',stroke_width=10,stroke_fill='white')
    t(130,place,fit(place,190,800),RED);t(266,sub,fit(sub,56,820),DK)
    for s,c,z,y in lines:t(y,s,fit(s,z,840),RED if c=='red' else DK)
    if rep:
        n,q=rep;f1,f2,f3=F(44),F(36,0),F(42);w=max(f1.getlength(n),f2.getlength(q));a=f3.getlength('અહેવાલ')+48;y=905
        d.rounded_rectangle((50,y,50+a+w+56,y+136),14,fill='white',outline=(205,206,212),width=3);d.rounded_rectangle((50,y,50+a,y+136),14,fill=RED);d.text((50+a/2,y+70),'અહેવાલ',font=f3,fill='white',anchor='mm')
        d.text((50+a+28,y+42),n,font=f1,fill=DK,anchor='lm');d.text((50+a+28,y+98),q,font=f2,fill=RED,anchor='lm')
    im.save(out,quality=94)
