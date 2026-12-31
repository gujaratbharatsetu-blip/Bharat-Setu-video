from PIL import Image,ImageDraw,ImageFont
from fontTools.ttLib import TTFont
V='/home/claude/bharat-setu-video/website/'
for n in ('guj','lat'):
    f=TTFont(V+n+'.woff2'); f.flavor=None; f.save(n+'.ttf')
def font(s,l=False,w=800):
    f=ImageFont.truetype(('lat' if l else 'guj')+'.ttf',s)
    try:
        a=f.get_variation_axes(); f.set_variation_by_axes([w if b['name'] in (b'Weight','Weight') else b['default'] for b in a])
    except OSError: pass
    return f
bg=Image.open(V+'ny/2027.webp').convert('RGB').resize((1080,1920),Image.LANCZOS)
# lower panel for text
grad=Image.new('L',(1,1920),0)
for y in range(1920): grad.putpixel((0,y),0 if y<1290 else min(246,int((y-1290)*2.4)))
bg.paste(Image.new('RGB',(1080,1920),(70,6,12)),(0,0),grad.resize((1080,1920)))
d=ImageDraw.Draw(bg)
import re
def line(y,t,size,fill):
    # Gujarati and Latin/digits drawn with their own fonts, centred, on one baseline
    parts=[(p,bool(re.match(r'[\x20-\x7e]',p))) for p in re.findall(r'[\x20-\x7e]+|[^\x20-\x7e]+',t)]
    fs=[font(size,l) for _,l in parts]; w=sum(f.getlength(p) for (p,_),f in zip(parts,fs)); x=(1080-w)/2
    assert w<1040,(t,w)
    for (p,_),f in zip(parts,fs):
        d.text((x,y),p,font=f,fill=fill,anchor='ls',stroke_width=2,stroke_fill=(40,0,0)); x+=f.getlength(p)
line(1510,'બાય બાય 2026',76,'white')
line(1618,'સ્વાગત છે 2027',96,(255,201,48))
line(1700,'નવા વર્ષની હાર્દિક શુભકામનાઓ',52,'white')
line(1785,'ભારત સેતુ ન્યૂઝ પરિવાર',50,(255,201,48))
line(1860,'bharatsetunews.com',40,'white')
lg=Image.open(V+'../assets/brand/newyear_2027/Final_Logo_Welcome2027.png').convert('RGBA'); lg=lg.crop(lg.getbbox()); lg=lg.resize((320,int(lg.height*320/lg.width)),Image.LANCZOS)
bg.paste(lg,(1080-lg.width-20,20),lg)
bg.save('card.jpg',quality=92)
