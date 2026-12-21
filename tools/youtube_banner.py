import sys; sys.argv=["x","916","A"]
exec(open("/home/claude/visavadar/build.py").read().split("# ---------- media sources")[0])
import cairocffi as cairo
W,H=2560,1440; SX,SY,SW,SH=507,508,1546,423
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
r=np.sqrt(((xx-1500)/1500)**2+((yy-720)/800)**2); k=np.clip(1-r*0.62,0.18,1)[...,None]
bg=(np.array([205,20,28],np.float32)*k+np.array([40,0,4],np.float32)*(1-k)).astype(np.uint8)
S=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(S)
def poly(p,rgba): 
    c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.set_source_rgba(*rgba); c.fill()
# navy side panels with gold edge
poly([(0,0),(250,0),(430,H),(0,H)],(.05,.13,.36,1)); poly([(W,0),(W-250,0),(W-430,H),(W,H)],(.05,.13,.36,1))
for p in ([(250,0),(270,0),(450,H),(430,H)],[(W-250,0),(W-270,0),(W-450,H),(W-430,H)]): poly(p,(1,.78,.15,1))
for y0,a in ((350,.10),(1000,.10)):
    c.move_to(0,y0); c.curve_to(800,y0-160,1700,y0+200,W,y0-60); c.set_source_rgba(1,.8,.3,.45); c.set_line_width(4); c.stroke()
arr=np.ndarray((H,W,4),np.uint8,S.get_data()); al=arr[...,3:].astype(np.float32)/255
bg=(bg*(1-al)+arr[...,2::-1]).clip(0,255).astype(np.uint8)
im=Image.fromarray(bg).convert("RGBA")
# faint Gujarat map
m=Image.open(REPO+"assets/graphics/gujarat_map_navy.png").convert("RGBA"); m=m.resize((1500,int(m.height*1500/m.width)),Image.LANCZOS)
wm=Image.new("RGBA",m.size,(255,255,255,0)); wm.putalpha(m.split()[3].point(lambda v:int(v*.07))); im.alpha_composite(wm,(530,120))
def fit(t,w): return t if t.width<=w else t.resize((w,int(t.height*w/t.width)),Image.LANCZOS)
# logo on white card (centre right)
LOGO=Image.open(REPO+"assets/brand/bharat_setu_logo.png").convert("RGBA"); LOGO=LOGO.crop(LOGO.getbbox())
lh=285; lg=LOGO.resize((int(LOGO.width*lh/LOGO.height),lh),Image.LANCZOS)
card=Image.new("RGBA",(lg.width+50,lh+40),(0,0,0,0)); ImageDraw.Draw(card).rounded_rectangle([0,0,card.width-1,card.height-1],34,fill=WHITE,outline=(255,200,40),width=6); card.alpha_composite(lg,(25,20))
MX=1870; cardx=MX-140-card.width; cs=shadow(card,14,8,150); im.alpha_composite(cs,(cardx-28,720-card.height//2-28))
# text block
tw=cardx-SX-60; a_=text_img("જનતાનો અવાજ",F900,150,WHITE); b_=text_img("સત્તા સુધીનો સેતુ",F900,150,YEL); T=[fit(a_,tw),fit(b_,tw)]
tot=sum(t.height for t in T)+34; y=720-tot//2
for t in T: im.alpha_composite(shadow(t,5,3,130),(SX+20-10,y-10)); y+=t.height+34
# microphone, own drawing
S=cairo.ImageSurface(cairo.FORMAT_ARGB32,520,1000); c=cairo.Context(S)
def rr(x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def g(x0,x1,st):
    q=cairo.LinearGradient(x0,0,x1,0); [q.add_color_stop_rgb(o,*v) for o,v in st]; c.set_source(q)
rr(225,470,70,480,30); g(225,295,[(0,(.05,.05,.07)),(.35,(.42,.43,.48)),(1,(.03,.03,.05))]); c.fill()
rr(165,60,190,250,95); q=cairo.RadialGradient(230,130,10,260,190,170); q.add_color_stop_rgb(0,.35,.45,.85); q.add_color_stop_rgb(1,.03,.09,.28); c.set_source(q); c.fill()
rr(130,290,260,190,22); c.set_source_rgb(1,1,1); c.fill_preserve(); c.set_source_rgb(1,.78,.15); c.set_line_width(7); c.stroke()
arr=np.ndarray((1000,520,4),np.uint8,S.get_data()).copy(); a=arr[...,3:].astype(np.float32); rgb=np.where(a>0,arr[...,2::-1].astype(np.float32)*255/np.maximum(a,1),0).clip(0,255).astype(np.uint8)
mic=Image.fromarray(np.dstack([rgb,arr[...,3]])); lm=LOGO.resize((226,int(LOGO.height*226/LOGO.width)),Image.LANCZOS); 
if lm.height>165: lm=LOGO.resize((int(LOGO.width*165/LOGO.height),165),Image.LANCZOS)
mic.alpha_composite(lm,(260-lm.width//2,385-lm.height//2)); mic=mic.rotate(-14,expand=True,resample=Image.BICUBIC); s=.8; mic=mic.resize((int(mic.width*s),int(mic.height*s)),Image.LANCZOS)
ms=shadow(mic,12,8,140); im.alpha_composite(ms,(MX+20-ms.width//2,455))
im.convert("RGB").save("BharatSetu_YouTube_Banner_v2.jpg",quality=93)
p=im.convert("RGB"); d=Image.new("RGB",(1546,423+30+870)); d.paste(p.crop((SX,SY,SX+SW,SY+SH)),(0,0)); d.paste(p.resize((1546,870)),(0,453)); d.save("chk.png")
