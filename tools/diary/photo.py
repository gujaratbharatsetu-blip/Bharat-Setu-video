"""One photo into the diary: photo.py <picture> <id: m94, l6, r5> <left> <top> <side>  (a square round the face, in the picture's own pixels). Then run build.py."""
import sys,os
from PIL import Image as I,ImageOps
f,i,x,y,s=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:6]); p=ImageOps.exif_transpose(I.open(f)).convert('RGBA'); w=I.new('RGBA',p.size,'white'); w.alpha_composite(p); p=w.convert('RGB')
p.crop((x,y,x+s,y+s)).resize((260,260),I.LANCZOS).save(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','website','neta',i+'.webp'),quality=86)
