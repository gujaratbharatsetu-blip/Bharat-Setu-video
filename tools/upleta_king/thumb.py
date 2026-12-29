# Upleta KING protest: thumbnail (white style), Short/Instagram cover, WhatsApp plate
import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
import cv2
c=cv2.imread('ramesh_cut.png',-1);a=c[...,3];ff=cv2.copyMakeBorder(a,8,0,8,8,cv2.BORDER_CONSTANT,value=0);m=np.zeros((ff.shape[0]+2,ff.shape[1]+2),np.uint8);cv2.floodFill(ff,m,(0,0),255);c[...,3]=a|cv2.bitwise_not(ff)[8:,8:-8];cv2.imwrite('ramesh_cutout.png',c);PP='ramesh_cutout.png'
f=next(iter([cv2.VideoCapture('crowd3.mp4')])) ;f.set(0,1500);_,f=f.read();f=cv2.resize(f,None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4);cv2.imwrite('bgt.png',cv2.addWeighted(f,1.45,cv2.GaussianBlur(f,(0,0),4),-.45,6))
NM='Upleta_King';TH=f'1_YouTube_Long_{NM}_Thumbnail.jpg';REP='નયનભાઈ રાવરાણી, રાજકોટ જિલ્લા રિપોર્ટર'
white('bgt.png',PP,'ઉપલેટા','તા. ઉપલેટા, જિ. રાજકોટ',[('‘કિંગ’ સામે','dark',150,415),('રસ્તા પર વિરોધ!','red',190,590),('સેન્સરની કાતર અડધી કેમ?','dark',104,775)],TH,rep=('નયનભાઈ રાવરાણી','રાજકોટ જિલ્લા રિપોર્ટર'),h=900,x=960,by=1085,cx=.5)
src=open('/home/claude/repo/tools/khapat_mati/cover.py').read();exec(src[src.index('def edge('):src.index("im=base(400")].replace("1080-p.width+20","PX").replace('રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ',REP))
PX=230;im=base(440,720,760,520);logo(im,300,754,200);d=ImageDraw.Draw(im)
T(d,50,280,'ઉપલેટા',200,RED,680,'lm');T(d,56,412,'તા. ઉપલેટા, જિ. રાજકોટ',52,DK,680,'lm');T(d,540,1310,'‘કિંગ’ સામે રસ્તા પર વિરોધ',130,DK,1000);T(d,540,1490,'કાતર અડધી કેમ?',200,RED,1000);desk(d,540,1625)
for p in('2_YouTube_Short','3_Instagram'): im.save(f'{p}_{NM}_Cover.jpg',quality=94)
PX=250;im=base(330,650,640,370);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36)
d.rounded_rectangle((30,350,590,430),14,fill=RED);d.text((310,392),'ઉપલેટા, જિ. રાજકોટ',font=F(46),fill='white',anchor='mm')
T(d,540,1130,'‘કિંગ’ સામે ઉપલેટામાં વિરોધ',112,DK,1000);T(d,540,1290,'ગાંધી ચોક ગુંજ્યો!',150,RED,1000)
for i,s in enumerate(['વિ.હિ.પ., બજરંગ દળ અને સમસ્ત હિન્દુ સમાજનો વિરોધ','માંગ: ફિલ્મ પર પ્રતિબંધ, કાયદેસર કાર્યવાહી','ફિલ્મની ટીમ: “વિવાદિત દૃશ્ય કાઢી નાખ્યું”']):
    y=1410+i*72;d.ellipse((60,y-11,82,y+11),fill=RED);T(d,106,y+3,s,48,(75,75,82),910,'lm',0)
desk(d,540,1650);d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save(f'4_WhatsApp_Plate_{NM}.jpg',quality=94)
o=Image.new('RGB',(1700,720),'gray')
for i,(n,s) in enumerate(((TH,(870,490)),(f'2_YouTube_Short_{NM}_Cover.jpg',(405,720)),(f'4_WhatsApp_Plate_{NM}.jpg',(405,720)))): o.paste(Image.open(n).resize(s,Image.LANCZOS),((0,880,1290)[i],0))
o.save('tt.jpg')
