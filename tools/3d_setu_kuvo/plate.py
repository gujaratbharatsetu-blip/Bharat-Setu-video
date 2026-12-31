import base64,threading,http.server,functools
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
def serve(d):
    sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=d));threading.Thread(target=sv.serve_forever,daemon=True).start();return sv.server_port
h=open('/home/claude/voice-sample/tools/3d_setu_bus/plate.html').read().replace("height:730px","height:685px")
for x,y in (('0 -955px/1080px','0 -640px/1080px'),('pub/logo_toli.png','pub/logo_orig.png'),('.l{top:26px;left:300px;width:480px}','.l{top:36px;left:362px;width:356px}'),('>બિલ પાસ, બસ સ્ટેન્ડ<','>સૂકો કૂવો<'),('>ગાયબ!<','>રાતે ભરાય?<'),('ગામમાં બન્યું નવું બસ સ્ટેન્ડ','20 વરસથી કૂવો કોરોધાકોડ'),('જીવાબાપા પહોંચ્યા, તો ઊભી ભેંસ','રાતે 2 વાગ્યે અડધો ભરેલો'),('તો બસ સ્ટેન્ડ ગયું ક્યાં?','તો પાણી આવે છે ક્યાંથી?'),('<b>3D સેતુ</b><span>જુઓ 3D એનિમેશનમાં, સહેલી ભાષામાં</span>','<b>ભાગ 1</b><span>સસ્પેન્સ વાર્તા: રાતે ભરાતો કૂવો</span>')):
    assert x in h,x; h=h.replace(x,y)
open('plate.html','w').write(h)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--ignore-gpu-blocklist']);g=b.new_page()
    g.goto(f'http://127.0.0.1:{serve("pub")}/index.html?w=1080');g.wait_for_function('window.ready',timeout=240000)
    open('scene.jpg','wb').write(base64.b64decode(g.evaluate('()=>cover()')[23:]))
    q=b.new_page(viewport={'width':1080,'height':1920});q.goto(f'http://127.0.0.1:{serve(".")}/plate.html');q.evaluate('document.fonts.ready');q.wait_for_timeout(700)
    q.screenshot(path='../4_WhatsApp_Plate_Kuvo_Bhag1.jpg',type='jpeg',quality=93);b.close()
