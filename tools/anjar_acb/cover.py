import sys;sys.path.insert(0,'/home/claude/bsv/tools/thumb_white')
from thumb import *
import cv2
NM='Anjar_ACB'
def logo(im,w,x,y):
    l=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');l=l.crop(l.getbbox());l=l.resize((w,int(l.height*w/l.width)),Image.LANCZOS);im.paste(l,(x,y),l)
def edge(im,p,x,y):
    G=Image.new('L',im.size);G.paste(p.getchannel('A'),(x,y));im.paste('white',mask=G.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(2)));im.paste(p,(x,y),p)

def desk2(d,cx,y):
    a,b='અહેવાલ','ભારત સેતુ ન્યૂઝ ડેસ્ક';f=F(38);u=f.getlength(a)+44;v=f.getlength(b)+52;x=cx-(u+v)/2
    d.rounded_rectangle((x,y,x+u+v,y+92),14,fill='white',outline=(205,206,212),width=3);d.rounded_rectangle((x,y,x+u,y+92),14,fill=RED);d.text((x+u/2,y+48),a,font=f,fill='white',anchor='mm');d.text((x+u+v/2,y+48),b,font=f,fill=DK,anchor='mm')
def base(top,bh,ph,py):
    im=Image.new('RGB',(1080,1920),'white');b=Image.open('st2.jpg').convert('RGB');s=max(1080/b.width,bh/b.height);b=b.resize((round(b.width*s),round(b.height*s)),Image.LANCZOS);o=int((b.width-1080)*.6);b=ImageEnhance.Brightness(b.crop((o,0,o+1080,bh))).enhance(1.05)
    im.paste(b,(0,top));p=Image.open('duo.png').convert('RGBA');p=p.crop(p.getbbox());p=p.resize((int(p.width*ph/p.height),ph),Image.LANCZOS);edge(im,p,1080-p.width-10,py)
    m=Image.new('L',(1080,1920));m.paste(Image.linear_gradient('L').resize((1080,110)),(0,top+bh-110));m.paste(255,(0,top+bh,1080,1920));m.paste(Image.linear_gradient('L').rotate(180).resize((1080,90)),(0,top));im.paste((255,255,255),mask=m);return im
def T(d,x,y,s,z,c,w,an='mm',b=1):
    f=F(z,b)
    while f.getlength(s)>w: f=F(f.size-2,b)
    d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill='white')

def tagx(d,cx,y,t='આરોપી (એ.સી.બી. મુજબ)',z=38):
    f=F(z);w=f.getlength(t)+48;d.rounded_rectangle((cx-w/2,y,cx+w/2,y+70),12,fill=RED,outline='white',width=4);d.text((cx,y+37),t,font=f,fill='white',anchor='mm')
white('st2.jpg','duo.png','અંજાર','ખાખીના નામે વેપાર! જિ. કચ્છ',[('માર ન ખાવાનો','dark',130,520),('ભાવ કેટલો?','red',175,720)],'long_th.jpg',h=760,x=800,by=1085,cx=.5)
im=Image.open('long_th.jpg');tagx(ImageDraw.Draw(im),1350,985,z=42);im.resize((1280,720),Image.LANCZOS).save(f'1_YouTube_Long_{NM}_Thumbnail.jpg',quality=93)
im=base(440,840,600,680);logo(im,270,40,460);d=ImageDraw.Draw(im)
T(d,50,280,'અંજાર',190,RED,980,'lm');T(d,56,412,'ખાખીના નામે વેપાર! • કચ્છ',58,DK,980,'lm');tagx(d,700,1190);T(d,540,1365,'માર ન ખાવાનો',135,DK,1000);T(d,540,1525,'ભાવ કેટલો?',180,RED,1000);desk2(d,540,1640)
for p in ('2_YouTube_Short','3_Instagram'): im.save(f'{p}_{NM}_Cover.jpg',quality=94)
im=base(330,720,520,520);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,300,390,30)
d.rounded_rectangle((30,350,560,430),14,fill=RED);d.text((295,392),'અંજાર, જિ. કચ્છ',font=F(44),fill='white',anchor='mm')
tagx(d,720,975);T(d,540,1125,'માર ન ખાવાનો ભાવ',110,DK,1000);T(d,540,1280,'₹25 લાખ?',165,RED,1000)
for i,t in enumerate(['PSIના નામે ₹25 લાખની માંગણી: એ.સી.બી.','30 ડિસેમ્બરે છટકું, બે ખાનગી માણસ ઝડપાયા','PSI સામે આરોપ સાબિત થયો નથી']):
    y=1405+i*74;d.ellipse((50,y-11,72,y+11),fill=RED);T(d,94,y+3,t,44,(75,75,82),950,'lm',0)
desk2(d,540,1650);d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save(f'4_WhatsApp_Plate_{NM}.jpg',quality=94)
