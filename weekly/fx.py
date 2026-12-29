import os,sys,time
os.environ.update(SLOT_OUT='/home/claude/week/lv/',SFX='/home/claude/pub/tv/sfx.wav',PUB='/home/claude/pub',REPO='/home/claude/repo/');sys.path.insert(0,'/home/claude/pub/tv')
import auto;auto.NEW=False
for k in ('t_A3_hDTPgY8U','t__5of_oPPu1I','t_O8czfHQ_L4s'):
    auto.git('fetch','-q','origin','live-bulletin');auto.git('reset','-q','--hard','origin/live-bulletin')
    st=auto.load();i=[x['k'] for x in st].index(k);s=st[i];n,tk=auto.draw(st,i)
    def ch(z):
        for q in z:
            if q['k']==k:q.update(nx=n,tk=tk,top=s['top'],no=s['no'])
        return z
    print(k,s['rep'],auto.save(ch,[k],'Reporter shown: '+k),flush=True)
