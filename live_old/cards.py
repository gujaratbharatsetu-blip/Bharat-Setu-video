import subprocess,sys
sys.path.insert(0,'/home/claude/live')
from items import *
from PIL import Image,ImageDraw,ImageFont,ImageFilter,features
print('raqm',features.check('raqm'))
F=R+'tools/fonts/'
W,H=1920,1080;RED=(196,18,34);NAVY=(24,42,92);GR=(70,70,76)
def f(n,s):return ImageFont.truetype(F+n,s)
def fit(t,n,s,w):
    while f(n,s).getlength(t)>w:s-=2
    return f(n,s)
def bg(sad,sub):
    im=Image.new('RGB',(W,H),(246,246,248));d=ImageDraw.Draw(im)
    d.rectangle((0,985,W,H),fill=(255,255,255));d.rectangle((700,985,W,H),fill=RED);d.rectangle((0,981,W,985),fill=RED)
    d.text((60,1033),'ભારત સેતુ ન્યૂઝ',font=f('Hind700.ttf',50),fill=RED,anchor='lm')
    d.text((740,1033),sub,font=fit(sub,'Hind700.ttf',46,1120),fill='white',anchor='lm')
    l=Image.open(R+'assets/brand/'+('bharat_setu_logo.png' if sad else 'BharatSetu_Logo_MerryChristmas_SantaHat.png')).convert('RGBA');l=l.crop(l.getbbox());l.thumbnail((300,220))
    im.paste(l,(W-50-l.width,28),l);return im
def logo_only(): pass
for k,p,dt,pl,a,b,sad in I:
    o=f'/home/claude/live/cards/{k}'
    im=bg(sad,f'{pl}   |   {dt} ડિસેમ્બર 2026')
    subprocess.run(['ffmpeg','-v','error','-y','-ss','45' if k=='manthan' else '22','-i',p,'-frames:v','1',o+'_f.png'],check=True)
    s=Image.open(o+'_f.png').convert('RGB').resize((928,522))
    d=ImageDraw.Draw(im);x,y=940,300
    d.rectangle((x-8,y-8,x+936,y+530),fill=(255,255,255),outline=(205,205,210),width=2);im.paste(s,(x,y))
    im.save(o+'_bg.png')
    t=Image.new('RGBA',(W,H));d=ImageDraw.Draw(t)
    d.rounded_rectangle((60,300,890,822),18,fill=(255,255,255,255),outline=(215,215,220,255),width=2);d.rectangle((60,300,76,822),fill=RED)
    d.rounded_rectangle((110,335,350,403),10,fill=NAVY);d.text((230,370),'હવે જુઓ',font=f('Hind700.ttf',42),fill='white',anchor='mm')
    d.text((110,500),a,font=fit(a,'NotoGuj900.ttf',92,750),fill=RED,anchor='lm')
    d.text((110,630),b,font=fit(b,'NotoGuj900.ttf',72,750),fill=GR,anchor='lm')
    d.text((110,752),pl,font=fit(pl,'Hind700.ttf',50,750),fill=NAVY,anchor='lm')
    t.save(o+'_t.png')
    im.paste(t,(0,0),t);im.resize((480,270)).save(o+'_p.jpg')
# opening
im=bg(0,'ગુજરાતના ગામેગામના સમાચાર');d=ImageDraw.Draw(im);o='/home/claude/live/cards/opening';im.save(o+'_bg.png')
t=Image.new('RGBA',(W,H));d=ImageDraw.Draw(t)
d.text((960,440),'ભારત સેતુ ન્યૂઝ બુલેટિન',font=f('NotoGuj900.ttf',130),fill=RED,anchor='mm')
d.text((960,610),'છેલ્લા ત્રણ દિવસના મુખ્ય સમાચાર, એકસાથે',font=f('Hind700.ttf',72),fill=GR,anchor='mm')
t.save(o+'_t.png');im.paste(t,(0,0),t);im.resize((480,270)).save(o+'_p.jpg')
ks=['opening']+[i[0] for i in I]
c=Image.new('RGB',(480*4,270*7))
for n,k in enumerate(ks):c.paste(Image.open(f'/home/claude/live/cards/{k}_p.jpg'),(n%4*480,n//4*270))
c.save('/home/claude/live/sheet.jpg')
