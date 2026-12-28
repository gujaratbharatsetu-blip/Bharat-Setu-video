import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
import cv2
def fr(p,t): c=cv2.VideoCapture(p);c.set(1,int(t*30));return c.read()[1]
PP='limdi_dukandar_cutout.png'
def up(b,k,al,be): b=cv2.resize(b,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4);b=cv2.convertScaleAbs(b,alpha=al,beta=be);return cv2.addWeighted(b,1.5,cv2.GaussianBlur(b,(0,0),4),-.5,0)
a=fr('vavedan.mp4',15);cv2.imwrite('bgt.png',up(a,2,1.0,0));cv2.imwrite('bg2.png',up(a[60:660],2,.92,-8))
REP=('કિશોર ડબગર','દાહોદ જિલ્લા પત્રકાર');NM='Limdi_Ration_Recharge';TH=f'1_YouTube_Long_{NM}_Thumbnail.jpg'
white('bg2.png',PP,'લીમડી','તા. ગોવિંદ ગુરુ લીમડી, જિ. દાહોદ',[('10 કિલો અનાજ સામે','dark',150,430),('₹350 રિચાર્જ?','red',260,680)],TH,rep=REP,h=835,x=985,by=1090,cx=.75)
src=open('/home/claude/repo/tools/khapat_mati/cover.py').read();exec(src[src.index('def edge('):src.index("im=base(400")].replace('1080-p.width+20','PX').replace('રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ','કિશોર ડબગર, દાહોદ જિલ્લા પત્રકાર').replace('o=(b.width-1080)//2','o=int((b.width-1080)*.1)'))
PX=330;im=base(440,720,800,528);logo(im,280,775,200);d=ImageDraw.Draw(im)
T(d,50,280,'લીમડી',220,RED,690,'lm');T(d,56,410,'તા. ગોવિંદ ગુરુ લીમડી, જિ. દાહોદ',58,DK,690,'lm');T(d,540,1310,'10 કિલો અનાજ સામે',150,DK,1000);T(d,540,1500,'₹350 રિચાર્જ?',230,RED,1000);desk(d,540,1640)
for p in('2_YouTube_Short','3_Instagram'): im.save(f'{p}_{NM}_Cover.jpg',quality=94)
PX=400;im=base(330,600,700,440);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36)
d.rounded_rectangle((40,350,560,430),14,fill=RED);d.text((300,392),'લીમડી, જિ. દાહોદ',font=F(46),fill='white',anchor='mm')
T(d,540,1130,'10 કિલો અનાજ સામે',105,DK,1000);T(d,540,1285,'₹350 રિચાર્જ?',165,RED,1000)
for i,s in enumerate(['લીમડીના સસ્તા અનાજના દુકાનદારોનું આવેદન','31 ડિસેમ્બર સુધીમાં ઉકેલ લાવવાની માંગ','ઉકેલ નહીં તો 1 જાન્યુઆરીથી અસહકાર']):
    y=1410+i*72;d.ellipse((60,y-11,82,y+11),fill=RED);T(d,106,y+3,s,48,(75,75,82),910,'lm',0)
desk(d,540,1650);d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save(f'4_WhatsApp_Plate_{NM}.jpg',quality=94)
o=Image.new('RGB',(1700,720),'gray')
for i,(n,s) in enumerate(((TH,(870,490)),(f'2_YouTube_Short_{NM}_Cover.jpg',(405,720)),(f'4_WhatsApp_Plate_{NM}.jpg',(405,720)))): o.paste(Image.open(n).resize(s,Image.LANCZOS),((0,880,1290)[i],0))
o.save('tt.jpg')
