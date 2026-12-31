import sys;sys.path.insert(0,'/home/claude/bsv/tools/thumb_white')
from thumb import *
NM='Sanjeli_Board';KC=R+'assets/people/ramesh_katara_cutout.png'
Image.open('p1.jpg').crop((200,760,1200,1590)).save('tbg.jpg',quality=95)
def tag(d,cx,y,t='રમેશભાઈ કટારા, રાજ્યમંત્રી • ધારાસભ્ય ફતેપુરા',z=34):
    f=F(z);w=f.getlength(t)+48;d.rounded_rectangle((cx-w/2,y,cx+w/2,y+70),12,fill=RED,outline='white',width=4);d.text((cx,y+37),t,font=f,fill='white',anchor='mm')
white('tbg.jpg',KC,'સંજેલી','તા. સંજેલી, જિ. દાહોદ',[('નેનકી જવું છે?','dark',150,520),('ડાબે તો ખેતર!','red',180,730)],'long_th.jpg',h=840,x=1215,by=1080,cx=.5)
im=Image.open('long_th.jpg');tag(ImageDraw.Draw(im),1500,985);im.resize((1280,720),Image.LANCZOS).save(f'1_YouTube_Long_{NM}_Thumbnail.jpg',quality=93)

def logo(im,w,x,y):
    l=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');l=l.crop(l.getbbox());l=l.resize((w,int(l.height*w/l.width)),Image.LANCZOS);im.paste(l,(x,y),l)
def edge(im,p,x,y):
    G=Image.new('L',im.size);G.paste(p.getchannel('A'),(x,y));im.paste('white',mask=G.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(2)));im.paste(p,(x,y),p)
def desk(d,cx,y):
    a,b='અહેવાલ','ભારત સેતુ ન્યુઝ ડેસ્ક';f=F(38);u=f.getlength(a)+44;v=f.getlength(b)+52;x=cx-(u+v)/2
    d.rounded_rectangle((x,y,x+u+v,y+92),14,fill='white',outline=(205,206,212),width=3);d.rounded_rectangle((x,y,x+u,y+92),14,fill=RED);d.text((x+u/2,y+48),a,font=f,fill='white',anchor='mm');d.text((x+u+v/2,y+48),b,font=f,fill=DK,anchor='mm')
def base(top,bh,ph,py,cx):
    im=Image.new('RGB',(1080,1920),'white');b=Image.open('p2.jpg').convert('RGB').crop((0,500,1200,1560));s=max(1080/b.width,bh/b.height);b=b.resize((round(b.width*s),round(b.height*s)),Image.LANCZOS);o=int((b.width-1080)*cx);b=ImageEnhance.Brightness(b.crop((o,0,o+1080,bh))).enhance(1.05)
    im.paste(b,(0,top));p=Image.open(KC).convert('RGBA');p=p.crop(p.getbbox());p=p.resize((int(p.width*ph/p.height),ph),Image.LANCZOS);edge(im,p,1080-p.width+20,py)
    m=Image.new('L',(1080,1920));m.paste(Image.linear_gradient('L').resize((1080,110)),(0,top+bh-110));m.paste(255,(0,top+bh,1080,1920));m.paste(Image.linear_gradient('L').rotate(180).resize((1080,90)),(0,top));im.paste((255,255,255),mask=m);return im
def T(d,x,y,s,z,c,w,an='mm',b=1):
    f=F(z,b)
    while f.getlength(s)>w: f=F(f.size-2,b)
    d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill='white')
im=base(440,840,560,720,0);logo(im,270,40,460);d=ImageDraw.Draw(im)
T(d,50,280,'સંજેલી',190,RED,980,'lm');T(d,56,412,'તા. સંજેલી, જિ. દાહોદ',58,DK,980,'lm');tag(d,720,1195,'રમેશભાઈ કટારા, રાજ્યમંત્રી',38)
T(d,540,1350,'નેનકી જવું છે?',140,DK,1000);T(d,540,1510,'ડાબે તો ખેતર!',175,RED,1000);desk(d,540,1625)
for p in ('2_YouTube_Short','3_Instagram'): im.save(f'{p}_{NM}_Cover.jpg',quality=94)
im=base(330,720,480,570,0);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,300,390,30)
d.rounded_rectangle((30,350,640,430),14,fill=RED);d.text((335,392),'સંજેલી, જિ. દાહોદ',font=F(44),fill='white',anchor='mm')
tag(d,740,975,'રમેશભાઈ કટારા, રાજ્યમંત્રી',38);T(d,540,1125,'બોર્ડ લાગ્યું, રસ્તો ગાયબ!',110,DK,1000);T(d,540,1285,'ડાબે વળીને ક્યાં જવું?',130,RED,1000)
for i,t in enumerate(['કોટા પંચાયત સામે નવું દિશા સૂચક બોર્ડ','અહેવાલ મુજબ સાચો રસ્તો આશરે 1 કિ.મી. દૂર','લોકોની માંગ: બોર્ડ સાચા વળાંક પર લગાવો']):
    y=1405+i*74;d.ellipse((50,y-11,72,y+11),fill=RED);T(d,94,y+3,t,44,(75,75,82),950,'lm',0)
desk(d,540,1650);d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save(f'4_WhatsApp_Plate_{NM}.jpg',quality=94)
