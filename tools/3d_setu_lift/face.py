import base64,threading,http.server,functools
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='pub'));threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--ignore-gpu-blocklist']);g=b.new_page();g.on('pageerror',lambda e:print(e));g.goto(f'http://127.0.0.1:{sv.server_port}/index.html?w=1080');g.wait_for_function('window.ready',timeout=240000)
    [open(f'face/f{i}.jpg','wb').write(base64.b64decode(g.evaluate('a=>face(a[0],a[1])',a)[23:])) for i,a in enumerate([[['tH0','bH0'],['tB0','bB0']],[['tH1','bH1'],['tB0','bB0']],[['tH2','bH0'],['tB0','bB0']]])];b.close()
