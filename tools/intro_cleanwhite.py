import sys,math,subprocess
sys.path.insert(0,'/home/claude/kas'); sys.path.insert(0,'/home/claude/prem')
from rbase import *
FPS=30; DUR=4.9
AD=None; AD_TXT='સંપર્ક કરો: ભારત સેતુ ન્યૂઝ'; RED=(220,28,40); NAVY=(16,32,92)
def eo(x): x=max(0,min(1,x)); return 1-(1-x)**4
def eio(x): x=max(0,min(1,x)); return 4*x**3 if x<0.5 else 1-(-2*x+2)**3/2
def render(W,H,out,still=None):
    port=H>W; ly=int(H*0.5) if port else int(H*0.52)
    lw=760 if port else 500; L0=LOGO.resize((lw,int(lw*LOGO.height/LOGO.width)),Image.LANCZOS)
    sh=Image.new('RGBA',(L0.width+80,L0.height+80),(0,0,0,0)); sh.paste((0,0,0,60),(40,60),L0.getchannel('A')); sh=sh.filter(ImageFilter.GaussianBlur(22))
    frames=[int(still*FPS)] if still is not None else range(int(DUR*FPS))
    if still is None: enc=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for f in frames:
        T=f/FPS; img=Image.new('RGBA',(W,H),(250,250,252,255)); d=ImageDraw.Draw(img,'RGBA')
        # soft grey ground shadow
        # red line draws from left, then settles to centred width
        k=eio(T/0.55); full=W*0.72; x1=full*k
        k2=eio((T-1.2)/0.6); left=(W-full)/2*k2; right=left+full if k2>0 else x1
        d.rectangle([left,ly-3,right,ly+3],fill=RED)
        # logo mask reveal rising from behind the line
        kl=eo((T-0.45)/0.7); push=1+0.025*max(0,T-1.1)/3.5
        if kl>0:
            Lg=L0.resize((int(L0.width*push),int(L0.height*push)),Image.LANCZOS)
            x0=W//2-Lg.width//2; ytar=ly-Lg.height-50; y0=int(ytar+(1-kl)*(Lg.height+60))
            lay=Image.new('RGBA',(W,H),(0,0,0,0))
            ks=eo((T-0.8)/0.6)
            if ks>0:
                s2=sh.resize((int(sh.width*push),int(sh.height*push))); s2.putalpha(s2.getchannel('A').point(lambda v:int(v*ks))); lay.alpha_composite(s2,(x0-40,y0-40))
            lay.alpha_composite(Lg,(x0,y0))
            mask=Image.new('L',(W,H),0); ImageDraw.Draw(mask).rectangle([0,0,W,ly-4],fill=255)
            img.paste(lay,(0,0),Image.composite(lay.getchannel('A'),Image.new('L',(W,H),0),mask))
        # tagline below line: slides down from line
        kt=eo((T-1.15)/0.6)
        if kt>0:
            lay=Image.new('RGBA',(W,H),(0,0,0,0)); dd=ImageDraw.Draw(lay)
            ty=ly+70-int((1-kt)*60)
            dd.text((W/2,ty),'તમારા વિસ્તારના સમાચાર',font=F(56 if port else 52,900),fill=NAVY,anchor='mm')
            sp=int(14*(1-eo((T-1.3)/1.2)))+6; t='BHARAT SETU NEWS'; fnt=F(38 if port else 34,700)
            tot=sum(fnt.getlength(c) for c in t)+sp*(len(t)-1); x=W/2-tot/2
            for c in t: dd.text((x,ty+78),c,font=fnt,fill=(140,140,155,int(255*eo((T-1.4)/0.6))),anchor='lm'); x+=fnt.getlength(c)+sp
            m=Image.new('L',(W,H),0); ImageDraw.Draw(m).rectangle([0,ly+4,W,H],fill=255)
            img.paste(lay,(0,0),Image.composite(lay.getchannel('A'),Image.new('L',(W,H),0),m))
        # ad slot (sponsor space)
        ka=eo((T-1.6)/0.6)
        if ka>0:
            if port: ax,ay,aw,ah=90,int(H*0.66),W-180,int(H*0.24)
            else: ax,ay,aw,ah=int(W*0.18),int(H*0.79),int(W*0.64),int(H*0.17)
            off=int((1-ka)*40); lay=Image.new('RGBA',(W,H),(0,0,0,0)); dd=ImageDraw.Draw(lay)
            if AD is not None:
                im=AD.copy(); r=min(aw/im.width,ah/im.height); im=im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
                lay.alpha_composite(im,(ax+(aw-im.width)//2,ay+off+(ah-im.height)//2))
                dd.rounded_rectangle([ax,ay+off-34,ax+150,ay+off-2],radius=8,fill=(200,200,210,255)); dd.text((ax+75,ay+off-18),'જાહેરાત',font=F(24,800),fill=(80,80,90),anchor='mm')
            else:
                dd.rounded_rectangle([ax,ay+off,ax+aw,ay+ah+off],radius=28,fill=(255,255,255,255),outline=(225,225,232,255),width=3)
                dd.rounded_rectangle([ax+aw/2-110,ay+off-22,ax+aw/2+110,ay+off+22],radius=22,fill=RED); dd.text((ax+aw/2,ay+off),'જાહેરાત',font=F(30,900),fill=(255,255,255),anchor='mm')
                dd.text((ax+aw/2,ay+off+ah*0.42),'તમારી જાહેરાત અહીં',font=F(64 if port else 56,900),fill=NAVY,anchor='mm')
                dd.text((ax+aw/2,ay+off+ah*0.72),AD_TXT,font=F(38 if port else 32,800),fill=(110,110,125),anchor='mm')
            lay.putalpha(lay.getchannel('A').point(lambda v:int(v*ka))); img.alpha_composite(lay)
        # outro: quick white fade last 0.25s
        if T>DUR+1: img.alpha_composite(Image.new('RGBA',(W,H),(255,255,255,int(255*(T-(DUR-0.2))/0.2))))
        if still is not None: img.convert('RGB').save(out,quality=90); return
        enc.stdin.write(img.convert('RGB').tobytes())
    enc.stdin.close(); enc.wait()
if __name__=='__main__':
    if sys.argv[1]=='still':
        for t in (0.3,0.7,1.0,1.5,3.0): render(1080,1920,f'w9_{t}.jpg',t)
    else:
        for a in sys.argv[1:]:
            W,H=(1080,1920) if a=='9x16' else (1920,1080); render(W,H,f'S3_{a}.mp4')
