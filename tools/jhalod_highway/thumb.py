import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
import cv2
PP=R+'assets/people/mukeshbhai_dangi_khedut_aagevan_cutout.png'
f=cv2.imread(R+'assets/places/dahod/jhalod_highway_khedut_bethak.jpg');f=f[int(f.shape[0]*.16):,int(f.shape[1]*.04):int(f.shape[1]*.97)];cv2.imwrite('bgt.png',cv2.addWeighted(f,1.4,cv2.GaussianBlur(f,(0,0),4),-.4,6))
NM='Jhalod_Highway_Khedut';TH=f'1_YouTube_Long_{NM}_Thumbnail.jpg'
EM=ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf",109)
def emo(ch,z):
    i=Image.new('RGBA',(150,150));ImageDraw.Draw(i).text((75,75),ch,font=EM,embedded_color=True,anchor='mm');i=i.crop(i.getbbox());return i.resize((int(i.width*z/i.height),z),Image.LANCZOS)
white('bgt.png',PP,'ઝાલોદ','તા. ઝાલોદ, જિ. દાહોદ',[('ખેડૂતની જમીન','dark',140,415),('સરકારની?','red',220,585),('6 ગામનો આક્ષેપ','dark',120,775)],TH,rep=('કિશોર ડબગર','દાહોદ જિલ્લા પત્રકાર'),h=900,x=960,by=1085,cx=.55)
src=open('/home/claude/repo/tools/khapat_mati/cover.py').read();exec(src[src.index('def edge('):src.index("im=base(400")].replace("1080-p.width+20","PX").replace('રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ','કિશોર ડબગર, દાહોદ જિલ્લા પત્રકાર'))
PX=190;im=base(440,800,760,440);logo(im,300,754,200);d=ImageDraw.Draw(im)
T(d,50,280,'ઝાલોદ',210,RED,680,'lm');T(d,56,412,'તા. ઝાલોદ, જિ. દાહોદ',58,DK,680,'lm');T(d,540,1310,'ખેડૂતની જમીન',170,DK,1000);T(d,540,1505,'સરકારની?',215,RED,1000);desk(d,540,1625)
for p in('2_YouTube_Short','3_Instagram'): im.save(f'{p}_{NM}_Cover.jpg',quality=94)
PX=300;im=base(330,640,640,365);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36)
d.rounded_rectangle((30,350,520,430),14,fill=RED);d.text((275,392),'ઝાલોદ, જિ. દાહોદ',font=F(46),fill='white',anchor='mm')
T(d,540,1130,'હાઈવે આવ્યો, જમીન ગઈ?',112,DK,1000);T(d,540,1290,'6 ગામના ખેડૂતોનો રોષ!',130,RED,1000)
for i,s in enumerate(['આક્ષેપ: જમીનનો પ્રકાર બદલી સરકાર હસ્તક કરી','2 જાન્યુઆરીએ હાઈવે ઓથોરિટી સાથે બેઠક','18 ગામ સાથે આમરણ ઉપવાસની ચીમકી']):
    y=1410+i*72;d.ellipse((60,y-11,82,y+11),fill=RED);T(d,106,y+3,s,48,(75,75,82),910,'lm',0)
desk(d,540,1650);d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save(f'4_WhatsApp_Plate_{NM}.jpg',quality=94)
o=Image.new('RGB',(1700,720),'gray')
for i,(n,s) in enumerate(((TH,(870,490)),(f'2_YouTube_Short_{NM}_Cover.jpg',(405,720)),(f'4_WhatsApp_Plate_{NM}.jpg',(405,720)))): o.paste(Image.open(n).resize(s,Image.LANCZOS),((0,880,1290)[i],0))
o.save('tt.jpg')
