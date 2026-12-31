import sys, math, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
exec(open('ov.py').read().replace("o.alpha_composite(s,(W-s.width-30,90))","").replace("e.alpha_composite(b,((W-b.width)//2,320))","").replace("o.save('base.png')","").replace("e.save('end.png')",""))
A=np.array(lg); l,_=ndimage.label(A[:,:,3]>40)
big=[i+1 for i in range(l.max()) if (l==i+1).sum()>100000]
slices=ndimage.find_objects(l)
rep=[i+1 for i,s in enumerate(slices) if s[1].start<5]
soft=lambda m: ndimage.binary_dilation(m,iterations=3)
drop=soft(np.isin(l,rep))
xx=np.arange(A.shape[1])[None,:]
main=[i+1 for i,s in enumerate(slices) if 380<s[1].start<450 and s[1].stop>1700][0]
camm=soft((l==main)&(xx>=1295))
core=A.copy(); core[drop|camm]=0
cam=A.copy(); cam[~camm]=0
core=Image.fromarray(core).crop((350,0,1764,1050)); cam=Image.fromarray(cam).crop((350,0,1764,1050))
bb=cam.getchannel('A').getbbox(); man=cam.crop(bb)
def draw(canvas,t,x,y,w,enter=0):
    k=w/core.width
    canvas.alpha_composite(core.resize((w,int(core.height*k)),Image.LANCZOS),(x,y)) if False else canvas.alpha_composite(C[w],(x,y))
    m=M[w]
    step=math.sin(t*2*math.pi*0.8); bob=abs(math.sin(t*2*math.pi*1.6))
    r=m.rotate(5*step,resample=Image.BILINEAR,expand=False,center=(m.width/2,m.height))
    push=max(0,math.sin(t*2*math.pi/4))
    px=int(x+bb[0]*k + step*0.035*w - push*0.05*w + enter*w)
    py=int(y+bb[1]*k - bob*0.025*w)
    canvas.alpha_composite(r,(min(px,W-r.width),py))
    ph=t%2.6
    if ph<0.18:
        cx,cy=px+int(r.width*0.12),py+int(r.height*0.22); R=int(w*0.09*(1-ph/0.18))+4
        fl=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(fl)
        d.polygon([(cx-R,cy),(cx,cy-R//5),(cx+R,cy),(cx,cy+R//5)],fill=(255,255,255,240))
        d.polygon([(cx,cy-R),(cx+R//5,cy),(cx,cy+R),(cx-R//5,cy)],fill=(255,255,255,240))
        canvas.alpha_composite(fl)

def small(w): return core.resize((w,int(core.height*w/core.width)),Image.LANCZOS)
bb0=core.getchannel('A').getbbox(); core=core.crop(bb0)
s=small(270); o=o.crop((0,0,W,H)); o.paste((0,0,0,0),(500,0,W,500)); o.alpha_composite(s,(W-s.width-12,16)); o.save('base2.png')
b=small(700); e.alpha_composite(b,((W-b.width)//2,330)); e.save('end2.png')
