import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
import cv2
L_='/home/claude/repo/assets/graphics/asiatic_lion_roar_cutout.png'
c=cv2.VideoCapture('bb.mp4');c.set(1,936);f=c.read()[1]
f=cv2.fastNlMeansDenoisingColored(f,None,4,6,5,15);f=cv2.resize(f,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC);f=cv2.convertScaleAbs(cv2.addWeighted(f,1.5,cv2.GaussianBlur(f,(0,0),7),-.5,0),alpha=1.35,beta=8)
X0,Y0=(110,400)
cv2.imwrite('bgl.png',f[Y0*4:(Y0+332)*4,X0*4:(X0+400)*4]);cv2.imwrite('bgt.png',f[Y0*4:(Y0+320)*4,X0*4:(X0+400)*4])
def small(im,x,y):
    d=ImageDraw.Draw(im);g=F(30,0);w=g.getlength('ફાઇલ ફોટો')+30;d.rounded_rectangle((x,y,x+w,y+48),9,fill=(25,25,30));d.text((x+w/2,y+26),'ફાઇલ ફોટો',font=g,fill='white',anchor='mm')
N1='1_YouTube_Long_Jafrabad_Sinh_Society_Thumbnail.jpg'
white('bgl.png',L_,'જાફરાબાદ','વઢેરા રોડ, જિ. અમરેલી',[('સોસાયટીમાં ઘૂસ્યા','dark',130,440),('બે સાવજ!','red',250,650)],N1,h=640,x=790,by=1085)
im=Image.open(N1);small(im,1130,1020);im.save(N1,quality=94)
src=open('/home/claude/repo/tools/anjar_king/cover.py').read();exec(src[src.index('def edge('):src.index("im=base(470")].replace("(1080-p.width)//2+30","PX").replace("PP","L_"))
PX=20;im=base(440,560,830,710);logo(im,300,754,200);d=ImageDraw.Draw(im)
T(d,50,280,'જાફરાબાદ',200,RED,690,'lm');T(d,56,412,'વઢેરા રોડ, જિ. અમરેલી',58,DK,680,'lm');T(d,540,1330,'સોસાયટીમાં ઘૂસ્યા',150,DK,1000);T(d,540,1520,'બે સાવજ!',240,RED,1000);small(im,40,1200)
im.save('2_YouTube_Short_Jafrabad_Sinh_Society_Cover.jpg',quality=94);im.save('3_Instagram_Jafrabad_Sinh_Society_Cover.jpg',quality=94)
PX=20;im=base(330,500,740,560);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36)
d.rounded_rectangle((50,360,640,440),14,fill=RED);d.text((345,402),'વઢેરા રોડ, જાફરાબાદ',font=F(46),fill='white',anchor='mm')
T(d,540,1140,'સોસાયટીમાં ઘૂસ્યા',120,DK,1000);T(d,540,1300,'બે સાવજ!',180,RED,1000);small(im,40,985)
for i,s in enumerate(['વિવેકાનંદ સોસાયટીમાં બે સિંહ ઘૂસ્યાની ઘટના','સિંહોએ એક પશુનું મારણ કર્યું હોવાની માહિતી','વીડિયો વાયરલ, રહીશોમાં ભયનો માહોલ']):
    y=1440+i*76;d.ellipse((60,y-11,82,y+11),fill=RED);T(d,106,y+3,s,50,(75,75,82),910,'lm',0)
d.rounded_rectangle((250,1680,830,1766),14,fill='white',outline=(205,206,212),width=3);d.text((540,1725),'બ્યુરો રિપોર્ટ, ભારત સેતુ',font=F(44),fill=DK,anchor='mm')
d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save('4_WhatsApp_Plate_Jafrabad_Sinh_Society.jpg',quality=94)
o=Image.new('RGB',(1700,720),'gray')
for i,(n,s) in enumerate(((N1,(870,490)),('2_YouTube_Short_Jafrabad_Sinh_Society_Cover.jpg',(405,720)),('4_WhatsApp_Plate_Jafrabad_Sinh_Society.jpg',(405,720)))): o.paste(Image.open(n).resize(s,Image.LANCZOS),((0,880,1290)[i],0))
o.save('tt.jpg')
