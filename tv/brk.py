"""Breaking screen v4: the map of Gujarat looks for the place, locks on it, then the story's own pictures. No explosions."""
import json,os,re,subprocess,sys
try:import cv2
except ImportError:
    subprocess.run([sys.executable,'-m','pip','install','-q','opencv-python-headless'],check=True);import cv2
import numpy as np
from slot import *
from tv3 import alarm,go,HERE
K=3;MW,MH=1060*K,840*K
D0=json.load(open(HERE+'map.json'))
def poly(s):
    return [[(float(a)*K,float(b)*K) for a,b in re.findall(r'(-?[\d.]+) (-?[\d.]+)',q)] for q in s.split('M') if q.strip()]
PL={n:(x*K,y*K,poly(s)) for n,x,y,s in D0}
def mapim(fill,on=(),lab=None):
    im=Image.new('RGB',(MW,MH),(240,241,245));d=ImageDraw.Draw(im)
    for n,(x,y,ps) in PL.items():
        for p in ps:
            if len(p)>2:d.polygon(p,fill=RED if n in on else fill)
    for n,(x,y,ps) in PL.items():
        for p in ps:d.line(p+[p[0]],fill='white',width=5,joint='curve')
    if lab in PL:
        x,y,_=PL[lab];d.text((x,y),lab,font=fit(lab,HD,64,230),fill='white',anchor='mm',stroke_width=3,stroke_fill=(120,0,12))
    return np.asarray(im)
def lay(w,h):
    im=Image.new('RGBA',(w,h));return im,ImageDraw.Draw(im)
def pre(im):
    a=np.asarray(im);return a[...,:3].copy(),cv2.merge([a[...,3]]*3)
def put(fr,L,x,y,al=1.0):
    c,a=L;x=int(round(x));y=int(round(y));h,w=a.shape[:2];x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0 or al<=0:return
    c=c[y0-y:y1-y,x0-x:x1-x];a=a[y0-y:y1-y,x0-x:x1-x];r=fr[y0:y1,x0:x1]
    if al<1:a=cv2.convertScaleAbs(a,alpha=al)
    fr[y0:y1,x0:x1]=cv2.add(cv2.multiply(r,255-a,scale=1/255),cv2.multiply(c,a,scale=1/255))
def ez(x):x=min(1,max(0,x));return 1-(1-x)**3
def sm(x):x=min(1,max(0,x));return x*x*(3-2*x)
def splash(name,place,dist,a,voice,src=None,ss=0,stills=None):
    v0=2.35;vd=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',voice]))
    v1=v0+vd;T=round((v1+3.3)*30)/30;alarm(G+'alarm.wav',T,v0,v1);N=int(round(T*30))
    di=dist if dist in PL else place if place in PL else None
    m0=mapim((196,201,214));m1=mapim((206,210,221),(di,) if di else tuple(PL),di)
    seq=[mapim((196,201,214),(n,)) for n in np.random.default_rng(5).permutation([n for n in PL if n!=di])[:7]]
    # texts
    im,d=lay(W,250);d.rectangle((0,0,W,250),fill=RED+(255,));d.rectangle((0,0,W,10),fill='white');d.rectangle((0,240,W,250),fill='white');d.text((960,140),'બ્રેકિંગ ન્યૂઝ',font=f(HD,180),fill='white',anchor='mm');SL=pre(im)
    im,d=lay(1130,1080);d.polygon([(150,0),(1130,0),(1130,1080),(0,1080)],fill=(255,255,255,244));d.polygon([(150,0),(172,0),(22,1080),(0,1080)],fill=RED+(255,));PN=pre(im)
    q='બ્રેકિંગ ન્યૂઝ';ft=f(HD,84);w=int(ft.getlength(q))+70;im,d=lay(w,130);d.rounded_rectangle((0,0,w-1,129),14,fill=RED+(255,));d.text((w/2,68),q,font=ft,fill='white',anchor='mm');TG=pre(im)
    t=place+'થી';im,d=lay(960,330);d.text((480,180),t,font=fit(t,HD,250,930),fill=RED,anchor='mm');P1=pre(im)
    im,d=lay(960,280);d.text((480,72),'મોટા સમાચાર',font=f(HD,118),fill=GR,anchor='mm');d.text((480,208),'આવી રહ્યા છે!',font=f(HD,118),fill=GR,anchor='mm');P2=pre(im)
    q='જિલ્લો: '+dist if dist and dist!=place else 'ગુજરાત';ft=f(HD,58);w=int(ft.getlength(q))+70;im,d=lay(w,96);d.rounded_rectangle((0,0,w-1,95),14,fill=NAVY+(255,));d.text((w/2,50),q,font=ft,fill='white',anchor='mm');CH=pre(im)
    im,d=lay(W,350);d.rectangle((0,34,W,350),fill=(255,255,255,255));d.rectangle((0,34,W,42),fill=RED);q='બ્રેકિંગ ન્યૂઝ  |  '+place;ft=fit(q,HD,58,1500);w=ft.getlength(q);d.rectangle((60,0,60+w+60,84),fill=RED);d.text((90,44),q,font=ft,fill='white',anchor='lm');d.text((960,212),a,font=fit(a,HD,150,1800),fill=RED,anchor='mm');HL=pre(im)
    lg=Image.open(HERE+'logo.png').convert('RGBA');lg=lg.crop(lg.getbbox());lg=lg.resize((210,int(210*lg.height/lg.width)),Image.LANCZOS);LG=pre(lg)
    im,d=lay(1500,1080);d.polygon([(500,0),(1500,0),(1000,1080),(0,1080)],fill=RED+(255,));d.polygon([(380,0),(500,0),(0,1080),(-120,1080)],fill='white');WP=pre(im)
    n3=int(np.ceil(T*30-(v1-.1)*30))+2;cut=[]
    if src:
        for z in(9,12,15):
            o=subprocess.run(['ffmpeg','-v','error','-ss',str(ss+z),'-t','1.4','-i',src,'-vf','fps=30,scale=1920:1080,setsar=1','-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True).stdout
            if len(o)>=W*H*3*30:cut.append(np.frombuffer(o,np.uint8).reshape(-1,H,W,3))
    x,y=(PL[di][0],PL[di][1]) if di else (MW/2,MH/2)
    def frame(i):
        t=i/30
        if t<v1+.12 or not cut:
            # camera: the whole state, then a push to the district, on the left half
            u=sm((t-1.55)/.85);z0=770/MH*(1+.03*t);z=z0*(1-u)+(1.05 if di else z0)*u+.02*max(0,t-v0)
            cx=MW*.48*(1-u)+x*u;cy=MH*.5*(1-u)+y*u;tx=960*(1-u)+(440 if di else 420)*u;ty=385*(1-u)+540*u
            if t<1.5:src_=seq[int(t/.21)%len(seq)] if (t%.21)<.15 else m0
            else:src_=m1 if t>1.7 or int(t*15)%2 else m0
            fr=cv2.warpAffine(src_,np.float32([[z,0,tx-cx*z],[0,z,ty-cy*z]]),(W,H),flags=cv2.INTER_LINEAR if z>.6 else cv2.INTER_AREA,borderValue=(240,241,245))
            if di and t>1.7:
                px,py=int((x-cx)*z+tx),int((y-cy)*z+ty)
                for k in range(3):
                    r=((t-1.7)*.75+k/3)%1;ov=fr.copy();cv2.circle(ov,(px,py),int(160+r*260),RED,9,cv2.LINE_AA);g=.75*(1-r);cv2.addWeighted(ov,g,fr,1-g,0,fr)
            # opening slab with a light sweep, leaves as the panel comes
            sy=1080-ez((t-.05)/.28)*330+ez((t-1.95)/.3)*400
            if sy<1080:
                put(fr,SL,0,sy);s=((t-.4)%.8)/.5
                if s<1:
                    X=int(-300+s*2500);b=fr[max(0,int(sy)):min(H,int(sy)+250)];ov=b.copy();cv2.fillPoly(ov,[np.int32([(X,0),(X+150,0),(X+50,250),(X-100,250)])],(255,255,255));cv2.addWeighted(ov,.28,b,.72,0,b)
            e=ez((t-2.0)/.38);put(fr,PN,W-1130*e,0)
            if e>0:
                c=1400+(1-e)*1130
                put(fr,TG,c-TG[0].shape[1]/2-130,70)
                q=ez((t-v0-.02)/.25);put(fr,P1,c-480+(1-q)*160,250,q)
                q=ez((t-v0-.3)/.25);put(fr,P2,c-480+(1-q)*160,580,q)
                q=ez((t-v0-.55)/.25);put(fr,CH,c-CH[0].shape[1]/2,890+(1-q)*40,q)
            put(fr,LG,W-240,24)
        else:
            s=t-(v1+.12);k=min(int(s/1.0),len(cut)-1);c=cut[k];j=min(int((s-k)*30),len(c)-1);fr=c[j].copy()
            zz=1+.04*(s-k);fr=cv2.warpAffine(fr,np.float32([[zz,0,W*(1-zz)],[0,zz,0]]),(W,H))
            if k and s-k<.12:fr=cv2.addWeighted(fr,.5+(s-k)*4,np.full_like(fr,255),.5-(s-k)*4,0)
        if cut:
            q=(t-(v1-.13))/.5
            if t>=v1+.12:put(fr,HL,0,1080-350*ez((t-v1-.3)/.28))
            if 0<q<1:put(fr,WP,W-q*(W+1560),0)
        else:put(fr,HL,0,1080-350*ez((t-v1)/.28))
        return fr
    if stills:
        for z in stills:Image.fromarray(frame(int(z*30))).save(f'/tmp/s_{z}.jpg')
        return T,v1
    o=S+name+'.ts'
    fc=f"[0:v]format=yuv420p[vo];[2]aresample=44100,volume=1.25,adelay={int(v0*1000)}:all=1,apad[vv];[1]volume=0.9[m];[m][vv]amix=2:duration=first:normalize=0,volume=1.45,alimiter=limit=0.84:level=0,aformat=channel_layouts=stereo[ao]"
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i',G+'alarm.wav','-i',voice,'-filter_complex',fc,'-map','[vo]','-map','[ao]','-t',f'{T:.3f}']+ENC+['-muxdelay','0','-muxpreload','0','-f','mpegts',o+'.tmp'],stdin=subprocess.PIPE)
    for i in range(N):p.stdin.write(frame(i).tobytes())
    p.stdin.close()
    if p.wait():raise RuntimeError('ffmpeg')
    os.replace(o+'.tmp',o);return T
