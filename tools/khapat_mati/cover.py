import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
import cv2
PP=R+'assets/people/bhupendra_patel_cm_cutout.png'
_a=cv2.imread(R+'assets/photos/khapat_mati/khapat_tractor_trolley_still.png')[120:345,176:478];_a=cv2.resize(_a,None,fx=4,fy=4,interpolation=cv2.INTER_LANCZOS4);cv2.imwrite('bgt.png',cv2.addWeighted(_a,1.5,cv2.GaussianBlur(_a,(0,0),4),-.5,6))
def edge(im,p,x,y,k=13):
    G=Image.new('L',im.size);G.paste(p.getchannel('A'),(x,y));im.paste('white',mask=G.filter(ImageFilter.MaxFilter(k)).filter(ImageFilter.GaussianBlur(2)));im.paste(p,(x,y),p)
def logo(im,w,x,y):
    l=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');l=l.crop(l.getbbox());l=l.resize((w,int(l.height*w/l.width)),Image.LANCZOS);im.paste(l,(x,y),l)
def desk(d,cx,y):
    a,b='અહેવાલ','રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ';f=F(42);g=F(42);u=f.getlength(a)+48;v=g.getlength(b)+56;x=cx-(u+v)/2
    d.rounded_rectangle((x,y,x+u+v,y+96),14,fill='white',outline=(205,206,212),width=3);d.rounded_rectangle((x,y,x+u,y+96),14,fill=RED);d.text((x+u/2,y+50),a,font=f,fill='white',anchor='mm');d.text((x+u+v/2,y+50),b,font=g,fill=DK,anchor='mm')
def base(top,ph,bh,py):
    im=Image.new('RGB',(1080,1920),'white');b=Image.open('bgt.png').convert('RGB');s=max(1080/b.width,bh/b.height);b=b.resize((round(b.width*s),round(b.height*s)),Image.LANCZOS);o=(b.width-1080)//2;b=ImageEnhance.Brightness(b.crop((o,0,o+1080,bh))).enhance(1.05)
    im.paste(b,(0,top));p=Image.open(PP).convert('RGBA');p=p.crop(p.getbbox());p=p.resize((int(p.width*ph/p.height),ph),Image.LANCZOS);edge(im,p,1080-p.width+20,py)
    m=Image.new('L',(1080,1920));m.paste(Image.linear_gradient('L').resize((1080,150)),(0,top+bh-150));m.paste(255,(0,top+bh,1080,1920));m.paste(Image.linear_gradient('L').rotate(180).resize((1080,90)),(0,top));im.paste((255,255,255),mask=m);return im
def T(d,x,y,s,z,c,w,an='mm',b=1):
    f=F(z,b)
    while f.getlength(s)>w: f=F(f.size-2,b)
    d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill='white')
im=base(400,790,870,480);logo(im,300,754,200);d=ImageDraw.Draw(im)
T(d,50,280,'ખાપટ',210,RED,680,'lm');T(d,56,412,'તા. ઉના, જિ. ગીર સોમનાથ',54,DK,680,'lm');T(d,540,1290,'માટીનો હિસાબ',150,DK,1000);T(d,540,1480,'કોણ આપશે?',200,RED,1000);desk(d,540,1625)
im.save('2_YouTube_Short_Khapat_Mati_Cover.jpg',quality=94);im.save('3_Instagram_Khapat_Mati_Cover.jpg',quality=94)
im=base(330,690,740,400);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36)
d.rounded_rectangle((50,360,470,440),14,fill=RED);d.text((260,402),'ખાપટ, તા. ઉના',font=F(48),fill='white',anchor='mm')
T(d,540,1130,'માટી ચોરીનો આક્ષેપ!',105,DK,1000);T(d,540,1292,'હિસાબ કોણ આપશે?',140,RED,1000)
for i,s in enumerate(['ખાપટમાં માટીની કથિત ચોરીનો વીડિયો વાયરલ','ખુલ્લેઆમ ખનન થતું હોવાનો આક્ષેપ','લોકમાંગ: તપાસ કરો, યોગ્ય કાર્યવાહી કરો']):
    y=1410+i*72;d.ellipse((60,y-11,82,y+11),fill=RED);T(d,106,y+3,s,48,(75,75,82),910,'lm',0)
desk(d,540,1650);d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save('4_WhatsApp_Plate_Khapat_Mati.jpg',quality=94)
o=Image.new('RGB',(1700,720),'gray')
for i,(n,s) in enumerate((('1_YouTube_Long_Khapat_Mati_Thumbnail.jpg',(870,490)),('2_YouTube_Short_Khapat_Mati_Cover.jpg',(405,720)),('4_WhatsApp_Plate_Khapat_Mati.jpg',(405,720)))): o.paste(Image.open(n).resize(s,Image.LANCZOS),((0,880,1290)[i],0))
o.save('tt.jpg')
