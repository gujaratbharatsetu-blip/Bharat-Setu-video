import sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R='/home/claude/repo/';F=R+'tools/fonts/';f=lambda n,s:ImageFont.truetype(F+n,s)
W,H=1920,1080;RED=(196,18,34);Y=(255,214,60);NA='NotoGuj900.ttf'
def make(part,date,out):
    im=Image.new('RGB',(W,H),(248,248,250));d=ImageDraw.Draw(im)
    d.rectangle((0,0,W,190),fill=RED);d.text((60,100),date,font=f(NA,128),fill='white',anchor='lm')
    def put(n,h,x,bottom=1080):
        p=Image.open(R+'assets/people/'+n).convert('RGBA');p=p.crop(p.getbbox());p=p.resize((int(p.width*h/p.height),h),Image.LANCZOS)
        s=Image.new('RGBA',p.size,(0,0,0,0));s.putalpha(p.getchannel('A').point(lambda v:v*0.35));s=s.filter(ImageFilter.GaussianBlur(14))
        im.paste(s,(x-10,bottom-h+8),s);im.paste(p,(x,bottom-h),p)
    put('jamnagar_police_officer_cutout_2026-12-24.png',720,1440);put('vijaybapu_choki_sorath_cutout.png',700,1130)
    d=ImageDraw.Draw(im);a,b=part
    def t(x,y,s,sz,w,c):
        while f(NA,sz).getlength(s)>w:sz-=3
        d.text((x,y),s,font=f(NA,sz),fill=c,anchor='lm')
    t(60,345,a,215,1050,(50,50,58));t(60,560,b,170,1050,(50,50,58))
    d.rectangle((0,680,1090,960),fill=RED);d.polygon([(1090,680),(1150,680),(1090,960)],fill=RED);t(60,825,'મોટા સમાચાર',200,1000,Y)
    d.text((60,1022),'ગામડાં સુપરફાસ્ટ',font=f(NA,74),fill=RED,anchor='lm')
    d.rounded_rectangle((1490,40,1870,150),16,fill='white');d.ellipse((1530,72,1576,118),fill=RED);d.text((1602,100),'LIVE',font=f('NotoGuj900.ttf',88),fill=RED,anchor='lm')
    l=Image.open(R+'assets/brand/BharatSetu_Logo_MerryChristmas_SantaHat.png').convert('RGBA');l=l.crop(l.getbbox());l.thumbnail((300,230));im.paste(l,(1120,205),l)
    im.resize((1280,720),Image.LANCZOS).save(out,quality=93)
make(('રાતના 9','વાગ્યા સુધીના'),'શનિવાર  26-12-2026','/home/claude/out/Live_Thumbnail.jpg')
