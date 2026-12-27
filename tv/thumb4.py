"""Live thumbnail in the look of the time of day: make(k,(line1,line2),date,[(cutout,height,x),...],out)"""
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import os
R=os.environ.get('REPO','/home/claude/repo/');F=R+'tools/fonts/';NA='NotoGuj900.ttf';f=lambda s:ImageFont.truetype(F+NA,s)
W,H=1920,1080;RED=(196,18,34);Y=(255,214,60);NAVY=(22,42,96);DK=(150,0,16);WH=(255,255,255)
#   background, bar, date, two lines, box, text in the box, foot
K={1:((248,248,250),RED,WH,(50,50,58),RED,Y,RED),2:((226,235,252),NAVY,WH,NAVY,RED,WH,NAVY),3:((255,205,60),DK,Y,DK,RED,WH,DK),4:((28,28,36),RED,WH,WH,Y,DK,Y)}
def make(k,part,date,who,out):
    bg,bar,dc,lc,box,bc,fc=K[k];im=Image.new('RGB',(W,H),bg);d=ImageDraw.Draw(im)
    if k in(2,4):d.polygon([(1180,0),(W,0),(W,H),(980,H)],fill=RED if k==4 else (190,208,244))
    d.rectangle((0,0,W,190),fill=bar);d.text((60,100),date,font=f(118),fill=dc,anchor='lm')
    for n,h,x in who:
        p=Image.open(R+'assets/people/'+n+'.png').convert('RGBA');p=p.crop(p.getbbox());p=p.resize((int(p.width*h/p.height),h),Image.LANCZOS)
        a=Image.new('L',(p.width+60,p.height+60));a.paste(p.getchannel('A'),(30,30));e=Image.new('RGBA',a.size,WH);e.putalpha(a.filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.GaussianBlur(1.5)))
        im.paste(e,(x-30,H-h-30),e);im.paste(p,(x,H-h),p)
    d=ImageDraw.Draw(im)
    def t(y,s,sz,w,c,x=60):
        while f(sz).getlength(s)>w:sz-=3
        d.text((x,y),s,font=f(sz),fill=c,anchor='lm')
    t(340,part[0],215,1000,lc);t(555,part[1],170,1000,lc)
    d.rectangle((0,680,1040,960),fill=box);d.polygon([(1040,680),(1100,680),(1040,960)],fill=box);t(825,'મોટા સમાચાર',200,950,bc)
    t(1022,'ગામડાં સુપરફાસ્ટ',74,900,fc)
    d.rounded_rectangle((1490,40,1870,150),16,fill='white');d.ellipse((1530,72,1576,118),fill=RED);d.text((1602,100),'LIVE',font=f(88),fill=RED,anchor='lm')
    l=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');l=l.crop(l.getbbox());l.thumbnail((290,220))
    q=Image.new('RGBA',(l.width+50,l.height+50));s=Image.new('RGBA',l.size,WH);s.putalpha(l.getchannel('A'));q.paste(s,(25,25));q=q.filter(ImageFilter.GaussianBlur(8));im.paste(q,(1595,185),q);im.paste(q,(1595,185),q);im.paste(l,(1620,210),l)
    im.resize((1280,720),Image.LANCZOS).save(out,quality=93)
