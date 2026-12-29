import sys,os,json;os.environ['SLOT_OUT']='/home/claude/week/lv/';os.makedirs('/home/claude/week/lv/g',exist_ok=True);os.makedirs('/home/claude/week/lv/s',exist_ok=True)
sys.path.insert(0,'/home/claude/pub/tv')
os.environ['SFX']='/home/claude/pub/tv/sfx.wav'
import tv4
st=json.load(open('/home/claude/pub/tv/stories.json'));st.sort(key=lambda s:s['p'],reverse=True)
for s in st[:6]:print(s['k'],s['pl'],s['a'],'|',s['b'],s['rep'],s['lab'],s['pip'])
tv4.ticker4([(x['pl'],x['a'],x['b']) for x in st])
q=[(x['pl'],x['a'],x['b'],x['rep']) for x in st if x['pl'] and 'ઘોડા' not in x['pl']][:2]
tv4.story('smp','/home/claude/week/src/cub2.mp4',23,133,'મોટા સમાચાર','ચેરમેન કોર્ટમાં!','પણ બચ્ચાં ક્યાં?',q,'rajak','/home/claude/pub/tv/'+st[0]['pip'],test=12,gaps=(0,75),day='26 ડિસેમ્બર',pl='ઘોડાવડી નેસ, ગીર સોમનાથ')
