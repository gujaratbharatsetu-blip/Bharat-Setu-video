import sys; sys.argv=["x","169","A","0"]
exec(open("build.py").read().split("# ---------- media sources")[0])
src=open("build.py").read(); i=src.index("def car_img"); exec(src[i:src.index("class CarWipe")])
LOGO=Image.open(REPO+"assets/brand/bharat_setu_logo.png").convert("RGBA"); GREY=(62,66,74)
from PIL import ImageEnhance
def fit(t,w): return t if t.width<=w else t.resize((w,int(t.height*w/t.width)),Image.LANCZOS)
def person(n,h):
    im=Image.open(f"cut_{n}.png").convert("RGBA"); im=im.crop(im.split()[3].point(lambda v:255 if v>40 else 0).getbbox()); a=im.split()[3]
    c=ImageEnhance.Contrast(ImageEnhance.Brightness(im.convert("RGB")).enhance(1.12)).enhance(1.06).convert("RGBA"); c.putalpha(a); return shadow(c.resize((int(c.width*h/c.height),h),Image.LANCZOS),16,6,80)
def P(im,a,x,y): im.paste(a,(int(x),int(y)),a)
def lg(w): return LOGO.resize((w,int(LOGO.height*w/LOGO.width)),Image.LANCZOS)
def base(w,h):
    g=np.linspace(255,226,h)[:,None,None]*np.ones((1,w,3)); return Image.fromarray(g.astype(np.uint8)).convert("RGBA")
def car(w,text):
    a,b,k=car_img(w,(190,30,40),text); a.alpha_composite(b); d=ImageDraw.Draw(a); 
    d.line([(200*k,86*k),(700*k,270*k)],fill=RED,width=int(20*k)); d.line([(200*k,86*k),(700*k,270*k)],fill=(255,70,70),width=int(9*k)); return a
im=base(1280,720)
j=person("jadeja",400); b=person("barot",415); P(im,j,1280-j.width+110,720-400-32); P(im,b,500,720-415-32)
P(im,pill("રાજકોટ | ગુજરાત હાઈકોર્ટ",H700,38,NAVY,WHITE,24,12,8),36,30)
a=fit(text_img("ગાડી પર નામ,",F900,112,GREY,5,WHITE),640); t=fit(text_img("મામલો હાઈકોર્ટમાં!",F900,130,RED,6,WHITE),760)
P(im,a,36,112); P(im,t,32,122+a.height)
c=car(385,"મારું ગામ"); P(im,c,50,720-c.height-10)
l=lg(210); P(im,l,1280-l.width-16,12); im.convert("RGB").save("work/thumb.jpg",quality=94)
im=base(1080,1920); l=lg(290); P(im,l,1080-l.width-36,215); P(im,pill("રાજકોટ | ગુજરાત હાઈકોર્ટ",H700,42,NAVY,WHITE,26,14,8),44,260)
a=fit(text_img("ગાડી પર નામ,",F900,165,GREY),980); t=fit(text_img("મામલો હાઈકોર્ટમાં!",F900,190,RED,6,WHITE),1000)
P(im,a,44,440); P(im,t,40,460+a.height); y=490+a.height+t.height
c=car(600,"મારું ગામ"); P(im,c,240,y)
j=person("jadeja",690); b=person("barot",730); P(im,j,1080-j.width+130,1920-690-32); P(im,b,-110,1920-730-32)
im.convert("RGB").save("work/cover.jpg",quality=94)
