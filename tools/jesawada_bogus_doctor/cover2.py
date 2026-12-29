# Short and Instagram cover with the accused and PI Rana, each with a name tag
import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
A=R+'assets/people/';PP=A+'sj_rana_pi_sog_dahod_cutout.png'
s=open(R+'tools/khapat_mati/cover.py').read();exec(s[s.index('def edge('):s.index("im=base(400")].replace("1080-p.width+20","PX").replace('રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ','કિશોર ડબગર, દાહોદ જિલ્લા પત્રકાર'))
PX=510;im=base(440,730,760,470);p=Image.open(A+'jesawada_accused_kalidas_haldar_cutout.png').convert('RGBA');p=p.crop(p.getbbox());h=560;p=p.resize((int(p.width*h/p.height),h),Image.LANCZOS);edge(im,p,20,640)
m=Image.new('L',im.size);m.paste(Image.linear_gradient('L').resize((1080,60)),(0,1140));m.paste(255,(0,1200,1080,1920));im.paste((255,255,255),mask=m);logo(im,300,754,200);d=ImageDraw.Draw(im)
def tag(cx,cy,t,c):
    f=F(44);w=f.getlength(t)+44;d.rounded_rectangle((cx-w/2,cy-38,cx+w/2,cy+38),12,fill=c,outline='white',width=4);d.text((cx,cy+3),t,font=f,fill='white',anchor='mm')
tag(265,1120,'આરોપી',RED);tag(790,1120,'પી.આઈ. એસ.જે. રાણા',(16,66,140))
T(d,50,280,'જેસાવાડા',200,RED,680,'lm');T(d,56,412,'તા. ગરબાડા, જિ. દાહોદ',56,DK,680,'lm');T(d,540,1290,'ડિગ્રી વગરનો ડોક્ટર?',130,DK,1000);T(d,540,1475,'દંડ કેટલો?',220,RED,1000);desk(d,540,1625)
for n in('2_YouTube_Short','3_Instagram'): im.save(n+'_Jesawada_Bogus_Doctor_Cover.jpg',quality=94)
