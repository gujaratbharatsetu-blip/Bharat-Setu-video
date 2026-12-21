import sys; sys.argv=["x","169","A"]
src=open("/home/claude/visavadar/build.py").read().split("# ---------- media sources")[0]; exec(src)
from PIL import ImageOps
def grab(f,t):
    c=cv2.VideoCapture(K+"src/"+f); c.set(cv2.CAP_PROP_POS_MSEC,t*1000); return Image.fromarray(cv2.cvtColor(c.read()[1],cv2.COLOR_BGR2RGB))
LOGO=Image.open(REPO+"assets/brand/bharat_setu_logo.png"); fire=grab("fire.mp4",20.0); man=grab("bite.mp4",30.0)
def fit(t,w): return t if t.width<=w else t.resize((w,int(t.height*w/t.width)),Image.LANCZOS)
def pillw(txt,size,bg,fg,out,w):
    t=text_img(txt,F900,size,fg); im=Image.new("RGBA",(t.width+68,t.height+40),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([3,3,im.width-4,im.height-4],22,fill=bg,outline=out,width=7); im.alpha_composite(t,(34,20)); return fit(im,w)
def logo(w):
    lg=LOGO.resize((w,int(LOGO.height*w/LOGO.width)),Image.LANCZOS); im=Image.new("RGBA",(w+36,lg.height+26),(0,0,0,0))
    ImageDraw.Draw(im).rounded_rectangle([0,0,im.width-1,im.height-1],20,fill=WHITE,outline=RED,width=5); im.alpha_composite(lg,(18,13)); return im
def make(w,h):
    v=h>w; im=Image.new("RGBA",(w,h),WHITE+(255,))
    if v:
        im.alpha_composite(ImageOps.fit(fire,(w,1180),centering=(.5,.35)).convert("RGBA"),(0,740))
        g=Image.new("L",(1,1180)); [g.putpixel((0,y),max(0,255-int(255*y/220))) for y in range(1180)]
        wh=Image.new("RGBA",(w,1180),WHITE+(255,)); wh.putalpha(g.resize((w,1180))); im.alpha_composite(wh,(0,740)); mw,mh=640,800; mx,my=w-mw-40,h-120-mh-40
    else:
        im.alpha_composite(ImageOps.fit(fire,(560,h),centering=(.5,.5)).convert("RGBA"),(w-560,0))
        g=Image.new("L",(560,1)); [g.putpixel((x,0),max(0,255-int(255*x/150))) for x in range(560)]
        wh=Image.new("RGBA",(560,h),WHITE+(255,)); wh.putalpha(g.resize((560,h))); im.alpha_composite(wh,(w-560,0)); mw,mh=400,470; mx,my=w-mw-50,h-86-mh-14
    a,b=man.size; p=man.crop((int(a*.08),int(b*.13),int(a*.92),int(b*.13)+int(a*.84*mh/mw))).resize((mw,mh),Image.LANCZOS)
    fr=Image.new("RGBA",(mw+20,mh+20),WHITE+(255,)); fr.paste(p,(10,10)); im.alpha_composite(shadow(fr,14,6,150),(mx-38,my-38))
    n=pill("મનોજ સોરઠિયા, AAP",H700,44 if v else 32,NAVY,WHITE,18,9,8); im.alpha_composite(n,(mx+(mw-n.width)//2,my+mh-n.height-12))
    lines=[fit(text_img("ધારાસભ્યના કાર્યાલયમાં",F900,84 if v else 68,(35,35,35)),w-100 if v else 690),pillw("મધરાતે આગ!",130 if v else 128,WHITE,RED,RED,w-100 if v else 700),pillw("શું ચોરાયું?",88 if v else 86,NAVY,YEL,WHITE,w-100 if v else 640)]
    if v:
        l=logo(300); im.alpha_composite(l,(w-l.width-30,30)); pl=pill("વિસાવદર",H700,56,RED,WHITE,22,12,8); im.alpha_composite(pl,(40,60)); y=300
    else:
        l=logo(180); im.alpha_composite(l,(w-l.width-24,20)); pl=pill("વિસાવદર, જૂનાગઢ",H700,40,RED,WHITE,20,10,8); im.alpha_composite(pl,(44,34)); y=130
    for t in lines: im.alpha_composite(t,((w-t.width)//2 if v else 44,y)); y+=t.height+(24 if v else 26)
    bt=text_img("પોલીસ: બે કોમ્પ્યુટર ચોરાયાં? ના ના" if 0 else "પોલીસ તપાસ ચાલુ, AAPની કડક કાર્યવાહીની માંગ",H700,46 if v else 42,WHITE); d=ImageDraw.Draw(im); bh=120 if v else 82
    bt=fit(bt,w-60); d.rectangle([0,h-bh,w,h],fill=RED); im.alpha_composite(bt,((w-bt.width)//2 if v else 44,h-bh+(bh-bt.height)//2)); return im.convert("RGB")
make(1280,720).save(K+"thumb.jpg",quality=93); make(1080,1920).save(K+"cover.jpg",quality=93)
a=Image.open(K+"cover.jpg").resize((405,720)); s=Image.new("RGB",(1700,720)); s.paste(Image.open(K+"thumb.jpg"),(0,0)); s.paste(a,(1290,0)); s.save(K+"work/th.jpg")
