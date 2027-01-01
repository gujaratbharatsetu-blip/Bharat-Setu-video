from PIL import Image,ImageDraw,ImageFont,ImageFilter
R='/home/claude/bharat-setu-video/';F=lambda s:ImageFont.truetype(R+'tools/fonts/NotoGuj900.ttf',s)
RED,DK=(190,14,28),(42,43,51);W,H=1080,1920
bg=Image.open('evb.png').convert('RGB');s=1100/bg.height;bg=bg.resize((int(bg.width*s),1100));im=Image.new('RGB',(W,H),'white');im.paste(bg,(-(bg.width-W)//2-250,820))
m=Image.new('L',(W,H));d=ImageDraw.Draw(m)
for y in range(820,1060): d.line((0,y,W,y),fill=int(255*(1060-y)/240))
im.paste((255,255,255),mask=m)
p=Image.open('person.png').convert('RGBA');p=p.crop(p.getbbox());h=1040;p=p.resize((int(p.width*h/p.height),h));x=(W-p.width)//2
g=Image.new('L',(W,H));g.paste(p.getchannel('A'),(x,H-h));im.paste('white',mask=g.filter(ImageFilter.MaxFilter(13)));im.paste(p,(x,H-h),p)
l=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');l=l.crop(l.getbbox());l=l.resize((270,int(l.height*270/l.width)));im.paste(l,(W-290,30),l)
d=ImageDraw.Draw(im)
for t,y,sz,c in [('જામનગર',330,170,RED),('તા. જામનગર, જિ. જામનગર',460,56,DK),('નકલી IPS',620,160,DK),('ઝડપાયો!',790,170,RED)]:
    d.text((540,y),t,font=F(sz),fill=c,anchor='mm',stroke_width=10,stroke_fill='white')
d.rounded_rectangle((120,1720,960,1840),24,fill=RED);d.text((540,1780),'કાર્ડમાંથી શું નીકળ્યું?',font=F(62),fill='white',anchor='mm')
im.save('2_YouTube_Short_Cover_Jamnagar.jpg',quality=94)
