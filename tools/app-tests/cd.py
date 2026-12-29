import sys,threading,http.server,functools
from playwright.sync_api import sync_playwright
D='/tmp/tb'
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=D));threading.Thread(target=sv.serve_forever,daemon=True).start();B='http://localhost:%d/'%sv.server_port
if __name__=='__main__':
  with sync_playwright() as p:
    c=p.chromium.launch().new_context(viewport={'width':390,'height':844},device_scale_factor=1,is_mobile=True,has_touch=True,user_agent='Mozilla/5.0 (Linux; Android 14; SM-A155F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36',permissions=[])
    g=c.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto(B+'#card');g.wait_for_timeout(5000)
    print(g.evaluate("[location.hash,document.querySelector('dialog[open]')?.id,!!document.getElementById('ns'),document.querySelector('dialog[open]')?.innerText,document.getElementById('ns')?.innerText]"))
    g.screenshot(path='/tmp/cd1.png')
