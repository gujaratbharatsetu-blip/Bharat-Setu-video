import base64,threading,functools,http.server
from playwright.sync_api import sync_playwright
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='pub');H.log_message=lambda *a:None
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=b.new_page()
    g.goto(f'http://127.0.0.1:{sv.server_port}/index.html?w=1080');g.wait_for_function('window.ready',timeout=240000)
    open('out/Cover.jpg','wb').write(base64.b64decode(g.evaluate('window.cover()').split(',')[1]))
