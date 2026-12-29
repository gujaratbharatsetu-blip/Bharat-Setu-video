import json
s=open('/tmp/tm.py').read().split("    for ww in")[0]
exec(s+'''
    g=c.new_page();g.on('pageerror',lambda e:print('ERR',e))
    def rt(r):
        u=r.request.url;J=lambda b:r.fulfill(body=json.dumps(b),headers={'access-control-allow-origin':'*'},content_type='application/json')
        if u.endswith('/admin/'):return r.fulfill(body=H,content_type='text/html; charset=utf-8')
        if '/malik/app.js' in u:return r.fulfill(body=open('/home/claude/web/pub/website/malik/app.js','rb').read(),content_type='text/javascript; charset=utf-8')
        if u.endswith('.woff2'):return r.fulfill(body=open('/home/claude/web/pub/website/'+u.split('/')[-1],'rb').read(),headers={'access-control-allow-origin':'*'})
        if '/poll/m-' in u:return J({'fields':{'n':{'integerValue':'3'}}})
        if 'script.google' in u:
            if '"got"' in (r.request.post_data or ''):return J({'ok':1,'yes':[{'n':'પહેલો','m':'9000000001'}],'no':[{'n':'બીજો','m':'9000000002','off':1},{'n':'ત્રીજો','m':'9000000003','off':0}],'late':2,'more':1})
            return J({'ok':1,'web':w,'msgs':[{'id':'0123456789abcdef','h':'નમૂનો','b':'સંદેશ','d':'26-12-2026 01:30','s':1}],'people':5,'newp':1,'likes':3,'newl':0,'list':[],'top':[],'sms':2})
        r.abort()
    g.route('**/*',rt);g.add_init_script('localStorage.bsadm2=JSON.stringify({t:1,n:1})');g.goto('https://gujaratbharatsetu-blip.github.io/admin/');g.wait_for_timeout(1200);g.click('text=કોને મળ્યો?');g.wait_for_timeout(500);g.locator('#ms').screenshot(path='/tmp/g.png')
''')
