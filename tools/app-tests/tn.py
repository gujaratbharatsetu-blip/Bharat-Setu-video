import json,time
from playwright.sync_api import sync_playwright
w=json.load(open('/tmp/web.json'));H=open('/home/claude/admin/index.html','rb').read()
M={'mode':'ok','n':5}
with sync_playwright() as p:
    c=p.chromium.launch().new_context(viewport={'width':390,'height':900})
    def rt(r):
        u=r.request.url
        if u.endswith('/admin/'):return r.fulfill(body=H,content_type='text/html; charset=utf-8')
        if '/malik/app.js' in u:return r.fulfill(body=open('website/malik/app.js','rb').read(),content_type='text/javascript; charset=utf-8')
        if 'script.google' in u:
            time.sleep(.0)
            if M['mode']=='hang':return
            if M['mode']=='down':return r.abort()
            b={'ok':0,'e':'login'} if M['mode']=='login' else {'ok':1,'web':w,'msgs':[],'people':M['n'],'newp':1,'likes':3,'newl':0,'list':[{'n':'SECRETNAME','m':'9999999999','d':'x','c':1}],'top':[{'id':'a','t':'વિડિયો','c':3,'w':['SECRETNAME']}],'sms':2}
            return r.fulfill(body=json.dumps(b),headers={'access-control-allow-origin':'*'},content_type='application/json')
        r.abort()
    c.route('**/*',rt)
    def go(mode,n=5,pre=None):
        M.update(mode=mode,n=n);g=c.new_page();g.on('pageerror',lambda e:print('ERR',e))
        if pre:g.add_init_script(pre)
        g.goto('https://gujaratbharatsetu-blip.github.io/admin/');g.wait_for_timeout(900)
        t=g.inner_text('#m');print('\n##',mode,'|',g.inner_text('#s'),'|',t[:75].replace('\n',' '),'| list',"SECRETNAME" in t,'| wide',g.evaluate('document.documentElement.scrollWidth-innerWidth'),'| secret in store',g.evaluate("(localStorage.bsadmc||'').includes('SECRET')||(localStorage.bsadmc||'').includes('99999')"));return g
    S="if(!localStorage.bsadm2&&!localStorage.x){localStorage.x=1;localStorage.bsadm2='{\"t\":\"x\",\"n\":\"x\"}'}"
    go('hang',pre=S); go('ok'); g=go('hang'); g.screenshot(path='/tmp/c.png'); go('ok',7); go('down')
    go('hang',pre="{const q=JSON.parse(localStorage.bsadmc);q.at-=864e5;localStorage.bsadmc=JSON.stringify(q)}")
    go('hang',pre="localStorage.bsadmc='{bad'"); go('ok',8)
    g=go('hang');g.evaluate("document.querySelector('#ms textarea').focus()");M['mode']='ok'
    g.evaluate("document.querySelector('#ms textarea').value='abc'")
    g.evaluate("document.getElementById(\"re\").disabled=false;document.getElementById(\"re\").onclick()");g.wait_for_timeout(700);print("focus kept",g.evaluate("[document.activeElement.tagName,document.activeElement.value]"))
    g=go("login");print("form",g.locator("#m>form").count(),"cache",g.evaluate("localStorage.bsadmc"))
