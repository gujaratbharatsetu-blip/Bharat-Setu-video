import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
import cv2
PP=R+'assets/people/jesawada_accused_kalidas_haldar_cutout.png'
c=cv2.VideoCapture('vcl.mp4');c.set(1,153);f=c.read()[1];f=f[90:560];f=cv2.resize(f,None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4);cv2.imwrite('bgt.png',cv2.addWeighted(f,1.45,cv2.GaussianBlur(f,(0,0),4),-.45,6))
NM='Jesawada_Bogus_Doctor';TH=f'1_YouTube_Long_{NM}_Thumbnail.jpg'
white('bgt.png',PP,'જેસાવાડા','તા. ગરબાડા, જિ. દાહોદ',[('ડિગ્રી વગરનો','dark',150,415),('ડોક્ટર?','red',230,590),('પકડાયો! દંડ કેટલો?','dark',110,775)],TH,rep=('કિશોર ડબગર','દાહોદ જિલ્લા પત્રકાર'),h=800,x=1020,by=1085,cx=.3)
src=open('/home/claude/repo/tools/khapat_mati/cover.py').read();exec(src[src.index('def edge('):src.index("im=base(400")].replace("1080-p.width+20","PX").replace('રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ','કિશોર ડબગર, દાહોદ જિલ્લા પત્રકાર'))
PX=440;im=base(440,700,760,540);logo(im,300,754,200);d=ImageDraw.Draw(im)
T(d,50,280,'જેસાવાડા',200,RED,680,'lm');T(d,56,412,'તા. ગરબાડા, જિ. દાહોદ',56,DK,680,'lm');T(d,540,1310,'ડિગ્રી વગરનો ડોક્ટર?',130,DK,1000);T(d,540,1490,'દંડ કેટલો?',220,RED,1000);desk(d,540,1625)
for p in('2_YouTube_Short','3_Instagram'): im.save(f'{p}_{NM}_Cover.jpg',quality=94)
PX=440;im=base(330,630,640,390);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36)
d.rounded_rectangle((30,350,590,430),14,fill=RED);d.text((310,392),'જેસાવાડા, જિ. દાહોદ',font=F(46),fill='white',anchor='mm')
T(d,540,1130,'ડિગ્રી વગર દવાખાનું!',112,DK,1000);T(d,540,1290,'એસ.ઓ.જી.એ ઝડપ્યો',130,RED,1000)
for i,s in enumerate(['₹9,776ની દવાઓ અને સાધનો કબજે','કાલીદાસ હલદર સામે ગુનો નોંધાયો','મેડિકલ એક્ટમાં પહેલા ગુને દંડ કેટલો? જુઓ વિડિયો']):
    y=1410+i*72;d.ellipse((60,y-11,82,y+11),fill=RED);T(d,106,y+3,s,48,(75,75,82),910,'lm',0)
desk(d,540,1650);d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save(f'4_WhatsApp_Plate_{NM}.jpg',quality=94)
o=Image.new('RGB',(1700,720),'gray')
for i,(n,s) in enumerate(((TH,(870,490)),(f'2_YouTube_Short_{NM}_Cover.jpg',(405,720)),(f'4_WhatsApp_Plate_{NM}.jpg',(405,720)))): o.paste(Image.open(n).resize(s,Image.LANCZOS),((0,880,1290)[i],0))
o.save('tt.jpg')
