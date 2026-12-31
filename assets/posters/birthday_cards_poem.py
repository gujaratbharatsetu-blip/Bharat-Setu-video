from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
import numpy as np
exec(open('mag.py').read().split('def magazine')[0])
exec('def cut'+open('mag2.py').read().split('def cut')[1].split('def studio')[0])
BLUE=(16,44,128)
POEM=['નવા વર્ષનો પહેલો સૂરજ','ખુશીઓ લાવ્યો ખાસ,','જન્મદિવસે પૂરી થાઓ','મનની દરેક આશ.','',
'કલમ તમારી સાચી રહે,','અવાજ રહે બુલંદ,','ગામ-ગામની વાત કહેતાં','મળજો સદા આનંદ.','',
'તંદુરસ્તી સાથે રહે,','હસતો રહે પરિવાર,','ભારત સેતુ પાઠવે છે','શુભેચ્છા અપરંપાર!']
def make(kind,name,sub,out):
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    t=np.clip(np.hypot(xx-540,yy-500)/1300,0,1)[...,None]
    bg=Image.fromarray((np.array([200,22,32])*(1-t)+np.array([96,4,14])*t).astype(np.uint8)).convert('RGBA')
    d=ImageDraw.Draw(bg)
    d.polygon([(0,330),(W,230),(W,450),(0,550)],fill=BLUE)
    d.line([(0,318),(W,218)],fill=WHITE,width=6);d.line([(0,562),(W,462)],fill=(255,196,90),width=8)
    g=lg(300);bg.alpha_composite(g,((W-g.width)//2,14));d=ImageDraw.Draw(bg)
    ti=Image.new('RGBA',(1100,200));ImageDraw.Draw(ti).text((550,100),'જન્મદિવસ મુબારક',font=fit(N,'જન્મદિવસ મુબારક',120,960,900),fill=WHITE,anchor='mm')
    ti=ti.rotate(5.3,expand=True,resample=Image.BICUBIC);bg.alpha_composite(ti,((W-ti.width)//2,390-ti.height//2))
    fw,fh=480,1080;fx,fy=34,600
    ph=Image.new('RGBA',(fw,fh))
    G=R+'assets/generated/2026-12-25-christmas-gujarat/'
    if kind=='rj': sc=Image.open(G+'santa_somnath.jpg').convert('RGB').crop((772,0,1152,855))
    else: sc=Image.open(G+'santa_kutch.jpg').convert('RGB').crop((845,140,1152,831))
    ph.paste(ImageEnhance.Sharpness(sc.resize((fw,fh),Image.LANCZOS)).enhance(1.25),(0,0))
    c=cut(kind);c=c.crop(c.getbbox())
    h=900 if kind=='rj' else 640
    p=c.resize((int(c.width*h/c.height),h),Image.LANCZOS)
    x=(fw-p.width)//2-(40 if kind=='rj' else 0);y=fh-int(h*(.80 if kind=='rj' else 1))
    ph.alpha_composite(p.crop((max(0,-x),0,min(p.width,fw-x),min(p.height,fh-y))),(max(0,x),y))
    bg.paste(ph,(fx,fy))
    d=ImageDraw.Draw(bg);d.rectangle([fx-6,fy-6,fx+fw+5,fy+fh+5],outline=WHITE,width=8)
    d.rounded_rectangle([538,594,1052,1685],26,fill=(255,249,236),outline=(255,196,90),width=6)
    d.text((795,650),'શુભેચ્છા કાવ્ય',font=N(46,900),fill=RED,anchor='mm')
    d.line([(660,692),(930,692)],fill=BLUE,width=4)
    size=42
    while max(N(size,700).getlength(l) for l in POEM)>470: size-=1
    y=740
    for i,l in enumerate(POEM):
        if not l: y+=34;continue
        d.text((795,y),l,font=N(size,700),fill=BLUE if 5<=i<=8 else (40,20,20),anchor='mm');y+=72
    d.rectangle([0,1715,W,H],fill=WHITE);d.rectangle([0,1715,W,1727],fill=BLUE)
    d.text((540,1782),name,font=fit(N,name,80,980,900),fill=RED,anchor='mm')
    d.text((540,1857),sub+'  •  1 જાન્યુઆરી 2027',font=fit(N,sub+'  •  1 જાન્યુઆરી 2027',36,1000,700),fill=BLUE,anchor='mm')
    bg.convert('RGB').save(out,quality=95)
make('rj','રજાક નાયા','જિલ્લા પત્રકાર, ગીર સોમનાથ','Poem_Rajak_Naya.jpg')
make('vk','એન. વિશ્વકર્મા','પત્રકાર, ભચાઉ (કચ્છ)','Poem_N_Vishwakarma.jpg')
s=Image.new('RGB',(1080,960))
for i,n in enumerate(['Poem_Rajak_Naya','Poem_N_Vishwakarma']): s.paste(Image.open(n+'.jpg').resize((540,960)),(i*540,0))
s.save('/tmp/poem.jpg')
