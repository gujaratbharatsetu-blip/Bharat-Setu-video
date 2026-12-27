# puts a TV mic with the ORIGINAL logo in Tiku's hand
from PIL import Image,ImageDraw,ImageFilter
import sys
D='/tmp/claude-tool-results/6a3867ca-6f65-5fac-b0f4-759eb3328320/mcp-claude-in-chrome-blob-1798411273900-'
a=Image.open(D+'qhdkic-52d4155a.jpg').convert('RGB');b=Image.open(D+'6tk91w-9a8e40d3.jpg').convert('RGB')
im=Image.new('RGB',(1536,864),(250,235,209));im.paste(a.crop((0,0,1536,440)),(0,0));im.paste(b.crop((0,260,1536,683)),(0,440))
K=1.25;im=im.resize((1920,1080),Image.LANCZOS)
S=4
def mic(im,cx,cy,w,rot,hand,hl=.75):          # cx,cy = middle of cube face, w = face width (pixels of im)
    n=int(w*3.2)*S;L=Image.new('RGBA',(n,n));d=ImageDraw.Draw(L);c=n//2;W=w*S;H=int(W*.80)
    # handle, tapered
    d.polygon([(c-W*.15,c+H*.4),(c+W*.15,c+H*.4),(c+W*.11,c+H*hl),(c-W*.11,c+H*hl)],fill=(28,28,32,255))
    d.polygon([(c-W*.09,c+H*.4),(c-W*.03,c+H*.4),(c-W*.03,c+H*(hl-.05)),(c-W*.07,c+H*(hl-.05))],fill=(92,92,100,255))
    # head: foam ball with mesh
    r=W*.27;hy=c-H*.5-r*.72
    ball=Image.new('RGBA',(n,n));bd=ImageDraw.Draw(ball)
    for i in range(60,0,-1):
        t=i/60;g=int(150-105*t);o=(1-t)*r*.35
        bd.ellipse((c-r*t-o,hy-r*1.05*t-o,c+r*t-o,hy+r*1.05*t-o),fill=(g,g,g+6,255))
    m=Image.new('L',(n,n));ImageDraw.Draw(m).ellipse((c-r,hy-r*1.05,c+r,hy+r*1.05),fill=255)
    base=Image.new('RGBA',(n,n));ImageDraw.Draw(base).ellipse((c-r,hy-r*1.05,c+r,hy+r*1.05),fill=(45,45,52,255));base.alpha_composite(ball)
    g=ImageDraw.Draw(base);st=max(6,int(r/9))
    for k in range(-n,n,st):g.line((k,0,k+n,n),fill=(20,20,24,255),width=max(1,S//3));g.line((k,n,k+n,0),fill=(20,20,24,255),width=max(1,S//3))
    L.paste(base,(0,0),m);d=ImageDraw.Draw(L)
    d.rounded_rectangle((c-r*.98,hy+r*.28,c+r*.98,hy+r*.52),r*.1,fill=(196,198,206,255))
    # cube: top, side, face
    e=W*.17;x0,y0,x1,y1=c-W/2,c-H/2,c+W/2,c+H/2
    d.polygon([(x1,y0),(x1+e,y0-e*.7),(x1+e,y1-e*.7),(x1,y1)],fill=(150,14,24,255))
    d.polygon([(x0,y0),(x0+e,y0-e*.7),(x1+e,y0-e*.7),(x1,y0)],fill=(232,60,66,255))
    # lower part of the ball stands in front of the top face
    neck=Image.new('L',(n,n));ImageDraw.Draw(neck).rectangle((c-r,hy+r*.1,c+r,y0-e*.12),fill=255)
    L.paste(base,(0,0),Image.composite(m,Image.new('L',(n,n)),neck))
    d=ImageDraw.Draw(L);d.rounded_rectangle((x0,y0,x1,y1),W*.05,fill=(200,20,32,255))
    q=W*.035;d.rounded_rectangle((x0+q,y0+q,x1-q,y1-q),W*.035,fill=(255,255,255,255))
    lg=Image.open('/home/claude/repo/assets/brand/bharat_setu_logo.png').convert('RGBA');lg=lg.crop(lg.getbbox())
    f=min((W-3*q)/lg.width,(H-3*q)/lg.height);lg=lg.resize((int(lg.width*f),int(lg.height*f)),Image.LANCZOS)
    L.alpha_composite(lg,(int(c-lg.width/2),int(c-lg.height/2)))
    L=L.rotate(rot,Image.BICUBIC).resize((n//S,n//S),Image.LANCZOS)
    out=im.convert('RGBA');p=(int(cx-n/S/2),int(cy-n/S/2))
    sh=Image.new('RGBA',L.size,(60,10,10,255));sh.putalpha(L.getchannel('A').filter(ImageFilter.GaussianBlur(5)).point(lambda v:int(v*.4)))
    o2=out.copy();o2.alpha_composite(sh,(p[0]+5,p[1]+7));o2.alpha_composite(L,p)
    if hand:                             # fingers stay in front of the handle
        hm=Image.new('L',im.size);ImageDraw.Draw(hm).polygon(hand,fill=255)
        o2=Image.composite(out,o2,hm.filter(ImageFilter.GaussianBlur(1)))
    return o2.convert('RGB')
if __name__=='__main__':
    im.crop((950,340,1400,640)).resize((1350,900)).save('/tmp/h0.png')
    # old foam ball is hidden by the bigger mic
    h=[(1052,470),(1070,456),(1100,452),(1128,460),(1128,480),(1118,512),(1080,522),(1050,512)]
    o=mic(im,1103,417,116,-3,None,.52);o.save('Jivabapa_Tiku.jpg',quality=95)
    o.crop((950,200,1400,640)).resize((1350,1320),Image.LANCZOS).save('/tmp/h1.png')
