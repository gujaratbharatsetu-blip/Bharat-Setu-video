from jb import *
FIRE=dict(a=(430,425),b=(385,445))
def myst(f,c):
    """hide who stands by the fire: only the fire stays sharp"""
    h,w=f.shape[:2];s=cv2.resize(f,(w//8,h//8),interpolation=cv2.INTER_AREA);s=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(s,(0,0),7),(w,h),interpolation=cv2.INTER_CUBIC),alpha=.75)
    if c not in _mm: m=np.zeros((h,w),np.uint8);cv2.ellipse(m,FIRE[c],(108,95),0,0,360,255,-1);_mm[c]=(cv2.GaussianBlur(m,(0,0),26).astype(np.float32)/255)[...,None]
    m=_mm[c];return (f*m+s*(1-m)).astype(np.uint8)
_mm={}
def qmark(z):
    im=Image.new("RGBA",(int(z*1.1),int(z*1.4)));ImageDraw.Draw(im).text((im.width/2,im.height/2),"?",font=F(z),fill=RED+(255,),anchor="mm",stroke_width=int(z*.05),stroke_fill="white");return np.array(im)
QM=qmark(420)
