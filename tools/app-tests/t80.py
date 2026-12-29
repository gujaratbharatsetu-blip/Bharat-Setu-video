s=open('/home/claude/guide/top.py').read().split("U='http")[0];exec(s)
U='http://127.0.0.1:8131/'
INIT="""{let sub=null;window.P=%s;Object.defineProperty(Notification,'permission',{get:()=>P});const S={endpoint:'https://fcm.googleapis.com/fcm/send/abc:123',toJSON(){return{endpoint:S.endpoint,keys:{p256dh:'B'.repeat(87),auth:'a'.repeat(22)}}},async unsubscribe(){sub=null}};PushManager.prototype.getSubscription=async()=>sub;PushManager.prototype.subscribe=async o=>{if(o.applicationServerKey.length!==65)throw 1;return sub=S};Notification.requestPermission=async()=>P==='default'?(P='granted'):P;window.N=[];ServiceWorkerRegistration.prototype.showNotification=function(t,o){N.push(t)}}"""
with sync_playwright() as p:
    b=p.chromium.launch()
    def pg(app,perm="'default'",hash='',size=(360,760)):
        c=b.new_context(viewport={'width':size[0],'height':size[1]},has_touch=True,is_mobile=True,device_scale_factor=2);g=c.new_page();g.on('pageerror',lambda e:print('ERR',e));g.log=[]
        def rt(r):
            u=r.request.url
            if '127.0.0.1' in u:return r.continue_()
            if 'firestore' in u:g.log.append(r.request.method);return r.fulfill(status=200,body='{}',headers={'access-control-allow-origin':'*'})
            r.abort()
        c.route('**/*',rt);g.add_init_script(INIT%perm)
        if app:g.add_init_script("const m0=matchMedia;window.matchMedia=q=>q.includes('standalone')?{matches:true,addEventListener(){}}:m0.call(window,q)")
        g.goto(U+hash);g.wait_for_timeout(900);return g
    q=lambda g:('ask',g.locator('#ns').count(),'greet',g.locator('#op').count(),g.log,g.evaluate('N'))

    st=lambda g:{'ask':g.locator('#ns').count(),'dn':g.locator('#ns.nsoff').count(),'red':g.locator('#ns .b:visible').count(),'later':g.locator('#ns .no:visible').count(),'news':g.locator('main .v').count()}
    g=pg(1,"'denied'");g.wait_for_timeout(1800);print('denied',st(g));g.screenshot(path='/tmp/n1.png')
    g.tap('#ns .no');g.wait_for_timeout(1500);print('after later',st(g));g.evaluate("document.dispatchEvent(new Event('visibilitychange'));dispatchEvent(new Event('visibilitychange'))");g.wait_for_timeout(2500);print('back to app',st(g))
    g.reload();g.wait_for_timeout(3000);print('reopen',st(g));g.screenshot(path='/tmp/n3.png')
    g.evaluate("localStorage.bsz3=1");g.reload();g.wait_for_timeout(3000);print('week later',st(g))
    g=pg(1);g.evaluate("0");g.wait_for_timeout(2500);print('fresh, allowed by phone question',st(g),g.log)
    INIT=INIT.replace("P==='default'?(P='granted'):P","P");g=pg(1);g.wait_for_timeout(2500);print('question dismissed',st(g));g.screenshot(path='/tmp/n2.png');g.tap('#ns .no');g.wait_for_timeout(1500);print(' later',st(g))
    g=pg(1,"'default'");g.evaluate("Notification.requestPermission=async()=>(P='denied');0");g.wait_for_timeout(600);
    g.wait_for_timeout(2000);print('refused now',st(g))
    g=pg(1,"'granted'");g.evaluate("localStorage.bsal=1");g.evaluate("sessionStorage.x=1");print('granted',st(g))
    g=pg(1,"'denied'");g.evaluate("localStorage.bsal=1");g.reload();g.wait_for_timeout(6500);print('was on, now off',st(g));g.tap('#ns .no');g.wait_for_timeout(800);print(' later',st(g))
    g=pg(0,"'denied'");g.wait_for_timeout(1000);print('browser denied',st(g));g=pg(1,"'denied'",hash='?store=1');g.wait_for_timeout(1500);print('store denied',st(g))
    from PIL import Image as I
    x=I.new('RGB',(2200,1520),'grey')
    for k in (1,2,3):x.paste(I.open(f'/tmp/n{k}.png').convert('RGB'),((k-1)*740,0))
    x.resize((1100,760)).save('/tmp/n.png')
