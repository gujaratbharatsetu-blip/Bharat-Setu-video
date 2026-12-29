# thumbnail, covers and WhatsApp plate for the Gir Gadhada liquor car (29 Dec 2026)
import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
from PIL import ImageOps
tm=Image.open('team_photo.jpg').convert('RGB');HSC=R+'assets/people/harsh_sanghavi_topi_cutout.png';PP=HSC
b=tm.crop((230,430,1280,1090)).resize((2100,1320),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,60));b.save('bgl.png')
tm.crop((0,380,1280,1160)).resize((1772,1080),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,60)).save('bgt.png')
NM='GirGadhada_Daru';N1=f'1_YouTube_Long_{NM}_Thumbnail.jpg';REP='રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ'
white('bgl.png',HSC,'ગીરગઢડા','તા. ગીરગઢડા, જિ. ગીર સોમનાથ',[('₹1.36 લાખનો મુદ્દામાલ!','dark',120,420),('એમાં દારૂ','red',190,590),('કેટલાનો?','red',190,785)],N1,rep=('રજાક નાયા','જિલ્લા પત્રકાર, ગીર સોમનાથ'),h=760,x=1130,by=1090,cx=.55)
s=open('/home/claude/repo/tools/anjar_king/cover.py').read();exec(s[s.index('def edge('):s.index('im=base(470')].replace('(1080-p.width)//2+30','PX').replace('એન. વિશ્વકર્મા, કચ્છ જિલ્લા પત્રકાર',REP))
PX=470;im=base(470,640,790,640);logo(im,300,754,200);d=ImageDraw.Draw(im)
T(d,50,280,'ગીરગઢડા',190,RED,680,'lm');T(d,56,412,'તા. ગીરગઢડા, જિ. ગીર સોમનાથ',54,DK,680,'lm');T(d,540,1330,'₹1.36 લાખનો મુદ્દામાલ!',130,DK,1000);T(d,540,1500,'દારૂ કેટલાનો?',200,RED,1000);desk(d,540,1630)
for n in('2_YouTube_Short','3_Instagram'): im.save(f'{n}_{NM}_Cover.jpg',quality=94)
im=Image.new('RGB',(1080,1920),'white');d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36)
d.rounded_rectangle((50,350,700,430),14,fill=RED);d.text((375,392),'ગીરગઢડા, જિ. ગીર સોમનાથ',font=F(44),fill='white',anchor='mm')
p=tm.crop((0,200,1280,1180));h=750;p=ImageOps.fit(p,(980,h),centering=(.5,.5));m=Image.new('L',(980,h));ImageDraw.Draw(m).rounded_rectangle((0,0,979,h-1),24,fill=255);im.paste(p,(50,455),m)
T(d,540,1290,'કારમાંથી 150 બોટલ દારૂ',112,DK,1000);T(d,540,1430,'₹1.36 લાખનો મુદ્દામાલ',140,RED,1000)
for i,x in enumerate(['ઝાંખીયા ફોરેસ્ટ ચેકપોસ્ટ પાસે વાહન ચેકિંગમાં કાર પકડાઈ','જૂનાગઢના ખડિયાનો 22 વર્ષનો યુવક ઝડપાયો','દારૂ ₹26,520 | કાર ₹50,000 | મોબાઈલ ₹60,000']):
    y=1535+i*58;d.ellipse((60,y-10,80,y+10),fill=RED);T(d,104,y+3,x,46,(75,75,82),910,'lm',0)
desk(d,540,1698);d.rectangle((0,1815,1080,1920),fill=RED);d.text((540,1870),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save(f'4_WhatsApp_Plate_{NM}.jpg',quality=94)
o=Image.new('RGB',(1920,720),'gray')
for i,(n,s) in enumerate(((N1,(1080,608)),(f'2_YouTube_Short_{NM}_Cover.jpg',(405,720)),(f'4_WhatsApp_Plate_{NM}.jpg',(405,720)))): o.paste(Image.open(n).resize(s,Image.LANCZOS),((0,1090,1505)[i],0))
o.save('tt.jpg')
