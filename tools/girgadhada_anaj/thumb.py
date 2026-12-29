# Gir Gadhada ration short-weight complaint: YouTube thumbnail (white style), 9:16 cover, WhatsApp plate
import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
import cv2
PP='man_cutout.png'
f=cv2.imread('shopf.png');f=cv2.resize(f,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4);cv2.imwrite('bgt.png',cv2.addWeighted(f,1.4,cv2.GaussianBlur(f,(0,0),4),-.4,4))
NM='GirGadhada_Anaj';TH=f'1_YouTube_Long_{NM}_Thumbnail.jpg';DS='રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ'
white('bgt.png',PP,'ગીર ગઢડા','જિ. ગીર સોમનાથ | સસ્તા અનાજની ફરિયાદ',[('SMSમાં 25 કિલો','dark',150,430),('હાથમાં 20!','red',230,610),('5 કિલો અનાજ ગયું ક્યાં?','dark',84,790)],TH,rep=('રજાક નાયા','જિલ્લા પત્રકાર, ગીર સોમનાથ'),h=900,x=1000,by=1100,cx=.6)
src=open('/home/claude/repo/tools/khapat_mati/cover.py').read();exec(src[src.index('def edge('):src.index("im=base(400")].replace("1080-p.width+20","PX"))
PX=420;im=base(440,760,760,480);logo(im,300,754,200);d=ImageDraw.Draw(im)
T(d,50,280,'ગીર ગઢડા',190,RED,680,'lm');T(d,56,412,'સસ્તા અનાજની ફરિયાદ',56,DK,680,'lm');T(d,540,1310,'SMSમાં 25, થેલામાં 20!',118,DK,1000);T(d,540,1490,'5 કિલો ક્યાં?',200,RED,1000);desk(d,540,1625)
for p in('2_YouTube_Short','3_Instagram'): im.save(f'{p}_{NM}_Cover.jpg',quality=94)
PX=470;im=base(330,640,640,350);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36)
d.rounded_rectangle((30,350,640,430),14,fill=RED);d.text((335,392),'ગીર ગઢડા, જિ. ગીર સોમનાથ',font=F(44),fill='white',anchor='mm')
T(d,540,1130,'SMSમાં 25, હાથમાં 20!',112,DK,1000);T(d,540,1290,'5 કિલો ક્યાં ગયા?',160,RED,1000)
for i,s in enumerate(['વૃદ્ધ માતાને 25ને બદલે 20 કિલો અનાજ મળ્યાની ફરિયાદ','માંગ: સ્ટોક, રજિસ્ટર, ઈ-પોસ અને વજનકાંટાની તપાસ','આક્ષેપની સત્તાવાર તપાસ હજુ બાકી']):
    y=1410+i*72;d.ellipse((60,y-11,82,y+11),fill=RED);T(d,106,y+3,s,48,(75,75,82),910,'lm',0)
desk(d,540,1650);d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save(f'4_WhatsApp_Plate_{NM}.jpg',quality=94)
o=Image.new('RGB',(1700,720),'gray')
for i,(n,s) in enumerate(((TH,(870,490)),(f'2_YouTube_Short_{NM}_Cover.jpg',(405,720)),(f'4_WhatsApp_Plate_{NM}.jpg',(405,720)))): o.paste(Image.open(n).resize(s,Image.LANCZOS),((0,880,1290)[i],0))
o.save('tt.jpg')
