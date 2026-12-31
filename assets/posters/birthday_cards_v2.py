from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance,ImageChops
exec(open('mag.py').read().split('def magazine')[0])
def cut(kind):
    c=Image.open(kind+'_cut.png').convert('RGBA')
    a=c.getchannel('A').point(lambda v:0 if v<90 else v).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8))
    rgb=c.convert('RGB').filter(ImageFilter.MedianFilter(3)).filter(ImageFilter.UnsharpMask(2,90,2))
    rgb=ImageEnhance.Contrast(ImageEnhance.Color(rgb).enhance(.92 if kind=='vk' else .95)).enhance(1.08)
    if kind=='vk': rgb=ImageEnhance.Brightness(rgb).enhance(.95)
    rgb.putalpha(a);return rgb
def person(kind,h,maxw=None):
    c=cut(kind);c=c.crop(c.getbbox())
    if kind=='rj': c=c.crop((0,0,c.width,int(c.height*.86)))
    k=h/c.height
    if maxw and c.width*k>maxw:k=maxw/c.width
    return c.resize((int(c.width*k),int(c.height*k)),Image.LANCZOS)
def studio(c0,c1,cy=800):
    m=Image.radial_gradient('L').resize((2600,2600)).crop((760,1300-cy,1840,3220-cy))
    bg=Image.composite(Image.new('RGB',(W,H),c1),Image.new('RGB',(W,H),c0),m)
    n=Image.effect_noise((W,H),18)
    return Image.blend(bg,Image.merge('RGB',[n]*3),.05).convert('RGBA')
def put(bg,p,x,y,shadow=90):
    s=Image.new('RGBA',bg.size);sh=Image.new('RGBA',p.size,(0,0,0,0));sh.putalpha(p.getchannel('A').point(lambda v:v*shadow//255))
    s.paste(sh,(x-26,y+14),sh);bg.alpha_composite(s.filter(ImageFilter.GaussianBlur(28)))
    l=Image.new('RGBA',bg.size);l.paste(p,(x,y),p);bg.alpha_composite(l)
def block(text,font,w,h,color):
    b=font.getbbox(text);m=Image.new('L',(b[2]-b[0]+8,b[3]-b[1]+8))
    ImageDraw.Draw(m).text((4-b[0],4-b[1]),text,font=font,fill=255)
    m=m.resize((w,h),Image.LANCZOS);o=Image.new('RGBA',(w,h),color+(0,));o.putalpha(m);return o
def cover(kind,name,sub,place,out):
    bg=studio((214,205,190),(70,58,48)) if False else studio((38,30,26),(150,112,78),760)
    bg.alpha_composite(block('જન્મદિવસ',N(300,900),1000,330,(250,244,232)),(40,185))
    p=person(kind,1430,1080) if kind=='rj' else person(kind,1380,1080)
    put(bg,p,(W-p.width)//2+(150 if kind=='rj' else 0),H-p.height if kind=='rj' else H-p.height,120)
    shade(bg,1290,H,0,230);d=ImageDraw.Draw(bg)
    def t(x,y,s,f,fill=WHITE,a='la'):
        d.text((x+2,y+3),s,font=f,fill=(20,14,10),anchor=a);d.text((x,y),s,font=f,fill=fill,anchor=a)
    g=lg(230);bg.alpha_composite(g,(W-g.width-28,24));d=ImageDraw.Draw(bg)
    t(44,44,'ખાસ અંક',N(40,900),GOLD);t(44,98,'1 જાન્યુઆરી 2027',N(34,700))
    if kind=='rj':
        t(44,600,'નવું વર્ષ',S(74,700));t(44,680,'નવી સફર',S(74,700),GOLD)
        d.line([(46,792),(300,792)],fill=GOLD,width=4)
        t(44,815,'ગામનો અવાજ,',N(34,700));t(44,862,place,N(34,700))
    t(540,1590,name,fit(S,name,190,1000,700),a='mm')
    d.line([(190,1700),(890,1700)],fill=GOLD,width=3)
    t(540,1750,sub,fit(N,sub,46,980,700),a='mm')
    t(540,1840,'હાર્દિક શુભેચ્છાઓ!',S(84,600),GOLD,'mm')
    bg.convert('RGB').save(out,quality=95)
def poster(kind,l1,l2,name,sub,out):
    bg=studio((228,220,208),(244,240,233),900);brown=(172,108,56)
    bg.alpha_composite(block(l1,N(300,900),960,520,brown),(60,190))
    bg.alpha_composite(block(l2,N(300,900),960,520,brown),(60,760))
    p=person(kind,1080,700) if kind=='rj' else person(kind,1000,720)
    g_=ImageEnhance.Contrast(p.convert('L')).enhance(1.12).convert('RGBA');g_.putalpha(p.getchannel('A'))
    y=1610-g_.height
    a=g_.getchannel('A');ramp=Image.new('L',g_.size,255);rd=ImageDraw.Draw(ramp)
    for i in range(220): rd.line([(0,g_.height-220+i),(g_.width,g_.height-220+i)],fill=int(255*(1-i/219)))
    g_.putalpha(ImageChops.multiply(a,ramp))
    put(bg,g_,(W-g_.width)//2+(170 if kind=='rj' else 0),y,70)
    d=ImageDraw.Draw(bg)
    g=lg(230);bg.alpha_composite(g,(W-g.width-24,12));d=ImageDraw.Draw(bg)
    d.text((60,80),'1 જાન્યુઆરી 2027',font=N(40,700),fill=INK,anchor='lm')
    bg.alpha_composite(block('જન્મદિવસ',N(300,900),880,190,(24,22,20)),(100,1530));d=ImageDraw.Draw(bg)
    d.text((540,1785),name,font=fit(N,name,62,960,900),fill=RED,anchor='mm')
    d.text((540,1852),sub,font=fit(N,sub,36,960,700),fill=INK,anchor='mm')
    bg.convert('RGB').save(out,quality=95)
def photo(kind,out):
    bg=studio((40,30,24),(172,132,94),700)
    if kind=='rj': p=person('rj',1700);p=p.crop((0,0,p.width,int(p.height*.66)));k=1500/p.height;p=p.resize((int(p.width*k),1500),Image.LANCZOS);put(bg,p,(1080-p.width)//2,H-p.height)
    else: p=person('vk',1500,1080);put(bg,p,(1080-p.width)//2,H-p.height)
    bg=bg.crop((0,H-int(1080*740/650)-(330 if kind=='rj' else 0),1080,H-(330 if kind=='rj' else 0)))
    bg.convert('RGB').save(out,quality=95)
cover('rj','રજાક નાયા','જિલ્લા પત્રકાર, ગીર સોમનાથ','ગીર સોમનાથથી','Magazine_Rajak_Naya.jpg')
cover('vk','એન. વિશ્વકર્મા','પત્રકાર, ભચાઉ (કચ્છ)','ભચાઉથી','Magazine_N_Vishwakarma.jpg')
poster('rj','રજાક','નાયા','રજાક નાયા','જિલ્લા પત્રકાર, ગીર સોમનાથ  •  ભારત સેતુ પરિવાર','Poster_Rajak_Naya.jpg')
poster('vk','એન.','વિશ્વકર્મા','એન. વિશ્વકર્મા','પત્રકાર, ભચાઉ (કચ્છ)  •  ભારત સેતુ પરિવાર','Poster_N_Vishwakarma.jpg')
photo('rj','ph_rj.jpg');photo('vk','ph_vk.jpg')
src=open('mag.py').read()
exec('def paper'+src.split('def paper')[1].split("magazine('rj'")[0])
def full(n): return (0,0)+Image.open(n).size
paper('ph_rj.jpg',full('ph_rj.jpg'),'રજાક નાયા','જિલ્લા પત્રકાર, ગીર સોમનાથ','આજે રજાક નાયાનો','Newspaper_Rajak_Naya.jpg')
paper('ph_vk.jpg',full('ph_vk.jpg'),'એન. વિશ્વકર્મા','પત્રકાર, ભચાઉ (કચ્છ)','આજે એન. વિશ્વકર્માનો','Newspaper_N_Vishwakarma.jpg')
s=Image.new('RGB',(1620,1920),(80,80,80))
for i,n in enumerate(['Magazine','Poster','Newspaper']):
    for j,p in enumerate(['Rajak_Naya','N_Vishwakarma']): s.paste(Image.open(f'{n}_{p}.jpg').resize((540,960)),(i*540,j*960))
s.save('/tmp/v10.jpg')
