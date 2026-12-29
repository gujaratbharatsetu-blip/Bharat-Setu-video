# Short + Instagram cover that keeps the answer hidden ("જજે શું કહ્યું?")
import sys;sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import *
PP=R+'assets/people/danabhai_bharwad_sinhbal_cutout.png';NM='GirGadhada_Sinhbal_Bhag3';DS='રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ'
src=open('/home/claude/repo/tools/khapat_mati/cover.py').read();exec(src[src.index('def edge('):src.index("im=base(400")].replace("1080-p.width+20","PX"))
PX=360;im=base(440,760,760,480);logo(im,300,754,200);d=ImageDraw.Draw(im)
T(d,50,280,'ગીર ગઢડા',190,RED,680,'lm');T(d,56,412,'સિંહબાળ કેસ: ભાગ 3',56,DK,680,'lm');T(d,540,1310,'"વીડિયો AIનો"ની દલીલ!',118,DK,1000);T(d,540,1490,'જજે શું કહ્યું?',200,RED,1000);desk(d,540,1625)
for p in('2_YouTube_Short','3_Instagram'): im.save(f'{p}_{NM}_Cover.jpg',quality=94)
im.resize((540,960)).save('cq.jpg')
