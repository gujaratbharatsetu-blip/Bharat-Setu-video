import sys,json;sys.path.insert(0,'/tmp')
from cd import *
UA='Mozilla/5.0 (Linux; Android 14; SM-A155F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36'
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True,user_agent=UA);log=[]
    def rt(r):
        q=json.loads(r.request.post_data or '{}');log.append(q);a=q.get('a')
        o={'otp':{'ok':0,'e':'ref'} if q.get('rf')=='BS999' else {'ok':1,'r':'R'},'ok':{'ok':1,'t':'tok.x','n':'નમૂનો','rf':1}}.get(a,{'ok':1})
        r.fulfill(body=json.dumps(o),headers={'access-control-allow-origin':'*'},content_type='application/json')
    c.route('**/script.google.com/**',rt)
    # admin
    H=open('/home/claude/admin/index.html','rb').read();c2=b.new_context(viewport={'width':390,'height':1500},device_scale_factor=2);N=int(__import__('time').time()*1000)
    T=[{'id':'BS101','n':'નમૂનો રમેશ','m':'9100000001','d':'','on':1,'t':6,'mo':{'12-2026':{'l':62,'k':38,'z':5,'w':11,'x':6,'n':2}}},{'id':'BS102','n':'નમૂનો મહેશ','m':'9100000002','d':'','on':1,'t':2,'mo':{'12-2026':{'l':20,'k':12,'w':4,'x':3,'d':1},'11-2026':{'l':3,'k':1,'z':2}}}]
    def ra(r):
        u=r.request.url
        if u.endswith('/admin/'):return r.fulfill(body=H,content_type='text/html; charset=utf-8')
        if '/malik/app.js' in u:return r.fulfill(body=open('/home/claude/web/pub/website/malik/app.js','rb').read(),content_type='text/javascript; charset=utf-8')
        if u.endswith('.woff2'):return r.fulfill(body=open('/home/claude/web/pub/website/'+u.split('/')[-1],'rb').read(),headers={'access-control-allow-origin':'*'})
        if 'script.google' in u:
            q=json.loads(r.request.post_data);J={'ok':1,'web':None,'msgs':[],'people':6,'newp':1,'likes':3,'newl':0,'st':{'k':3,'z':1,'o':1,'n':1},'list':[{'n':'નમૂનો '+w,'m':'920000000%d'%i,'d':'26-12-2026 10:00','c':i,'b':i%2,'s':s,'z':0 if s=='n' else N-i*36e5} for i,(s,w) in enumerate([('k','રમેશ'),('o','મહેશ'),('z','કિરણ'),('n','સુરેશ')])],'top':[],'sms':2,'rf':T}
            if q['a']=='refd':J={'ok':1,'r':[{'d':'25-12-2026 10:00','n':'નમૂનો '+str(i),'m':'920000000%d'%i,'s':s,'h':N,'z':N-i*36e5 if s!='n' else 0,'c':i} for i,s in enumerate('kwxznd')]}
            if q['a']=='refotp':J={'ok':1,'r':'Z'}
            if q['a']=='refadd' and q['c']=='1111':J={'ok':0,'e':'code'}
            elif q['a']=='refadd':T.append({'id':'BS103','n':q['n'],'m':'9100000003','on':1,'t':0,'mo':{}});J={'ok':1,'id':'BS103','rf':T}
            if q['a']=='refon':T[1]['on']=q['on'];J={'ok':1,'rf':T}
            return r.fulfill(body=json.dumps(J),headers={'access-control-allow-origin':'*'},content_type='application/json')
        r.abort()
    c2.route('**/*',ra);a=c2.new_page();a.on('pageerror',lambda e:print('ERR',e));a.add_init_script('localStorage.bsadm2=JSON.stringify({t:1,n:1})');a.goto('https://gujaratbharatsetu-blip.github.io/admin/');a.wait_for_timeout(1200);a.locator('text=નામ જુઓ').first.click();a.wait_for_timeout(500);a.locator('#rf').screenshot(path='/tmp/r3.png')
    a.click('summary');a.fill('#rf details input >> nth=0','નવો માણસ');a.fill('#rf details input >> nth=1','9100000003');a.click('#rf details .b');a.wait_for_timeout(500);print(a.inner_text('#rf .lm'));a.locator('#rf').screenshot(path='/tmp/r5.png');a.evaluate("document.activeElement.blur();document.dispatchEvent(new Event('visibilitychange',{bubbles:true}))");a.wait_for_timeout(700);print('kept after coming back',a.locator('#rf details label').nth(2).is_visible());a.fill('#rf details input >> nth=2','1111');a.click('#rf details .b');a.wait_for_timeout(400);print(a.inner_text('#rf .lm'));a.fill('#rf details input >> nth=2','2222');a.click('#rf details .b');a.wait_for_timeout(500);print(a.inner_text('#rf .lm'));a.locator('#rf >> text=ID બંધ કરો').nth(1).click();a.wait_for_timeout(300);print(a.inner_text('#rf .lm'));a.select_option('#rf select','all');print(a.inner_text('#rf .g').replace('\n',' '),'wide',a.evaluate("document.documentElement.scrollWidth-innerWidth"));a.screenshot(path='/tmp/r4.png',full_page=True)
    print(a.evaluate("decodeURIComponent(document.querySelector('#rf a.un').href)"))

    a.reload();a.wait_for_timeout(1500);x=a.locator('section',has=a.locator('h2',has_text='કોણે લૉગિન')).last;x.screenshot(path='/tmp/o1.png');print('WIDE',a.evaluate('document.documentElement.scrollWidth-innerWidth'),'names kept',a.evaluate("localStorage.bsadmc.includes('9200000')"))
