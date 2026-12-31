from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
import numpy as np, random
exec(open('mag.py').read().split('def magazine')[0])
exec('def cut'+open('mag2.py').read().split('def cut')[1].split('def studio')[0])
NAVY=(13,24,58);OR=(255,153,28);BR=(196,20,30)
def make(kind,name,sub,out,seed):
    random.seed(seed)
    bg=Image.new('RGBA',(W,H),NAVY);d=ImageDraw.Draw(bg)
    for i in range(9000):
        x=random.randrange(W);y=int(abs(random.gauss(0,330)))
        if i%5==0: y=random.randrange(H) if x<90 or x>990 else y
        s=random.choice([1,1,2,2,3,5])
        d.ellipse([x,y,x+s,y+s],fill=random.choice([(255,206,90),(232,170,50),(255,232,160),(190,135,40)]))
    g=lg(330);bg.alpha_composite(g,((W-g.width)//2,26));d=ImageDraw.Draw(bg)
    cx,cy,r=540,780,405
    S4=4
    def disc(rad,col,width=None):
        m=Image.new('L',(rad*2*S4+40,)*2);md=ImageDraw.Draw(m);box=[20,20,20+rad*2*S4,20+rad*2*S4]
        if width: md.ellipse(box,outline=255,width=width*S4)
        else: md.ellipse(box,fill=255)
        m=m.resize((m.width//S4,)*2,Image.LANCZOS);bg.paste(Image.new('RGBA',m.size,col),(cx-m.width//2,cy-m.height//2),m)
    disc(440,OR,11);disc(r,(255,255,255))
    R2=388;size=R2*2
    sh=Image.radial_gradient('L').resize((size*2,size*2)).crop((size//2,size//2,size//2+size,size//2+size))
    ph=Image.composite(Image.new('RGB',(size,size),(36,66,150)),Image.new('RGB',(size,size),(150,185,240)),sh).convert('RGBA')
    c=cut(kind);c=c.crop(c.getbbox())
    if kind=='rj':
        k=1250/c.height;p=c.resize((int(c.width*k),1250),Image.LANCZOS)
        face=p.crop((0,0,p.width,400)).getchannel('A').getbbox();fx=(face[0]+face[2])//2
        ph.alpha_composite(p.crop((max(0,fx-R2),0,min(p.width,fx+R2),size-50)),(max(0,R2-fx),50))
    else:
        p=c.resize((700,int(c.height*700/c.width)),Image.LANCZOS)
        ph.alpha_composite(p.crop((0,0,700,min(p.height,size))),((size-700)//2,size-min(p.height,size)))
    m=Image.new('L',(size*4,size*4));ImageDraw.Draw(m).ellipse([0,0,size*4-1,size*4-1],fill=255)
    bg.paste(ph,(cx-R2,cy-R2),m.resize((size,size),Image.LANCZOS));d=ImageDraw.Draw(bg)
    def brush(y0,y1,col):
        for y in range(y0,y1,7):
            edge=min(y-y0,y1-y)/(y1-y0)
            a=int(110-edge*170+random.randrange(-55,45));b=int(970+edge*170+random.randrange(-45,55))
            d.rounded_rectangle([a,y,b,y+random.randrange(9,18)],5,fill=col)
        for _ in range(90):
            x=random.choice([random.randrange(30,190),random.randrange(890,1050)]);y=random.randrange(y0,y1)
            d.line([(x,y),(x+random.randrange(20,80),y-random.randrange(0,8))],fill=col,width=random.randrange(2,7))
    brush(1150,1490,OR)
    d.text((540,1215),'HAPPY',font=S(105,700),fill=(15,15,20),anchor='mm')
    d.text((540,1320),'BIRTHDAY',font=fit(S,'BIRTHDAY',170,800,700),fill=(15,15,20),anchor='mm')
    d.text((540,1432),name,font=fit(N,name,82,760,900),fill=BR,anchor='mm',stroke_width=5,stroke_fill=WHITE)
    d.text((540,1535),sub,font=fit(N,sub,42,900,700),fill=WHITE,anchor='mm')
    for i,l in enumerate(['ભારત સેતુ પરિવાર તરફથી આપને','જન્મદિવસની હાર્દિક શુભેચ્છાઓ!','સુખ, સ્વાસ્થ્ય અને સફળતા સદા સાથે રહે.']):
        d.text((540,1620+i*64),l,font=fit(N,l,44,940,700),fill=OR,anchor='mm')
    d.rectangle([0,1825,W,H],fill=BR);d.rectangle([0,1825,W,1833],fill=WHITE)
    d.text((40,1878),'ગુજરાતનો અવાજ, ભારત સેતુ',font=N(34,700),fill=WHITE,anchor='lm')
    d.text((1040,1878),'01.01.2027',font=N(40,900),fill=WHITE,anchor='rm')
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
make('rj','રજાક નાયા','જિલ્લા પત્રકાર, ગીર સોમનાથ','Ring_Rajak_Naya.jpg',3)
make('vk','એન. વિશ્વકર્મા','પત્રકાર, ભચાઉ (કચ્છ)','Ring_N_Vishwakarma.jpg',8)
s=Image.new('RGB',(1080,960))
for i,n in enumerate(['Ring_Rajak_Naya','Ring_N_Vishwakarma']): s.paste(Image.open(n+'.jpg').resize((540,960)),(i*540,0))
s.save('/tmp/ring.jpg')
