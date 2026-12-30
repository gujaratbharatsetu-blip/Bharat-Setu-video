import sys;R='/home/claude/repo/';sys.path.insert(0,R+'tools/thumb_white')
from thumb import *
PP=R+'assets/people/nitin_gadkari_cutout.png';Image.open('b1.png').crop((0,200,1204,1250)).save('bgt.png')
src=open(R+'tools/khapat_mati/cover.py').read();exec(src[src.index('def edge('):src.index("im=base(400")].replace('રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ','રસીદ સુમરા, અમરેલી જિલ્લા પત્રકાર'))
NM='Una_Nilgai'
im=base(400,560,880,720);logo(im,300,750,200);d=ImageDraw.Draw(im)
T(d,50,280,'ઉના',220,RED,680,'lm');T(d,56,412,'જિ. ગીર સોમનાથ',60,DK,680,'lm');T(d,540,1350,'નીલગાય આડે આવી,',120,DK,1000);T(d,540,1500,'કારનો કચ્ચરઘાણ!',180,RED,1000);desk(d,540,1630)
for p in('2_YouTube_Short','3_Instagram'): im.save(f'{p}_{NM}_Cover.jpg',quality=94)
im=base(330,420,740,620);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36)
d.rounded_rectangle((30,360,640,440),14,fill=RED);d.text((335,402),'ઉના, જિ. ગીર સોમનાથ',font=F(46),fill='white',anchor='mm')
T(d,540,1130,'નીલગાય આડે આવી, કારનો કચ્ચરઘાણ!',105,DK,1000);T(d,540,1292,'ચેતવણી ક્યાં?',140,RED,1000)
for i,s in enumerate(['ઉના-ભાવનગર નેશનલ હાઈવે પર અકસ્માત','કારમાં સવાર લોકોને ગંભીર ઈજા','ઘાયલોને હોસ્પિટલ ખસેડાયા']):
    y=1410+i*72;d.ellipse((60,y-11,82,y+11),fill=RED);T(d,106,y+3,s,48,(75,75,82),910,'lm',0)
desk(d,540,1650);d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save(f'4_WhatsApp_Plate_{NM}.jpg',quality=94)
o=Image.new('RGB',(850,720),'gray')
for i,n in enumerate((f'2_YouTube_Short_{NM}_Cover.jpg',f'4_WhatsApp_Plate_{NM}.jpg')): o.paste(Image.open(n).resize((405,720),Image.LANCZOS),(i*440,0))
o.save('tt.jpg')
for n,x,y in(('2_YouTube_Short_Una_Nilgai_Cover',790,1228),('3_Instagram_Una_Nilgai_Cover',790,1228),('4_WhatsApp_Plate_Una_Nilgai',810,1020)):
    im=Image.open(n+'.jpg');d=ImageDraw.Draw(im);f=F(44);s='ગડકરી સાહેબ, જવાબ?';w=f.getlength(s)+48
    d.rounded_rectangle((x-w/2,y-40,x+w/2,y+40),14,fill=RED,outline='white',width=4);d.text((x,y+3),s,font=f,fill='white',anchor='mm');im.save(n+'.jpg',quality=94)
