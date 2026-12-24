"""Builds videos.json from the channel's YouTube feeds. Run: python update.py OUT [OLD]"""
import json,re,sys,urllib.request
from xml.etree import ElementTree as T
CH='UCQ9gFRVoJu6JfyGdiws_lug'
D={ # district: Gujarati and English place names found in titles
'અમરેલી':'અમરેલી રાજુલા જાફરાબાદ સાવરકુંડલા ધારી બાબરા લાઠી લીલીયા બગસરા ખાંભા કુંકાવાવ શિયાળબેટ ટીંબી વઢેરા બાબરકોટ વીજપડી કુંભારીયા ડુંગર_રાજુલા લુણસાપુર મોરંગી છતડીયા કાગવદર Amreli Rajula Jafrabad Savarkundla Dhari Babra Lathi Liliya Bagasara Khambha Shiyalbet Timbi Vadhera Babarkot Vijpadi Kagvadar Chhatadiya',
'રાજકોટ':'રાજકોટ ધોરાજી જેતપુર ઉપલેટા ગોંડલ જસદણ જામકંડોરણા કોટડા_સાંગાણી લોધિકા પડધરી વીંછિયા જેતલસર મેટોડા વીરપુર દેરડી સુલતાનપુર Rajkot Dhoraji Jetpur Upleta Gondal Jasdan Lodhika Paddhari Jetalsar Metoda Virpur',
'ગીર સોમનાથ':'ગીર_સોમનાથ વેરાવળ સોમનાથ કોડીનાર ઉના તાલાલા સૂત્રાપાડા જસાધાર Gir_Somnath Veraval Somnath Kodinar Talala Jasadhar',
'જૂનાગઢ':'જૂનાગઢ જુનાગઢ વિસાવદર કેશોદ માંગરોળ માણાવદર મેંદરડા ભેંસાણ વંથલી Junagadh Visavadar Keshod Manavadar',
'સુરત':'સુરત વેસુ બારડોલી ઓલપાડ કામરેજ Surat Bardoli','અમદાવાદ':'અમદાવાદ ધોળકા સાણંદ વિરમગામ Ahmedabad','ભાવનગર':'ભાવનગર મહુવા પાલીતાણા તળાજા Bhavnagar Mahuva Palitana Talaja',
'જામનગર':'જામનગર ધ્રોલ જામજોધપુર Jamnagar','દેવભૂમિ દ્વારકા':'દ્વારકા ખંભાળિયા ઓખા_બંદર Dwarka','પોરબંદર':'પોરબંદર કુતિયાણા Porbandar','મોરબી':'મોરબી વાંકાનેર ટંકારા હળવદ Morbi','સુરેન્દ્રનગર':'સુરેન્દ્રનગર ચોટીલા લીંબડી Surendranagar','બોટાદ':'બોટાદ ગઢડા Botad','કચ્છ':'કચ્છ ભુજ ગાંધીધામ માંડવી Kutch Bhuj',
'ગાંધીનગર':'ગાંધીનગર Gandhinagar','વડોદરા':'વડોદરા Vadodara','આણંદ':'આણંદ Anand','ખેડા':'ખેડા નડિયાદ Kheda Nadiad','ભરૂચ':'ભરૂચ અંકલેશ્વર Bharuch','મહેસાણા':'મહેસાણા વિસનગર Mehsana','પાટણ':'પાટણ Patan','બનાસકાંઠા':'બનાસકાંઠા પાલનપુર ડીસા Banaskantha','વાવ-થરાદ':'થરાદ Tharad','સાબરકાંઠા':'સાબરકાંઠા હિંમતનગર Sabarkantha','અરવલ્લી':'અરવલ્લી મોડાસા Aravalli','પંચમહાલ':'પંચમહાલ ગોધરા Panchmahal','દાહોદ':'દાહોદ Dahod','મહીસાગર':'મહીસાગર લુણાવાડા Mahisagar','છોટા ઉદેપુર':'છોટા_ઉદેપુર Chhota_Udepur','નર્મદા':'નર્મદા_જિલ્લ રાજપીપળા Rajpipla','તાપી':'તાપી_જિલ્લ વ્યારા Vyara','નવસારી':'નવસારી Navsari','વલસાડ':'વલસાડ વાપી Valsad Vapi','ડાંગ':'ડાંગ_જિલ્લ આહવા Dang'}
RX={d:re.compile('|'.join((r'\b'+w.replace('_',' ')+r'\b') if w.isascii() else r'(?<![\u0A80-\u0AFF])'+w.replace('_','[ -]') for w in s.split())) for d,s in D.items()}
def places(t):
    t=re.sub(r'#\S+','',t).replace('ઓખા','')
    return [d for d,r in RX.items() if r.search(t)]
def row(i,s,t,p): return {'id':i,'s':s,'t':t.strip(),'p':p[:16],'d':places(t)}
def feed(kind):
    u='https://www.youtube.com/feeds/videos.xml?playlist_id='+kind+CH[2:]
    r=T.fromstring(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read())
    n={'a':'http://www.w3.org/2005/Atom','y':'http://www.youtube.com/xml/schemas/2015'}
    return [(e.find('y:videoId',n).text,e.find('a:title',n).text,e.find('a:published',n).text) for e in r.findall('a:entry',n)]
def merge(old,s,entries):
    if not entries: return old
    ids={e[0] for e in entries}; since=min(e[2] for e in entries)[:16]
    # newer than the feed's oldest entry but missing from it: deleted or made private
    keep=[v for v in old if v['id'] not in ids and not(v['s']==s and v['p']>=since)]
    return keep+[row(i,s,t,p) for i,t,p in entries]
if __name__=='__main__':
    out,src=sys.argv[1],sys.argv[-1]
    old=json.load(open(src,encoding='utf-8')); new=old; ok=0
    for s,k in((0,'UULF'),(1,'UUSH')):
        try: new=merge(new,s,feed(k)); ok+=1
        except Exception as e: print('feed',k,e)
    if not ok: sys.exit('No feed could be read')
    new=[row(v['id'],v['s'],v['t'],v['p']) for v in new]
    new.sort(key=lambda v:v['p'],reverse=True)
    json.dump(new,open(out,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
    print(len(old),'->',len(new),'videos; changed' if new!=old else 'videos; same')
