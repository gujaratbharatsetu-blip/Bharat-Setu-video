import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
import cv2
PP=R+'assets/people/mahuva_ration_aagevan_cutout.png'
c=cv2.VideoCapture('v108.mp4');c.set(1,20);f=c.read()[1];f=cv2.resize(f,None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4);cv2.imwrite('bgt.png',cv2.addWeighted(f,1.4,cv2.GaussianBlur(f,(0,0),4),-.4,6))
NM='Mahuva_Ration_Dukandar';TH=f'1_YouTube_Long_{NM}_Thumbnail.jpg'
EM=ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf",109)
def emo(ch,z):
    i=Image.new('RGBA',(150,150));ImageDraw.Draw(i).text((75,75),ch,font=EM,embedded_color=True,anchor='mm');i=i.crop(i.getbbox());return i.resize((int(i.width*z/i.height),z),Image.LANCZOS)
white('bgt.png',PP,'મહુવા','તા. મહુવા, જિ. ભાવનગર',[('રેશન જોઈએ?','dark',150,415),('₹400','red',215,585),('રિચાર્જ?','red',210,775)],TH,rep=('અબ્બાસ રવજાણી','મહુવા તાલુકા પત્રકાર'),h=930,x=860,by=1085,cx=.5)
src=open('/home/claude/repo/tools/khapat_mati/cover.py').read();exec(src[src.index('def edge('):src.index("im=base(400")].replace("1080-p.width+20","PX").replace('રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ','અબ્બાસ રવજાણી, મહુવા તાલુકા પત્રકાર'))
im=Image.open(TH);edge(im,emo('📱',330),1660,690);im.save(TH,quality=94)
PX=330;im=base(440,760,760,480);logo(im,300,754,200);edge(im,emo('📱',250),60,850);d=ImageDraw.Draw(im)
T(d,50,280,'મહુવા',210,RED,680,'lm');T(d,56,412,'તા. મહુવા, જિ. ભાવનગર',58,DK,680,'lm');T(d,540,1310,'રેશન જોઈએ છે?',160,DK,1000);T(d,540,1505,'₹400નું રિચાર્જ?',185,RED,1000);desk(d,540,1625)
for p in('2_YouTube_Short','3_Instagram'): im.save(f'{p}_{NM}_Cover.jpg',quality=94)
PX=20;im=base(330,690,640,400);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36);edge(im,emo('🔒',240),790,760)
d.rounded_rectangle((560,350,1040,430),14,fill=RED);d.text((800,392),'મહુવા, જિ. ભાવનગર',font=F(46),fill='white',anchor='mm')
T(d,540,1130,'રેશનની દુકાને તાળું?',115,DK,1000);T(d,540,1290,'1 જાન્યુઆરીથી ચીમકી!',130,RED,1000)
for i,s in enumerate(['માંગ: ક્વિન્ટલે ₹300, ઓછામાં ઓછું ₹30,000 કમિશન','CBDCનું ફરજિયાત દબાણ બંધ કરો','31 ડિસેમ્બર સુધી ઉકેલ નહીં, તો અસહકાર આંદોલન']):
    y=1410+i*72;d.ellipse((60,y-11,82,y+11),fill=RED);T(d,106,y+3,s,48,(75,75,82),910,'lm',0)
desk(d,540,1650);d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save(f'4_WhatsApp_Plate_{NM}.jpg',quality=94)
o=Image.new('RGB',(1700,720),'gray')
for i,(n,s) in enumerate(((TH,(870,490)),(f'2_YouTube_Short_{NM}_Cover.jpg',(405,720)),(f'4_WhatsApp_Plate_{NM}.jpg',(405,720)))): o.paste(Image.open(n).resize(s,Image.LANCZOS),((0,880,1290)[i],0))
o.save('tt.jpg')
