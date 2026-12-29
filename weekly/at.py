import os,sys,time;os.environ.update(SLOT_OUT='/home/claude/week/lv/',SFX='/home/claude/pub/tv/sfx.wav',PUB='/home/claude/pub',REPO='/home/claude/repo/');sys.path.insert(0,'/home/claude/pub/tv')
import auto;auto.NEW=True;st=auto.load();i=[x['k'] for x in st].index('t_vEGAMQZvZRk');t=time.time();print(auto.draw(st,i)[0],st[i]['look'],round(time.time()-t),auto.slots(st))
