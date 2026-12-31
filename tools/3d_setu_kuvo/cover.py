import sys,base64,subprocess,time,threading,http.server,functools,os
from playwright.sync_api import sync_playwright
mode,w=sys.argv[1],sys.argv[2]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='pub'));threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--ignore-gpu-blocklist']);g=b.new_page();err=[]
    g.on('console',lambda m:print('C',m.text[:900],flush=True) if m.type in('error','warning') else None);g.on('pageerror',lambda e:print('E',e,flush=True))
    g.goto(f'http://127.0.0.1:{sv.server_port}/index.html?w={w}');g.wait_for_function('window.ready',timeout=240000)
    open('cover.jpg','wb').write(base64.b64decode(g.evaluate('()=>cover()')[23:]));b.close();sys.exit()
    F=lambda t:base64.b64decode(g.evaluate('t=>frame(t)',t)[23:])
    if mode=='s':
        for t in map(float,sys.argv[3:]):
            a=time.time();d=F(t);open(f'st/{t:05.2f}.jpg','wb').write(d);print(t,round(time.time()-a,2),flush=True)
    else:
        a,e=int(sys.argv[3]),int(sys.argv[4]);o=f'seg/{a:05d}.mp4';tm=o.replace('.mp4','_t.mp4')
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-vf','scale=in_range=pc:out_range=tv:out_color_matrix=bt709','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',tm],stdin=subprocess.PIPE)
        for i in range(a,e): ff.stdin.write(F(i/30))
        ff.stdin.close();assert ff.wait()==0;os.rename(tm,o)
    b.close()
