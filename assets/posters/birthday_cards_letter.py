from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
import numpy as np, random
exec(open('mag.py').read().split('def magazine')[0])
exec('def cut'+open('mag2.py').read().split('def cut')[1].split('def studio')[0])
NAVY=(13,24,58);OR=(255,153,28);BR=(196,20,30)

def make(kind,dear,place,name,sub,out):
    bg=Image.new('RGBA',(W,H),(255,250,238));d=ImageDraw.Draw(bg)
    g=lg(290);bg.alpha_composite(g,(50,40));d=ImageDraw.Draw(bg)
    cx,cy,r=850,225,160
    size=r*2
    c=cut(kind);c=c.crop(c.getbbox())
    ph=Image.new('RGBA',(size,size),(120,160,225,255))
    if kind=='rj':
        p=c.resize((int(c.width*620/c.height),620),Image.LANCZOS)
        a=p.crop((0,0,p.width,190)).getchannel('A').getbbox();fx=(a[0]+a[2])//2
        ph.alpha_composite(p.crop((max(0,fx-r),0,min(p.width,fx+r),size-20)),(max(0,r-fx),20))
    else:
        p=c.resize((300,int(c.height*300/c.width)),Image.LANCZOS)
        ph.alpha_composite(p.crop((0,0,300,min(p.height,size))),(10,size-min(p.height,size)))
    m=Image.new('L',(size*4,size*4));ImageDraw.Draw(m).ellipse([0,0,size*4-1,size*4-1],fill=255)
    bg.paste(ph,(cx-r,cy-r),m.resize((size,size),Image.LANCZOS));d=ImageDraw.Draw(bg)
    d.ellipse([cx-r-8,cy-r-8,cx+r+8,cy+r+8],outline=OR,width=9)
    d.line([(60,430),(1020,430)],fill=BR,width=5)
    d.text((1020,478),'તા. 1 જાન્યુઆરી 2027',font=N(36,700),fill=NAVY,anchor='rm')
    d.text((540,555),'શુભેચ્છા પત્ર',font=N(76,900),fill=BR,anchor='mm')
    d.text((70,650),dear,font=N(46,900),fill=NAVY,anchor='lm')
    body=['સાદર નમસ્કાર.','',
    'નવા વર્ષના પહેલા દિવસે આપનો','જન્મદિવસ, એટલે ભારત સેતુ પરિવાર','માટે બેવડી ખુશીનો અવસર.','',
    place,'અવાજ આપ ભારત સેતુ સુધી','પહોંચાડો છો. આપની આ સફર','વધુ મજબૂત બને.','',
    'ઈશ્વર આપને સારું સ્વાસ્થ્ય,','લાંબું આયુષ્ય અને ખૂબ સફળતા આપે,','આપના પરિવારમાં સદા ખુશી રહે,','એવી હાર્દિક શુભકામના.']
    y=730
    for l in body:
        if not l: y+=30;continue
        d.text((70,y),l,font=fit(N,l,42,940,700),fill=(35,28,30),anchor='lm');y+=61
    d.text((1010,1655),'સ્નેહ સહ,',font=N(40,700),fill=NAVY,anchor='rm')
    d.text((1010,1720),'ભારત સેતુ ન્યુઝ પરિવાર',font=N(46,900),fill=BR,anchor='rm')
    d.rectangle([0,1790,W,H],fill=NAVY)
    d.text((540,1832),name,font=N(48,900),fill=WHITE,anchor='mm')
    d.text((540,1886),sub,font=N(32,700),fill=OR,anchor='mm')
    B=36
    fr=Image.new('RGB',(W,H),BR);fr.paste(bg.convert('RGB').resize((W-2*B,H-2*B),Image.LANCZOS),(B,B))
    f=N(22,900);unit='ભારત સેતુ  •  ન્યુઝ  •  '
    def strip(L):
        n=max(1,round(L/f.getlength(unit)));u=Image.new('RGBA',(int(f.getlength(unit)*n)+1,B))
        ImageDraw.Draw(u).text((0,B//2),unit*n,font=f,fill=WHITE,anchor='lm')
        return u.resize((L,B),Image.LANCZOS)
    a=strip(W-2*B);b=strip(H-2*B)
    for im,pos in [(a,(B,0)),(a,(B,H-B)),(b.rotate(90,expand=True),(0,B)),(b.rotate(-90,expand=True),(W-B,B))]:
        fr.paste(im,pos,im)
    d=ImageDraw.Draw(fr)
    for x in (B//2,W-B//2):
        for y in (B//2,H-B//2): d.ellipse([x-7,y-7,x+7,y+7],fill=OR)
    d.rectangle([B-3,B-3,W-B+2,H-B+2],outline=OR,width=3)
    fr.save(out,quality=95)
make('rj','પ્રિય રજાકભાઈ,','ગીર સોમનાથના ગામ-ગામનો','રજાક નાયા','જિલ્લા પત્રકાર, ગીર સોમનાથ','Letter_Rajak_Naya.jpg')
make('vk','પ્રિય વિશ્વકર્માભાઈ,','ભચાઉ અને કચ્છના લોકોનો','એન. વિશ્વકર્મા','પત્રકાર, ભચાઉ (કચ્છ)','Letter_N_Vishwakarma.jpg')
s=Image.new('RGB',(1080,960))
for i,n in enumerate(['Letter_Rajak_Naya','Letter_N_Vishwakarma']): s.paste(Image.open(n+'.jpg').resize((540,960)),(i*540,0))
s.save('/tmp/letter.jpg')
