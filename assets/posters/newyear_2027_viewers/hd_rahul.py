# Runs viewers.py at 3x (4962x7017, A4 at 600 dpi) so zooming stays sharp
import os
from PIL import Image,ImageDraw,ImageFont
S=3
_new,_draw,_font,_paste=Image.new,ImageDraw.Draw,ImageFont.truetype,Image.Image.paste
def sc(v):
    if isinstance(v,(int,float)): return v*S
    return type(v)(sc(a) for a in v)
src=open('rahul.py').read()
C=os.path.abspath('../newyear_2027_letters/common.py')
com=open(C).read().replace('__file__',repr(C)).split('import textwrap')[0]
ny=open(os.path.abspath('../newyear_2027_letters/ny.py')).read()
g={'__file__':os.path.abspath('rahul.py')}
exec(com,g)
W,H=g['W'],g['H']
class Font:
    def __init__(s,f): s.f=f
    def getlength(s,t): return s.f.getlength(t)/S
N0,logo=g['N'],g['logo']
g['N']=lambda s,w=700: Font(N0(s*S,w))
g['lg']=lambda w: logo.resize((w*S,int(logo.height*w*S/logo.width)),Image.LANCZOS)
class Draw:
    def __init__(s,im): s.d=_draw(im)
    def text(s,xy,t,font=None,**k): s.d.text(sc(xy),t,font=font.f,**k)
    def __getattr__(s,n):
        def f(xy,*a,**k):
            for key in ('width','radius'):
                if key in k: k[key]*=S
            if n=='ellipse' or n=='line' or n=='rectangle' or n=='rounded_rectangle' or n=='polygon': xy=sc(xy)
            return getattr(s.d,n)(xy,*a,**k)
        return f
class Page:
    def __init__(s,im): s.im=im
    def paste(s,o,pos,m=None): s.im.paste(o,sc(pos),m)
    def __getattr__(s,n): return getattr(s.im,n)
page=[]
def new_page():
    p=Page(_new('RGB',(W*S,H*S),g['CREAM']));page.append(p);return p
# header/footer come from the saved letterhead, unchanged
header=ny[ny.index("    im=Image.new('RGB',(W,H)"):ny.index("    d.text((90,470)")].replace("Image.new('RGB',(W,H),CREAM)","new_page()").replace("ImageDraw.Draw(im)","Draw(im.im)")
footer=ny[ny.index('    d.rectangle([0,2215'):ny.index("    fn=f'NewYear")]
import textwrap
g.update(new_page=new_page,Draw=Draw,i=9)
exec(textwrap.dedent(header),g)
body=src[src.index("def t("):src.index("exec(__import__('textwrap').dedent(footer))")]
body=body.replace("(mw*3,mh*3)","(mw*S*2,mh*S*2)").replace("*k*3","*k*S*2").replace("g3.resize((mw,mh)","g3.resize((mw*S,mh*S)").replace("outline=(255,255,255))","outline=(255,255,255),width=3)")
g.update(S=S,ImageDraw=ImageDraw)
exec(body,g)
exec(textwrap.dedent(footer),g)
out=page[0].im
out.save('BharatSetu_Patra_Rahul_Chaudhary_2027.jpg',quality=95,subsampling=0,dpi=(600,600))
out.save('BharatSetu_Patra_Rahul_Chaudhary_2027.pdf',resolution=600,quality=95)
print(out.size)
