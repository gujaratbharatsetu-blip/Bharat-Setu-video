import sys,os,math,subprocess
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,cv2
import jb
R=jb.R
jb.santa=lambda w:[np.zeros((10,10,4),np.uint8)]
from gfx import *
src=open(R+"tools/una_nilgai/k.py").read()
T=Theme(False,"થોરડી, તા. ગીર ગઢડા, જિ. ગીર સોમનાથ");W,H=T.W,T.H
exec(src[src.index("def _lg(w):"):src.index("AL,BE,IN,EN=")])
exec(src[src.index("def _wm(fr,G):"):src.index("SHOT=lambda p:p")])
TG=tag("ગ્રાફિક્સ");TGs=tag("ગ્રાફિક્સ (પ્રતીકાત્મક)")
A_=R+"assets/"
def cov(p,w=1920,h=1080):
    q=cv2.imread(p);k=max(w/q.shape[1],h/q.shape[0]);q=cv2.resize(q,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC);y,x=(q.shape[0]-h)//2,(q.shape[1]-w)//2;return q[y:y+h,x:x+w].copy()
LP1=cov(A_+"stock/rajkot_zoo_dipdo/leopard_gir_kmh4321.jpg");LP2=cov(A_+"stock/timbi_gauchar/leopard_geoff_brooks.jpg")
# night scene: a house verandah before dawn
def night():
    g=np.linspace(0,1,1080)[:,None,None];a=np.array((8,12,34),np.float32);b=np.array((28,44,78),np.float32)
    im=Image.fromarray(np.repeat((a+(b-a)*g).astype(np.uint8),1920,1));d=ImageDraw.Draw(im);r=np.random.default_rng(3)
    for _ in range(150): x,y=r.integers(0,1920),r.integers(0,460);d.ellipse((x,y,x+3,y+3),fill=(200,210,235))
    d.ellipse((130,260,260,390),fill=(245,240,205));d.rectangle((0,760,1920,1080),fill=(14,28,22))
    d.rectangle((900,400,1800,760),fill=(74,62,60));d.polygon([(850,410),(1350,250),(1850,410)],fill=(120,62,46));d.rectangle((880,400,1820,440),fill=(98,52,40))
    for x in (915,1345,1760): d.rectangle((x,440,x+26,790),fill=(150,130,110))
    d.rectangle((1560,520,1700,760),fill=(40,32,30));d.rectangle((880,770,1820,800),fill=(110,100,92));return im
NB=night();LP=emoji("🐆",330)
def cot(d,x,y):
    for dx in(20,500): d.rectangle((x+dx,y,x+dx+22,y+100),fill=(120,78,40))
    d.rounded_rectangle((x,y-12,x+542,y+28),10,fill=(160,108,58))
    d.rounded_rectangle((x+40,y-70,x+470,y-8),30,fill=(150,60,110));d.ellipse((x+440,y-112,x+530,y-22),fill=(196,142,108));d.pieslice((x+434,y-118,x+536,y-24),170,350,fill=(235,228,215))
def NIGHT(u,leap=None,head="વહેલી સવારે આશરે 4 વાગ્યે"):
    im=NB.copy().convert("RGBA");d=ImageDraw.Draw(im);cot(d,1050,690)
    k=ease((u-leap)/.6) if leap is not None and u>leap else 0
    x=-330+min(1,u/2.6)*760+k*470;y=600-170*math.sin(math.pi*min(1,k));q=LP.transpose(Image.FLIP_LEFT_RIGHT)
    lay=Image.new("RGBA",im.size);lay.paste(q,(int(x),int(y)),q);im.alpha_composite(lay);d=ImageDraw.Draw(im)
    if u<(leap or 99): txt(d,1640,560-10*math.sin(u*3),"Zzz",70,(220,230,255))
    txt(d,960,150,head,88,"white")
    if k>=1: d.ellipse((520,240,900,420),fill="white");txt(d,710,330,"હુમલો!",96,RED)
    fr=np.array(im.convert("RGB"))[...,::-1].copy();T.blit(fr,TGs,40,215);return fr
