import sys,subprocess,glob
sys.path.insert(0,'/home/claude/repo/tools/thumb_white')
from thumb import white
subprocess.run(['ffmpeg','-v','error','-y','-ss','1','-i',glob.glob('/mnt/user-data/uploads/*1000321692.mp4')[0],'-frames:v','1','-vf','scale=1920:1080:flags=lanczos,unsharp=5:5:0.8','bg.jpg'],check=True)
white('bg.jpg','/home/claude/repo/assets/people/jayesh_radadiya_cutout.png','થાણાગાલોળ','તા. જેતપુર, જિ. રાજકોટ',[('ખાડો ખોદે કોઈ,','dark',92,420),('ને પડે કોઈ!','red',150,590),('ધારાસભ્ય સાહેબ, દેખાય છે?','dark',52,750)],'1_YouTube_Long_Jetpur_Khado_Thumbnail.jpg',rep=('ચિરાગ સોલંકી','જેતપુર તાલુકા પત્રકાર'),h=700,x=1220,by=1080,cx=.45)

from PIL import Image,ImageDraw,ImageFont
im=Image.open('1_YouTube_Long_Jetpur_Khado_Thumbnail.jpg').convert('RGB');d=ImageDraw.Draw(im)
f=ImageFont.truetype('/home/claude/repo/tools/fonts/NotoGuj700.ttf',34)
t='ધારાસભ્ય જયેશ રાદડિયા • ફાઇલ ફોટો';w=d.textlength(t,font=f)
d.rounded_rectangle((1920-w-60,1010,1900,1065),8,fill='white');d.text((1920-w-40,1014),t,font=f,fill=(20,30,70))
im.save('1_YouTube_Long_Jetpur_Khado_Thumbnail.jpg',quality=93)
