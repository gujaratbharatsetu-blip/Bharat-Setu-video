"""Bharat Setu live: TV-channel style slots."""
import subprocess,json,os,sys
from PIL import Image,ImageDraw,ImageFont
RP=os.environ.get('REPO','/home/claude/repo/')
F=RP+'tools/fonts/';OUT=os.environ.get('SLOT_OUT','/home/claude/live/v2/')
G=OUT+'g/';S=OUT+'s/'
RED=(200,16,32);GR=(55,55,62);NAVY=(22,42,96);W,H=1920,1080;VW,VH=1536,864
f=lambda n,s:ImageFont.truetype(F+n,s)
HD='NotoGuj900.ttf';TX='Hind700.ttf'
def fit(t,n,s,w):
    while f(n,s).getlength(t)>w:s-=2
    return f(n,s)
def wrap(t,ft,w):
    o=[];c=''
    for x in t.split():
        if ft.getlength((c+' '+x).strip())<=w:c=(c+' '+x).strip()
        else:o.append(c);c=x
    return [z for z in o+[c] if z]
def pn(pl):
    q=[z.strip() for z in pl.split(',')]
    return q[1] if len(q)>1 and q[0] in ('વોર્ડ 1','બાપુની વાડી','લાદી રોડ','પંચવટી સોસાયટી','નવાગઢ') else q[0]
def bg():
    im=Image.new('RGB',(W,H),(247,247,249));d=ImageDraw.Draw(im)
    d.rectangle((VW,0,W,110),fill=RED);d.text((1728,58),'આ બુલેટિનમાં',font=f(TX,52),fill='white',anchor='mm')
    d.rectangle((VW,0,VW+5,VH),fill=RED)
    d.rectangle((VW+5,742,W,VH),fill=NAVY)
    d.text((1730,775),'આગળના સમાચાર',font=f(TX,38),fill='white',anchor='mm')
    d.rectangle((0,VH,W,984),fill=(255,255,255));d.rectangle((0,VH,W,VH+5),fill=RED)
    d.rectangle((0,984,W,H),fill=RED)
    im.crop((VW,0,W,VH)).save(G+'bgr.png');im.crop((0,VH,W,H)).save(G+'bgb.png')
def panel(items,name):
    p=Image.new('RGB',(379,632),(247,247,249));d=ImageDraw.Draw(p);y=8
    for pl,a in items:
        d.text((18,y),pn(pl),font=fit(pn(pl),TX,36,340),fill=RED);y+=46
        for l in wrap(a,f(HD,36),345)[:2]:d.text((18,y),l,font=f(HD,36),fill=GR);y+=48
        y+=10;d.line((18,y,360,y),fill=(214,214,220),width=2);y+=6
    p.save(G+name)
def label(t,c,name):
    p=Image.new('RGB',(392,115),c);ImageDraw.Draw(p).text((196,60),t,font=fit(t,HD,56,360),fill='white',anchor='mm');p.save(G+name)
def line(t,c,name):
    p=Image.new('RGB',(1528,115),(255,255,255));ImageDraw.Draw(p).text((28,60),t,font=fit(t,HD,70,1470),fill=c,anchor='lm');p.save(G+name)
def ticker(items):
    ft=f(TX,52);x=0;P=[]
    for pl,a,b in items:
        t=f'{pn(pl)}: {a} {b}';P.append((x,t));x+=int(ft.getlength(t))+110
    L=x;im=Image.new('RGB',(L+W,92),RED);d=ImageDraw.Draw(im)
    for q in (0,L):
        for x,t in P:
            if q+x<L+W: d.text((q+x,48),t,font=ft,fill='white',anchor='lm');z=q+x+ft.getlength(t)+42;d.ellipse((z,36,z+24,60),fill=(255,214,60))
    im.save(G+'ticker.png');open(G+'ticker.len','w').write(str(L));return L
def tk_label():
    p=Image.new('RGB',(330,96),(255,255,255));d=ImageDraw.Draw(p);d.text((165,50),'ભારત સેતુ ન્યૂઝ',font=fit('ભારત સેતુ ન્યૂઝ',TX,46,300),fill=RED,anchor='mm');p.save(G+'tk.png')
ENC=['-c:v','libx264','-preset','veryfast','-b:v','3600k','-maxrate','4000k','-bufsize','7000k','-profile:v','high','-level','4.1','-pix_fmt','yuv420p','-r','30','-g','60','-keyint_min','60','-sc_threshold','0','-bf','2','-c:a','aac','-b:a','128k','-ar','44100','-ac','2']
def render(name,src,ss,to,lab,lines,panels,T0=0,test=None):
    """lab=(text) lines=[(text,color)..] panels=[png,png]"""
    D=round((to-ss)*30)/30;L=int(open(G+'ticker.len').read())
    label(lab,RED,name+'_l1.png');label(lab,NAVY,name+'_l2.png')
    for i,(t,c) in enumerate(lines):line(t,c,f'{name}_h{i}.png')
    inp=['-ss',f'{ss:.3f}','-t',f'{D:.3f}','-i',src]
    im=[G+'bgr.png',G+panels[0],G+panels[1],G+name+'_l1.png',G+name+'_l2.png',G+'ticker.png',G+'tk.png',os.environ.get('SFX','/home/claude/live/sfx.wav')]+[G+f'{name}_h{i}.png' for i in range(len(lines))]+[G+'bgb.png']
    for p in im: inp+=['-i',p]
    n=len(lines);per=5
    fc=f"[0:v]fps=30,scale={VW}:{VH}:flags=bilinear,setsar=1,fade=t=in:st=0:d=0.3:color=white,pad={W}:{H}:0:0,format=yuv420p[v];[v][1]overlay={VW}:0[a0v];[a0v][{9+n}]overlay=0:{VH}[a];"
    fc+=f"[a][2]overlay={VW+5}:110:enable='lt(mod(t+{T0},16),8)'[b];[b][3]overlay={VW+5}:110:enable='gte(mod(t+{T0},16),8)'[c];"
    c='c'
    for i in range(n):
        o=f'h{i}';fc+=f"[{c}][{9+i}]overlay=x='392+max(0,1-mod(t,{per})/0.35)*1528':y=869:enable='eq(mod(floor(t/{per}),{n}),{i})'[{o}];";c=o
    fc+=f"[{c}][4]overlay=0:869:enable='lt(mod(t,1.6),0.8)'[l1];[l1][5]overlay=0:869:enable='gte(mod(t,1.6),0.8)'[l2];"
    fc+=f"[l2][6]overlay=x='330-mod(170*(t+{T0}),{L})':y=986[t1];[t1][7]overlay=0:984[t2];"
    fc+=f"[t2]drawtext=fontfile={F+'NotoGuj900.ttf'}:fontsize=54:fontcolor=0xFFD63C:x=1730-tw/2:y=800:text='%{{eif\\:floor(max(0,{D}-t)/60)\\:d\\:2}}\\:%{{eif\\:mod(max(0,{D}-t),60)\\:d\\:2}}',format=yuv420p[vo];"
    fc+=f"[0:a]aresample=44100,aformat=channel_layouts=stereo,afade=t=in:d=0.08,afade=t=out:st={D-0.15:.3f}:d=0.15,apad[a0];[8:a]volume=0.55[s];[a0][s]amix=2:duration=first:normalize=0,alimiter=limit=0.9[ao]"
    out=S+name+'.ts'
    cmd=['ffmpeg','-v','error','-y']+inp+['-filter_complex',fc,'-map','[vo]','-map','[ao]','-t',f'{test or D:.3f}']+ENC+['-muxdelay','0','-muxpreload','0','-f','mpegts',out+'.tmp']
    subprocess.run(cmd,check=True);os.replace(out+'.tmp',out);return D
