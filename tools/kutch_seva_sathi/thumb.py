import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
import cv2
PP='neta_cut.png'
a=cv2.imread('pc.jpg')[190:720,120:1180];a=cv2.resize(a,None,fx=2.4,fy=2.4,interpolation=cv2.INTER_LANCZOS4);cv2.imwrite('bgt.png',cv2.addWeighted(a,1.4,cv2.GaussianBlur(a,(0,0),3),-.4,4))
REP=('એન. વિશ્વકર્મા','કચ્છ જિલ્લા પત્રકાર')
white('bgt.png',PP,'કચ્છ','જિલ્લા કોંગ્રેસ કાર્યાલય, જિ. કચ્છ',[('સફાઈ કરશે કોંગ્રેસ?','dark',150,440),('સરકાર શું','red',205,590),('કરશે?','red',205,790)],'1_YouTube_Long_Kutch_Seva_Sathi_Thumbnail.jpg',rep=REP,h=1010,x=1010,by=1090,cx=.5)
src=open('/home/claude/repo/tools/khapat_mati/cover.py').read();exec(src[src.index('def edge('):src.index("im=base(400")].replace('રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ','એન. વિશ્વકર્મા, કચ્છ જિલ્લા પત્રકાર'))
cv2.imwrite('bgt.png',cv2.imread('gv.jpg')[70:640])
im=base(400,900,870,390);logo(im,300,754,200);d=ImageDraw.Draw(im)
T(d,50,280,'કચ્છ',230,RED,680,'lm');T(d,56,412,'જિલ્લા કોંગ્રેસ કાર્યાલય',58,DK,680,'lm');T(d,540,1330,'સફાઈ કરશે કોંગ્રેસ?',150,DK,1000);T(d,540,1500,'સરકાર શું કરશે?',200,RED,1000);desk(d,540,1625)
im.save('2_YouTube_Short_Kutch_Seva_Sathi_Cover.jpg',quality=94);im.save('3_Instagram_Kutch_Seva_Sathi_Cover.jpg',quality=94)
im=base(330,740,740,345);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36)
d.rounded_rectangle((50,360,470,440),14,fill=RED);d.text((260,402),'કચ્છ જિલ્લો',font=F(50),fill='white',anchor='mm')
T(d,540,1130,'સફાઈ કરશે કોંગ્રેસ?',120,DK,1000);T(d,540,1290,'સરકાર શું કરશે?',150,RED,1000)
for i,s in enumerate(['કચ્છ કોંગ્રેસ સેવાદળની "સેવા સાથી" ટીમ લોન્ચ','28 ડિસેમ્બર: કોંગ્રેસ અને સેવાદળ સ્થાપના દિવસ','દાવો: સેવાના દરેક કાર્યમાં અગ્રેસર રહીશું']):
    y=1410+i*72;d.ellipse((60,y-11,82,y+11),fill=RED);T(d,106,y+3,s,48,(75,75,82),910,'lm',0)
desk(d,540,1650);d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save('4_WhatsApp_Plate_Kutch_Seva_Sathi.jpg',quality=94)
o=Image.new('RGB',(1700,720),'gray')
for i,(n,s) in enumerate((('1_YouTube_Long_Kutch_Seva_Sathi_Thumbnail.jpg',(870,490)),('2_YouTube_Short_Kutch_Seva_Sathi_Cover.jpg',(405,720)),('4_WhatsApp_Plate_Kutch_Seva_Sathi.jpg',(405,720)))): o.paste(Image.open(n).resize(s,Image.LANCZOS),((0,880,1290)[i],0))
o.save('tt.jpg')
