from PIL import Image,ImageDraw,ImageFont,ImageOps
import subprocess
R='/home/claude/repo/'
F=lambda s:ImageFont.truetype(R+'tools/fonts/NotoGuj900.ttf',s)
subprocess.run(['ffmpeg','-v','error','-y','-ss','0.5','-i','2_YouTube_Short_Jetpur_Khado_9x16.mp4','-frames:v','1','f.png'],check=True)
bg=ImageOps.fit(Image.open('bg.jpg').convert('RGB'),(1080,1920))
d=ImageDraw.Draw(bg);RED=(196,18,30);NAVY=(14,30,80)
p=Image.open(R+'assets/people/jayesh_radadiya_cutout.png').convert('RGBA');p=p.crop(p.getbbox());p=p.resize((int(p.width*820/p.height),820))
bg.paste(p,(1080-p.width+60,1920-820),p)
d.rounded_rectangle((40,320,1040,560),28,fill='white');d.text((540,400),'થાણાગાલોળ',font=F(120),fill=RED,anchor='mm');d.text((540,505),'તા. જેતપુર  •  જિ. રાજકોટ',font=F(48),fill=NAVY,anchor='mm')
d.rounded_rectangle((40,590,1040,870),28,fill=RED);d.text((540,665),'ખાડો ખોદે કોઈ,',font=F(100),fill='white',anchor='mm');d.text((540,790),'ને પડે કોઈ!',font=F(120),fill='white',anchor='mm')
l=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');l=l.crop(l.getbbox());l=l.resize((300,int(l.height*300/l.width)));bg.paste(l,(750,60),l)
d.rounded_rectangle((30,1810,720,1890),14,fill='white');d.text((50,1850),'ધારાસભ્ય જયેશ રાદડિયા • ફાઇલ ફોટો',font=F(34),fill=NAVY,anchor='lm')
bg.save('2_YouTube_Short_Jetpur_Khado_Cover.jpg',quality=93)
