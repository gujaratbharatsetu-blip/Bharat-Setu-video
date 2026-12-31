import base64,re,threading,http.server,functools
from playwright.sync_api import sync_playwright
h=open('../3d_setu_train/plate.html').read()
h=h.replace('url(scene.jpg) 0 -600px/1080px','url(scene.jpg) 0 -420px/1080px').replace('ટ્રેનના છેલ્લા ડબ્બા પર','હેલિકોપ્ટરનું એન્જિન').replace('મોટો X કેમ?','બંધ પડે તો?')
h=re.sub(r'<ul>.*?</ul>','<ul><li>નીચેથી આવતી હવા પંખાને ફરતો રાખે</li><li>આને કહેવાય ઓટોરોટેશન</li><li>તાલીમ પામેલો પાઇલટ હળવેથી ઉતારી શકે</li></ul>',h).replace('font-size:49px','font-size:44px')
open('pub/plate.html','w').write(h.replace('url(pub/','url(').replace('src=pub/','src=').replace('url(scene.jpg)','url(plate_scene.jpg)'))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='pub'));threading.Thread(target=sv.serve_forever,daemon=True).start()
u=f'http://127.0.0.1:{sv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':1080,'height':1920});g.goto(u+'index.html?w=1080');g.wait_for_function('window.ready',timeout=240000)
    open('pub/plate_scene.jpg','wb').write(base64.b64decode(g.evaluate('()=>{window.clean=1;return frame(1.6)}')[23:]))
    g.goto(u+'plate.html');g.wait_for_timeout(1500);g.screenshot(path='../../videos/2026-12-31-heli-engine/4_WhatsApp_Plate_Helicopter.jpg',type='jpeg',quality=93);b.close()
