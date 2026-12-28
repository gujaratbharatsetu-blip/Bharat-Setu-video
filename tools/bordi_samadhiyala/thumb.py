import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
import cv2
_s=open('cut.py').read().split("r=[]")[0];exec(_s)
def fr(p,t): c=cv2.VideoCapture(p);c.set(1,int(t*30));return c.read()[1]
f=fr('v894.mp4',float(sys.argv[1]) if len(sys.argv)>1 else 31.4)[10:480,300:848];f=cv2.resize(f,None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4);q=cut(f)
e=(q[...,3]>60).astype('u1');k,l,st,c=cv2.connectedComponentsWithStats(cv2.erode(e,np.ones((9,9))));j=1+st[1:,4].argmax();m=cv2.dilate((l==j).astype('u1'),np.ones((13,13)));q[...,3]=q[...,3]*m;q[...,:3]=cv2.convertScaleAbs(q[...,:3],alpha=1.1,beta=6)
PP='devshibhai_rathod_bordi_cutout.png';cv2.imwrite(PP,q)
b=fr('v920.mp4',1);b=cv2.resize(b,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4);cv2.imwrite('bgt.png',cv2.addWeighted(b,1.4,cv2.GaussianBlur(b,(0,0),4),-.4,4))
import gs
g=gs.make(1);sc=g.road(2,.95,900,1,0)
# ghost alone, transparent
import types
s=open('ghost.py').read();ns={'__name__':'g','sys':types.SimpleNamespace(argv=[])};a=s[:s.index('# ---------- layers')].split('RED=(208')[0]+s[s.index('# ---------- layers'):s.index('# ---------- footage')];exec(a,ns);G=ns['ghost'](2.2,1.0)
A=G[...,3:].astype(np.float32)/255;rgb=np.where(A>0,G[...,2::-1]/np.maximum(A,1e-3),0).clip(0,255).astype(np.uint8);gi=Image.fromarray(np.dstack([rgb,G[...,3]]));gi=gi.crop(gi.getbbox());gi.save('ghost_road_cartoon.png')
gz=lambda h:gi.resize((int(gi.width*h/gi.height),h),Image.LANCZOS)
REP=('ચિરાગ સોલંકી','જેતપુર તાલુકા પત્રકાર');NM='Bordi_Samadhiyala_CC_Road';TH=f'1_YouTube_Long_{NM}_Thumbnail.jpg'
white('bgt.png',PP,'બોરડી સમઢિયાળા','તા. જેતપુર, જિ. રાજકોટ',[('CC રોડમાં','dark',170,415),('ભૂત?','red',300,680)],TH,rep=REP,h=900,x=1000,by=1085,cx=.4)
src=open('/home/claude/repo/tools/khapat_mati/cover.py').read();exec(src[src.index('def edge('):src.index("im=base(400")].replace('1080-p.width+20','PX').replace('રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ','ચિરાગ સોલંકી, જેતપુર તાલુકા પત્રકાર'))
im=Image.open(TH);edge(im,gz(400),700,625);im.save(TH,quality=94)
PX=430;im=base(440,700,760,500);logo(im,280,775,200);edge(im,gz(560),20,560);d=ImageDraw.Draw(im)
T(d,50,280,'બોરડી સમઢિયાળા',200,RED,700,'lm');T(d,56,400,'તા. જેતપુર, જિ. રાજકોટ',58,DK,690,'lm');T(d,540,1310,'CC રોડમાં',165,DK,1000);T(d,540,1505,'ભૂત કે ભ્રષ્ટાચાર?',185,RED,1000);desk(d,540,1625)
for p in('2_YouTube_Short','3_Instagram'): im.save(f'{p}_{NM}_Cover.jpg',quality=94)
PX=330;im=base(330,690,640,420);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36)
d.rounded_rectangle((40,350,650,430),14,fill=RED);d.text((345,392),'બોરડી સમઢિયાળા, તા. જેતપુર',font=F(40),fill='white',anchor='mm')
T(d,540,1130,'CC રોડમાં ભ્રષ્ટાચારનો આક્ષેપ!',115,DK,1000);T(d,540,1285,'રોડ માટે ઉપવાસ!',150,RED,1000)
for i,s in enumerate(['દેવશીભાઈ રાઠોડના તાલુકા પંચાયતના આંગણે પ્રતીક ઉપવાસ','આક્ષેપ: નીચે ખોદાણ નહીં, સિમેન્ટ ઓછો, કોર રિપોર્ટ નહીં','TDOની ખાતરી: 8 દિવસમાં તપાસ કરી યોગ્ય કાર્યવાહી']):
    y=1410+i*72;d.ellipse((60,y-11,82,y+11),fill=RED);T(d,106,y+3,s,48,(75,75,82),910,'lm',0)
desk(d,540,1650);d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save(f'4_WhatsApp_Plate_{NM}.jpg',quality=94)
o=Image.new('RGB',(1700,720),'gray')
for i,(n,s) in enumerate(((TH,(870,490)),(f'2_YouTube_Short_{NM}_Cover.jpg',(405,720)),(f'4_WhatsApp_Plate_{NM}.jpg',(405,720)))): o.paste(Image.open(n).resize(s,Image.LANCZOS),((0,880,1290)[i],0))
o.save('tt.jpg')
