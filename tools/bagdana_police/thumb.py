import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
N='Bagdana_Police_Bandobast'
white('bgl.png','officers.png','બગદાણા','તા. મહુવા, જિ. ભાવનગર',[('પોલીસ તૈયાર!','dark',170,440),('રસ્તો ક્યારે?','red',230,655)],f'1_YouTube_Long_{N}_Thumbnail.jpg',rep=('અબ્બાસ રવજાણી','મહુવા તાલુકા પત્રકાર'),h=1000,x=960,by=1100)
src=open('/home/claude/repo/tools/khapat_mati/cover.py').read()
exec(src[src.index('def edge('):src.index("im=base(400")].replace("PP","'officers.png'").replace("bgt.png","bgl.png").replace("1080-p.width+20","PX").replace('રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ','અબ્બાસ રવજાણી, મહુવા તાલુકા પત્રકાર'))
PX=290;im=base(440,700,860,490);logo(im,300,754,170);d=ImageDraw.Draw(im)
T(d,50,280,'બગદાણા',190,RED,680,'lm');T(d,56,412,'તા. મહુવા, જિ. ભાવનગર',58,DK,680,'lm');T(d,540,1290,'પોલીસ તૈયાર!',160,DK,1000);T(d,540,1480,'રસ્તો ક્યારે?',215,RED,1000);desk(d,540,1625)
for n in('2_YouTube_Short','3_Instagram'): im.save(f'{n}_{N}_Cover.jpg',quality=94)
im=base(330,690,780,350);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36)
d.rounded_rectangle((30,340,330,404),12,fill=RED);d.text((180,374),'બગદાણા, તા. મહુવા',font=F(32),fill='white',anchor='mm')
T(d,540,1130,'પોલીસ તૈયાર!',125,DK,1000);T(d,540,1290,'રસ્તો ક્યારે?',165,RED,1000)
for i,s in enumerate(['એસ.પી. અને ડીવાયએસપીએ આશ્રમની મુલાકાત લીધી','સુરક્ષા, ટ્રાફિક અને પાર્કિંગનું નિરીક્ષણ','અર્ધશતાબ્દી મહોત્સવ: 20 થી 25 જાન્યુઆરી']):
    y=1410+i*72;d.ellipse((60,y-11,82,y+11),fill=RED);T(d,106,y+3,s,48,(75,75,82),910,'lm',0)
desk(d,540,1650);d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save(f'4_WhatsApp_Plate_{N}.jpg',quality=94)
o=Image.new('RGB',(1700,720),'gray')
for i,(n,s) in enumerate(((f'1_YouTube_Long_{N}_Thumbnail.jpg',(870,490)),(f'2_YouTube_Short_{N}_Cover.jpg',(405,720)),(f'4_WhatsApp_Plate_{N}.jpg',(405,720)))): o.paste(Image.open(n).resize(s,Image.LANCZOS),((0,880,1290)[i],0))
o.save('tt.jpg')
