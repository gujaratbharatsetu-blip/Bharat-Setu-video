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
    g=pg(1);print('app start',q(g));g.screenshot(path='/tmp/o.png');g.tap('#ns .b');g.wait_for_timeout(1200);print('allowed',q(g));g.reload();g.wait_for_timeout(900);print('reopen granted, lost sub',q(g))
    g=pg(1);g.tap('#ns .no');g.wait_for_timeout(500);print('later',q(g));g.wait_for_timeout(5600);print('after greeting',q(g),'news',g.locator('main .v').count(),'box',g.locator('.bl').count());g.reload();g.wait_for_timeout(700);print('same day',q(g))
    g=pg(0);print('browser',q(g));g.tap('#ns .no');g.wait_for_timeout(300);print(' later',q(g))
    print('install page',q(pg(0,hash='#app')));print('granted',q(pg(0,"'granted'")))
    g=pg(1,"'denied'",size=(360,640));print('denied',q(g));g.screenshot(path='/tmp/o1.png')
    g=pg(0);g.evaluate("Notification.requestPermission=async()=>'default';0")
