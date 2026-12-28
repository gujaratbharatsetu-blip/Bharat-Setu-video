import sys;sys.path.insert(0,'/home/claude/studio')
import shot,base64,subprocess,time
from playwright.sync_api import sync_playwright
mode=sys.argv[1];W,H,F=1280,720,24
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page();g.on('pageerror',lambda e:print('E',str(e)[:500]));g.goto(f'http://127.0.0.1:{shot.serve()}/index.html');g.wait_for_function('window.studio',timeout=120000)
    g.select_option('#eps','hak1');g.wait_for_timeout(3000);n=g.evaluate('studio.tl.len');print('len',n,flush=True)
    J='([t,j])=>{const s=studio.stage;s.draw(studio.tl,t,j);if(j)s.draw(studio.tl,t,j);return s.out.toDataURL("image/jpeg",.93).split(",")[1]}'
    if mode=='still':
        g.evaluate('studio.stage.size(640,360)')
        for k,(t,d) in enumerate(g.evaluate('studio.tl.S.map(s=>[s.t0,s.d])')): open(f'/tmp/h{k:02}.jpg','wb').write(base64.b64decode(g.evaluate(J,[t+d*.55,True])))
    else:
        w=g.evaluate('''async()=>{const m=await import('./stage.js'),b=await m.mixdown(studio.tl),n=b.length,o=new Int16Array(n*2);for(let c=0;c<2;c++){const a=b.getChannelData(c);for(let i=0;i<n;i++)o[2*i+c]=Math.max(-1,Math.min(1,a[i]))*32767}const f=new Blob([o]);return new Promise(r=>{const R=new FileReader;R.onload=()=>r(R.result.split(',')[1]);R.readAsDataURL(f)})}''');open('/tmp/hak.pcm','wb').write(base64.b64decode(w))
        g.evaluate(f'studio.stage.size({W},{H});studio.stage.sun.shadow.mapSize.set(1536,1536)')
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r',str(F),'-i','-','-f','s16le','-ar','48000','-ac','2','-i','/tmp/hak.pcm','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-af','loudnorm=I=-20:TP=-2','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart','/tmp/hak_tmp.mp4'],stdin=subprocess.PIPE)
        N=int(n*F);t0=time.time()
        for i in range(N):
            ff.stdin.write(base64.b64decode(g.evaluate(J,[i/F,i==0])))
            if i%200==0: print(i,N,round(time.time()-t0),flush=True)
        ff.stdin.close();ff.wait();print('DONE',flush=True)
    b.close()
