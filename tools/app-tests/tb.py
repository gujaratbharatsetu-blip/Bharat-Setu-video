src=open('/tmp/tk.py').read().split("src+='''")[0].replace("exec(src)","")
exec(src)
src+='''
    g=go('ok',5,"localStorage.bsadm2='{\\"t\\":\\"x\\",\\"n\\":\\"x\\"}'")
    H1="Object.defineProperty(document,'hidden',{configurable:true,get:()=>%s})"
    g.evaluate(H1%'true');M['n']=9;c.clock.run_for(125000);g.wait_for_timeout(600);print('background',g.inner_text('#m')[:10].split())
    M['n']=12;g.evaluate((H1%'false')+";document.dispatchEvent(new Event('visibilitychange',{bubbles:true}))");g.wait_for_timeout(600);print('back at once',g.inner_text('#m')[:10].split())
    M['mode']='down';c.clock.run_for(125000);g.wait_for_timeout(500);print(g.inner_text('#s'))
    M.update(mode='ok',n=14);g.evaluate("dispatchEvent(new Event('online'))");g.wait_for_timeout(600);print('online again',g.inner_text('#m')[:10].split())
    g.evaluate('scrollTo(0,600)');M['n']=20;c.clock.run_for(125000);g.wait_for_timeout(600);print('reading, unchanged',g.inner_text('#m')[:10].split())
'''
exec(src)
