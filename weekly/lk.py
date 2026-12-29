exec(open('/home/claude/week/lt.py').read().split("tv4.ticker4")[0])
q=[(x['pl'],x['a'],x['b'],x['rep']) for x in st if 'ઘોડા' not in x['pl']][:2]
for k in(1,2,3,4):
    tv4.ticker4([(x['pl'],x['a'],x['b']) for x in st],k)
    tv4.story(f'k{k}','/home/claude/week/src/ig.mp4',14,67,'મોટા સમાચાર','IGની ઓચિંતી એન્ટ્રી!','જામનગર પોલીસમાં દોડધામ',q,('rajak','narsinh','kishor','rasid')[k-1],'/home/claude/pub/tv/'+st[0]['pip'],test=5,gaps=(0,75),day='26 ડિસેમ્બર',pl='જામનગર',no=(3 if k==1 else None),k=k)
