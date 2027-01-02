import re,subprocess,threading,http.server,functools,shutil
from playwright.sync_api import sync_playwright
h=subprocess.check_output(['git','show','HEAD:tools/3d_setu_train/plate.html'],text=True)
h=h.replace('url(scene.jpg) 0 -600px/1080px','url(plate_scene.jpg) 0 -830px/1080px').replace('ટ્રેનના છેલ્લા ડબ્બા પર','આખા શહેરની લાઈટ જાય,').replace('મોટો X કેમ?','પાછી કોણ કરે?')
h=re.sub(r'<ul>.*?</ul>','<ul><li>પાવર સ્ટેશનને ચાલુ થવા પણ વીજળી જોઈએ</li><li>પહેલો વારો પાણીથી ચાલતા પાવર સ્ટેશનનો</li><li>પછી એક પછી એક વિસ્તારમાં લાઈટ</li></ul>',h).replace('font-size:49px','font-size:44px').replace('src=pub/logo_toli.png','src=logo.png').replace('url(pub/','url(')
h=h.replace('left:300px;width:480px','left:350px;width:380px').replace('top:1050px','top:1072px').replace('font-size:100px','font-size:88px').replace('font-size:150px','font-size:132px')
open('pub/plate.html','w').write(h);shutil.copy('cover.jpg','pub/plate_scene.jpg')
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='pub'));threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920});g.goto(f'http://127.0.0.1:{sv.server_port}/plate.html');g.wait_for_timeout(1500);g.screenshot(path='deliver/4_WhatsApp_Plate_Blackout_3D.jpg',type='jpeg',quality=93);b.close()
