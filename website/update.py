"""Builds videos.json from the channel's YouTube feeds. Run: python update.py OUT [OLD]"""
import json,re,sys,urllib.error,urllib.parse,urllib.request
from xml.etree import ElementTree as T
CH='UCQ9gFRVoJu6JfyGdiws_lug'
D={ # district: Gujarati and English place names found in titles
'અમરેલી':'અમરેલી રાજુલા જાફરાબાદ સાવરકુંડલા ધારી બાબરા લાઠી લીલીયા બગસરા ખાંભા કુંકાવાવ શિયાળબેટ ટીંબી વઢેરા બાબરકોટ વીજપડી કુંભારીયા ડુંગર_રાજુલા લુણસાપુર મોરંગી છતડીયા કાગવદર Amreli Rajula Jafrabad Savarkundla Dhari Babra Lathi Liliya Bagasara Khambha Shiyalbet Timbi Vadhera Babarkot Vijpadi Kagvadar Chhatadiya',
'રાજકોટ':'રાજકોટ ધોરાજી જેતપુર ઉપલેટા ગોંડલ જસદણ જામકંડોરણા કોટડા_સાંગાણી લોધિકા પડધરી વીંછિયા જેતલસર મેટોડા વીરપુર દેરડી સુલતાનપુર Rajkot Dhoraji Jetpur Upleta Gondal Jasdan Lodhika Paddhari Jetalsar Metoda Virpur',
'ગીર સોમનાથ':'ગીર_સોમનાથ ગીરગઢડા વેરાવળ સોમનાથ કોડીનાર ઉના તાલાલા સૂત્રાપાડા જસાધાર Gir_Somnath Gir_Gadhada Veraval Somnath Kodinar Talala Jasadhar',
'જૂનાગઢ':'જૂનાગઢ જુનાગઢ વિસાવદર કેશોદ માંગરોળ માણાવદર મેંદરડા ભેંસાણ વંથલી Junagadh Visavadar Keshod Manavadar',
'સુરત':'સુરત વેસુ બારડોલી ઓલપાડ કામરેજ Surat Bardoli','અમદાવાદ':'અમદાવાદ ધોળકા સાણંદ વિરમગામ Ahmedabad','ભાવનગર':'ભાવનગર મહુવા પાલીતાણા તળાજા ગારિયાધાર Bhavnagar Mahuva Palitana Talaja',
'જામનગર':'જામનગર ધ્રોલ જામજોધપુર Jamnagar','દેવભૂમિ દ્વારકા':'દ્વારકા ખંભાળિયા ઓખા_બંદર Dwarka','પોરબંદર':'પોરબંદર કુતિયાણા Porbandar','મોરબી':'મોરબી વાંકાનેર ટંકારા હળવદ Morbi','સુરેન્દ્રનગર':'સુરેન્દ્રનગર ચોટીલા લીંબડી Surendranagar','બોટાદ':'બોટાદ ગઢડા Botad','કચ્છ':'કચ્છ ભુજ ગાંધીધામ માંડવી Kutch Bhuj',
'ગાંધીનગર':'ગાંધીનગર Gandhinagar','વડોદરા':'વડોદરા Vadodara','આણંદ':'આણંદ Anand','ખેડા':'ખેડા નડિયાદ Kheda Nadiad','ભરૂચ':'ભરૂચ અંકલેશ્વર Bharuch','મહેસાણા':'મહેસાણા વિસનગર Mehsana','પાટણ':'પાટણ Patan','બનાસકાંઠા':'બનાસકાંઠા પાલનપુર ડીસા Banaskantha','વાવ-થરાદ':'થરાદ Tharad','સાબરકાંઠા':'સાબરકાંઠા હિંમતનગર Sabarkantha','અરવલ્લી':'અરવલ્લી મોડાસા Aravalli','પંચમહાલ':'પંચમહાલ ગોધરા Panchmahal','દાહોદ':'દાહોદ Dahod','મહીસાગર':'મહીસાગર લુણાવાડા Mahisagar','છોટા ઉદેપુર':'છોટા_ઉદેપુર Chhota_Udepur','નર્મદા':'નર્મદા_જિલ્લ રાજપીપળા Rajpipla','તાપી':'તાપી_જિલ્લ વ્યારા Vyara','નવસારી':'નવસારી Navsari','વલસાડ':'વલસાડ વાપી Valsad Vapi','ડાંગ':'ડાંગ_જિલ્લ આહવા Dang'}
RX={d:re.compile('|'.join((r'\b'+w.replace('_',' ')+r'\b') if w.isascii() else r'(?<![\u0A80-\u0AFF])'+w.replace('_','[ -]') for w in s.split())) for d,s in D.items()}
def places(t):
    t=re.sub(r'#\S+','',t).replace('ઓખા',''); t=re.sub('ગીર[ -]?ગઢડા','ગીરગઢડા',t)
    return [d for d,r in RX.items() if r.search(t)]
# ---- One curiosity line under each long video, to send people to YouTube. teasers.json {id: line} wins; otherwise by topic, first match.
# Sad news gets a plain line. The lines promise nothing the title does not say.
import os
try: TZ=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'teasers.json'),encoding='utf-8'))
except Exception: TZ={}
RULES=[('મોત|હત્યા|જીવ લીધો|મૃત્યુ|આપઘાત|દુષ્કર્મ|murder|death','બનાવની પૂરી વિગત વીડિયોમાં જુઓ.'),
('અકસ્માત|ટક્કર|અડફેટ|accident|crash','કેવી રીતે બન્યો આ બનાવ? પૂરી વિગત વીડિયોમાં.'),
('કૂતરા|શ્વાન|ભૂંડ|dog attack','તંત્ર શું કરે છે? બનાવની પૂરી વિગત વીડિયોમાં.'),
('સિંહ|સાવજ|દીપડ|lion','કેમેરામાં શું દેખાયું? પૂરો વીડિયો જુઓ.'),
('હુમલો|મારામારી|attack','વાત અહીં સુધી કેવી રીતે પહોંચી? પૂરો અહેવાલ જુઓ.'),
('લાંચ|bribe|ACB','કયા કામ માટે? કેવી રીતે ઝડપાયા? આખી વાત વીડિયોમાં.'),
('ગાંજો|ગાંજા|દારૂ|liquor|દરોડા','માલ ક્યાંથી પકડાયો? આખો મામલો વીડિયોમાં જુઓ.'),
('છેતરપિંડી|ફ્રોડ|fraud','છેતરાયા કેવી રીતે? તમારી સાથે ન થાય એ માટે જુઓ.'),
('પાણી|water','લોકો ક્યાં સુધી રાહ જુએ? સ્થળ પરની હાલત જુઓ.'),
('(?<!ક)રોડ|રસ્તા|ખાડા|ગંદકી|કચરા','જવાબદારી કોની? સ્થળ પરની હાલત વીડિયોમાં જુઓ.'),
('આક્ષેપ|વિવાદ|ખુલાસો','એક બાજુ આક્ષેપ, બીજી બાજુ શું? આખો મામલો સમજો.'),
('આંદોલન|બંધ!|ધરણા|protest','લોકોની માગ શું છે? પૂરો અહેવાલ જુઓ.')]
def tease(i,t):
    if i in TZ: return TZ[i]
    for k,l in RULES:
        if re.search(k,t,re.I): return l
    return 'આખી વાત શું છે? પૂરો અહેવાલ વીડિયોમાં જુઓ.'
def hook(i,t,de):
    """The line under a video: teasers.json first, else the opening of the video's own YouTube description
    (whole sentences, up to about 100 characters), else a line by topic. Deaths and crimes keep the plain line."""
    if i in TZ or re.search(RULES[0][0],t,re.I): return tease(i,t)
    for l in de.split('\n')[:4]:
        l=re.sub('[\U0001F000-\U0001FAFF\u2190-\u21FF\u2300-\u27BF\u2B00-\u2BFF\uFE0F\u200D]','',re.sub(r'https?:\S+|#\S+','',l)); l=' '.join(l.split())
        if len(re.findall('[\u0A80-\u0AFF]',l))<15: continue
        if re.search('ભારત સેતુ|અહેવાલ:|સબ્સ્ક્રાઇબ|ફોલો|લાઈક|સંપર્ક|[0-9૦-૯]{10}',l) or re.search(RULES[0][0],l,re.I) or l[:25]==t.strip()[:25]: break
        o=''
        for x in re.findall(r'.+?(?:(?<!\.)[!?.।](?=\s|$)|$)',l):
            if o and len(o+x)>100: break
            o+=x
        o=o.strip()
        return o if len(o)<=140 else tease(i,t)
    return tease(i,t)
def row(i,s,t,p): return {'id':i,'s':s,'t':t.strip(),'p':p[:16],'d':places(t),**({} if s else {'x':tease(i,t.strip())})}
def get(q,tries=3):
    import time
    u='https://www.youtube.com/feeds/videos.xml?'+q
    for k in range(tries):
        try: return T.fromstring(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'BharatSetuSite/1.0'}),timeout=30).read())
        except Exception as e:
            print('feed',q[:22],'try',k+1,e)
            if k==tries-1: raise
            time.sleep(8*(k+1))
def both():
    """The channel's own feed: long videos and Shorts together, told apart by their link."""
    n={'a':'http://www.w3.org/2005/Atom','y':'http://www.youtube.com/xml/schemas/2015'}
    o={0:[],1:[]}
    for e in get('channel_id='+CH).findall('a:entry',n):
        o[int('/shorts/' in e.find('a:link',n).get('href',''))].append((e.find('y:videoId',n).text,e.find('a:title',n).text,e.find('a:published',n).text))
    return o
def feed(kind):
    r=get('playlist_id='+kind+CH[2:])
    n={'a':'http://www.w3.org/2005/Atom','y':'http://www.youtube.com/xml/schemas/2015'}
    return [(e.find('y:videoId',n).text,e.find('a:title',n).text,e.find('a:published',n).text) for e in r.findall('a:entry',n)]
def post(u,d,h={}):
    return json.load(urllib.request.urlopen(urllib.request.Request(u,json.dumps(d).encode(),{'Content-Type':'application/json',**h}),timeout=30))
def token(scope='https://www.googleapis.com/auth/youtube.readonly'):
    """A one-hour, read-only YouTube token. No stored key: GitHub vouches for this workflow, and Google
    (project bharat-setu-website, identity pool "github") accepts only this repository's main branch."""
    aud='//iam.googleapis.com/projects/640845660753/locations/global/workloadIdentityPools/github/providers/github-actions'
    e=os.environ
    q=urllib.request.Request(e['ACTIONS_ID_TOKEN_REQUEST_URL']+'&audience='+urllib.parse.quote('https:'+aud,safe=''),headers={'Authorization':'Bearer '+e['ACTIONS_ID_TOKEN_REQUEST_TOKEN']})
    t=json.load(urllib.request.urlopen(q,timeout=30))['value']
    f=post('https://sts.googleapis.com/v1/token',{'audience':aud,'grantType':'urn:ietf:params:oauth:grant-type:token-exchange','requestedTokenType':'urn:ietf:params:oauth:token-type:access_token','scope':'https://www.googleapis.com/auth/cloud-platform','subjectTokenType':'urn:ietf:params:oauth:token-type:jwt','subjectToken':t})['access_token']
    return post('https://iamcredentials.googleapis.com/v1/projects/-/serviceAccounts/website-youtube@bharat-setu-website.iam.gserviceaccount.com:generateAccessToken',{'scope':[scope]},{'Authorization':'Bearer '+f})['accessToken']
def api(tok):
    """The official YouTube Data API: newest 50 of each list."""
    o={}
    for s,k in((0,'UULF'),(1,'UUSH')):
        u='https://www.googleapis.com/youtube/v3/playlistItems?part=snippet,contentDetails,status&maxResults=50&playlistId='+k+CH[2:]
        d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'Authorization':'Bearer '+tok}),timeout=30))
        o[s]=[(i['contentDetails']['videoId'],i['snippet']['title'],i['contentDetails']['videoPublishedAt']) for i in d['items'] if i['status']['privacyStatus']=='public' and 'videoPublishedAt' in i['contentDetails']]
    return o
def live(tok,last=''):
    """The live that is running now: (id, title), or ('',''). Looks at the channel's newest uploads and its list of lives (3 units)."""
    g=lambda u:json.load(urllib.request.urlopen(urllib.request.Request('https://www.googleapis.com/youtube/v3/'+u,headers={'Authorization':'Bearer '+tok}),timeout=30))['items']
    ids=[last] if last else []
    for k,n in(('UULV',10),('UU',30)):
        try: ids+=[i['contentDetails']['videoId'] for i in g(f'playlistItems?part=contentDetails&maxResults={n}&playlistId={k}{CH[2:]}')]
        except urllib.error.HTTPError as e:
            if e.code!=404: raise
    on=[i for i in g('videos?part=snippet,liveStreamingDetails,status&id='+','.join(dict.fromkeys(ids))) if i['snippet'].get('liveBroadcastContent')=='live' and i['status']['privacyStatus']=='public'] if ids else []
    if not on: return '',''
    i=max(on,key=lambda i:i.get('liveStreamingDetails',{}).get('actualStartTime','')); return i['id'],i['snippet']['title']
# Reporters: page name -> how their name is written in video descriptions
REP={'rasid':r'રસીદ\S*\s+સુમરા|Rasid\S*\s+Sumra','nayan':r'નયન\S*\s+રાવ?રાણી|Nayan\S*\s+Rav?rani','chirag':r'ચિરાગ\S*\s+સોલંકી|Chirag\S*\s+Solanki','rajak':r'રજાક\S*\s+નાયા|Raj+ak\S*\s+Naya','abbas':r'અબ્બાસ\S*\s+(?:બરકત\S*\s+)?ર(?:વ|ાવ)જાણી|Abb?as\S*\s+(?:Barkat\S*\s+)?Rav?jani','kishor':r'કિશોર\S*\s+(?:બાબુ\S*\s+)?ડબગર|Kishor\S*\s+(?:Babu\S*\s+)?Dabgar','narsinh':r'(?<![\w.])એન\.?\s*વિશ્વકર્મા|(?<![\w.])N\.?\s*Vish?wakarma|નરસ(?:િં|ીં|િ|ી)\S*\s+(?:હરિ\S*\s+)?સુથાર|Narsin\S*\s+(?:Hari\S*\s+)?Suthar'}
def details(tok,vs):
    """Adds to each video: l = length in seconds, b = reporter named in the text, r = place among this week's ten most viewed long videos."""
    seen={}; de={}
    for k in range(0,len(vs),50):
        u='https://www.googleapis.com/youtube/v3/videos?part=snippet,contentDetails,statistics&maxResults=50&id='+','.join(v['id'] for v in vs[k:k+50])
        for i in json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'Authorization':'Bearer '+tok}),timeout=30))['items']:
            m=re.match(r'P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?',i['contentDetails']['duration']); d,h,mi,se=(int(x or 0) for x in m.groups())
            de[i['id']]=i['snippet'].get('description','')
            t=i['snippet']['title']+' '+i['snippet'].get('description','')
            seen[i['id']]=(d*86400+h*3600+mi*60+se,int(i.get('statistics',{}).get('viewCount',0)),next((n for n,x in REP.items() if re.search(x,t,re.I)),''))
    since=(datetime.utcnow()-timedelta(days=7)).isoformat()[:16]
    top=sorted((v for v in vs if not v['s'] and v['p']>=since and v['id'] in seen),key=lambda v:-seen[v['id']][1])[:10]
    for v in vs:
        if v['id'] in seen:
            l,_,b=seen[v['id']]
            for k in 'lbr': v.pop(k,None)
            if not v['s']: v['x']=hook(v['id'],v['t'],de[v['id']])
            if l: v['l']=l
            if b: v['b']=b
    for n,v in enumerate(top): v['r']=n+1
    print('details for',len(seen),'videos; reporters:',{n:sum(v.get('b')==n for v in vs) for n in REP},'; top views:',[seen[v['id']][1] for v in top])
def merge(old,s,entries):
    if not entries: return old
    ids={e[0] for e in entries}; since=min(e[2] for e in entries)[:16]
    # newer than the feed's oldest entry but missing from it: deleted or made private
    keep=[v for v in old if v['id'] not in ids and not(v['s']==s and v['p']>=since)]
    return keep+[row(i,s,t,p) for i,t,p in entries]
# ---- Pages for search engines: the home list, one page per district, sitemap ----
from html import escape as X
from datetime import datetime,timedelta
BASE='https://bharatsetunews.com/'
SLUG={'અમરેલી':'amreli','રાજકોટ':'rajkot','ગીર સોમનાથ':'gir-somnath','જૂનાગઢ':'junagadh','સુરત':'surat','અમદાવાદ':'ahmedabad','ભાવનગર':'bhavnagar','જામનગર':'jamnagar','દેવભૂમિ દ્વારકા':'dwarka','પોરબંદર':'porbandar','મોરબી':'morbi','સુરેન્દ્રનગર':'surendranagar','બોટાદ':'botad','કચ્છ':'kutch','ગાંધીનગર':'gandhinagar','વડોદરા':'vadodara','આણંદ':'anand','ખેડા':'kheda','ભરૂચ':'bharuch','મહેસાણા':'mehsana','પાટણ':'patan','બનાસકાંઠા':'banaskantha','વાવ-થરાદ':'vav-tharad','સાબરકાંઠા':'sabarkantha','અરવલ્લી':'aravalli','પંચમહાલ':'panchmahal','દાહોદ':'dahod','મહીસાગર':'mahisagar','છોટા ઉદેપુર':'chhota-udepur','નર્મદા':'narmada','તાપી':'tapi','નવસારી':'navsari','વલસાડ':'valsad','ડાંગ':'dang'}
MN='જાન્યુઆરી ફેબ્રુઆરી માર્ચ એપ્રિલ મે જૂન જુલાઈ ઑગસ્ટ સપ્ટેમ્બર ઑક્ટોબર નવેમ્બર ડિસેમ્બર'.split()
def head(t):
    q=[x.strip() for x in re.sub(r'#\S+','',t).split('|') if x.strip()]; t=q[0] if q else t
    t=re.sub('[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F\u200D]','',t); t=re.sub(r'([!?])(?=[\u0A80-\u0AFF])',r'\1 ',t); t=' '.join(t.split())
    if re.search('[\u0A80-\u0AFF]',t):
        t=re.sub(r'([!?])\s+[A-Za-z][\x20-\x7E]*$',r'\1',t); t=re.sub(r"([\u0A80-\u0AFF])\s+[A-Za-z][A-Za-z ,&'-]*$",r'\1',t)
    return t.strip()
def url(v): return 'https://www.youtube.com/'+('shorts/' if v['s'] else 'watch?v=')+v['id']
def day(v):
    d=datetime.fromisoformat(v['p'])+timedelta(hours=5,minutes=30); return f"{d.day} {MN[d.month-1]}"+(f' {d.year}' if d.year!=datetime.now().year else '')
GO='<span class="go"><i>પૂરો વીડિયો </i>YouTube પર જુઓ</span>'
def card(v,big=0):
    h=head(v['t']); m=re.match(r'^(.{6,60}?[!?:])\s+(.+)$',h)
    b='<em>'+X(m[1])+' </em>'+X(m[2]) if m else X(h)
    t=f'<span style="display:block"><b>{b}</b><small>{X(" · ".join([x for x in (", ".join(v["d"]),day(v)) if x]))}</small></span>'
    if v.get('x'): t=t[:-7]+f'<span class="tz">{X(v["x"])}</span>'+GO+'</span>'
    dur=f'<span class="du">{v["l"]//60}:{v["l"]%60:02d}</span>' if v.get('l') and not v['s'] else ''
    i=f'<span class="pic"><img src="https://i.ytimg.com/vi/{v["id"]}/{"maxresdefault" if big else "mqdefault"}.jpg" alt=""{"" if big else " loading=lazy"}>{dur}</span>'
    return f'<div class="c{" cl" if big else ""}"><a class="v{" lead" if big else ""}" href="{url(v)}">'+(t+i if big else i+t)+'</a></div>'
def ld(vs,name,u):
    d={'@context':'https://schema.org','@graph':[{'@type':'NewsMediaOrganization','@id':BASE+'#org','name':'ભારત સેતુ ન્યૂઝ','alternateName':'Bharat Setu News','url':BASE,'logo':BASE+'icon-512.png','sameAs':['https://www.youtube.com/@GujaratBharatSetu','https://www.instagram.com/bharatsetu_gujarat_news/','https://www.facebook.com/1491212284078659']},
      {'@type':'CollectionPage','name':name,'url':u,'inLanguage':'gu','publisher':{'@id':BASE+'#org'},'mainEntity':{'@type':'ItemList','itemListElement':[{'@type':'ListItem','position':n+1,'url':url(v),'name':head(v['t'])} for n,v in enumerate(vs)]}}]}
    return '<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False).replace('<','\\u003c')+'</script>'
def home_page(site,app):
    """The channel's own website (index.html): the map with a bridge from every reporter's district to the head office, and the team, both taken from TEAM in app.html so that they never differ."""
    T=eval(re.search(r'TEAM=(\{.*?\});',app)[1]); hq=re.search(r"HQ='([^']+)'",app)[1]
    M=re.findall(r'\["([^"]+)", (\d+), (\d+), "([^"]+)"\]',open(site+'/map.js',encoding='utf-8').read()); at={d:(int(x),int(y)) for d,x,y,_ in M}
    assert len(M)==34 and set(T)<=set(at)
    near={'અમરેલી':(0,48),'રાજકોટ':(-6,-24),'ભાવનગર':(16,-24),'ગીર સોમનાથ':(-14,52),'કચ્છ':(0,-22),'દાહોદ':(-14,-22)}; hx,hy=at[hq]; arcs=dots=''
    for i,d in enumerate(k for k in T if k!=hq):
        x,y=at[d]; w=((hx-x)**2+(hy-y)**2)**.5; a,b=near.get(d,(0,-22))
        arcs+=f'<path class="br" pathLength="1" style="animation-delay:{.3+i*.18:.2f}s" d="M{x} {y}Q{(x+hx)/2+(w*.12 if x>hx else 0):.0f} {min(y,hy)-w*.3+ (abs(y-hy)*.3):.0f} {hx} {hy}"/>'
        dots+=f'<circle cx="{x}" cy="{y}" r="9"/><text x="{x+a}" y="{y+b}">{d}</text>'
    svg=f'<svg class="map" viewBox="0 0 1000 780" role="img" aria-label="ગુજરાતનો નકશો: સુરતની હેડ ઓફિસ અને પત્રકારોવાળા જિલ્લા">'+''.join(f'<path class="d{" hq" if d==hq else " on" if d in T else ""}" d="{p}"/>' for d,_,_,p in M)+arcs+dots+f'<circle cx="{hx}" cy="{hy}" r="13"/><text class="hq" x="{hx-8}" y="{hy+58}">{hq}</text></svg>'
    ini=lambda n:f'<span class="ini" aria-hidden="true">{n[0]}</span>'
    b=T[hq][0]; team=f'<div class="boss">{ini(b[0])}<div><b>{b[0]}</b>{b[1]}, હેડ ઓફિસ {hq}</div></div><div class="ppl">'+''.join('<div>'+(f'<img src="team/{m[2]}" alt="" loading="lazy">' if m[2] else ini(m[0]))+f'<b>{m[0]}</b><span>{m[1]}, {d}</span></div>' for d,l in T.items() if d!=hq for m in l)+'</div>'
    f=site+'/index.html'; s=open(f,encoding='utf-8').read()
    for k,v in (('MAP',svg),('TEAM',team)):
        assert f'<!--{k}--><!--/{k}-->' in s; s=s.replace(f'<!--{k}--><!--/{k}-->',v)
    open(f,'w',encoding='utf-8').write(s)
def pages(site):
    import os
    V=json.load(open(site+'/videos.json',encoding='utf-8')); L=[v for v in V if not v['s']]; src=open(site+'/app.html',encoding='utf-8').read()
    home_page(site,src)
    by={d:[v for v in V if d in v['d']] for d in SLUG}; by={d:v for d,v in by.items() if v}
    links='<nav class="chips" aria-label="જિલ્લા">'+''.join(f'<a href="%s{SLUG[d]}/">{d}</a>' for d in by)+'</nav>'
    home=card(L[0],1)+'<h2>તાજા સમાચાર</h2><div class="list">'+''.join(map(card,L[1:10]))+'</div><h2>જિલ્લા પ્રમાણે સમાચાર</h2>'+links.replace('%s','')
    out=re.sub(r'<!--LIST-->.*?<!--/LIST-->',lambda m:home,src,flags=re.S)
    out=out.replace('<!--SEO--><!--/SEO-->',f'<link rel="canonical" href="{BASE}app.html">'+ld(L[:20],'ભારત સેતુ ન્યૂઝ: તાજા સમાચાર',BASE+'app.html'))
    assert home in out and 'canonical' in out
    # version of the site itself (not of the video list): open apps reload when it changes
    import hashlib; ver=hashlib.sha1((src+open(site+'/map.js',encoding='utf-8').read()+open(site+'/art.js',encoding='utf-8').read()+open(site+'/stats.js',encoding='utf-8').read()).encode()).hexdigest()[:10]
    assert '<html lang="gu"' in out; out=out.replace('<html lang="gu"','<html data-v="'+ver+'" lang="gu"',1); json.dump({'v':ver},open(site+'/version.json','w'))
    open(site+'/app.html','w',encoding='utf-8').write(out)
    css=re.search(r'<style>.*?</style>',src,re.S)[0].replace('url(guj','url(../guj').replace('url(lat','url(../lat')
    for d,vs in by.items():
        s=SLUG[d]; en=s.replace('-',' ').title(); u=BASE+s+'/'; lo=[v for v in vs if not v['s']]; sh=[v for v in vs if v['s']]
        ti=f'{d} સમાચાર | {en} News in Gujarati | ભારત સેતુ'
        de=f'{d} જિલ્લાના તાજા સ્થાનિક સમાચાર. '+' '.join(head(v['t']) for v in (lo or sh)[:2])
        b=f'<h1 class="dh1">{d} જિલ્લાના સમાચાર</h1>'+('<div class="list">'+''.join(map(card,lo[:60]))+'</div>' if lo else '')+(f'<h2>શોર્ટ્સ</h2><div class="list">'+''.join(map(card,sh[:30]))+'</div>' if sh else '')
        os.makedirs(f'{site}/{s}',exist_ok=True)
        open(f'{site}/{s}/index.html','w',encoding='utf-8').write(f'''<!DOCTYPE html>
<html lang="gu"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{X(ti)}</title><meta name="description" content="{X(de[:300])}"><link rel="canonical" href="{u}"><meta property="og:title" content="{X(ti)}"><meta property="og:description" content="{X(de[:200])}"><meta property="og:image" content="{BASE}share.jpg"><link rel="icon" href="../icon-192.png"><meta name="theme-color" content="#ffffff">{ld((lo or sh)[:20],ti,u)}
{css}</head><body><header><div class="w"><div class="top"><a href="../"><img src="../logo.webp" alt="ભારત સેતુ ન્યૂઝ, હોમ" width="74" height="56"></a><a class="sub" href="https://www.youtube.com/@GujaratBharatSetu?sub_confirmation=1">Subscribe</a></div></div></header>
<main class="w">{b}<h2>બીજા જિલ્લા</h2>{links.replace('%s','../')}<div class="bs"><a class="b" href="../app.html#send">{d} જિલ્લાના સમાચાર મોકલો</a><a class="b n" href="../app.html">બધા સમાચાર જુઓ</a></div></main>
<footer><div class="w"><p>ભારત સેતુ ન્યૂઝ, હેડ ઓફિસ સુરત. WhatsApp: 93263 58974</p></div></footer><script src="../stats.js"></script><script>statPage("{s}/","{d} જિલ્લો")</script></body></html>''')
    # one small page per reporter, so a shared link shows the name and photo in WhatsApp; it opens the reporter's page on the site
    for n,ro,f,sl,d in re.findall(r"\['([^']+)','([^']+)','([^']*)','(\w+)','([^']+)'\]",src):
        if sl not in REP: continue
        os.makedirs(f'{site}/patrakar/{sl}',exist_ok=True); im=BASE+(f'team/{f}' if f else 'share.jpg')
        open(f'{site}/patrakar/{sl}/index.html','w',encoding='utf-8').write(f'<!DOCTYPE html><html lang="gu"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>{X(n)} | ભારત સેતુ ન્યૂઝ</title><meta property="og:title" content="{X(n)}, {X(d)} | ભારત સેતુ ન્યૂઝ"><meta property="og:description" content="{X(ro)}. મારા અહેવાલો અહીં જુઓ."><meta property="og:image" content="{im}"><script>location.replace("../../app.html#r-{sl}")</script></head><body><a href="../../app.html#r-{sl}">{X(n)}ના અહેવાલો જુઓ</a></body></html>')
    os.makedirs(site+'/app',exist_ok=True)
    open(site+'/app/index.html','w',encoding='utf-8').write(f'<!DOCTYPE html><html lang="gu"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>ભારત સેતુ એપ ફોનમાં નાખો</title><meta property="og:title" content="ભારત સેતુ એપ ફોનમાં નાખો"><meta property="og:description" content="ગુજરાતના ગામ, તાલુકા અને જિલ્લાના સમાચાર. મફત."><meta property="og:image" content="{BASE}share.jpg"><script>location.replace("../app.html#app")</script></head><body><a href="../app.html#app">ભારત સેતુ એપ ફોનમાં નાખો</a></body></html>')
    new=lambda vs:max(v['p'] for v in vs)[:10]
    open(site+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{u}</loc><lastmod>{m}</lastmod></url>' for u,m in [(BASE,new(V)),(BASE+'app.html',new(V))]+[(BASE+SLUG[d]+'/',new(v)) for d,v in by.items()])+'</urlset>')
    print('pages:',len(by),'districts')
if __name__=='__main__' and sys.argv[1]=='--pages': pages(sys.argv[2])
elif __name__=='__main__':
    out,src=sys.argv[1],sys.argv[-1]
    old=json.load(open(src,encoding='utf-8')); new=old; ok=0; tok=''; had={v['id']:v for v in old}
    if os.environ.get('ACTIONS_ID_TOKEN_REQUEST_URL'):
        try:
            tok=token()
            for s,e in api(tok).items(): new=merge(new,s,e)
            ok=2; print('official API used')
        except Exception as e: print('official API failed:',getattr(e,'url','').split('?')[0],type(e).__name__,getattr(e,'code',''),(e.read().decode()[:600] if hasattr(e,'read') else ''))
    for s,k in(() if ok else ((0,'UULF'),(1,'UUSH'))):
        try: new=merge(new,s,feed(k)); ok+=1
        except Exception as e: print('feed',k,e)
    if ok<2:
        try:
            for s,e in both().items(): new=merge(new,s,e)
            ok=2; print('channel feed used')
        except Exception as e: print('No feed could be read; keeping the list as it is',e)
    if not ok: # YouTube's feed is down: use the videos listed by hand in extra.json
        try:
            have={v['id'] for v in new}
            new=new+[v for v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'extra.json'),encoding='utf-8')) if v['id'] not in have]
        except Exception as e: print('extra.json',e)
    new=[{**row(v['id'],v['s'],v['t'],v['p']),**{k:had[v['id']][k] for k in ('l','b','r',*(() if v['id'] in TZ else ('x',))) if k in had.get(v['id'],{})}} for v in new]
    if tok:
        try: details(tok,new)
        except Exception as e: print('details failed:',type(e).__name__,getattr(e,'code',''))
    new.sort(key=lambda v:v['p'],reverse=True)
    json.dump(new,open(out,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
    print(len(old),'->',len(new),'videos; changed' if new!=old else 'videos; same')
