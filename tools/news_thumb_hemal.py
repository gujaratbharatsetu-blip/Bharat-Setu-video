import sys; sys.argv=["x","169","A","0"]
exec(open("build.py").read().split("# ---------- media sources")[0])
from PIL import ImageOps, ImageEnhance
LOGO=Image.open(REPO+"assets/brand/bharat_setu_logo.png").convert("RGBA")
def fr(f,t):
    c=cv2.VideoCapture(K+"src/"+f);c.set(cv2.CAP_PROP_POS_MSEC,t*1000);f=c.read()[1]
    f=cv2.resize(f,None,fx=1.5,fy=1.5,interpolation=cv2.INTER_LANCZOS4); return ImageEnhance.Contrast(ImageEnhance.Color(Image.fromarray(f[:,:,::-1])).enhance(1.15)).enhance(1.08)
def block(txt,s,bg,fg,mw):
    t=text_img(txt,F900,s,fg)
    if t.width>mw-60: t=t.resize((mw-60,int(t.height*(mw-60)/t.width)),Image.LANCZOS)
    im=Image.new("RGBA",(t.width+60,t.height+40),bg+(255,)); im.alpha_composite(t,(30,20)); return im
def face(D):
    f=fr("bite.mp4",float(FT)); W0,H0=f.size
    s=int(H0*.62); x=int(W0*FX-s/2); y=int(H0*FY-s/2); f=f.crop((x,y,x+s,y+s)).resize((D,D),Image.LANCZOS)
    m=Image.new("L",(D*2,D*2)); ImageDraw.Draw(m).ellipse([0,0,D*2-1,D*2-1],fill=255); m=m.resize((D,D),Image.LANCZOS)
    o=Image.new("RGBA",(D+24,D+24)); d=ImageDraw.Draw(o); d.ellipse([0,0,D+23,D+23],fill=RED); d.ellipse([6,6,D+17,D+17],fill=WHITE); o.paste(f,(12,12),m); return o
FT,FX,FY=20.4,.60,.47
def P(im,a,x,y): im.alpha_composite(a,(int(x),int(y)))
def logo(w): return LOGO.resize((w,int(LOGO.height*w/LOGO.width)),Image.LANCZOS)
bgf=fr("wreck.mp4",.3)
im=ImageOps.fit(bgf,(1280,720)).convert("RGBA")
P(im,pill("જાફરાબાદ | હેમાળ-દુધાળા",H700,36,RED,WHITE,26,13,0),0,28)
a=block("ધડાકો... અને બધું ખતમ!",92,NAVY,YEL,850); b=block("હાઈવે પર શું થયું?",92,RED,YEL,850); y=720-a.height-b.height-26; P(im,a,0,y); P(im,b,0,y+a.height+4)
f=face(390); P(im,f,1280-f.width-14,720-f.height-52); p=pill("અશોકગીરી, મૃતકના સગા",H700,32,NAVY,WHITE,18,10,6); P(im,p,1280-14-f.width/2-p.width/2,720-p.height-12)
l=logo(220); P(im,l,1280-l.width-14,12); im.convert("RGB").save("work/thumb.jpg",quality=93)
im=Image.new("RGBA",(1080,1920)); im.paste(ImageEnhance.Brightness(ImageOps.fit(bgf,(1080,1920)).filter(ImageFilter.GaussianBlur(30))).enhance(.4),(0,0))
im.paste(ImageOps.fit(bgf,(1080,980)),(0,200)); P(im,pill("જાફરાબાદ | હેમાળ-દુધાળા",H700,40,RED,WHITE,26,15,0),0,60)
a=block("ધડાકો... અને બધું ખતમ!",120,NAVY,YEL,1080); b=block("હાઈવે પર શું થયું?",120,RED,YEL,1080); P(im,a,0,1500); P(im,b,0,1504+a.height)
f=face(500); P(im,f,(1080-f.width)/2+200,910); p=pill("અશોકગીરી, મૃતકના સગા",H700,40,NAVY,WHITE,22,12,6); P(im,p,(1080)/2+200-p.width/2,1410); l=logo(290); P(im,l,1080-l.width-24,24); im.convert("RGB").save("work/cover.jpg",quality=93)
