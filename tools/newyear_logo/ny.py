# New Year logo 2026->2027: original logo untouched + a tear-off calendar strip below it. python3 ny.py -> out/
# Loop 6 s, 30 fps: "બાય બાય 2026" page tears off, "વેલકમ 2027" shows, then back.
import numpy as np,cv2,subprocess,os,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R="/home/claude/repo/";os.makedirs("out",exist_ok=True)
F=lambda s,n="NotoGuj900":ImageFont.truetype(R+f"tools/fonts/{n}.ttf",int(s),layout_engine=ImageFont.Layout.RAQM)
W,H=1040,1040;RED=(190,14,28);NAVY=(24,42,112);Y=(255,214,64)
lg=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");lg=lg.crop(lg.getbbox());lg=lg.resize((900,int(lg.height*900/lg.width)),Image.LANCZOS)
LX,LY=70,20;PX,PY,PW,PH=70,LY+lg.height+34,900,196
def page(a,b,bg,ca,cb):
    im=Image.new("RGBA",(PW,PH));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,PW-1,PH-1),26,fill=bg+(255,),outline=(255,255,255,255) if bg!=(255,255,255) else NAVY+(255,),width=7)
    s=150
    while d.textlength(a,font=F(s))+d.textlength(b,font=F(s*1.12))+s*.3>PW-70: s-=2
    f,g=F(s),F(s*1.12);wa,wb=d.textlength(a,font=f),d.textlength(b,font=g);x=(PW-wa-wb-s*.3)/2;base=PH*.74
    d.text((x,base),a,font=f,fill=ca,anchor="ls");d.text((x+wa+s*.3,base),b,font=g,fill=cb,anchor="ls");return im
BYE=page("બાય બાય","2026",(255,255,255),NAVY,RED);WEL=page("વેલકમ","2027",RED,(255,255,255),Y)
def rings(im):
    d=ImageDraw.Draw(im)
    for x in(PX+150,PX+PW-150):
        d.ellipse((x-13,PY+8,x+13,PY+34),fill=(40,40,48,255));d.rounded_rectangle((x-9,PY-30,x+9,PY+26),9,fill=(205,210,218,255),outline=(70,74,84,255),width=4)
def shadow(im,o=5,r=7,k=.5):
    a=im.getchannel("A").filter(ImageFilter.GaussianBlur(r)).point(lambda v:int(v*k));s=Image.new("RGBA",im.size);s.paste((0,0,0,255),(o,o),a);s.alpha_composite(im);return s
def warp(p,q,al=1):
    a=np.array(p).astype(np.float32);a[...,:3]*=a[...,3:]/255
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[PW,0],[PW,PH],[0,PH]]),np.float32(q));o=cv2.warpPerspective(a,M,(W,H),flags=cv2.INTER_AREA if 0 else cv2.INTER_LINEAR)
    A=o[...,3:];o[...,:3]=np.where(A>0,o[...,:3]*255/np.maximum(A,1),0);o[...,3]*=al;return Image.fromarray(np.clip(o,0,255).astype(np.uint8))
def tear(p,u):  # u 0..1: bottom lifts, page comes loose, swings away to the right and fades
    l=min(1,u/.35);l=l*l*(3-2*l);v=max(0,(u-.35)/.65);sp=26*l;hy=PH*(1-.32*l)
    q=np.float32([[PX,PY],[PX+PW,PY],[PX+PW+sp,PY+hy],[PX-sp,PY+hy]])
    if v>0:
        c=q.mean(0);a=math.radians(-24*v);k=1-.45*v;q=(q-c)@np.float32([[math.cos(a),math.sin(a)],[-math.sin(a),math.cos(a)]])*k+c+np.float32([330*v*v+90*v,-60*math.sin(v*math.pi)+150*v*v])
    return warp(p,q,1-max(0,(v-.45)/.55))
def star(d,x,y,r,a): d.polygon([(x+(r if i%2==0 else r*.26)*math.cos(math.pi*i/4),y+(r if i%2==0 else r*.26)*math.sin(math.pi*i/4)) for i in range(8)],fill=Y+(int(255*a),))
def base(p): 
    im=Image.new("RGBA",(W,H));im.alpha_composite(lg,(LX,LY));im.alpha_composite(p,(PX,PY));return im
def frame(t):
    t%=6
    if t<2.5: im=base(BYE)
    elif t<3.3: im=base(WEL);rings(im);im.alpha_composite(tear(BYE,(t-2.5)/.8));return shadow(im)
    elif t<5.2: 
        im=base(WEL);d=ImageDraw.Draw(im)
        for i,(x,y,r) in enumerate([(PX+34,PY+8,40),(PX+PW-26,PY+30,46),(PX+PW-70,PY+PH-8,32),(PX+64,PY+PH-4,30)]):
            a=math.sin(math.pi*(((t-3.3)*1.05+i*.27)%1)) if t<5.0 else 0
            if a>.02: star(d,x,y,r*a,1)
    else: im=base(BYE);rings(im);im.alpha_composite(tear(WEL,(t-5.2)/.8));return shadow(im)
    rings(im);return shadow(im)
if __name__=="__main__":
    a=shadow((lambda i:(rings(i),i)[1])(base(BYE)));a.save("out/BharatSetu_Logo_ByeBye2026.png");frame(3.76).save("out/BharatSetu_Logo_Welcome2027.png")
    N=180;fr=[frame(i/30) for i in range(N)]
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgba","-s",f"{W}x{H}","-r","30","-i","-","-c:v","prores_ks","-profile:v","4444","-pix_fmt","yuva444p10le","out/BharatSetu_NewYearLogo_NoBackground.mov"],stdin=subprocess.PIPE)
    for f in fr:p.stdin.write(f.tobytes())
    p.stdin.close();p.wait()
    # sample: how it sits in a real 16:9 frame, then close-up
    bgp=Image.open(R+"assets/places/gujarat/court_building_lawn_from_owner.jpg").convert("RGB");k=max(1920/bgp.width,1080/bgp.height);bgp=bgp.resize((int(bgp.width*k)+1,int(bgp.height*k)+1),Image.LANCZOS).crop((0,0,1920,1080))
    big=Image.new("RGB",(1920,1080),(236,239,243));o=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1920x1080","-r","30","-i","-","-c:v","libx264","-crf","18","-pix_fmt","yuv420p","-movflags","+faststart","out/Sample_NewYear_Logo.mp4"],stdin=subprocess.PIPE)
    for f in fr: b=big.copy();q=f.resize((980,980),Image.LANCZOS);b.paste(q,(470,50),q);o.stdin.write(b.tobytes())
    for f in fr: b=bgp.copy();q=f.resize((270,270),Image.LANCZOS);b.paste(q,(1920-270-16,14),q);o.stdin.write(b.tobytes())
    o.stdin.close();o.wait()
    s=Image.new("RGB",(1800,1200),(120,130,140))
    for i,t in enumerate((1,2.7,2.95,3.15,4,5.6)): q=frame(t).resize((600,600));s.paste(q,(i%3*600,i//3*600),q)
    s.save("chk.jpg")
