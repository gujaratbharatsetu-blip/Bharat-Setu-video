# python3 r3.py s <shot> t t t  (stills)   |  python3 r3.py v <shot> <seconds>
import sys,base64,subprocess,threading,http.server,functools,os,time
from playwright.sync_api import sync_playwright
mode,sh=sys.argv[1:3]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='pub'));threading.Thread(target=sv.serve_forever,daemon=True).start()
os.makedirs('st',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--ignore-gpu-blocklist','--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=b.new_page()
    g.on('console',lambda m:print('C',m.text[:600],flush=True) if m.type=='error' else None);g.on('pageerror',lambda e:print('E',e,flush=True))
    g.goto(f'http://127.0.0.1:{sv.server_port}/index.html');g.wait_for_function('window.ready',timeout=120000)
    F=lambda t:base64.b64decode(g.evaluate('([s,t])=>frame(s,t)',[sh,t])[23:])
    if mode=='s':
        for t in map(float,sys.argv[3:]): a=time.time();open(f'st/{sh}_{t:04.1f}.jpg','wb').write(F(t));print(sh,t,round(time.time()-a,2),flush=True)
    else:
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',f't_{sh}.mp4'],stdin=subprocess.PIPE)
        for i in range(int(float(sys.argv[3])*30)): ff.stdin.write(F(i/30))
        ff.stdin.close();assert ff.wait()==0;os.rename(f't_{sh}.mp4',f'{sh}.mp4');print('done',sh)
    b.close()
