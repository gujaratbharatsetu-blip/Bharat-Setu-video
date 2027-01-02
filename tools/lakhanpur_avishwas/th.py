import sys,subprocess
sys.path.insert(0,'.')
subprocess.run('cd ../repo && git show HEAD:tools/thumb_white/thumb.py > ../work/thumb_white.py',shell=True,check=True)
import thumb_white as t
from PIL import ImageFont
t.R='/home/claude/lakhanpur/a/'
t.F=lambda s,b=1:ImageFont.truetype(t.R+'fonts/'+('NotoGuj900.ttf' if b else 'Hind700.ttf'),s)
import shutil,os
os.makedirs(t.R+'assets/brand',exist_ok=True);shutil.copy(t.R+'bharat_setu_logo.png',t.R+'assets/brand/')
subprocess.run(['ffmpeg','-v','error','-y','-ss','8','-i','/mnt/user-data/uploads/53ec3d12-1000323214.mp4','-frames:v','1','bg.png'],check=True)
t.white('bg.png',t.R+'harsh_sanghavi_topi_cutout.png','લખણપુર','તા. સુખસર, જિ. દાહોદ',[('ખુરશી ગઈ ને','dark',90,420),('પથ્થર છૂટ્યા!','red',130,560),('ગૃહમંત્રીજી, જવાબ આપો!','dark',62,720)],'1_Lakhanpur_Thumbnail_16x9.jpg',rep=('કિશોર ડબગર','દાહોદ'),h=860,x=1080,by=1090,cx=.6)
