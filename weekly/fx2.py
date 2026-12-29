import os,sys
os.environ.update(SLOT_OUT='/home/claude/week/lv/',SFX='/home/claude/pub/tv/sfx.wav',PUB='/home/claude/pub',REPO='/home/claude/repo/');sys.path.insert(0,'/home/claude/pub/tv')
import auto;auto.NEW=False;X='t_O8czfHQ_L4s'
auto.git('fetch','-q','origin','live-bulletin');auto.git('reset','-q','--hard','origin/live-bulletin')
st=[s for s in auto.load() if s['k']!=X];U={}
for k in ('t_A3_hDTPgY8U','t__5of_oPPu1I'):
    i=[x['k'] for x in st].index(k);n,tk=auto.draw(st,i);U[k]=dict(nx=n,tk=tk,top=st[i]['top'],no=st[i]['no'])
def ch(z):
    z=[q for q in z if q['k']!=X]
    for q in z:q.update(U.get(q['k'],{}))
    return z
print(auto.save(ch,list(U),'The wrong footage leaves the live'),U)
