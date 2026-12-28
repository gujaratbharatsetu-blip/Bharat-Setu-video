import sys,subprocess,time,json
from playwright.sync_api import sync_playwright
import threading,http.server
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory='/home/claude/promo',**k)
    def log_message(s,*a): pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=s.serve_forever,daemon=True).start()
F=25
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':1920,'height':1080});g.on('pageerror',lambda e:print('E',str(e)[:400]))
    g.goto(f'http://127.0.0.1:{s.server_port}/v.html');g.evaluate('rdy');T=g.evaluate('T')
    if sys.argv[1]=='s':
        for i,t in enumerate(map(float,sys.argv[2:])): g.evaluate('async t=>{draw(t);await Promise.all([...document.querySelectorAll(".st")].filter(i=>i.src&&i.offsetParent).map(i=>i.decode()))}',t);g.screenshot(path=f'/tmp/q{i:02}.jpg',type='jpeg',quality=88)
    else:
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r',str(F),'-i','-','-i','mix.wav','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart','out_tmp.mp4'],stdin=subprocess.PIPE)
        N=int(T['END']*F);t0=time.time()
        for i in range(N):
            g.evaluate('async t=>{draw(t);await Promise.all([...document.querySelectorAll(".st")].filter(i=>i.src&&i.offsetParent).map(i=>i.decode()))}',i/F);ff.stdin.write(g.screenshot(type='jpeg',quality=92))
            if i%250==0: print(i,N,round(time.time()-t0),flush=True)
        ff.stdin.close();ff.wait();print('DONE',flush=True)
    b.close()
