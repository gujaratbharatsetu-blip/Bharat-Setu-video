import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
import cv2
q=cv2.imread('w1.png',-1);k=q.shape[0]/700
for P in([(0,0),(222,0),(232,212),(150,262),(104,305),(62,415),(16,482),(0,482)],[(352,664),(398,655),(500,625),(576,596),(640,560),(800,560),(800,700),(372,700)],[(0,600),(60,640),(92,612),(96,700),(0,700)]):
    m=np.zeros(q.shape[:2],np.uint8);cv2.fillPoly(m,[np.int32(np.array(P)*k)],255);q[...,3]=np.minimum(q[...,3],255-cv2.GaussianBlur(m,(0,0),2))
q[...,:3]=cv2.convertScaleAbs(q[...,:3],alpha=1.12,beta=6);PP='ashish_shah_limkheda_cutout.png';cv2.imwrite(PP,q)
c=cv2.VideoCapture('v711.mp4');c.set(1,10);f=c.read()[1];f=cv2.resize(f,None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4);cv2.imwrite('bgt.png',cv2.addWeighted(f,1.4,cv2.GaussianBlur(f,(0,0),4),-.4,4))
EM=ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf",109)
def lock(z):
    i=Image.new('RGBA',(150,150));ImageDraw.Draw(i).text((75,75),'🔒',font=EM,embedded_color=True,anchor='mm');i=i.crop(i.getbbox());return i.resize((int(i.width*z/i.height),z),Image.LANCZOS)
REP=('કિશોર ડબગર','દાહોદ જિલ્લા પત્રકાર');NM='Limkheda_Ration_Dukandar'
TH=f'1_YouTube_Long_{NM}_Thumbnail.jpg'
white('bgt.png',PP,'લીમખેડા','તા. લીમખેડા, જિ. દાહોદ',[('રેશનની દુકાને','dark',150,415),('તાળું?','red',290,690)],TH,rep=REP,h=930,x=850,by=1085,cx=.12)
src=open('/home/claude/repo/tools/khapat_mati/cover.py').read();exec(src[src.index('def edge('):src.index("im=base(400")].replace("1080-p.width+20","PX").replace('રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ','કિશોર ડબગર, દાહોદ જિલ્લા પત્રકાર'))
im=Image.open(TH);edge(im,lock(330),1560,700);im.save(TH,quality=94)
PX=20;im=base(440,740,760,500);logo(im,300,754,200);edge(im,lock(300),730,860);d=ImageDraw.Draw(im)
T(d,50,280,'લીમખેડા',200,RED,680,'lm');T(d,56,412,'તા. લીમખેડા, જિ. દાહોદ',58,DK,680,'lm');T(d,540,1310,'રેશનની દુકાને',160,DK,1000);T(d,540,1505,'તાળું લાગશે?',185,RED,1000);desk(d,540,1625)
for p in('2_YouTube_Short','3_Instagram'): im.save(f'{p}_{NM}_Cover.jpg',quality=94)
im=base(330,690,640,420);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36);edge(im,lock(260),760,740)
d.rounded_rectangle((560,350,1040,430),14,fill=RED);d.text((800,392),'લીમખેડા, જિ. દાહોદ',font=F(46),fill='white',anchor='mm')
T(d,540,1130,'રેશનની દુકાને તાળું?',115,DK,1000);T(d,540,1290,'1 જાન્યુઆરીથી ચીમકી!',130,RED,1000)
for i,s in enumerate(['માંગ: ક્વિન્ટલે ₹300, મહિને ઓછામાં ઓછું ₹30,000 કમિશન','CBDCનું ફરજિયાત દબાણ બંધ કરો','31 ડિસેમ્બર સુધી ઉકેલ નહીં, તો અસહકાર આંદોલન']):
    y=1410+i*72;d.ellipse((60,y-11,82,y+11),fill=RED);T(d,106,y+3,s,48,(75,75,82),910,'lm',0)
desk(d,540,1650);d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save(f'4_WhatsApp_Plate_{NM}.jpg',quality=94)
o=Image.new('RGB',(1700,720),'gray')
for i,(n,s) in enumerate(((TH,(870,490)),(f'2_YouTube_Short_{NM}_Cover.jpg',(405,720)),(f'4_WhatsApp_Plate_{NM}.jpg',(405,720)))): o.paste(Image.open(n).resize(s,Image.LANCZOS),((0,880,1290)[i],0))
o.save('tt.jpg')
