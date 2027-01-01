import sys,subprocess
sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import white
D='/home/claude/dhoraji/'
subprocess.run(['ffmpeg','-v','error','-y','-ss','3','-i',D+'raw/521.mp4','-frames:v','1','-vf','scale=1920:-2:flags=lanczos,unsharp=5:5:0.8','bg.jpg'],check=True)
white('bg.jpg',D+'work/cut/chavda.png','ધોરાજી','તા. ધોરાજી, જિ. રાજકોટ',[('સરદાર ટાઉનહોલમાં','dark',100,500),('લાદી રામભરોસે!','red',150,680),('લિફ્ટ પણ બંધ','dark',84,825)],'1_YouTube_Thumbnail_Dhoraji.jpg',rep=('નયન રાવરાણી','પત્રકાર'),h=760,x=1040,by=1080)
