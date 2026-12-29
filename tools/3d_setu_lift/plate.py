import base64,threading,http.server,functools
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
def serve(d):
    sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=d));threading.Thread(target=sv.serve_forever,daemon=True).start();return sv.server_port
pw=sync_playwright().start();b=pw.chromium.launch(args=['--ignore-gpu-blocklist']);g=b.new_page()
g.goto(f'http://127.0.0.1:{serve("/home/claude/w/lift/pub")}/index.html?w=1080');g.wait_for_function('window.ready',timeout=240000)
d=g.evaluate("""()=>{const di=CanvasRenderingContext2D.prototype.drawImage;let n=0;CanvasRenderingContext2D.prototype.drawImage=function(im,...a){if(im instanceof ImageBitmap)return;return di.call(this,im,...a)};const r=face(['tH1','bH1'],['tB1','bB1']);CanvasRenderingContext2D.prototype.drawImage=di;return r}""")
open('/home/claude/w/out/scene_lift.jpg','wb').write(base64.b64decode(d[23:]))
s=open('/home/claude/w/plate.py').read();h=s[s.index("h=f'''")+6:];h=h[:h.index("'''")].replace('{{','{').replace('}}','}')
for x,y in (('w/out/scene.jpg) 0 -650px/1080px','w/out/scene_lift.jpg) 0 -590px/1080px'),('ઓખા - બેટ દ્વારકા','દસમો માળ'),('500 મીટર, થાંભલો નહીં!','લિફ્ટનો તાર તૂટે તો?'),('તો પડતો કેમ નથી?','લિફ્ટ પડે કે નહીં?'),('દરિયાની વચ્ચે 500 મીટરનો ગાળો','લિફ્ટમાં 4થી 8 તાર હોય છે'),('એક થાંભલો 130 મીટર ઊંચો','અટકે તો કૂદશો નહીં, અંદર જ રહો'),('તમારા ગામના નાળા પર પુલ ક્યારે?','તમારી લિફ્ટ છેલ્લે ક્યારે ચેક થઈ?')):
    assert x in h,x;h=h.replace(x,y)
open('/home/claude/plate.html','w').write(h)
p=b.new_page(viewport={'width':1080,'height':1920});p.goto(f'http://127.0.0.1:{serve("/home/claude")}/plate.html');p.evaluate('document.fonts.ready');p.wait_for_timeout(700)
print(p.evaluate("[...document.querySelectorAll('.h,li,.r')].map(e=>{const r=document.createRange();r.selectNodeContents(e);return Math.round(r.getBoundingClientRect().width)})"))
p.screenshot(path='/home/claude/w/out/4_WhatsApp_Plate_Lift.jpg',type='jpeg',quality=93);b.close();pw.stop()
