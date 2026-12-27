"""NOT IN USE since 28 Dec 2026: the owner chose the white style for every thumbnail, see tools/jafrabad_medical_camp/thumb.py.
BHARAT SETU YouTube thumbnail, style approved by the owner on 27 Dec 2026: real footage behind, cut-out person with white edge,
red place tag, white line, red line in a white box, original logo.
bg=frame('video.mp4',19,(0,0,1315,740)); th(bg,'person_cutout.png',960,800,'place','line 1','line 2','out.jpg',by=1090)
h=person height, x=person left edge, by=person bottom edge (1920x1080); output 1280x720."""
import subprocess,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
R=os.environ.get('REPO','/home/claude/repo/');W,H=1920,1080;RED=(196,18,34)
f=lambda s:ImageFont.truetype(R+'tools/fonts/NotoGuj900.ttf',s)
def fit(t,s,w):
    while f(s).getlength(t)>w:s-=2
    return f(s)
def cut(p):
    im=Image.open(p).convert('RGBA');return im.crop(im.getbbox())
def frame(video,t,box,blur=0,dark=.9):
    p='/tmp/_thumb_frame.png';subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',video,'-frames:v','1',p],check=True)
    im=Image.open(p).convert('RGB').crop(box).resize((W,H),Image.LANCZOS)
    if blur:im=im.filter(ImageFilter.GaussianBlur(blur))
    return ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(dark)).enhance(1.15)
def th(bg,person,h,x,pl,l1,l2,out,by=H):
    im=bg.convert('RGBA');g=Image.new('L',(W,1));g.putdata([int(200*max(0,1-i/1150)) for i in range(W)]);sh=Image.new('RGBA',(W,H),(0,0,0,255));sh.putalpha(g.resize((W,H)));im.alpha_composite(sh)
    p=cut(person);p=p.resize((int(p.width*h/p.height),h),Image.LANCZOS)
    a=p.getchannel('A');pad=Image.new('L',(p.width+80,p.height+80));pad.paste(a,(40,40));edge=pad.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(1.5));wt=Image.new('RGBA',pad.size,'white');wt.putalpha(edge)
    y=by-h
    def comp(q,x,y):
        c=q.crop((max(0,-x),max(0,-y),q.width,q.height));im.alpha_composite(c.crop((0,0,min(c.width,W-max(0,x)),min(c.height,H-max(0,y)))),(max(0,x),max(0,y)))
    comp(wt,x-40,y-40);comp(p,x,y)
    d=ImageDraw.Draw(im);ft=f(120);w=ft.getlength(pl);d.rectangle((0,55,w+110,225),fill=RED);d.text((55,143),pl,font=ft,fill='white',anchor='lm')
    d.text((55,600),l1,font=fit(l1,200,1020),fill='white',anchor='lm',stroke_width=14,stroke_fill=(15,15,18))
    ft=fit(l2,235,1000);w=ft.getlength(l2);d.rounded_rectangle((35,745,35+w+70,1025),22,fill='white');d.rectangle((35,745,57,1025),fill=RED);d.text((78,892),l2,font=ft,fill=RED,anchor='lm')
    l=cut(R+'assets/brand/bharat_setu_logo.png');l.thumbnail((300,235));q=Image.new('RGBA',(l.width+60,l.height+60));s=Image.new('RGBA',l.size,'white');s.putalpha(l.getchannel('A'));q.paste(s,(30,30));q=q.filter(ImageFilter.GaussianBlur(9));im.alpha_composite(q,(1580,-5));im.alpha_composite(q,(1580,-5));im.alpha_composite(l,(1610,25))
    im.convert('RGB').resize((1280,720),Image.LANCZOS).save(out,quality=94)
