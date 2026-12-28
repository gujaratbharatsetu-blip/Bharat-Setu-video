import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
import cv2
q=cv2.imread('c14.3.png',-1);n,l,s,_=cv2.connectedComponentsWithStats((q[...,3]>60).astype(np.uint8));k=1+s[1:,4].argmax();q[...,3][l!=k]=0
c=q[...,:3];c=cv2.convertScaleAbs(cv2.addWeighted(c,1.4,cv2.GaussianBlur(c,(0,0),4),-.4,0),alpha=1.25,beta=12);q[...,:3]=c;y,x=np.where(q[...,3]>0);q=q[y.min():y.max(),x.min():x.max()];cv2.imwrite('hose_cutout.png',q)
a=cv2.imread('ph.jpg');cv2.imwrite('bgl.png',a[130:930,70:1033]);cv2.imwrite('bgt.png',cv2.convertScaleAbs(a[60:960,60:1160],alpha=1.08,beta=6))
white('bgl.png','hose_cutout.png','નંદગામ','તા. ભચાઉ, જિ. કચ્છ',[('પંપ બંધ...','dark',170,440),('આગ ચાલુ!','red',240,650)],'1_YouTube_Long_Bhachau_Truck_Aag_Thumbnail.jpg',('એન. વિશ્વકર્મા','કચ્છ જિલ્લા પત્રકાર'),h=690,x=850,by=1085)
src=open('/home/claude/repo/tools/anjar_king/cover.py').read();exec(src[src.index('def edge('):src.index("im=base(470")].replace("(1080-p.width)//2+30","PX").replace("PP","'hose_cutout.png'"))
PX=20;im=base(440,620,830,650);logo(im,300,754,200);d=ImageDraw.Draw(im)
T(d,50,280,'નંદગામ',200,RED,680,'lm');T(d,56,412,'તા. ભચાઉ, જિ. કચ્છ',58,DK,680,'lm');T(d,540,1320,'પંપ બંધ...',150,DK,1000);T(d,540,1500,'આગ ચાલુ!',220,RED,1000);desk(d,540,1640)
im.save('2_YouTube_Short_Bhachau_Truck_Aag_Cover.jpg',quality=94);im.save('3_Instagram_Bhachau_Truck_Aag_Cover.jpg',quality=94)
im=base(330,560,740,510);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36)
d.rounded_rectangle((50,360,560,440),14,fill=RED);d.text((305,402),'નંદગામ, ભચાઉ, કચ્છ',font=F(44),fill='white',anchor='mm')
T(d,540,1130,'ટ્રક સળગી, અંદર',110,DK,1000);T(d,540,1292,'ડ્રાઇવર સૂતો હતો!',150,RED,1000)
for i,s in enumerate(['સદભાગ્યે ડ્રાઇવરને બચાવી લેવાયો, થોડો દાઝ્યો','બે ટીમે 1 કલાકથી વધુની જહેમતે આગ કાબૂમાં લીધી','આજુબાજુ 10થી વધુ ટ્રક હતી, મોટી જાનહાનિ ટળી']):
    y=1410+i*72;d.ellipse((60,y-11,82,y+11),fill=RED);T(d,106,y+3,s,48,(75,75,82),910,'lm',0)
desk(d,540,1650);d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save('4_WhatsApp_Plate_Bhachau_Truck_Aag.jpg',quality=94)
o=Image.new('RGB',(1700,720),'gray')
for i,(n,s) in enumerate((('1_YouTube_Long_Bhachau_Truck_Aag_Thumbnail.jpg',(870,490)),('2_YouTube_Short_Bhachau_Truck_Aag_Cover.jpg',(405,720)),('4_WhatsApp_Plate_Bhachau_Truck_Aag.jpg',(405,720)))): o.paste(Image.open(n).resize(s,Image.LANCZOS),((0,880,1290)[i],0))
o.save('tt.jpg')
