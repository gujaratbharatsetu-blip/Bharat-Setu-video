src=open('/tmp/tn.py').read().split("    S=\"if(")[0]
src=src.replace("    def go(","    c.clock.install()\n    def go(").replace("g.wait_for_timeout(900)","c.clock.run_for(900);g.wait_for_timeout(500)")
src+='''
    g=go('ok',5,"localStorage.bsadm2='{\\"t\\":\\"x\\",\\"n\\":\\"x\\"}'")
    M['n']=9;c.clock.run_for(125000);g.wait_for_timeout(600);print('after 2 min',g.inner_text('#m')[:10].split())
    M['n']=11;g.evaluate('scrollTo(0,600)');c.clock.run_for(125000);g.wait_for_timeout(600);print('scrolled',g.inner_text('#m')[:10].split())
'''
exec(src)
