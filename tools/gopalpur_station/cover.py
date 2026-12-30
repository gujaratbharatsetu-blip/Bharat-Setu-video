import sys;R='/home/claude/repo/';sys.path.insert(0,R+'tools/thumb_white')
from thumb import *
PP='v2_cut.png';Image.open('p2.jpg').save('bgt.png')
src=open(R+'tools/khapat_mati/cover.py').read();exec(src[src.index('def edge('):src.index("im=base(400")].replace('રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ','એન. વિશ્વકર્મા, પત્રકાર, કચ્છ'))
NM='Gopalpur_Station'
im=base(440,720,760,520);logo(im,300,754,200);d=ImageDraw.Draw(im)
T(d,50,280,'ગોપાલપુર',200,RED,680,'lm');T(d,56,412,'ગાંધીધામ, જિ. કચ્છ',54,DK,680,'lm');T(d,540,1310,'સાડા ત્રણ મહિનામાં',130,DK,1000);T(d,540,1490,'ટાઇલ્સ ઉખડી!',200,RED,1000);desk(d,540,1625)
for p in('2_YouTube_Short','3_Instagram'): im.save(f'{p}_{NM}_Cover.jpg',quality=94)
im=base(330,690,740,400);d=ImageDraw.Draw(im);d.rectangle((0,0,1080,16),fill=RED);logo(im,340,370,36)
d.rounded_rectangle((30,360,590,440),14,fill=RED);d.text((310,402),'ગોપાલપુર, જિ. કચ્છ',font=F(46),fill='white',anchor='mm')
T(d,540,1130,'નવું રેલવે સ્ટેશન, ટાઇલ્સ ઉખડી!',105,DK,1000);T(d,540,1292,'જવાબદાર કોણ?',140,RED,1000)
for i,s in enumerate(['15 સપ્ટેમ્બરે લોકાર્પણ થયું હતું','ગેટ તૂટેલો, બગીચો સુકાયેલો','કામ હલકી ગુણવત્તાનું હોવાનો આક્ષેપ']):
    y=1410+i*72;d.ellipse((60,y-11,82,y+11),fill=RED);T(d,106,y+3,s,48,(75,75,82),910,'lm',0)
desk(d,540,1650);d.rectangle((0,1800,1080,1920),fill=RED);d.text((540,1862),'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',font=F(50,0),fill='white',anchor='mm')
im.save(f'4_WhatsApp_Plate_{NM}.jpg',quality=94)
o=Image.new('RGB',(850,720),'gray')
for i,n in enumerate((f'2_YouTube_Short_{NM}_Cover.jpg',f'4_WhatsApp_Plate_{NM}.jpg')): o.paste(Image.open(n).resize((405,720),Image.LANCZOS),(i*440,0))
o.save('tt.jpg')
