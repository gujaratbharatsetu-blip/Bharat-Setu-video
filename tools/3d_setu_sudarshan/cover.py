import base64,threading,http.server,functools
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='pub'));threading.Thread(target=sv.serve_forever,daemon=True).start()
JS='''async()=>{await frame(13.6);const g=[...document.querySelectorAll('canvas')];const {cv,pts}=window.raw();const o=document.createElement('canvas');o.width=1080;o.height=1920;const c=o.getContext('2d');c.drawImage(cv,0,0,1080,1920);
const gr=c.createLinearGradient(0,0,0,900);gr.addColorStop(0,'rgba(8,20,45,.55)');gr.addColorStop(1,'rgba(8,20,45,0)');c.fillStyle=gr;c.fillRect(0,0,1080,900);
const T=(s,x,y,z,col,sw=.17)=>{c.font=`800 condensed ${z}px An`;c.textAlign='center';c.lineJoin='round';c.shadowColor='rgba(0,0,0,.6)';c.shadowBlur=30;c.shadowOffsetY=10;c.strokeStyle='#101722';c.lineWidth=z*sw;c.strokeText(s,x,y);c.shadowColor='transparent';c.fillStyle=col;c.fillText(s,x,y)};
const L=await createImageBitmap(await(await fetch('logo.png')).blob());c.drawImage(L,770,170,264,202);
T('500 મીટર',540,590,250,'#ffd21f');T('વચ્ચે એક પણ થાંભલો નહીં!',540,742,104,'#fff');
const [a,b]=pts.sort((p,q)=>p[0]-q[0]),y0=1280;c.lineCap='round';for(const[w,col]of[[30,'#fff'],[17,'#e0161f']]){c.strokeStyle=col;c.lineWidth=w;c.beginPath();for(const p of[a,b]){c.moveTo(p[0],p[1]+30);c.lineTo(p[0],y0)}c.moveTo(a[0],y0);c.lineTo(b[0],y0);c.moveTo(a[0]+42,y0-38);c.lineTo(a[0]+6,y0);c.lineTo(a[0]+42,y0+38);c.moveTo(b[0]-42,y0-38);c.lineTo(b[0]-6,y0);c.lineTo(b[0]-42,y0+38);c.stroke()}
c.fillStyle='#e0161f';c.beginPath();c.roundRect(60,1365,960,190,40);c.fill();c.fillStyle='#fff';c.font='800 condensed 138px An';c.fillText('તો પડતો કેમ નથી?',540,1506);
return o.toDataURL('image/jpeg',.94)}'''
with sync_playwright() as p:
    b=p.chromium.launch(args=['--ignore-gpu-blocklist']);g=b.new_page();g.on('pageerror',lambda e:print(e))
    g.goto(f'http://127.0.0.1:{sv.server_port}/index.html?w=1080');g.wait_for_function('window.ready',timeout=240000)
    open('2_YouTube_Short_Cover_Sudarshan_Setu.jpg','wb').write(base64.b64decode(g.evaluate(JS)[23:]));b.close()
