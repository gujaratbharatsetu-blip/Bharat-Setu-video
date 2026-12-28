import sys,json,base64,asyncio,threading,http.server,functools
from playwright.sync_api import sync_playwright
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/studio/app');H.log_message=lambda *a:None
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory='/home/claude/studio/app',**k)
    def log_message(s,*a): pass
def serve():
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=s.serve_forever,daemon=True).start();return s.server_port
def shots(js):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        g=b.new_page();g.on('console',lambda m:print('C',m.text[:300]));g.on('pageerror',lambda e:print('E',str(e)[:600]))
        g.goto(f'http://127.0.0.1:{serve()}/t.html');g.wait_for_function('window.ok',timeout=60000)
        for n,pr,t,w,h in js:
            d=g.evaluate('([p,t,w,h])=>shot(p,t,w,h)',[pr,t,w,h]);open(f'/tmp/{n}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
        b.close()
if __name__=='__main__':
    def S(cast,line,set='angan',light='savar'): return {'scenes':[{'set':set,'light':light,'cast':cast,'lines':[line]}]}
    A=[{'id':i,'x':(k-2)*.95} for k,i in enumerate(['bapa','tiku','chako','manju','file'])]
    B=[{'id':i,'x':(k-2)*.95} for k,i in enumerate(['ramesh','savita','camera','lalo','jamadar'])]
    C=[{'id':'ramesh','x':-.45},{'id':'savita','x':.45}]
    shots([('s1',S(A,{'who':'bapa','cam':'wide','mood':'khush','dur':3}),1.5,1280,720),('s2',S(B,{'who':'savita','cam':'wide','mood':'khush','dur':3},'kacheri'),1.5,1280,720),
     ('s3',S(A,{'who':'bapa','cam':'close','mood':'khush','dur':3,'text':'કેમ છો'}),1.0,1280,720),('s4',S(C,{'who':'savita','cam':'close','mood':'rade','dur':4},'nishal','sanj'),2,1280,720),
     ('s5',S(A,{'who':'tiku','cam':'close','mood':'hase','dur':3}),1.0,1280,720),('s6',S(C,{'who':'ramesh','cam':'two','mood':'udas','dur':4,'card':'₹1,10,000\nદીકરીના હકના'},'osri','sanj'),2,1280,720)])
