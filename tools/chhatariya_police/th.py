import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
import cv2
a=cv2.imread('a7.3.png',-1)[0:1431,990:2190]
cv2.imwrite('leader.png',a)
f=cv2.VideoCapture('c698.mp4');f.set(0,2000);_,f=f.read();f=cv2.resize(f,None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4);cv2.imwrite('bgt.png',cv2.addWeighted(f,1.45,cv2.GaussianBlur(f,(0,0),4),-.45,6))
NM='Chhatariya_Police'
white('bgt.png','leader.png','છતરીયા','તા. ધારી, જિ. અમરેલી',[('પોલીસ સ્ટેશને','dark',140,420),('ઉમટ્યો સમાજ!','red',180,590),('અધિકારી ક્યાં ગયા?','dark',104,765)],f'1_YouTube_Long_{NM}_Thumbnail.jpg',rep=('અસ્લમ ગાહા','અમરેલી'),h=930,x=960,by=1085,cx=.5)

src=open('/home/claude/repo/tools/khapat_mati/cover.py').read();exec(src[src.index('def edge('):src.index("im=base(400")].replace("1080-p.width+20","PX").replace('રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ','અસ્લમ ગાહા, અમરેલી'))
PP='leader.png'
def seg(im):
    pass
PX=200;im=base(440,760,760,480);logo(im,300,754,200);d=ImageDraw.Draw(im)
T(d,50,280,'છતરીયા',200,RED,680,'lm');T(d,56,412,'તા. ધારી, જિ. અમરેલી',52,DK,680,'lm');T(d,540,1310,'પોલીસ સ્ટેશને ઉમટ્યો સમાજ!',130,DK,1000);T(d,540,1490,'અધિકારી ક્યાં?',200,RED,1000);desk(d,540,1625)
for p in('2_YouTube_Short','3_Instagram'): im.save(f'{p}_{NM}_Cover.jpg',quality=94)
PX=240;im=base(330,660,640,330);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36)
d.rounded_rectangle((30,350,590,430),14,fill=RED);d.text((310,392),'છતરીયા, તા. ધારી',font=F(46),fill='white',anchor='mm')
T(d,540,1130,'ફરિયાદ ચાર પર, સમાજ સાથે!',112,DK,1000);T(d,540,1290,'અધિકારી ક્યાં?',150,RED,1000)
for i,s in enumerate(['દીકરીને હેરાનગતિ થતી હોવાનો આક્ષેપ','માંગ: ખોટી ફરિયાદો પાછી ખેંચો','માંગ: હકદાર ગરીબ પરિવારોને પ્લોટ આપો']):
    y=1410+i*72;d.ellipse((60,y-11,82,y+11),fill=RED);T(d,106,y+3,s,48,(75,75,82),910,'lm',0)
desk(d,540,1650);d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save(f'4_WhatsApp_Plate_{NM}.jpg',quality=94)
o=Image.new('RGB',(830,720),'gray')
for i,n in enumerate((f'2_YouTube_Short_{NM}_Cover.jpg',f'4_WhatsApp_Plate_{NM}.jpg')): o.paste(Image.open(n).resize((405,720)),(i*425,0))
o.save('tt.jpg')
