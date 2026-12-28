import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
import cv2
_s=open('cut.py').read().split("r=[]")[0];exec(_s)
def fr(p,t): c=cv2.VideoCapture(p);c.set(1,int(t*30));return c.read()[1]
f=fr('v166.mp4',float(sys.argv[1]) if len(sys.argv)>1 else 16)[20:478,200:640];f=cv2.resize(f,None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4);q=cut(f)
e=(q[...,3]>60).astype('u1');k,l,st,c=cv2.connectedComponentsWithStats(cv2.erode(e,np.ones((9,9))));j=1+st[1:,4].argmax();m=cv2.dilate((l==j).astype('u1'),np.ones((13,13)));q[...,3]=q[...,3]*m;q[...,:3]=cv2.convertScaleAbs(q[...,:3],alpha=1.12,beta=8)
PP='kirankumar_st_driver_cutout.png';cv2.imwrite(PP,q)
b=fr('v171.mp4',2);b=cv2.resize(b,None,fx=2.6,fy=2.6,interpolation=cv2.INTER_LANCZOS4);cv2.imwrite('bgt.png',cv2.addWeighted(b,1.5,cv2.GaussianBlur(b,(0,0),4),-.5,10))
REP=('ચિરાગ સોલંકી','જેતપુર તાલુકા પત્રકાર');NM='Jetpur_ST_Bus_Akasmat';TH=f'1_YouTube_Long_{NM}_Thumbnail.jpg'
b2=fr('v175.mp4',5)[0:430];b2=cv2.resize(b2,None,fx=2.6,fy=2.6,interpolation=cv2.INTER_LANCZOS4);b2=cv2.convertScaleAbs(b2,alpha=1.12,beta=-32);cv2.imwrite('bg2.png',cv2.addWeighted(b2,1.5,cv2.GaussianBlur(b2,(0,0),4),-.5,0))
white('bg2.png',PP,'જેતપુર','રાજકોટ-સોમનાથ હાઈવે, જિ. રાજકોટ',[('એસ.ટી. બસની','dark',150,425),('બ્રેક ફેલ?','red',260,680)],TH,rep=REP,h=760,x=1290,by=1085,cx=.60)
src=open('/home/claude/repo/tools/khapat_mati/cover.py').read();exec(src[src.index('def edge('):src.index("im=base(400")].replace('1080-p.width+20','PX').replace('રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ','ચિરાગ સોલંકી, જેતપુર તાલુકા પત્રકાર').replace('o=(b.width-1080)//2','o=int((b.width-1080)*.12)'))
PX=470;im=base(440,640,800,560);logo(im,280,775,200);d=ImageDraw.Draw(im)
T(d,50,280,'જેતપુર',220,RED,690,'lm');T(d,56,410,'રાજકોટ-સોમનાથ હાઈવે',58,DK,690,'lm');T(d,540,1310,'એસ.ટી. બસની',160,DK,1000);T(d,540,1500,'બ્રેક ફેલ?',230,RED,1000);desk(d,540,1640)
for p in('2_YouTube_Short','3_Instagram'): im.save(f'{p}_{NM}_Cover.jpg',quality=94)
PX=490;im=base(330,600,700,445);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36)
d.rounded_rectangle((40,350,560,430),14,fill=RED);d.text((300,392),'જેતપુર, જિ. રાજકોટ',font=F(46),fill='white',anchor='mm')
T(d,540,1130,'એસ.ટી. બસ અને ટેમ્પાનો અકસ્માત',105,DK,1000);T(d,540,1285,'બ્રેક ફેલ થઈ?',165,RED,1000)
for i,s in enumerate(['દીવ-રાજકોટ રૂટની બસ, ધવલ સ્કૂલ સામે અકસ્માત','14માંથી 3 મુસાફર અને ડ્રાઈવરને ઈજા, સારવાર હેઠળ','બ્રેક ફેલ થયાનું ડ્રાઈવરનું કથન, પોલીસ તપાસ ચાલુ']):
    y=1410+i*72;d.ellipse((60,y-11,82,y+11),fill=RED);T(d,106,y+3,s,48,(75,75,82),910,'lm',0)
desk(d,540,1650);d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save(f'4_WhatsApp_Plate_{NM}.jpg',quality=94)
o=Image.new('RGB',(1700,720),'gray')
for i,(n,s) in enumerate(((TH,(870,490)),(f'2_YouTube_Short_{NM}_Cover.jpg',(405,720)),(f'4_WhatsApp_Plate_{NM}.jpg',(405,720)))): o.paste(Image.open(n).resize(s,Image.LANCZOS),((0,880,1290)[i],0))
o.save('tt.jpg')
