import subprocess,glob
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
U='/mnt/user-data/uploads'
def clip(n): return glob.glob(f'{U}/*{n}.mp4')[0]
F='fonts/Hind.ttf'
def font(s): return ImageFont.truetype(F,s)
def text(d,cx,y,t,s,fill=(255,255,255,255),stroke=None):
    f=font(s); d.text((cx+3,y+4),t,font=f,fill=(0,0,0,150),anchor='ma')
    d.text((cx,y),t,font=f,fill=fill,anchor='ma',stroke_width=stroke if stroke is not None else max(2,s//24),stroke_fill=(25,20,30,210))
def logo(im,w,x,y):
    l=Image.open('bharat_setu_logo.png').convert('RGBA'); l=l.crop(l.getbbox()); l=l.resize((w,round(l.height*w/l.width)),Image.LANCZOS)
    sh=Image.new('RGBA',im.size,(0,0,0,0)); a=l.getchannel('A').point(lambda v:v*110//255)
    sh.paste((0,0,0,255),(x+3,y+4),a); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6))); im.alpha_composite(l,(x,y))
def layer(W,H,name,fn=None,logow=None,logoxy=None):
    im=Image.new('RGBA',(W,H),(0,0,0,0))
    if fn: fn(im,ImageDraw.Draw(im))
    if logow: logo(im,logow,*logoxy)
    im.save(name); return name
GOLD=(255,214,110,255)
# overlays
layer(1920,1080,'l_logo.png',logow=140,logoxy=(1740,40))
layer(1080,1920,'v_logo.png',logow=125,logoxy=(915,200))
layer(1920,1080,'l_title.png',lambda i,d:(text(d,960,800,'ખાંભલીયાની સાંજ',110),text(d,960,955,'રાજુલા • અમરેલી',48,GOLD)))
layer(1920,1080,'l_end.png',lambda i,d:(d.rectangle((0,0,1920,1080),fill=(0,0,0,110)),text(d,960,330,'પંખીડાં રે, પાછાં આવજો',110,GOLD),text(d,960,560,'ફોલો કરો: ભારત સેતુ ન્યૂઝ',66)))
layer(1080,1920,'v_title.png',lambda i,d:(text(d,540,1520,'ખાંભલીયાની સાંજ',100),text(d,540,1665,'રાજુલા • અમરેલી',50,GOLD)))
def card(line,arrow):
    def fn(i,d):
        d.rectangle((0,0,1080,1920),fill=(0,0,0,120))
        text(d,540,620,'પૂરું ગીત સાંભળો',100,GOLD)
        text(d,540,790,'પૂરો વીડિયો જુઓ',92)
        d.rounded_rectangle((110,1200,970,1340),70,fill=(215,30,35,255))
        text(d,540,1225,line,58,stroke=0)
        if arrow:
            pts=[(910,1340),(960,1430),(880,1530),(640,1590)]
            d.line(pts[:3]+[(680,1585)],fill=(255,255,255,255),width=38,joint='curve')
            d.line(pts[:3]+[(680,1585)],fill=(215,30,35,255),width=24,joint='curve')
            d.polygon([(600,1600),(705,1540),(712,1635)],fill=(215,30,35,255),outline=(255,255,255,255),width=6)
    return fn
layer(1080,1920,'v_end_yt.png',card('નીચે આપેલી લિંક પર ક્લિક કરો',True))
layer(1080,1920,'v_end_ig.png',card('લિંક બાયોમાં છે',False))
GRADE='eq=contrast=1.08:saturation=1.28:gamma=0.98,unsharp=5:5:0.6'
def seg(out,src,ss,dur,vert):
    n=round(dur*30)
    if not vert:
        vf=(f"fps=30,scale=2112:1188:flags=lanczos,crop=1920:1080:'(iw-ow)*(0.2+0.6*n/{n})':'(ih-oh)*0.5',{GRADE},setsar=1")
        fc=f"[0:v]{vf}[v]"
    else:
        fc=(f"[0:v]fps=30,split[a][b];[a]scale=-2:1920,crop=1080:1920,gblur=sigma=30,eq=brightness=-0.12[bg];"
            f"[b]scale=-2:1188:flags=lanczos,crop=1080:1188:'(iw-ow)*(0.25+0.5*n/{n})':0,{GRADE}[fg];[bg][fg]overlay=0:330,setsar=1[v]")
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss),'-i',clip(src),'-filter_complex',fc,'-map','[v]','-an','-frames:v',str(n),'-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',out],check=True)
def render(out,shots,vert,overlays,dur,fade):
    lst=[]
    for k,(src,ss,d) in enumerate(shots):
        p=f'seg_{out[4:-4]}_{k}.mp4'; seg(p,src,ss,d,vert); lst.append(f"file '{p}'")
    open('list.txt','w').write('\n'.join(lst))
    cmd=['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','list.txt','-i','song.mp3']
    fc='';last='0:v'
    for k,(png,a,b) in enumerate(overlays):
        cmd+=['-loop','1','-framerate','30','-t',str(dur),'-i',png]
        if a is None: fc+=f"[{last}][{k+2}:v]overlay[o{k}];"
        else:
            fc+=(f"[{k+2}:v]format=rgba,fade=in:st={a}:d=0.5:alpha=1,fade=out:st={b-0.5}:d=0.5:alpha=1[t{k}];"
                 f"[{last}][t{k}]overlay=enable='between(t,{a},{b})'[o{k}];")
        last=f'o{k}'
    fc+=f"[1:a]atrim=0:{dur},loudnorm=I=-14:TP=-1.5,afade=out:st={dur-fade}:d={fade}[a]"
    subprocess.run(cmd+['-filter_complex',fc,'-map',f'[{last}]','-map','[a]','-t',str(dur),'-r','30','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-b:a','192k','-movflags','+faststart',out],check=True)
    print(out,flush=True)
E,A,B,C,D='97','95','96','98','100'
E,A,B,C,D='1000319097','1000319095','1000319096','1000319098','1000319100'
long=[(E,13,4),(A,14,3.8),(B,0,4.5),(C,6.8,2.9),(D,0,5.8),(A,0,5),(A,7,8),(B,8,7),(A,21,5),(D,8,9),(C,30,4.6),(B,12,5),(E,0,5),(A,17,5.5)]
render('out/1_YouTube_Long_Pankhida.mp4',long,False,[('l_logo.png',None,None),('l_title.png',0.2,4.8),('l_end.png',71,75.1)],75,2.0)
short=[(E,13,4),(A,14,3.7),(C,31,2.3)]
for tag,num,name in (('yt','2','YouTube_Short'),('ig','3','Instagram')):
    render(f'out/{num}_{name}_Pankhida.mp4',short,True,[('v_logo.png',None,None),('v_title.png',0.0,4.0),(f'v_end_{tag}.png',7.3,10.6)],10,0.8)
# thumbnail and cover from the sent photo
ph=Image.open(f'{U}/9d866642-image.jpg').convert('RGB')
ph=ImageEnhance.Color(ImageEnhance.Contrast(ph).enhance(1.12)).enhance(1.35)
def grad(im,y0,y1,a=170):
    g=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(g)
    for y in range(y0,y1): d.line((0,y,im.width,y),fill=(20,12,30,int(a*(y-y0)/(y1-y0))))
    im.alpha_composite(g)
t=ph.resize((1920,1079),Image.LANCZOS).resize((1920,1080)).convert('RGBA')
grad_top=Image.new('RGBA',t.size,(0,0,0,0))
d=ImageDraw.Draw(t)
text(d,880,40,'પંખીડાં રે, પાછાં આવજો',140,GOLD,10); text(d,520,560,'ખાંભલીયા • રાજુલા',76,stroke=8)
logo(t,150,1730,35); t.convert('RGB').save('out/1_YouTube_Long_Thumbnail.jpg',quality=92)
def cover(name):
    bg=ph.resize((3418,1920),Image.LANCZOS)
    c=bg.crop((1300,0,2380,1920)).convert('RGBA'); d=ImageDraw.Draw(c)
    text(d,540,420,'પંખીડાં રે,',140,GOLD,10); text(d,540,590,'પાછાં આવજો',140,GOLD,10); text(d,540,1420,'ખાંભલીયા • રાજુલા',76,stroke=8)
    logo(c,130,910,200); c.convert('RGB').save(name,quality=92)
cover('out/2_3_Short_Instagram_Cover.jpg')
