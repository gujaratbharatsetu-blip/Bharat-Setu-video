import sys,json;sys.path.insert(0,'/tmp')
from cd import *
UA='Mozilla/5.0 (Linux; Android 14; SM-A155F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36'
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True,user_agent=UA);log=[]
    F={'fail':1}
    def rt(r):
        q=json.loads(r.request.post_data or '{}');log.append(q);a=q.get('a')
        o={'otp':{'ok':1,'r':'R'},'ok':{'ok':1,'t':'tok','n':'નમૂનો'},'gam':{'ok':1,'s':35,'gv':None,'gd':{'n':6,'s':46}}}.get(a,{'ok':1})
        if a=='gam' and F['fail']: F['fail']=0;return r.abort()
        r.fulfill(body=json.dumps(o),headers={'access-control-allow-origin':'*'},content_type='application/json')
    c.route('**/script.google.com/**',rt)
    g=c.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto(B+'?gam=1#gam');g.wait_for_timeout(3500);print('wall',g.locator('#ns').count())
    g.fill('#g-v','ડુંગર');g.select_option('#g-d','અમરેલી');g.select_option('#g-t','રાજુલા')
    for k,n in zip(['li','pa','ra','ga','da','sh','bu'],[1,2,2,1,3,1,0]): g.locator(f'#g-{k} .vgo button').nth(n).click()
    g.locator('#g-m .vgo button').nth(3).click();g.fill('#g-x','પુલ અધૂરો છે');g.click('.vrf .b.big');g.wait_for_timeout(500);g.screenshot(path='/tmp/g1.png')
    g.fill('[name=name]','નમૂનો');g.fill('[name=tel]','9000000001');g.click('#ld .b');g.wait_for_timeout(400);g.fill('[name=code]','1234');g.click('#ld .b');g.wait_for_timeout(1200)
    print('after fail:',g.inner_text('.vrf .er'),'|',g.input_value('#g-x'));g.click('.vrf .b.big');g.wait_for_timeout(1200);print(g.inner_text('.vra'),log[-1] if log[-1].get('a')=='gam' else log)
    g.evaluate("document.querySelector('#bar').style.display='none'");g.screenshot(path='/tmp/g2.png',full_page=True)
    g.goto(B+'?gam=1#seva');g.wait_for_timeout(2500);g.screenshot(path='/tmp/g3.png');g.goto(B+'?gam=1#home');g.wait_for_timeout(3000);g.evaluate("[...document.querySelectorAll('.nb')].pop().scrollIntoView();scrollBy(0,-150)");g.wait_for_timeout(300);g.screenshot(path='/tmp/g4.png')
    # admin
    H=open('/home/claude/admin/index.html','rb').read();c2=b.new_context(viewport={'width':390,'height':1500},device_scale_factor=2)
    row=lambda i,v,s,x:['28-12-2026 05:3%d'%i,'નમૂનો %d'%i,'900000000%d'%i,v,'રાજુલા' if i<4 else 'જેતપુર','અમરેલી' if i<4 else 'રાજકોટ','5','0','0','-','0','5','10','3',str(s),x]
    J={'ok':1,'web':None,'msgs':[],'people':6,'newp':1,'likes':3,'newl':0,'list':[],'top':[],'sms':2,'gam':{'n':5,'today':5,'r':[row(1,'ગામ 1',35,'પુલ અધૂરો છે'),row(2,'ગામ 2',60,''),row(3,'ગામ 1',20,'પાણી 15 દિવસે આવે છે'),row(4,'ગામ 3',80,''),row(5,'ગામ 4',45,'')]}}
    def ra(r):
        u=r.request.url
        if u.endswith('/admin/'):return r.fulfill(body=H,content_type='text/html; charset=utf-8')
        if '/malik/app.js' in u:return r.fulfill(body=open('/home/claude/web/pub/website/malik/app.js','rb').read(),content_type='text/javascript; charset=utf-8')
        if u.endswith('.woff2'):return r.fulfill(body=open('/home/claude/web/pub/website/'+u.split('/')[-1],'rb').read(),headers={'access-control-allow-origin':'*'})
        if 'script.google' in u:return r.fulfill(body=json.dumps(J),headers={'access-control-allow-origin':'*'},content_type='application/json')
        r.abort()
    c2.route('**/*',ra);a=c2.new_page();a.on('pageerror',lambda e:print('ERR',e));a.add_init_script('localStorage.bsadm2=JSON.stringify({t:1,n:1})');a.goto('https://gujaratbharatsetu-blip.github.io/admin/');a.wait_for_timeout(1200);a.select_option('section select >> nth=0','અમરેલી');a.wait_for_timeout(200);a.screenshot(path='/tmp/g5.png');print('admin wide',a.evaluate("document.documentElement.scrollWidth-innerWidth"),'names in phone store',a.evaluate("localStorage.bsadmc.includes('90000')"))
