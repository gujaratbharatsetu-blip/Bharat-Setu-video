import base64,sys,threading,functools,http.server,os
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='pub'));threading.Thread(target=sv.serve_forever,daemon=True).start()
os.makedirs('st',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--ignore-gpu-blocklist']);g=b.new_page();g.on('pageerror',lambda e:print('E',e));g.on('console',lambda m:print('C',m.text[:200]) if m.type=='error' else None)
    g.goto(f'http://127.0.0.1:{sv.server_port}/index.html?w=1080');g.wait_for_function('window.ready',timeout=120000)
    for t in sys.argv[1:]:
        open(f'st/{t}.jpg','wb').write(base64.b64decode(g.evaluate(f'frame({t})')[23:]))
    b.close()
