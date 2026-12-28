import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
import cv2,subprocess
# background: 108 staff at the fire; circle in front: the fire with the visitor hidden
c=cv2.VideoCapture('c.mp4');c.set(1,240);f=c.read()[1]
def up(f,k,g=1.08):
    f=cv2.fastNlMeansDenoisingColored(f,None,3,4,5,15);f=cv2.resize(f,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4);return cv2.convertScaleAbs(cv2.addWeighted(f,1.6,cv2.GaussianBlur(f,(0,0),4),-.6,0),alpha=g,beta=6)
F_=up(f,3);cv2.imwrite('bgl.png',F_[30:1434,800:2491]);cv2.imwrite('bgt.png',F_[:,430:2350])
c=cv2.VideoCapture('b.mp4');c.set(0,3500);b=c.read()[1];h,w=b.shape[:2]
s=cv2.convertScaleAbs(cv2.GaussianBlur(b,(0,0),30),alpha=.8);m=np.zeros((h,w),np.uint8);cv2.ellipse(m,(400,445),(125,100),0,0,360,255,-1);m=(cv2.GaussianBlur(m,(0,0),24)/255.)[...,None]
b=up((b*m+s*(1-m)).astype(np.uint8),3,1.15);b=b[888:1728,780:1620]
q=Image.fromarray(b[...,::-1]).resize((800,800),Image.LANCZOS);d=ImageDraw.Draw(q);d.text((400,265),'?',font=F(470),fill=RED,anchor='mm',stroke_width=24,stroke_fill='white')
a=Image.new('L',(1600,1600));ImageDraw.Draw(a).ellipse((0,0,1599,1599),fill=255);o=Image.new('RGBA',(860,860));ImageDraw.Draw(o).ellipse((4,4,855,855),fill=RED);o.paste(q,(30,30),a.resize((800,800),Image.LANCZOS));o.save('mys.png')
N1='1_YouTube_Long_Rajula_Thandi_Thumbnail.jpg';REP=('રસીદ સુમરા','અમરેલી જિલ્લા રિપોર્ટર')
white('bgl.png','mys.png','રાજુલા','તા. રાજુલા, જિ. અમરેલી',[('રાતે તાપણે','dark',130,430),('આવ્યું કોણ?','red',230,640)],N1,rep=REP,h=520,x=850,by=1060,cx=.6)
src=open('/home/claude/repo/tools/anjar_king/cover.py').read();exec(src[src.index('def edge('):src.index("im=base(470")].replace("(1080-p.width)//2+30","PX").replace("PP","'mys.png'").replace('એન. વિશ્વકર્મા, કચ્છ જિલ્લા પત્રકાર','રસીદ સુમરા, અમરેલી જિલ્લા રિપોર્ટર'))
PX=570;im=base(470,440,800,790);logo(im,300,754,200);d=ImageDraw.Draw(im)
T(d,50,280,'રાજુલા',200,RED,680,'lm');T(d,56,412,'તા. રાજુલા, જિ. અમરેલી',58,DK,640,'lm');T(d,540,1375,'રાતે તાપણે',140,DK,1000);T(d,540,1565,'આવ્યું કોણ?',210,RED,1000);desk(d,540,1690)
im.save('2_YouTube_Short_Rajula_Thandi_Cover.jpg',quality=94);im.save('3_Instagram_Rajula_Thandi_Cover.jpg',quality=94)
# WhatsApp plate: the full news, cattle shown
c=cv2.VideoCapture('a.mp4');c.set(1,165);cv2.imwrite('cow.png',up(c.read()[1],3,1.25))
im=Image.new('RGB',(1080,1920),'white');d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36)
d.rounded_rectangle((50,350,600,430),14,fill=RED);d.text((325,392),'રાજુલા, જિ. અમરેલી',font=F(46),fill='white',anchor='mm')
def ph(p,y,h,box=None):
    b=Image.open(p).convert('RGB');b=b.crop(box) if box else b;k=max(980/b.width,h/b.height);b=b.resize((round(b.width*k),round(b.height*k)),Image.LANCZOS);x=(b.width-980)//2;t=(b.height-h)//2;m=Image.new('L',(980,h));ImageDraw.Draw(m).rounded_rectangle((0,0,979,h-1),24,fill=255);im.paste(b.crop((x,t,x+980,t+h)),(50,y),m)
ph('cow.png',455,440);ph('bgt.png',915,330,(0,260,1920,1200))
T(d,540,1325,'ટાઢ એવી કે પશુ પણ',110,DK,1000);T(d,540,1450,'તાપણાના સહારે!',150,RED,1000)
for i,s in enumerate(['પશુઓ તાપતાં હોય એવો વીડિયો વાયરલ','108નો સ્ટાફ તાપણે, પણ ફરજ પર તૈનાત','રાતે ચા અને કાવાની દુકાનોએ ભીડ']):
    y=1545+i*56;d.ellipse((60,y-10,80,y+10),fill=RED);T(d,104,y+3,s,44,(75,75,82),910,'lm',0)
desk(d,540,1702);d.rectangle((0,1815,1080,1920),fill=RED);d.text((540,1870),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save('4_WhatsApp_Plate_Rajula_Thandi.jpg',quality=94)
o=Image.new('RGB',(1700,720),'gray')
for i,(n,s) in enumerate(((N1,(870,490)),('2_YouTube_Short_Rajula_Thandi_Cover.jpg',(405,720)),('4_WhatsApp_Plate_Rajula_Thandi.jpg',(405,720)))): o.paste(Image.open(n).resize(s,Image.LANCZOS),((0,880,1290)[i],0))
o.save('tt.jpg')
