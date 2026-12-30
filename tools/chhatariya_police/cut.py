from PIL import Image,ImageDraw
import subprocess
from rembg import remove,new_session
s=new_session('u2net_human_seg');ims=[]
for t in(6,6.6,7.3):
    subprocess.run(f"ffmpeg -v error -y -ss {t} -i c710.mp4 -frames:v 1 -vf scale=2544:-2:flags=lanczos,unsharp=5:5:0.8 p{t}.png".split())
    remove(Image.open(f'p{t}.png'),session=s).save(f'a{t}.png');ims.append(Image.open(f'a{t}.png').resize((848,478)))
o=Image.new('RGB',(2544,478),(0,120,60))
for i,m in enumerate(ims):o.paste(m,(i*848,0),m)
o.save('cuts.jpg')
