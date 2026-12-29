import sys;sys.path.insert(0,'/tmp')
from cd import *
UC='Mozilla/5.0 (Linux; Android 14; SM-A155F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36'
UI=UC.replace('SM-A155F','SM-A155F; wv')+' Instagram 300.0';IP='Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 Version/18.0 Mobile/15E148 Safari/604.1'
T="document.getElementById('m').innerText.replace(/\\n+/g,' / ').slice(0,230)"
EV="(()=>{const e=new Event('beforeinstallprompt',{cancelable:true});e.prompt=()=>{window.PR=1};e.userChoice=Promise.resolve({outcome:'%s'});dispatchEvent(e)})()"
with sync_playwright() as p:
    b=p.chromium.launch()
    def pg(u,path='',alone=0):
        c=b.new_context(viewport={'width':360,'height':760},device_scale_factor=2,is_mobile=True,has_touch=True,service_workers='block',user_agent=u);g=c.new_page();g.on('pageerror',lambda e:print('ERR',e))
        if alone:g.add_init_script("const mm=window.matchMedia.bind(window);window.matchMedia=q=>/standalone/.test(q)?{matches:true,addListener(){},addEventListener(){}}:mm(q)")
        g.goto(B+path);g.wait_for_timeout(1800);return g
    g=pg(UC);print('1',g.evaluate('location.hash'),g.evaluate(T));g.screenshot(path='/tmp/k1.png')
    g.click('.ap .big');g.wait_for_timeout(1500);print('2',g.evaluate(T));g.screenshot(path='/tmp/k2.png')
    g.evaluate(EV%'accepted');g.wait_for_timeout(300);print('3',g.evaluate(T));g.screenshot(path='/tmp/k3.png');g.click('.ap .big');g.wait_for_timeout(300);print('4',g.evaluate('window.PR'),g.evaluate(T));g.screenshot(path='/tmp/k4.png')
    g=pg(UC);
    for h in ('home','videos','district','3d','vote','send','join','r-rasid','podcast','card','seva'):
        g.evaluate(f"location.hash='{h}'");g.wait_for_timeout(350);print(h,g.evaluate("document.body.className.includes('gt')"),end=' ')
    print();g.evaluate("location.hash='home'");g.wait_for_timeout(300);g.click('.ap .big');g.wait_for_timeout(35500);print('5 no offer',g.evaluate(T));g.wait_for_timeout(2500);print(g.evaluate(T));g.screenshot(path='/tmp/k5.png');g.click('.ap .more');g.wait_for_timeout(500);print('6 bypass',g.evaluate("document.body.className"),g.locator('#m a.v').count())
    for n,u,pa,al in(('insta',UI,'',0),('iphone',IP,'',0),('notif',UC,'?n=1',0),('ref',UC,'?ref=BS101',0),('installed',UC,'',1)):
        g=pg(u,pa,al);print(n,g.evaluate("document.body.className.includes('gt')"),g.evaluate(T)[:150]);g.screenshot(path=f'/tmp/k_{n}.png')
    c=b.new_context(viewport={'width':1300,'height':800});g=c.new_page();g.goto(B);g.wait_for_timeout(1500);print('pc',g.evaluate("document.body.className"),g.locator('#m a.v').count())
