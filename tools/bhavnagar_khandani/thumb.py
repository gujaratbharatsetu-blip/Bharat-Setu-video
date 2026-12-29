import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
import cv2
# round portrait of the injured man from his own statement clip (frame turned upright)
q=Image.open('f68_4.png').convert('RGB');q=q.resize((q.width*2,q.height*2),Image.LANCZOS).rotate(58,Image.BICUBIC,expand=True);cx,cy,r=1372,1150,525;q=q.crop((cx-r,cy-r,cx+r,cy+r));q=ImageEnhance.Brightness(q).enhance(1.06)
m=Image.new('L',q.size);ImageDraw.Draw(m).ellipse((0,0,2*r-1,2*r-1),fill=255);p=Image.new('RGBA',(2*r+60,2*r+60));ImageDraw.Draw(p).ellipse((0,0,2*r+59,2*r+59),fill=RED);p.paste(q,(30,30),m);p.save('p_jigar.png');PP='p_jigar.png'
f=cv2.imread('f69.png');f=cv2.resize(f,None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4);cv2.imwrite('bgt.png',cv2.addWeighted(f,1.45,cv2.GaussianBlur(f,(0,0),4),-.45,6))
NM='Bhavnagar_Khandani';TH=f'1_YouTube_Long_{NM}_Thumbnail.jpg';DS='ભારત સેતુ ન્યુઝ ડેસ્ક, ભાવનગર'
white('bgt.png',PP,'ભાવનગર','કાળીયાબીડ વિસ્તાર',[('ઓફિસમાં ઘૂસીને','dark',150,415),('છરી!','red',240,590),('કાયદો ભાડે ગયો?','dark',112,775)],TH,rep=('ભારત સેતુ ન્યુઝ ડેસ્ક','ભાવનગર'),h=620,x=1040,by=1010,cx=.75)
src=open('/home/claude/repo/tools/khapat_mati/cover.py').read();exec(src[src.index('def edge('):src.index("im=base(400")].replace("1080-p.width+20","PX").replace('રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ',DS))
PX=470;im=base(440,560,760,600);logo(im,300,754,200);d=ImageDraw.Draw(im)
T(d,50,280,'ભાવનગર',200,RED,680,'lm');T(d,56,412,'કાળીયાબીડ વિસ્તાર',56,DK,680,'lm');T(d,540,1310,'ઓફિસમાં ઘૂસીને છરી!',130,DK,1000);T(d,540,1490,'કાયદો ભાડે ગયો?',220,RED,1000);desk(d,540,1625)
for p in('2_YouTube_Short','3_Instagram'): im.save(f'{p}_{NM}_Cover.jpg',quality=94)
PX=520;im=base(330,500,640,470);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36)
d.rounded_rectangle((30,350,640,430),14,fill=RED);d.text((335,392),'ભાવનગર, કાળીયાબીડ',font=F(46),fill='white',anchor='mm')
T(d,540,1130,'ગાડી પાછી માંગી તો',112,DK,1000);T(d,540,1290,'છરીના ઘા!',150,RED,1000)
for i,s in enumerate(['ભાડે આપેલી ગાડી 20% વ્યાજે ગીરવે મુકાયાનો આરોપ','₹2 લાખની ખંડણી માંગી ઓફિસમાં હુમલાનો આરોપ','ઈજાગ્રસ્ત જીગરભાઈ હોસ્પિટલમાં સારવાર હેઠળ']):
    y=1410+i*72;d.ellipse((60,y-11,82,y+11),fill=RED);T(d,106,y+3,s,48,(75,75,82),910,'lm',0)
desk(d,540,1650);d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save(f'4_WhatsApp_Plate_{NM}.jpg',quality=94)
o=Image.new('RGB',(1700,720),'gray')
for i,(n,s) in enumerate(((TH,(870,490)),(f'2_YouTube_Short_{NM}_Cover.jpg',(405,720)),(f'4_WhatsApp_Plate_{NM}.jpg',(405,720)))): o.paste(Image.open(n).resize(s,Image.LANCZOS),((0,880,1290)[i],0))
o.save('tt.jpg')
