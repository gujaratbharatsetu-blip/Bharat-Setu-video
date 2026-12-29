import sys;sys.path.insert(0,'/tmp')
from cd import *
UA='Mozilla/5.0 (Linux; Android 14; SM-A155F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36'
from PIL import Image
im=Image.open('/tmp/ny.jpg');im.crop((205,275,275,345)).resize((700,700)).save('/tmp/face.jpg')
import base64
with sync_playwright() as p:
    c=p.chromium.launch().new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,user_agent=UA)
    def shot(g,f):
        d=g.evaluate("document.querySelector('canvas.cv').toDataURL('image/jpeg',.9)");open(f,'wb').write(base64.b64decode(d.split(',')[1]))
    for q,t in (('','ny'),('?card=ut','ut')):
        g=c.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto(B+q+'#card');g.wait_for_timeout(3500)
        print(t,g.evaluate("[!!document.getElementById('ns'),!!document.querySelector('dialog[open]'),document.documentElement.scrollWidth-innerWidth]"))
        g.screenshot(path=f'/tmp/p_{t}.png',full_page=True);shot(g,f'/tmp/{t}_0.jpg')
        g.fill('#c-n','રમેશભાઈ પટેલ');g.fill('#c-v','રાજુલા, જિ. અમરેલી');g.set_input_files('#c-f','/tmp/face.jpg');g.wait_for_timeout(1500);shot(g,f'/tmp/{t}_1.jpg')
    g=c.new_page();g.goto(B+'?card=ut#seva');g.wait_for_timeout(3000);g.evaluate("document.getElementById('ns')?.remove()");g.screenshot(path='/tmp/seva.png')
    g=c.new_page();g.goto(B+'?card=ut#home');g.wait_for_timeout(3500);g.evaluate("document.getElementById('ns')?.remove();document.querySelector('.ub')?.scrollIntoView()");g.wait_for_timeout(400);g.screenshot(path='/tmp/home.png')
fs=['ut_0.jpg','ut_1.jpg','ny_0.jpg','ny_1.jpg']
o=Image.new('RGB',(4*480,853));[o.paste(Image.open('/tmp/'+f).resize((470,836)),(i*480,8)) for i,f in enumerate(fs)];o.save('/tmp/all.png')
