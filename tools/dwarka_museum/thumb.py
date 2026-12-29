import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
import cv2
PP=R+'assets/people/pal_ambaliya_congress_cutout.png'
import subprocess
def grab(p,t,o):
    c=cv2.VideoCapture(p);c.set(cv2.CAP_PROP_POS_FRAMES,int(t*30));_,f=c.read();cv2.imwrite(o,f);return f
grab('fall.mp4',1.72,'bgt.png');grab('load.mp4',4.75,'bg2.png')
NM='Dwarka_Museum_Chhat';TH=f'1_YouTube_Long_{NM}_Thumbnail.jpg'
EM=ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf",109)
def emo(ch,z):
    i=Image.new('RGBA',(150,150));ImageDraw.Draw(i).text((75,75),ch,font=EM,embedded_color=True,anchor='mm');i=i.crop(i.getbbox());return i.resize((int(i.width*z/i.height),z),Image.LANCZOS)
white('bgt.png',PP,'દ્વારકા','જિ. દેવભૂમિ દ્વારકા',[('93 કરોડનું મ્યુઝિયમ','dark',130,410),('છત ધડામ!','red',235,575),('અંદર ચાલતું શું હતું?','dark',112,775)],TH,rep=('ભારત સેતુ ન્યુઝ ડેસ્ક','દ્વારકા'),h=800,x=960,by=1085,cx=.72)
def gt(p,x,y,w=230):
    i=Image.open(p).convert('RGB');d=ImageDraw.Draw(i);d.rounded_rectangle((x,y,x+w,y+44),8,fill=(20,20,26));d.text((x+w/2,y+24),'પ્રતીકાત્મક ગ્રાફિક્સ',font=F(26,0),fill='white',anchor='mm');i.save(p,quality=94)
gt(TH,1676,1026)
src=open('/home/claude/repo/tools/khapat_mati/cover.py').read();exec(src[src.index('def edge('):src.index("im=base(400")].replace("1080-p.width+20","PX").replace('રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ','ભારત સેતુ ન્યુઝ ડેસ્ક, દ્વારકા'))
PX=130;im=base(440,690,760,520);logo(im,300,754,200);d=ImageDraw.Draw(im)
T(d,50,280,'દ્વારકા',210,RED,680,'lm');T(d,56,412,'જિ. દેવભૂમિ દ્વારકા',58,DK,680,'lm');T(d,540,1310,'93 કરોડનું મ્યુઝિયમ',170,DK,1000);T(d,540,1505,'છત ધડામ!',250,RED,1000);desk(d,540,1650)
for p in('2_YouTube_Short','3_Instagram'): im.save(f'{p}_{NM}_Cover.jpg',quality=94);gt(f'{p}_{NM}_Cover.jpg',20,1130)
PX=190;im=base(330,560,640,430);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36)
d.rounded_rectangle((30,350,520,430),14,fill=RED);d.text((275,392),'દ્વારકા',font=F(46),fill='white',anchor='mm')
T(d,540,1130,'93 કરોડના મ્યુઝિયમની છત પડી',112,DK,1000);T(d,540,1290,'જવાબદાર કોણ?',150,RED,1000)
for i,s in enumerate(['લોકાર્પણ પહેલાં જ છતનો એક ભાગ ધરાશાયી','28 ડિસેમ્બર, સવારે આશરે 6:30, જાનહાનિ નહીં','પાલ આંબલિયાનો સવાલ: કમલમની છત કેમ નહીં?']):
    y=1410+i*72;d.ellipse((60,y-11,82,y+11),fill=RED);T(d,106,y+3,s,48,(75,75,82),910,'lm',0)
desk(d,540,1650);d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save(f'4_WhatsApp_Plate_{NM}.jpg',quality=94);gt(f'4_WhatsApp_Plate_{NM}.jpg',20,900)
o=Image.new('RGB',(1700,720),'gray')
for i,(n,s) in enumerate(((TH,(870,490)),(f'2_YouTube_Short_{NM}_Cover.jpg',(405,720)),(f'4_WhatsApp_Plate_{NM}.jpg',(405,720)))): o.paste(Image.open(n).resize(s,Image.LANCZOS),((0,880,1290)[i],0))
o.save('tt.jpg')
