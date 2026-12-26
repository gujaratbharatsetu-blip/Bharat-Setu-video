import sys,subprocess as sp
from playwright.sync_api import sync_playwright as S
v=sys.argv[1];ts=[float(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 and ',' in sys.argv[2] else None
a,b=(float(sys.argv[2]),float(sys.argv[3])) if not ts else (0,0)
with S() as p:
  br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);g=br.new_page(viewport={'width':1080,'height':1920});g.goto('file:///home/claude/ad/ad.html#'+v);g.evaluate('ready')
  sh=lambda t,**k:(g.evaluate(f"(async()=>{{render({t});await Promise.all([s0,s1].filter(i=>i.src).map(i=>i.decode().catch(()=>0)))}})()"),g.screenshot(type='jpeg',quality=93,**k))[1]
  if ts:
    for i,t in enumerate(ts): sh(t,path=f'st{i:02}.jpg')
  else:
    f=sp.Popen(f'ffmpeg -v error -y -f image2pipe -c:v mjpeg -framerate 30 -i - -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p part_{v}_{a:g}.mp4'.split(),stdin=sp.PIPE)
    for n in range(round(a*30),round(b*30)): f.stdin.write(sh(n/30))
    f.stdin.close();f.wait()
