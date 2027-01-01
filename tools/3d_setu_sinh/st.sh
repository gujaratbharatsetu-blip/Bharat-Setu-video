python3 r.py s 540 "$@"; python3 - "$@" <<'P'
import sys
from PIL import Image,ImageDraw
T=[float(x) for x in sys.argv[1:]]
S=Image.new('RGB',(6*360,((len(T)+5)//6)*640),'black')
for i,t in enumerate(T):
    im=Image.open(f'st/{t:05.2f}.jpg').resize((360,640));ImageDraw.Draw(im).text((6,620),str(t),fill='white');S.paste(im,((i%6)*360,(i//6)*640))
S.save('st/sheet.jpg',quality=85)
P
