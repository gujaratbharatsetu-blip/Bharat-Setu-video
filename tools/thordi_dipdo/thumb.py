# thumbnail (white style, plain real photo), covers, WhatsApp plate
import jb
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
R=jb.R;RED,DK=(190,14,28),(42,43,51)
F=lambda s,b=1:ImageFont.truetype(R+'tools/fonts/'+('NotoGuj900.ttf' if b else 'Hind700.ttf'),s)
ph=Image.open('t/w2.png').convert('RGB')
def shot(w,h,cx=.45,cy=.4,z=1.0):
    s=max(w/ph.width,h/ph.height)*z;q=ph.resize((round(ph.width*s),round(ph.height*s)),Image.LANCZOS);x=int(min(max(cx*q.width-w/2,0),q.width-w));y=int(min(max(cy*q.height-h/2,0),q.height-h))
    return ImageEnhance.Sharpness(ImageEnhance.Color(q.crop((x,y,x+w,y+h))).enhance(1.12)).enhance(1.7)
def logo(im,w,x,y):
    l=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');l=l.crop(l.getbbox());l=l.resize((w,int(l.height*w/l.width)),Image.LANCZOS)
    G=Image.new('L',im.size);G.paste(l.getchannel('A'),(x,y));im.paste('white',mask=G.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(4)));im.paste(l,(x,y),l)
def T(d,x,y,s,z,c,w,an='mm',b=1):
    f=F(z,b)
    while f.getlength(s)>w: f=F(f.size-2,b)
    d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill='white')
def chip(d,x,y,s,z=56):
    f=F(z);w=f.getlength(s)+56;d.rounded_rectangle((x,y,x+w,y+z*1.8),16,fill=RED);d.text((x+w/2,y+z*.9),s,font=f,fill='white',anchor='mm')
def rep(d,cx,y,z=42):
    a,b,c='અહેવાલ','રજાક નાયા','જિલ્લા પત્રકાર, ગીર સોમનાથ';f,g,h=F(z),F(z+4),F(z-8,0);u=f.getlength(a)+48;v=max(g.getlength(b),h.getlength(c))+56;x=cx-(u+v)/2
    d.rounded_rectangle((x,y,x+u+v,y+128),14,fill='white',outline=(205,206,212),width=3);d.rounded_rectangle((x,y,x+u,y+128),14,fill=RED);d.text((x+u/2,y+66),a,font=f,fill='white',anchor='mm');d.text((x+u+28,y+40),b,font=g,fill=DK,anchor='lm');d.text((x+u+28,y+92),c,font=h,fill=RED,anchor='lm')
im=Image.new('RGB',(1920,1080),'white');m=Image.new('L',(1220,1080),255);m.paste(Image.linear_gradient('L').rotate(90).resize((220,1080)),(0,0));im.paste(shot(1220,1080,.42,.4,1.05),(700,0),m)
logo(im,300,1590,24);d=ImageDraw.Draw(im)
T(d,50,130,'થોરડી',200,RED,780,'lm');T(d,54,272,'તા. ગીર ગઢડા, જિ. ગીર સોમનાથ',54,DK,760,'lm');T(d,50,430,'90 વર્ષનાં માજી પર',96,DK,780,'lm');T(d,50,605,'દીપડો',170,RED,780,'lm');T(d,50,780,'ત્રાટક્યો!',170,RED,780,'lm')
rep(d,385,905);im.save('1_YouTube_Long_Thordi_Dipdo_Thumbnail.jpg',quality=94)
def band(w,h,top,H):
    im=Image.new('RGB',(w,H),'white');p=shot(w,h,.4,.45);m=Image.new('L',p.size,255);g=Image.linear_gradient('L').resize((w,90));m.paste(g,(0,0));m.paste(g.rotate(180),(0,h-90));im.paste(p,(0,top),m);return im
im=band(1080,860,450,1920);logo(im,300,754,200);d=ImageDraw.Draw(im)
T(d,50,285,'થોરડી',190,RED,680,'lm');T(d,56,418,'તા. ગીર ગઢડા, જિ. ગીર સોમનાથ',48,DK,680,'lm');T(d,540,1375,'ઓસરીમાં',140,DK,1000);T(d,540,1545,'દીપડો!',220,RED,1000);rep(d,540,1670)
im.save('2_YouTube_Short_Thordi_Dipdo_Cover.jpg',quality=94);im.save('3_Instagram_Thordi_Dipdo_Cover.jpg',quality=94)
im=band(1080,700,330,1920);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36);chip(d,50,350,'થોરડી, તા. ગીર ગઢડા',48)
T(d,540,1130,'દીપડાનો હુમલો!',130,RED,1000);T(d,540,1272,'હુમલા પછી પાંજરું?',100,DK,1000)
for i,s in enumerate(['ઓસરીમાં સૂતેલાં 90 વર્ષનાં અજબાઈબેનને ઈજા','108 થી ગીર ગઢડા હોસ્પિટલ, હવે ભયમુક્ત','અહેવાલ મુજબ એક અઠવાડિયામાં ત્રીજો હુમલો','વન વિભાગે પાંજરું ગોઠવ્યું']):
    y=1385+i*72;d.ellipse((60,y-11,82,y+11),fill=RED);T(d,106,y+3,s,46,(75,75,82),910,'lm',0)
rep(d,540,1660);d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save('4_WhatsApp_Plate_Thordi_Dipdo.jpg',quality=94)
o=Image.new('RGB',(1700,720),'gray')
for i,(n,s) in enumerate((('1_YouTube_Long_Thordi_Dipdo_Thumbnail.jpg',(870,490)),('2_YouTube_Short_Thordi_Dipdo_Cover.jpg',(405,720)),('4_WhatsApp_Plate_Thordi_Dipdo.jpg',(405,720)))): o.paste(Image.open(n).resize(s,Image.LANCZOS),((0,880,1290)[i],0))
o.save('tt.jpg')
