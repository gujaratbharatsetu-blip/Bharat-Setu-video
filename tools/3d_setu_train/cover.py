import base64,threading,http.server,functools,sys
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='pub'));threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--ignore-gpu-blocklist']);g=b.new_page();g.on('pageerror',lambda e:print(e));g.goto(f'http://127.0.0.1:{sv.server_port}/index.html?w=1080');g.wait_for_function('window.ready',timeout=240000)
    open('cover.jpg','wb').write(base64.b64decode(g.evaluate('()=>cover()')[23:]));window=0;g.evaluate('()=>{window.CVR=1}');open('scene.jpg','wb').write(base64.b64decode(g.evaluate('()=>{window.clean=1;return frame(29.2)}')[23:]));b.close()
