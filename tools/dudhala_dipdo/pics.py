# thumbnail, covers, WhatsApp plate from the real hospital frame (no cut-out)
import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
src=Image.open('f2_1.0.png').convert('RGB')
def shot(w,h,box):
    q=src.crop(box);s=max(w/q.width,h/q.height);q=q.resize((round(q.width*s),round(q.height*s)),Image.LANCZOS);o=(q.width-w)//2;t=(q.height-h)//2
    return ImageEnhance.Sharpness(ImageEnhance.Brightness(q.crop((o,t,o+w,t+h))).enhance(1.06)).enhance(1.6)
def logo(im,w,x,y):
    l=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');l=l.crop(l.getbbox());l=l.resize((w,int(l.height*w/l.width)),Image.LANCZOS)
    G=Image.new('L',im.size);G.paste(l.getchannel('A'),(x,y));im.paste('white',mask=G.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(4)));im.paste(l,(x,y),l)
def T(d,x,y,s,z,c,w,an='mm',b=1):
    f=F(z,b)
    while f.getlength(s)>w: f=F(f.size-2,b)
    d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill='white')
def chip(d,x,y,s,z=56):
    f=F(z);w=f.getlength(s)+56;d.rounded_rectangle((x,y,x+w,y+z*1.8),16,fill=RED);d.text((x+w/2,y+z*.9),s,font=f,fill='white',anchor='mm')
P=Image.open('lakha.png').convert('RGBA')
def person(im,h,cx,by):
    p=P.resize((round(P.width*h/P.height),h),Image.LANCZOS);p=ImageEnhance.Sharpness(p).enhance(1.5);x,y=cx-p.width//2,by-h
    G=Image.new('L',im.size);G.paste(p.getchannel('A'),(x,y));im.paste('white',mask=G.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(2)));im.paste(p,(x,y),p)
def rep(d,cx,y):
    a,b='અહેવાલ','પત્રકાર રસીદ સુમરા';f=F(46);u=f.getlength(a)+48;v=f.getlength(b)+56;x=cx-(u+v)/2
    d.rounded_rectangle((x,y,x+u+v,y+92),14,fill='white',outline=(205,206,212),width=3);d.rounded_rectangle((x,y,x+u,y+92),14,fill=RED);d.text((x+u/2,y+48),a,font=f,fill='white',anchor='mm');d.text((x+u+v/2,y+48),b,font=f,fill=DK,anchor='mm')
def bg(w,h):
    q=Image.open('hbg.png').convert('RGB');k=max(w/q.width,h/q.height);q=q.resize((round(q.width*k),round(q.height*k)),Image.LANCZOS);o=(q.width-w)//2;return q.crop((o,0,o+w,h))
im=Image.new('RGB',(1920,1080),'white');m=Image.new('L',(1220,1080),255);m.paste(Image.linear_gradient('L').rotate(90).resize((220,1080)),(0,0));im.paste(bg(1220,1080),(700,0),m)
person(im,880,1400,1085);logo(im,300,1590,24);d=ImageDraw.Draw(im)
T(d,50,115,'દુધાળા',185,RED,760,'lm');T(d,54,252,'તા. ધારી, જિ. અમરેલી',54,DK,760,'lm');T(d,50,400,'વાડીમાં સૂતા હતા,',96,DK,800,'lm');T(d,50,560,'દીપડો',160,RED,800,'lm');T(d,50,735,'ત્રાટક્યો!',160,RED,800,'lm');chip(d,50,850,'હુમલા પછી પાંજરું!')
rep(d,355,975)
im.save('1_YouTube_Long_Dudhala_Dipdo_Thumbnail.jpg',quality=94)
def fadeph(im,y,h,box):
    p=shot(1080,h,box);m=Image.new('L',p.size,255);g=Image.linear_gradient('L').resize((1080,90));m.paste(g,(0,0));m.paste(g.rotate(180),(0,h-90));im.paste(p,(0,y),m)
def base(top,h,ph,by):
    im=Image.new('RGB',(1080,1920),'white');g=Image.linear_gradient('L').resize((1080,90));m=Image.new('L',(1080,h),255);m.paste(g,(0,0));m.paste(g.rotate(180),(0,h-90));im.paste(bg(1080,h),(0,top),m);person(im,ph,540,by)
    m=Image.new('L',(1080,1920));m.paste(Image.linear_gradient('L').resize((1080,110)),(0,by-110));m.paste(255,(0,by,1080,1920));im.paste('white',mask=m);return im
im=base(440,850,760,1290);logo(im,300,754,200);d=ImageDraw.Draw(im)
T(d,50,280,'દુધાળા',190,RED,680,'lm');T(d,56,412,'તા. ધારી, જિ. અમરેલી',54,DK,680,'lm');T(d,540,1340,'ઊંઘ પણ',140,DK,1000);T(d,540,1510,'જોખમી!',200,RED,1000);rep(d,540,1650)
im.save('2_YouTube_Short_Dudhala_Dipdo_Cover.jpg',quality=94);im.save('3_Instagram_Dudhala_Dipdo_Cover.jpg',quality=94)
im=base(340,730,640,1070);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36);chip(d,50,370,'દુધાળા, તા. ધારી',48)
T(d,540,1150,'દીપડાનો હુમલો!',130,RED,1000);T(d,540,1292,'હુમલા પછી પાંજરું?',100,DK,1000)
for i,s in enumerate(['વાડીમાં સૂતેલા 65 વર્ષના લાખાભાઈને ઈજા','એ જ દિવસે સરસિયા રેન્જમાં સિંહણનો હુમલો','કરમદડી રાઉન્ડમાં વન વિભાગે પાંજરું મૂક્યું','લોકોમાં ભારે ફફડાટ']):
    y=1395+i*72;d.ellipse((60,y-11,82,y+11),fill=RED);T(d,106,y+3,s,46,(75,75,82),910,'lm',0)
rep(d,540,1680);d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save('4_WhatsApp_Plate_Dudhala_Dipdo.jpg',quality=94)
o=Image.new('RGB',(1700,720),'gray')
for i,(n,s) in enumerate((('1_YouTube_Long_Dudhala_Dipdo_Thumbnail.jpg',(870,490)),('2_YouTube_Short_Dudhala_Dipdo_Cover.jpg',(405,720)),('4_WhatsApp_Plate_Dudhala_Dipdo.jpg',(405,720)))): o.paste(Image.open(n).resize(s,Image.LANCZOS),((0,880,1290)[i],0))
o.save('tt.jpg')
