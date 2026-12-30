# Dahod ICDS oil tins, 30 Dec 2026: shared parts (New Year toli logo, photos, cards)
import sys,subprocess,math,os
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
import jb
from jb import *
from gfx import emoji
R=jb.R;P=R+"assets/photos/dahod_icds_tel/"
def toli(w,h):
    q=subprocess.run(["ffmpeg","-v","error","-c:v","libvpx-vp9","-i",R+"assets/brand/newyear_2027/logo_toli_both.webm","-vf",f"fps=30,scale={w}:{h}","-f","rawvideo","-pix_fmt","rgba","-"],capture_output=True).stdout
    return np.frombuffer(q,np.uint8).reshape(-1,h,w,4)
def theme(V):
    jb.santa=lambda _:toli(510,308) if V else toli(490,296)
    T=Theme(V,"દાહોદ, જિ. દાહોદ");T.SX,T.SY=(560,195) if V else (1422,8);return T
def txt(d,x,y,s,z,c=DK,b=1,an="mm",mw=None):
    f=F(z,b)
    while mw and d.textlength(s,f)>mw: f=F(f.size-2,b)
    d.text((x,y),s,font=f,fill=c,anchor=an)
def ph(n): return cv2.imread(P+n+".jpg")
def place(T):
    V=T.V;w,h=(500,250) if V else (560,190);im=shadowed(w,h);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED)
    txt(d,40+w/2,30+h*.39,"દાહોદ",120 if V else 100,RED,mw=w-60);txt(d,40+w/2,30+h*.81,"એ.પી.એમ.સી. યાર્ડ, જિ. દાહોદ",40 if V else 38,DK,0,mw=w-50);return np.array(im)
def tag(t):
    f=F(30,0);w=int(tl(t,f))+36;im=Image.new("RGBA",(w,50));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,49),9,fill=(25,25,30,215));d.text((w/2,27),t,font=f,fill="white",anchor="mm");return np.array(im)
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
def tune(dur,seed=0):
    """comic plucked sting under the sing-song lines"""
    out=np.zeros(int(dur*SR),np.float32);notes=[392,494,587,494,440,523,659,523];st=.27
    for i in range(int(dur/st)):
        f=notes[(i+seed)%8];t=np.arange(int(.24*SR))/SR;x=(np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t))*np.exp(-t*14)*.11
        k=int(i*st*SR);out[k:k+len(x)]+=x[:max(0,len(out)-k)]
        if i%2==0: t=np.arange(int(.12*SR))/SR;y=np.sin(2*np.pi*98*t)*np.exp(-t*30)*.25;out[k:k+len(y)]+=y[:max(0,len(out)-k)]
    return np.stack([out,out],1)
def writer(out,W,H,mix,crf="21"):
    return subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",mix,"-c:v","libx264","-preset","veryfast","-crf",crf,"-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
def mixdown(M,n):
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",n],input=M.tobytes())
