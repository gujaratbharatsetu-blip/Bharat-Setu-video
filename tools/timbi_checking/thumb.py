# Timbi checking: thumbnail (white style), Short/Instagram cover, WhatsApp plate
import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
import cv2,subprocess
subprocess.run("ffmpeg -v error -y -ss 1.2 -i b_breath.mp4 -frames:v 1 f_br.png",shell=True)
f=cv2.imread('f_br.png');f=cv2.resize(f,None,fx=4,fy=4,interpolation=cv2.INTER_LANCZOS4);f=cv2.addWeighted(f,1.45,cv2.GaussianBlur(f,(0,0),4),-.45,10);cv2.imwrite('bgt.png',f)
# cut-out of the policeman holding the breath analyser (grabCut on the bright uniform against the night)
x0,y0,x1,y1=[4*v for v in(455,55,700,464)];m=np.zeros(f.shape[:2],np.uint8);bg=np.zeros((1,65),np.float64);fg=np.zeros((1,65),np.float64)
s=cv2.resize(f,None,fx=.5,fy=.5);ms=np.zeros(s.shape[:2],np.uint8);cv2.grabCut(s,ms,(x0//2,y0//2,(x1-x0)//2,(y1-y0)//2),bg,fg,6,cv2.GC_INIT_WITH_RECT)
a=np.where((ms==1)|(ms==3),255,0).astype(np.uint8);a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((7,7),np.uint8));n,lab,st,_=cv2.connectedComponentsWithStats(a);k=1+np.argmax(st[1:,4]);a=np.where(lab==k,255,0).astype(np.uint8);a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8));a=cv2.GaussianBlur(cv2.resize(a,(f.shape[1],f.shape[0])),(0,0),3)
cv2.imwrite('cop.png',np.dstack([f,a]));PP='cop.png'
subprocess.run('ffmpeg -v error -y -ss 4.5 -i b_wide.mp4 -frames:v 1 f_bg.png',shell=True);g=cv2.imread('f_bg.png');g=cv2.resize(g,None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4);cv2.imwrite('bgt.png',cv2.addWeighted(g,1.45,cv2.GaussianBlur(g,(0,0),4),-.45,14))
NM='Timbi_Checking';TH=f'1_YouTube_Long_{NM}_Thumbnail.jpg';REP='રસીદ સુમરા, રિપોર્ટર, જાફરાબાદ'
white('bgt.png',PP,'ટીંબી','તા. જાફરાબાદ, જિ. અમરેલી',[('રસ્તા પર 17 નાકા!','dark',150,415),('દારૂ ક્યાંથી?','red',190,590),('દરિયે કોની નજર?','dark',104,775)],TH,rep=('રસીદ સુમરા','રિપોર્ટર, જાફરાબાદ'),h=930,x=1210,by=1085,cx=.5)
src=open('/home/claude/repo/tools/khapat_mati/cover.py').read();exec(src[src.index('def edge('):src.index("im=base(400")].replace("1080-p.width+20","PX").replace('રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ',REP))
PX=420;im=base(440,700,760,540);logo(im,300,754,200);d=ImageDraw.Draw(im)
T(d,50,280,'ટીંબી',200,RED,680,'lm');T(d,56,412,'તા. જાફરાબાદ, જિ. અમરેલી',52,DK,680,'lm');T(d,540,1310,'રસ્તા પર 17 નાકા!',130,DK,1000);T(d,540,1490,'દારૂ ક્યાંથી?',200,RED,1000);desk(d,540,1625)
for p in('2_YouTube_Short','3_Instagram'): im.save(f'{p}_{NM}_Cover.jpg',quality=94)
PX=440;im=base(330,630,640,390);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36)
d.rounded_rectangle((30,350,560,430),14,fill=RED);d.text((295,392),'ટીંબી, જિ. અમરેલી',font=F(46),fill='white',anchor='mm')
T(d,540,1130,'રસ્તા પર 17 નાકા!',112,DK,1000);T(d,540,1290,'દારૂ આવે છે ક્યાંથી?',130,RED,1000)
for i,s in enumerate(['31 ડિસેમ્બર પહેલાં અમરેલી પોલીસનું ચેકિંગ','આ વર્ષે દરિયાકાંઠેથી હજારો બોટલ પકડાઈ','સવાલ: 17 પોઇન્ટ પરથી કેટલો દારૂ પકડાયો?']):
    y=1410+i*72;d.ellipse((60,y-11,82,y+11),fill=RED);T(d,106,y+3,s,48,(75,75,82),910,'lm',0)
desk(d,540,1650);d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save(f'4_WhatsApp_Plate_{NM}.jpg',quality=94)
o=Image.new('RGB',(1700,720),'gray')
for i,(n,s) in enumerate(((TH,(870,490)),(f'2_YouTube_Short_{NM}_Cover.jpg',(405,720)),(f'4_WhatsApp_Plate_{NM}.jpg',(405,720)))): o.paste(Image.open(n).resize(s,Image.LANCZOS),((0,880,1290)[i],0))
o.save('tt.jpg')
