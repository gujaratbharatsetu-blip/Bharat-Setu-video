import json,base64,threading,http.server,functools,sys
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='pub'));threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--ignore-gpu-blocklist']);g=b.new_page();g.on('pageerror',lambda e:print(e));g.goto(f'http://127.0.0.1:{sv.server_port}/index.html?w=1080');g.wait_for_function('window.ready',timeout=240000)
    open('cover.jpg','wb').write(base64.b64decode(g.evaluate('()=>cover()')[23:]));window=0;g.evaluate('()=>{window.CVR=0}');open('scene.jpg','wb').write(base64.b64decode(g.evaluate('()=>{window.clean=1;return frame(%s)}'%(json.load(open('pub/words.json'))[65][1]))[23:]));b.close()
from PIL import Image,ImageDraw
c=Image.open('cover.jpg').convert('RGB');cr=Image.open('scene.jpg').convert('RGB').crop((230,520,850,1140)).resize((390,390),Image.LANCZOS)
x,y=345,1270;d=ImageDraw.Draw(c);d.ellipse((x-14,y-14,x+404,y+404),fill=(32,28,36));d.ellipse((x-9,y-9,x+399,y+399),fill=(255,255,255))
m=Image.new('L',(1560,1560),0);ImageDraw.Draw(m).ellipse((0,0,1559,1559),fill=255);c.paste(cr,(x,y),m.resize((390,390),Image.LANCZOS));c.save('cover.jpg',quality=93)
