import numpy as np, math, random
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance,ImageChops
exec(open('mag.py').read().split('def magazine')[0])
exec('def cut'+open('mag2.py').read().split('def cut')[1].split('def studio')[0])
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def arr(a): return Image.fromarray(np.clip(a,0,255).astype(np.uint8),'RGB')
def screen(base,layer): return ImageChops.screen(base,layer)
def background(seed,cy):
    random.seed(seed);np.random.seed(seed)
    r=np.hypot(xx-540,(yy-cy)*.75)
    t=np.clip(1-r/900,0,1)[...,None]**1.6
    a=np.array([5,7,22],np.float32)*(1-t)+np.array([38,62,150],np.float32)*t
    ang=np.arctan2(yy-cy,xx-540)
    rays=(np.clip(np.sin(ang*17)+np.sin(ang*29+1.7),0,2)/2)*np.clip(1-r/1300,0,1)
    a+=rays[...,None]*np.array([80,95,150],np.float32)
    for gx,gy,col,s in [(60,cy+80,(255,120,30),380),(1020,cy-160,(30,150,255),380),(540,cy,(255,185,90),300)]:
        a+=np.exp(-(((xx-gx)**2+(yy-gy)**2)/(2*s*s)))[...,None]*np.array(col,np.float32)*.42
    bg=arr(a)
    n=Image.effect_noise((270,480),70).resize((W,H),Image.BICUBIC).filter(ImageFilter.GaussianBlur(22))
    sm=np.clip((np.array(n,np.float32)-118)*3,0,120)*np.clip((yy-900)/700,0,1)
    bg=screen(bg,arr(np.dstack([sm*.9,sm*.75,sm])))
    l=Image.new('RGB',(W,H));d=ImageDraw.Draw(l)
    for fx,fy,col in [(150,430,(255,190,60)),(950,520,(80,200,255)),(90,1020,(255,90,120)),(990,1100,(255,190,60))]:
        for i in range(70):
            q=random.random()*6.283;r1=random.randrange(30,80);r2=r1+random.randrange(40,110)
            d.line([(fx+r1*math.cos(q),fy+r1*math.sin(q)),(fx+r2*math.cos(q),fy+r2*math.sin(q))],fill=col,width=2)
            d.ellipse([fx+r2*math.cos(q)-3,fy+r2*math.sin(q)-3,fx+r2*math.cos(q)+3,fy+r2*math.sin(q)+3],fill=(255,240,210))
    bg=screen(bg,screen(l,l.filter(ImageFilter.GaussianBlur(9))))
    b=Image.new('RGB',(W,H));d=ImageDraw.Draw(b)
    for i in range(110):
        x,y=random.randrange(W),random.randrange(H);s=random.randrange(6,34)
        k=random.uniform(.15,.6);d.ellipse([x-s,y-s,x+s,y+s],fill=(int(255*k),int(185*k),int(80*k)))
    return screen(bg,b.filter(ImageFilter.GaussianBlur(7))).convert('RGBA')
def grade(p):
    a=p.getchannel('A');rgb=p.convert('RGB')
    blur=rgb.filter(ImageFilter.GaussianBlur(18))
    n=np.array(rgb,np.float32);b=np.array(blur,np.float32)
    n=n+(n-b)*.18
    x=np.clip(n/255,0,1);x=x*x*(3-2*x)*.35+x*.65
    lum=x.mean(axis=2,keepdims=True)
    x=x+(1-lum)*np.array([-.02,0,.045])+lum*np.array([.035,.008,-.035])
    g=arr(x*255)
    al=np.array(a,np.float32)/255
    def rim(dx,col):
        s=np.roll(al,dx,axis=1);e=np.clip(al-s,0,1)
        e=np.array(Image.fromarray((e*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(7)),np.float32)/255*al
        return (e*.9)[...,None]*np.array(col,np.float32)
    g=screen(g,arr(rim(24,(255,140,40))+rim(-24,(40,160,255))))
    g=g.convert('RGBA');g.putalpha(a);return g
def place(bg,p,x,y):
    for col,rad,op in [((255,170,60),45,.75),((255,235,200),10,.55)]:
        m=Image.new('L',(W,H));m.paste(p.getchannel('A'),(x,y))
        m=m.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(rad))
        bg=screen(bg.convert('RGB'),Image.composite(Image.new('RGB',(W,H),col),Image.new('RGB',(W,H)),m.point(lambda v:int(v*op*.75)))).convert('RGBA')
    l=Image.new('RGBA',(W,H));l.paste(p,(x,y),p);bg.alpha_composite(l);return bg
def gold(text,font,maxw,depth=16):
    size=font.size
    while font.getlength(text)>maxw: size-=4;font=ImageFont.truetype(font.path,size,layout_engine=ImageFont.Layout.RAQM)
    b=font.getbbox(text);pad=90;w,h=b[2]-b[0]+pad*2,b[3]-b[1]+pad*2
    m=Image.new('L',(w,h));ImageDraw.Draw(m).text((pad-b[0],pad-b[1]),text,font=font,fill=255)
    o=Image.new('RGBA',(w,h))
    def lay(mask,col,dx=0,dy=0):
        l=Image.new('RGBA',(w,h),col+(0,));a=Image.new('L',(w,h));a.paste(mask,(dx,dy));l.putalpha(a);o.alpha_composite(l)
    lay(m.filter(ImageFilter.GaussianBlur(16)),(0,0,0),10,depth+10)
    for i in range(depth,0,-1): lay(m,(int(70+60*(1-i/depth)),int(36+36*(1-i/depth)),6),i//3,i)
    lay(m.filter(ImageFilter.MaxFilter(7)),(120,70,10))
    stops=[(0,(255,250,214)),(.38,(255,208,86)),(.52,(178,112,20)),(.62,(255,226,128)),(1,(196,128,28))]
    ys=np.clip((np.arange(h)-pad)/(h-2*pad),0,1)
    col=np.stack([np.interp(ys,[s for s,_ in stops],[c[i] for _,c in stops]) for i in range(3)],1)
    face=arr(np.repeat(col[:,None,:],w,1)).convert('RGBA');face.putalpha(m);o.alpha_composite(face)
    er=m.filter(ImageFilter.MinFilter(5));lay(ImageChops.subtract(m,ImageChops.offset(er,0,3)),(255,255,235))
    return o
def mid(bg,o,y): bg.alpha_composite(o,((W-o.width)//2,y-o.height//2))
def flare(bg,x,y,s):
    l=np.exp(-((xx-x)**2/(2*(s*3.2)**2)+(yy-y)**2/(2*(s*.05)**2)))+np.exp(-((xx-x)**2+(yy-y)**2)/(2*(s*.22)**2))+np.exp(-((xx-x)**2/(2*(s*.04)**2)+(yy-y)**2/(2*(s*1.1)**2)))*.6
    return screen(bg.convert('RGB'),arr(l[...,None]*np.array([255,225,170],np.float32))).convert('RGBA')
def make(kind,name,sub,out,seed):
    bg=background(seed,900)
    bg.alpha_composite(Image.new('RGBA',(W,H),(0,0,0,0)))
    mid(bg,gold('HAPPY BIRTHDAY',S(120,700),900,10),250)
    mid(bg,gold('જન્મદિવસ',N(300,900),960,26),440)
    p=grade(cut(kind).crop(cut(kind).getbbox()))
    if kind=='rj':
        p=p.crop((0,0,p.width,int(p.height*.84)));k=1260/p.height;p=p.resize((int(p.width*k),1260),Image.LANCZOS);x=(W-p.width)//2;y=540
    else:
        p=p.resize((880,int(p.height*880/p.width)),Image.LANCZOS);x=100;y=1680-p.height
    p=p if kind=="rj" else ImageEnhance.Brightness(p).enhance(.93)
    a=p.getchannel('A');r=np.ones((p.height,p.width),np.float32);f=260
    r[-f:]*=np.linspace(1,0,f)[:,None]
    p.putalpha(Image.fromarray((np.array(a,np.float32)*r).astype(np.uint8)))
    bg=place(bg,p,x,y)
    shade(bg,1360,H,0,225)
    bg=flare(bg,150,1475,190)
    mid(bg,gold(name,N(180,900),970,22),1570)
    d=ImageDraw.Draw(bg)
    d.rounded_rectangle([110,1680,970,1752],36,fill=(165,18,28),outline=(255,206,100),width=3)
    d.text((540,1716),sub,font=fit(N,sub,38,800,700),fill=WHITE,anchor='mm')
    d.text((540,1800),'હાર્દિક શુભેચ્છાઓ!  •  1 જાન્યુઆરી 2027',font=N(36,700),fill=(255,226,160),anchor='mm')
    g=lg(215);bg.alpha_composite(g,(W-g.width-22,14))
    random.seed(seed+5);l=Image.new('RGB',(W,H));d=ImageDraw.Draw(l)
    for i in range(170):
        x0,y0=random.randrange(W),random.choice([random.randrange(0,170),random.randrange(1340,H),random.randrange(H)])
        s=random.randrange(1,4)
        if 560<y0<1340 and 230<x0<850: continue
        d.ellipse([x0-s,y0-s,x0+s,y0+s],fill=(255,random.randrange(190,240),random.randrange(90,180)))
    bg=screen(bg.convert('RGB'),screen(l,l.filter(ImageFilter.GaussianBlur(5))))
    v=np.clip(1.12-(np.hypot((xx-540)/900,(yy-960)/1400))**2.2*.5,0,1)[...,None]
    arr(np.array(bg,np.float32)*v).save(out,quality=95)
make('rj','રજાક નાયા','જિલ્લા પત્રકાર, ગીર સોમનાથ','Heavy_Rajak_Naya.jpg',11)
make('vk','એન. વિશ્વકર્મા','પત્રકાર, ભચાઉ (કચ્છ)','Heavy_N_Vishwakarma.jpg',12)
s=Image.new('RGB',(1080,960))
for i,n in enumerate(['Heavy_Rajak_Naya','Heavy_N_Vishwakarma']): s.paste(Image.open(n+'.jpg').resize((540,960)),(i*540,0))
s.save('/tmp/h.jpg')
