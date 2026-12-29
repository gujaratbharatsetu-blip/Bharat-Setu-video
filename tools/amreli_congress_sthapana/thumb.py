import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
import cv2
PP=R+'assets/people/amreli_congress_nara_karyakar_cutout.png'
f=cv2.imread('p4.jpg')[180:1179,380:1690];cv2.imwrite('bgt.png',cv2.addWeighted(f,1.4,cv2.GaussianBlur(f,(0,0),4),-.4,6))
NM='Amreli_Congress_Khurshi';TH=f'1_YouTube_Long_{NM}_Thumbnail.jpg'
EM=ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf",109)
def emo(ch,z):
    i=Image.new('RGBA',(150,150));ImageDraw.Draw(i).text((75,75),ch,font=EM,embedded_color=True,anchor='mm');i=i.crop(i.getbbox());return i.resize((int(i.width*z/i.height),z),Image.LANCZOS)
white('bgt.png',PP,'અમરેલી','તા. અમરેલી, જિ. અમરેલી',[('કોંગ્રેસની','dark',150,415),('ખુરશી ક્યાં ગઈ?','red',220,585),('ઓફિસમાં તો થપ્પી!','dark',120,775)],TH,rep=('ભારત સેતુ ન્યુઝ ડેસ્ક','અમરેલી'),h=930,x=960,by=1085,cx=.5)
src=open('/home/claude/repo/tools/khapat_mati/cover.py').read();exec(src[src.index('def edge('):src.index("im=base(400")].replace("1080-p.width+20","PX").replace('રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ','ભારત સેતુ ન્યુઝ ડેસ્ક, અમરેલી'))
PX=190;im=base(440,800,760,440);logo(im,300,754,200);d=ImageDraw.Draw(im)
T(d,50,280,'અમરેલી',210,RED,680,'lm');T(d,56,412,'તા. અમરેલી, જિ. અમરેલી',58,DK,680,'lm');T(d,540,1310,'કોંગ્રેસની',170,DK,1000);T(d,540,1505,'ખુરશી ક્યાં ગઈ?',215,RED,1000);desk(d,540,1625)
for p in('2_YouTube_Short','3_Instagram'): im.save(f'{p}_{NM}_Cover.jpg',quality=94)
PX=300;im=base(330,640,640,365);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36)
d.rounded_rectangle((30,350,520,430),14,fill=RED);d.text((275,392),'અમરેલી',font=F(46),fill='white',anchor='mm')
T(d,540,1130,'કોંગ્રેસનો 142મો સ્થાપના દિવસ',112,DK,1000);T(d,540,1290,'જોશ ઓફિસ સુધી કે ગામડાં સુધી?',130,RED,1000)
for i,s in enumerate(['અમરેલી કોંગ્રેસ કાર્યાલયમાં ધ્વજવંદન, નારા','2017માં જિલ્લાની 5માંથી 5, 2022માં 0','સરકારને પણ સવાલ: ખેડૂતોના કેટલા પ્રશ્ન ઉકેલાયા?']):
    y=1410+i*72;d.ellipse((60,y-11,82,y+11),fill=RED);T(d,106,y+3,s,48,(75,75,82),910,'lm',0)
desk(d,540,1650);d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save(f'4_WhatsApp_Plate_{NM}.jpg',quality=94)
o=Image.new('RGB',(1700,720),'gray')
for i,(n,s) in enumerate(((TH,(870,490)),(f'2_YouTube_Short_{NM}_Cover.jpg',(405,720)),(f'4_WhatsApp_Plate_{NM}.jpg',(405,720)))): o.paste(Image.open(n).resize(s,Image.LANCZOS),((0,880,1290)[i],0))
o.save('tt.jpg')
