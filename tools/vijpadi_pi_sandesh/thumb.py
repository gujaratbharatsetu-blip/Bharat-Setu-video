# Vijpadi PI message: thumbnail (white style), Short/Instagram cover, WhatsApp plate
import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
import cv2
r=cv2.imread('trio.png',-1);r=r[:800];cv2.imwrite('trio_top.png',r);PP='trio_top.png'
f=cv2.imread('f46.png')[150:520];f=cv2.resize(f,None,fx=4,fy=4,interpolation=cv2.INTER_LANCZOS4);cv2.imwrite('bgt.png',cv2.addWeighted(f,1.45,cv2.GaussianBlur(f,(0,0),4),-.45,6))
NM='Vijpadi_PI_Sandesh';TH=f'1_YouTube_Long_{NM}_Thumbnail.jpg';REP='રસીદ સુમરા, અમરેલી જિલ્લા પત્રકાર'
white('bgt.png',PP,'વીજપડી','તા. સાવરકુંડલા, જિ. અમરેલી',[('રસ્તા પર','dark',150,415),("'કાયદાનો પાઠ'!",'red',190,590),('DGPનો હુકમ શું કહે છે?','dark',104,775)],TH,rep=('રસીદ સુમરા','અમરેલી જિલ્લા પત્રકાર'),h=860,x=930,by=1085,cx=.5)
src=open('/home/claude/repo/tools/khapat_mati/cover.py').read();exec(src[src.index('def edge('):src.index("im=base(400")].replace("1080-p.width+20","PX").replace('રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ',REP))
PX=250;im=base(440,700,760,540);logo(im,300,754,200);d=ImageDraw.Draw(im)
T(d,50,280,'વીજપડી',200,RED,680,'lm');T(d,56,412,'તા. સાવરકુંડલા, જિ. અમરેલી',52,DK,680,'lm');T(d,540,1310,"રસ્તા પર 'કાયદાનો પાઠ'!",130,DK,1000);T(d,540,1490,'DGPનો હુકમ શું?',200,RED,1000);desk(d,540,1625)
for p in('2_YouTube_Short','3_Instagram'): im.save(f'{p}_{NM}_Cover.jpg',quality=94)
PX=280;im=base(330,630,640,390);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36)
d.rounded_rectangle((30,350,590,430),14,fill=RED);d.text((310,392),'વીજપડી, જિ. અમરેલી',font=F(46),fill='white',anchor='mm')
T(d,540,1130,"રસ્તા પર 'કાયદાનો પાઠ'!",112,DK,1000);T(d,540,1290,'DGPનો હુકમ શું કહે છે?',130,RED,1000)
for i,s in enumerate(['રી-કન્સ્ટ્રક્શનમાં પી.આઈ. ચૌધરીનો વીડિયો વાયરલ','DGPના પરિપત્રમાં જાહેરમાં ફેરવવાની મનાઈ','સવાલ: પરિપત્રના ભંગની તપાસ થશે?']):
    y=1410+i*72;d.ellipse((60,y-11,82,y+11),fill=RED);T(d,106,y+3,s,48,(75,75,82),910,'lm',0)
desk(d,540,1650);d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save(f'4_WhatsApp_Plate_{NM}.jpg',quality=94)
o=Image.new('RGB',(1700,720),'gray')
for i,(n,s) in enumerate(((TH,(870,490)),(f'2_YouTube_Short_{NM}_Cover.jpg',(405,720)),(f'4_WhatsApp_Plate_{NM}.jpg',(405,720)))): o.paste(Image.open(n).resize(s,Image.LANCZOS),((0,880,1290)[i],0))
o.save('tt.jpg')
