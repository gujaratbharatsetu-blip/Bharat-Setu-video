# thumbnail, covers, WhatsApp plate
import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
import os
P=R+'assets/photos/dahod_icds_tel/'
CUT=R+'assets/people/surabhi_gautam_collector_dahod_cutout.png'
if not os.path.exists(CUT):
    from rembg import remove,new_session
    q=Image.open(R+'assets/people/surabhi_gautam_collector_dahod_portrait.jpg').convert('RGB');r=remove(q,session=new_session('isnet-general-use'));r.crop(r.getbbox()).save(CUT)
white(P+'tins_labels_1.jpg',CUT,'દાહોદ','એ.પી.એમ.સી. યાર્ડ, જિ. દાહોદ',[('આંગણવાડીનું તેલ','dark',110,430),('યાર્ડમાં?','red',180,600),('કલેક્ટર, તપાસ ક્યારે?','red',100,780)],'1_YouTube_Long_Dahod_Tel_Thumbnail.jpg',rep=('કિશોર ડબગર','દાહોદ'),h=900,x=1330,by=1080,cx=.45)
def logo(im,w,x,y):
    l=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');l=l.crop(l.getbbox());l=Image.open(R+'assets/brand/newyear_2027/Final_Logo_ByeBye2026.png').convert('RGBA');l=l.crop(l.getbbox());l=l.resize((w,int(l.height*w/l.width)),Image.LANCZOS)
    G=Image.new('L',im.size);G.paste(l.getchannel('A'),(x,y));im.paste('white',mask=G.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(4)));im.paste(l,(x,y),l)
def T(d,x,y,s,z,c,w,an='mm',b=1):
    f=F(z,b)
    while f.getlength(s)>w: f=F(f.size-2,b)
    d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill='white')
def photo(im,n,y,h,cx=.5):
    q=Image.open(P+n+'.jpg').convert('RGB');s=max(1080/q.width,h/q.height);q=q.resize((round(q.width*s),round(q.height*s)),Image.LANCZOS);o=int((q.width-1080)*cx);q=q.crop((o,(q.height-h)//2,o+1080,(q.height-h)//2+h))
    m=Image.new('L',q.size,255);g=Image.linear_gradient('L').resize((1080,90));m.paste(g,(0,0));m.paste(g.rotate(180),(0,h-90));im.paste(q,(0,y),m)
def cut(im,h,x,by):
    p=Image.open(CUT).convert('RGBA');p=p.resize((int(p.width*h/p.height),h),Image.LANCZOS);G=Image.new('L',im.size);G.paste(p.getchannel('A'),(x,by-h));im.paste('white',mask=G.filter(ImageFilter.MaxFilter(13)));im.paste(p,(x,by-h),p)
im=Image.new('RGB',(1080,1920),'white');photo(im,'tins_labels_1',470,820);cut(im,720,640,1350);logo(im,400,640,180);d=ImageDraw.Draw(im)
T(d,50,270,'દાહોદ',170,RED,560,'lm');T(d,56,400,'એ.પી.એમ.સી. યાર્ડ',52,DK,560,'lm');T(d,540,1440,'આંગણવાડીનું તેલ',120,DK,1000);T(d,540,1620,'યાર્ડમાં?',210,RED,1000);T(d,540,1780,'કલેક્ટર, તપાસ ક્યારે?',80,DK,1000)
im.save('2_YouTube_Short_Dahod_Tel_Cover.jpg',quality=94);im.save('3_Instagram_Dahod_Tel_Cover.jpg',quality=94)
im=Image.new('RGB',(1080,1920),'white');photo(im,'tins_labels_2',340,770);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,430,620,30)
T(d,50,150,'દાહોદ',160,RED,540,'lm');T(d,56,268,'એ.પી.એમ.સી. યાર્ડ',50,DK,540,'lm')
T(d,540,1180,'આંગણવાડીનું તેલ',120,DK,1000);T(d,540,1320,'યાર્ડમાં?',150,RED,1000)
for i,s in enumerate(['રેંકડામાં સિંગતેલના ડબા, ICDS લેબલ સાથે','લેબલ: બીજે વેચવું કે વાપરવું ગુનો','AAPએ કલેક્ટર અને ICDS પાસે તપાસ માગી','હકીકત સત્તાવાર તપાસ પછી જ સ્પષ્ટ થશે']):
    y=1440+i*76;d.ellipse((60,y-11,82,y+11),fill=RED);T(d,106,y+3,s,44,(75,75,82),920,'lm',0)
T(d,540,1752,'અહેવાલ: કિશોર ડબગર, દાહોદ',42,DK,1000)
d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save('4_WhatsApp_Plate_Dahod_Tel.jpg',quality=94)
o=Image.new('RGB',(1700,720),'gray')
for i,(n,s) in enumerate((('1_YouTube_Long_Dahod_Tel_Thumbnail.jpg',(870,490)),('2_YouTube_Short_Dahod_Tel_Cover.jpg',(405,720)),('4_WhatsApp_Plate_Dahod_Tel.jpg',(405,720)))): o.paste(Image.open(n).resize(s,Image.LANCZOS),((0,880,1290)[i],0))
o.save('tt.jpg')
