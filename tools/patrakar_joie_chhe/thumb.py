from jb import *
LG=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");D0=cv2.imread("duo.png")
NAVY=(22,42,92);G=(18,140,86)
# cut the pair out of the plain grey background
sm=cv2.resize(D0,(1024,768),interpolation=cv2.INTER_AREA);mk=np.full(sm.shape[:2],cv2.GC_PR_BGD,np.uint8);b=np.median(sm[:40],axis=(0,1));lb=cv2.cvtColor(sm,cv2.COLOR_BGR2LAB).astype(int);df=np.abs(lb-np.array([[cv2.cvtColor(np.uint8([[b]]),cv2.COLOR_BGR2LAB)[0,0]]]).astype(int)).sum(2)
mk[df>45]=cv2.GC_PR_FGD;mk[df>110]=cv2.GC_FGD;mk[:55]=cv2.GC_BGD;mk[:,:60]=cv2.GC_BGD;mk[:,940:]=cv2.GC_BGD
cv2.grabCut(sm,mk,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK);a=((mk==1)|(mk==3)).astype(np.uint8);n,l,s,_=cv2.connectedComponentsWithStats(a);a=(l==1+np.argmax(s[1:,4])).astype(np.uint8)
inv=1-a;n,l,s,_=cv2.connectedComponentsWithStats(inv)
for i in range(1,n):
    if s[i,4]<1500: a[l==i]=1
a=cv2.GaussianBlur(cv2.resize(a*255,(2048,1536),interpolation=cv2.INTER_CUBIC),(0,0),2.2);a=np.clip((a.astype(float)-70)*1.5,0,255).astype(np.uint8)
CUT=Image.fromarray(np.dstack([D0[...,::-1],a]),"RGBA");CUT=CUT.crop(CUT.getbbox());CUT.save("bharatsetu_reporters_symbolic_cutout.png")
def grad(W,H): g=Image.linear_gradient("L").resize((W,H)).point(lambda v:255-int(v*.12));return Image.merge("RGB",(g,g,g))
def fit(d,s,z,mw,b=1):
    while d.textlength(s,F(z,b))>mw: z-=2
    return F(z,b)
def paste(im,h,x,y):
    q=CUT.resize((int(CUT.width*h/CUT.height),h),Image.LANCZOS);g=Image.new("L",im.size);g.paste(q.getchannel("A"),(x,y));im.paste((255,255,255),mask=g.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(3)));im.paste(q,(x,y),q);return q.width
def logo(im,w,x,y):
    L=LG.copy();L.thumbnail((w,w),Image.LANCZOS);im.paste(L,(im.width-L.width+x,y),L)
def wa(d,cx,y,z=1.):
    f,g=F(46*z,0),F(80*z);a,n="WhatsApp","93263 58974";A=d.textlength(a,f)+56*z;w=A+d.textlength(n,g)+60*z;h=124*z;x=cx-w/2;d.rounded_rectangle((x,y,x+w,y+h),18,fill="white",outline=G,width=5);d.rounded_rectangle((x,y,x+A,y+h),18,fill=G);d.rectangle((x+A-18,y,x+A,y+h),fill=G);d.text((x+A/2,y+h/2+3),a,font=f,fill="white",anchor="mm");d.text((x+A+(w-A)/2,y+h/2+4),n,font=g,fill=RED,anchor="mm")
def T_(im):
    d=ImageDraw.Draw(im);return d,lambda x,y,s,f,c,an="mm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=13,stroke_fill="white")
W,H=1920,1080;im=grad(W,H);paste(im,860,860,222);logo(im,330,-16,12);d,t=T_(im)
t(56,150,"29 જિલ્લા ખાલી!",fit(d,"29 જિલ્લા ખાલી!",150,900),NAVY,"lm");t(56,390,"પત્રકાર",fit(d,"પત્રકાર",280,900),RED,"lm");t(56,640,"જોઈએ છે!",fit(d,"જોઈએ છે!",240,880),RED,"lm");t(60,815,"હિંમત છે? તો આવો",fit(d,"હિંમત છે? તો આવો",92,800),GR,"lm");wa(d,480,905,1.05);im.save("1_YouTube_Patrakar_Joie_Chhe_Thumbnail.jpg",quality=93,subsampling=0)
def tall(name,plate):
    W,H=1080,1920;im=grad(W,H);d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);paste(im,900 if not plate else 800,-90+(60 if plate else 0),450 if not plate else 370)
    top=1130 if not plate else 1010;fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,130)),(0,top));ImageDraw.Draw(fd).rectangle((0,top+130,W,H),fill=255);im.paste((240,240,242),mask=fd)
    logo(im,290,-26,200 if not plate else 60);d,t=T_(im);dy=0 if not plate else -140;t(44,270+dy,"29 જિલ્લા",fit(d,"29 જિલ્લા",150,690),NAVY,"lm");t(48,385+dy,"ખુરશી ખાલી છે!",fit(d,"ખુરશી ખાલી છે!",80,690),DK,"lm")
    if not plate:
        t(W/2,1275,"પત્રકાર",F(215),RED);t(W/2,1465,"જોઈએ છે!",F(180),RED);wa(d,W/2,1590,1.1)
    else:
        t(W/2,1140,"પત્રકાર જોઈએ છે!",fit(d,"પત્રકાર જોઈએ છે!",170,W-80),RED)
        for i,s in enumerate(["અનુભવી હો કે નવા, હિંમત જોઈએ","તમારો રિપોર્ટ, તમારા નામ સાથે","ભારત સેતુના કાર્ડ સાથે તમારી ઓળખ","મોકલો: નામ, જિલ્લો અને તાલુકો"]): y=1290+i*78;d.ellipse((90,y-12,114,y+12),fill=RED);d.text((140,y+3),s,font=fit(d,s,58,W-200,0),fill=DK,anchor="lm")
        wa(d,W/2,1620,1.1);d.rectangle((0,1795,W,H),fill=RED);d.text((W/2,1860),"જિલ્લા દીઠ મુખ્ય પત્રકાર એક જ: મોડું ન કરો",font=F(50,0),fill="white",anchor="mm")
    im.save(name,quality=93,subsampling=0)
tall("2_Shorts_Instagram_Patrakar_Joie_Chhe_Cover.jpg",0);tall("4_WhatsApp_Plate_Patrakar_Joie_Chhe.jpg",1)
o=Image.new("RGB",(2050,700),"white")
for n,x,s in(("1_YouTube_Patrakar_Joie_Chhe_Thumbnail.jpg",0,(1244,700)),("2_Shorts_Instagram_Patrakar_Joie_Chhe_Cover.jpg",1250,(394,700)),("4_WhatsApp_Plate_Patrakar_Joie_Chhe.jpg",1650,(394,700))): o.paste(Image.open(n).resize(s,Image.LANCZOS),(x,0))
o.save("tt.jpg")
