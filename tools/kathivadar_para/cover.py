import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
N='Kathivadar_Para'
white('cctv.png','face_cut.png','કથીવદર પરા','તા. રાજુલા, જિ. અમરેલી',[('વંડી વિવાદમાં','dark',120,450),('મા-દીકરા પર હુમલો!','red',150,610),('આક્ષેપ: પોલીસ','dark',110,780),('કોની સાથે?','red',140,930)],f'1_YouTube_Long_{N}_Thumbnail.jpg',h=1000,x=1000,by=1080)
def logo(im,w,x,y):
    l=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');l=l.crop(l.getbbox());l=l.resize((w,int(l.height*w/l.width)),Image.LANCZOS);im.paste(l,(x,y),l)
def T(d,x,y,s,z,c,w=1000,an='mm',b=1):
    f=F(z,b)
    while f.getlength(s)>w: f=F(f.size-2,b)
    d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill='white')
def base(top,ph,bh,py):
    im=Image.new('RGB',(1080,1920),'white');b=Image.open('cctv.png').convert('RGB');s=max(1080/b.width,bh/b.height);b=b.resize((round(b.width*s),round(b.height*s)),Image.LANCZOS);o=(b.width-1080)//2;im.paste(b.crop((o,0,o+1080,bh)),(0,top))
    p=Image.open('face_cut.png').convert('RGBA');p=p.crop(p.getbbox());p=p.resize((int(p.width*ph/p.height),ph),Image.LANCZOS);x=1080-p.width+10
    G=Image.new('L',im.size);G.paste(p.getchannel('A'),(x,py));im.paste('white',mask=G.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(2)));im.paste(p,(x,py),p)
    m=Image.new('L',(1080,1920));m.paste(Image.linear_gradient('L').resize((1080,150)),(0,top+bh-150));m.paste(255,(0,top+bh,1080,1920));m.paste(Image.linear_gradient('L').rotate(180).resize((1080,90)),(0,top));im.paste((255,255,255),mask=m);return im
im=base(440,860,850,520);logo(im,270,40,500);d=ImageDraw.Draw(im)
T(d,50,280,'કથીવદર પરા',170,RED,980,'lm');T(d,56,412,'તા. રાજુલા, જિ. અમરેલી',54,DK,980,'lm');T(d,540,1360,'વંડી વિવાદમાં હુમલો!',110,DK);T(d,540,1520,'પોલીસ કોની સાથે?',150,RED);T(d,540,1660,'પીડિત પરિવારનો આક્ષેપ',60,DK)
for p in ('2_YouTube_Short','3_Instagram'): im.save(f'{p}_{N}_Cover.jpg',quality=94)
im=base(330,780,780,350);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36)
d.rounded_rectangle((30,360,720,440),14,fill=RED);d.text((375,402),'કથીવદર પરા, તા. રાજુલા',font=F(46),fill='white',anchor='mm')
T(d,540,1170,'વંડી વિવાદમાં યુવક-માતા પર હુમલો',80,DK);T(d,540,1310,'પોલીસ કોની સાથે?',140,RED)
for i,t in enumerate(['પાંચ શખ્સો સામે હુમલાનો આક્ષેપ','પોલીસ આરોપીઓને છાવરે છે: પીડિત','એસ.પી. પાસે ન્યાયની માંગ']):
    y=1430+i*76;d.ellipse((60,y-11,82,y+11),fill=RED);T(d,106,y+3,t,50,(75,75,82),910,'lm',0)
T(d,540,1700,'આરોપ સાબિત થયા નથી; સામા પક્ષનો જવાબ બાકી',36,(75,75,82),1000,'mm',0)
d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save(f'4_WhatsApp_Plate_{N}.jpg',quality=94)
