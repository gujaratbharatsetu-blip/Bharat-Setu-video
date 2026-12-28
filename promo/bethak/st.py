import sys,base64,json,time,os,threading,http.server
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory='/home/claude/promo',**k)
    def log_message(s,*a): pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=s.serve_forever,daemon=True).start()
J=json.load(open('/tmp/jobs.json'))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page();g.on('pageerror',lambda e:print('E',str(e)[:500]));g.on('console',lambda m:m.type=='error' and '404' not in m.text and print('C',m.text[:300]))
    g.goto(f'http://127.0.0.1:{s.server_port}/st.html');g.wait_for_function('window.ok',timeout=90000);t0=time.time()
    for i,(n,P,A,o) in enumerate(J):
        open(n,'wb').write(base64.b64decode(g.evaluate('([p,a,o])=>shot(p,a,o)',[P,A,o]).split(',')[1]))
        if i%50==0: print(i,len(J),round(time.time()-t0,1),flush=True)
    b.close();print('OK')
