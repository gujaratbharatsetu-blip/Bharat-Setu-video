import re,sys,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
R='/home/claude/repo/';SR=48000
CLIP={'A':'/mnt/user-data/uploads/ca0aad40-1000320961.mp4','B':'/mnt/user-data/uploads/735192ff-1000320960.mp4'}
RED=(196,18,30);DK=(30,30,36);NAVY=(14,30,80);WH=(255,255,255);YE=(255,214,0)
def F(s,w=900): return ImageFont.truetype(R+f'tools/fonts/NotoGuj{w}.ttf',s,layout_engine=ImageFont.Layout.RAQM)
def put(fr,im,x,y,a=1.0):
    if a<=0: return
    if a<1: im=im.copy();im.putalpha(im.getchannel('A').point(lambda v:int(v*a)))
    fr.paste(im,(int(x),int(y)),im)
ease=lambda t:1-(1-min(1,max(0,t)))**3
def box(lines,w=None,pad=30,fill=WH,bar=True,center=True):
    w=w or int(max(F(s).getlength(t) for t,s,c in lines))+2*pad+20;fit=[]
    for t,s,c in lines:
        while F(s).getlength(t)>w-60: s-=2
        fit.append((t,s,c))
    h=int(sum(s*1.38 for t,s,c in fit))+pad
    im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,h-1),24,fill=fill)
    if bar: d.rounded_rectangle((0,0,20,h-1),10,fill=RED if fill==WH else YE)
    y=pad/2
    for t,s,c in fit:
        d.text((w/2+8 if center else 48,y+s*.72),t,font=F(s),fill=c,anchor='mm' if center else 'lm');y+=s*1.38
    return im
def video(key,ss,dur,vf,W,H):
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',CLIP[key],'-t',str(dur+.2),'-vf',f'fps=30,{vf}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    n=W*H*3;return [Image.frombytes('RGB',(W,H),p[i:i+n]) for i in range(0,len(p)-n+1,n)]
# lion positions (seconds in clip, x, y in source pixels)
TR={'A':[[(5,370,114),(6,288,204),(7,150,350)],[(26,388,120),(27,306,204),(28,190,345)]],
    'B':[[(16,573,551),(18,634,602),(20,704,666),(22,834,786)],[(26,570,577),(28,596,640),(30,704,713),(31,792,777)]]}
def lion(key,t):
    for tr in TR[key]:
        if tr[0][0]<=t<=tr[-1][0]:
            ts,xs,ys=zip(*tr);return float(np.interp(t,ts,xs)),float(np.interp(t,ts,ys))
def ring(fr,x,y,r,t):
    r=r*(1+.06*np.sin(t*8));d=ImageDraw.Draw(fr);d.ellipse((x-r,y-r,x+r,y+r),outline=WH,width=13);d.ellipse((x-r+3,y-r+3,x+r-3,y+r-3),outline=RED,width=8)
def logo_frames(size,secs,off=0):
    w,h=size;p=subprocess.run(['ffmpeg','-v','error','-stream_loop','-1','-c:v','libvpx-vp9','-i',R+'assets/brand/newyear_2027/logo_toli_welcome.webm','-t',str(off+secs+1),'-ss',str(off),'-vf',f'fps=30,scale={w}:{h}','-f','rawvideo','-pix_fmt','rgba','-'],capture_output=True).stdout
    n=w*h*4;return [Image.frombytes('RGBA',(w,h),p[i:i+n]) for i in range(0,len(p)-n+1,n)]
def load(p,ss=0,t=None):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',p,'-vn','-f','f32le','-ac','2','-ar',str(SR),'-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
rms=lambda x:np.sqrt((x**2).mean())
def ding(f=1320,d=.45):
    t=np.arange(int(d*SR))/SR;x=(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*np.exp(-t*9)*.09;return np.stack([x,x],1).astype(np.float32)
def whoosh(d=.35):
    n=int(d*SR);x=np.convolve(np.random.RandomState(1).randn(n),np.ones(24)/24,'same')*np.sin(np.linspace(0,np.pi,n))**2*.3;return np.stack([x,x],1).astype(np.float32)
def add(M,x,t,g=1):
    i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
MU=load(R+'assets/music/lokdayro_instrumental_90s.mp3')
def bed(x,off=0,g=.025):
    n=len(x);m=np.tile(MU,((n+off)//len(MU)+2,1))[off:off+n];return x+m*(g/rms(MU))
def wav(name,x):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0',name],input=x.astype(np.float32).tobytes(),check=True)
def enc(out,W,H,audio=None):
    c=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-']
    if audio: c+=['-i',audio,'-c:a','aac','-b:a','192k','-shortest']
    return subprocess.Popen(c+['-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
