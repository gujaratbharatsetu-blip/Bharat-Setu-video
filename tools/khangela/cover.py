import sys;sys.path.insert(0,'/home/claude/bsv/tools/thumb_white')
from thumb import *
NM='Khangela'
white('st_bar.jpg','sp.png','દાહોદ','ખંગેલા • ગુજરાત-MP સરહદ',[('૩૧મીએ નાકાબંધી!'.translate(str.maketrans('૦૧૨૩૪૫૬૭૮૯','0123456789')),'dark',120,520),('દારૂ આવશે','red',170,700),('ક્યાંથી?','red',190,880)],f'1_YouTube_Long_{NM}_Thumbnail.jpg',h=900,x=1150,by=1085,cx=.6)
Image.open(f'1_YouTube_Long_{NM}_Thumbnail.jpg').resize((1280,720),Image.LANCZOS).save(f'1_YouTube_Long_{NM}_Thumbnail.jpg',quality=93)

def T(d,x,y,s,z,c,w,an='mm',b=1):
    f=F(z,b)
    while f.getlength(s)>w: f=F(f.size-2,b)
    d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill='white')
def logo(im,w,x,y):
    l=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');l=l.crop(l.getbbox());l=l.resize((w,int(l.height*w/l.width)),Image.LANCZOS);im.paste(l,(x,y),l)
def base(top,bh,ph,py):
    im=Image.new('RGB',(1080,1920),'white');b=Image.open('st_bar.jpg').convert('RGB');s=max(1080/b.width,bh/b.height);b=b.resize((round(b.width*s),round(b.height*s)),Image.LANCZOS);o=int((b.width-1080)*.55);im.paste(b.crop((o,0,o+1080,bh)),(0,top))
    m=Image.new('L',(1080,1920));m.paste(Image.linear_gradient('L').resize((1080,110)),(0,top+bh-110));m.paste(255,(0,top+bh,1080,1920));m.paste(Image.linear_gradient('L').rotate(180).resize((1080,90)),(0,top));im.paste((255,255,255),mask=m)
    p=Image.open('sp.png').convert('RGBA');p=p.resize((int(p.width*ph/p.height),ph),Image.LANCZOS);x=1080-p.width-20;G=Image.new('L',im.size);G.paste(p.getchannel('A'),(x,py));im.paste('white',mask=G.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(2)));im.paste(p,(x,py),p);return im
def desk(d,cx,y):
    a,b='અહેવાલ','ભારત સેતુ ન્યૂઝ ડેસ્ક';f=F(38);u=f.getlength(a)+44;v=f.getlength(b)+52;x=cx-(u+v)/2
    d.rounded_rectangle((x,y,x+u+v,y+92),14,fill='white',outline=(205,206,212),width=3);d.rounded_rectangle((x,y,x+u,y+92),14,fill=RED);d.text((x+u/2,y+48),a,font=f,fill='white',anchor='mm');d.text((x+u+v/2,y+48),b,font=f,fill=DK,anchor='mm')
im=base(440,840,720,560);logo(im,270,40,460);d=ImageDraw.Draw(im)
T(d,50,280,'દાહોદ',190,RED,980,'lm');T(d,56,412,'ખંગેલા • ગુજરાત-MP સરહદ',58,DK,980,'lm');T(d,540,1365,'31મીએ નાકાબંધી!',125,DK,1000);T(d,540,1525,'દારૂ આવશે ક્યાંથી?',140,RED,1000);desk(d,540,1640)
for p in ('2_YouTube_Short','3_Instagram'): im.save(f'{p}_{NM}_Cover.jpg',quality=94)
im=base(330,720,600,440);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,300,390,30)
d.rounded_rectangle((30,350,540,430),14,fill=RED);d.text((285,392),'ખંગેલા, જિ. દાહોદ',font=F(44),fill='white',anchor='mm')
T(d,540,1125,'31મીએ નાકાબંધી!',110,DK,1000);T(d,540,1280,'દારૂ આવશે ક્યાંથી?',125,RED,1000)
for i,t in enumerate(['ખંગેલા ચેકપોસ્ટનો SPના હાથે શુભારંભ','ઑક્ટોબરમાં અહીં 37,632 બોટલ પકડાઈ હતી','કૅમેરા, CCTV ને સઘન ચેકિંગ']):
    y=1405+i*74;d.ellipse((50,y-11,72,y+11),fill=RED);T(d,94,y+3,t,44,(75,75,82),950,'lm',0)
desk(d,540,1650);d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save(f'4_WhatsApp_Plate_{NM}.jpg',quality=94)
