"""The day's prices of Gujarat's market yards, from the Government of India's open data (data.gov.in, Agmarknet, Government Open Data License - India).
Called from watch.py once an hour; the result is one small document in Firestore (poll/mandi) that the app reads. Rupees per quintal in the data, per 20 kg in the app.
Nothing is estimated: a price that cannot be right is left out, and each yard keeps the date of its own last report. The key is the GitHub secret MANDI_KEY."""
import html,json,os,re,statistics,time,urllib.parse,urllib.request
from datetime import datetime,timedelta,timezone
URL='https://api.data.gov.in/resource/9ef84268-d588-465a-a308-a864a43d0070?'
KEEP=7 # days a yard's last report stays
# yard in the data=name|district of today. A name in brackets is a sub yard; v after the name = the vegetable yard
Y='''Anand=આણંદ|આણંદ;Anand(Veg,Yard,Anand)=આણંદ v|આણંદ;Anklav=આંકલાવ|આણંદ;Borsad=બોરસદ|આણંદ;Borsad(Asodar)=આસોદર|આણંદ;Borsad(Veg Yard Barsad)=બોરસદ v|આણંદ;Khambhat=ખંભાત|આણંદ;Khambhat(Grain Market)=ખંભાત (અનાજ)|આણંદ;Khambhat(Veg Yard Khambhat)=ખંભાત v|આણંદ;Petlad=પેટલાદ|આણંદ;Petlad(Veg Yard, Petlad)=પેટલાદ v|આણંદ;Sojitra=સોજીત્રા|આણંદ;Tarapur=તારાપુર|આણંદ;Umreth=ઉમરેઠ|આણંદ
Bagasara=બગસરા|અમરેલી;Khambha=ખાંભા|અમરેલી;Babra=બાબરા|અમરેલી;Damnagar=દામનગર|અમરેલી;Dhari=ધારી|અમરેલી;Dhari(Chalala)=ચલાલા|અમરેલી;Lathi=લાઠી|અમરેલી;Rajula (Dungar)=ડુંગર|અમરેલી;Rajula=રાજુલા|અમરેલી;Savarkundla=સાવરકુંડલા|અમરેલી;The Agricultural Produce Market Committee-Amreli=અમરેલી|અમરેલી;Amreli=અમરેલી|અમરેલી;Timbi=ટીંબી|અમરેલી
Halvad=હળવદ|મોરબી;Morbi=મોરબી|મોરબી;Vankaner=વાંકાનેર|મોરબી;Vankaner(Sub yard)=વાંકાનેર (સબ યાર્ડ)|મોરબી
Khedbrahma=ખેડબ્રહ્મા|સાબરકાંઠા;Himatnagar=હિંમતનગર|સાબરકાંઠા;Himatnagar(Gambhoi)=ગાંભોઈ|સાબરકાંઠા;Himatnagar(Veg.Market Himatnagar)=હિંમતનગર v|સાબરકાંઠા;Idar=ઈડર|સાબરકાંઠા;Idar(Jadar)=જાદર|સાબરકાંઠા;Khedbrahma(Lambadia)=લાંબડિયા|સાબરકાંઠા;Khedbrahma(Posina)=પોશીના|સાબરકાંઠા;Prantij=પ્રાંતિજ|સાબરકાંઠા;Prantij(Salala)=સલાલ|સાબરકાંઠા;Talod=તલોદ|સાબરકાંઠા;Talod(Harsol)=હરસોલ|સાબરકાંઠા;Vadali=વડાલી|સાબરકાંઠા
Bayad=બાયડ|અરવલ્લી;Bayad(Demai)=ડેમાઈ|અરવલ્લી;Bayad(Sadamba)=સાઠંબા|અરવલ્લી;Bhiloda=ભિલોડા|અરવલ્લી;Dhansura=ધનસુરા|અરવલ્લી;Malpur=માલપુર|અરવલ્લી;Meghraj=મેઘરજ|અરવલ્લી;Meghraj(Rellavada)=રેલ્લાવાડા|અરવલ્લી;Modasa=મોડાસા|અરવલ્લી;Modasa(Tintoi)=ટીંટોઈ|અરવલ્લી
Abadasa=અબડાસા|કચ્છ;Anjar=અંજાર|કચ્છ;Anjar(Veg,Sub Yard)=અંજાર v|કચ્છ;Bachau=ભચાઉ|કચ્છ;Bhuj=ભુજ|કચ્છ;K.Mandvi=માંડવી (કચ્છ)|કચ્છ;Mundra=મુન્દ્રા|કચ્છ;Nakhatrana=નખત્રાણા|કચ્છ;Rapar=રાપર|કચ્છ
Ahmedabad=અમદાવાદ|અમદાવાદ;Ahmedabad(Chimanbhai Patal Market Vasana)=અમદાવાદ, વાસણા|અમદાવાદ;Ahmedabad(Fruit Market, Naroda)=અમદાવાદ, નરોડા (ફળ)|અમદાવાદ;Ahmedabad(Manekchowk)=અમદાવાદ, માણેકચોક|અમદાવાદ;Ahmedabad(Rajnagar sub yard)=અમદાવાદ, રાજનગર|અમદાવાદ;Bavla=બાવળા|અમદાવાદ;Dhandhuka=ધંધુકા|અમદાવાદ;Dhandkuka(Dholera)=ધોલેરા|અમદાવાદ;Dholka=ધોળકા|અમદાવાદ;Dholka(Koth)=કોઠ|અમદાવાદ;Dholka(Market Yard Veg)=ધોળકા v|અમદાવાદ;Mandal=માંડલ|અમદાવાદ;Sanad=સાણંદ|અમદાવાદ;Viramgam=વિરમગામ|અમદાવાદ
Barvala=બરવાળા|બોટાદ;Ranpur=રાણપુર|બોટાદ;Botad=બોટાદ|બોટાદ;Botad(Bhabarkot)=ભાંભરકોટ|બોટાદ;Botad(Haddad)=હડદડ|બોટાદ;Gadada=ગઢડા|બોટાદ
Amirgadh=અમીરગઢ|બનાસકાંઠા;Danta=દાંતા|બનાસકાંઠા;Deesa=ડીસા|બનાસકાંઠા;Deesa(Bhildi)=ભીલડી|બનાસકાંઠા;Deesa(Deesa Veg Yard)=ડીસા v|બનાસકાંઠા;Dhanera=ધાનેરા|બનાસકાંઠા;Dhanera(Samarwada)=સામરવાડા|બનાસકાંઠા;Dhanera(Veg,Yard Dhanera)=ધાનેરા v|બનાસકાંઠા;Palanpur=પાલનપુર|બનાસકાંઠા;Palanpur(Veg,Yard Palanpur)=પાલનપુર v|બનાસકાંઠા;Panthawada=પાંથાવાડા|બનાસકાંઠા;Thara=થરા|બનાસકાંઠા;Thara(Shihori)=શિહોરી|બનાસકાંઠા;Vadgam=વડગામ|બનાસકાંઠા
Bhabhar=ભાભર|વાવ-થરાદ;Diyodar=દિયોદર|વાવ-થરાદ;Lakhani=લાખણી|વાવ-થરાદ;Tharad=થરાદ|વાવ-થરાદ;Tharad(Rah)=રાહ|વાવ-થરાદ;Vav=વાવ|વાવ-થરાદ
Ahwa-Dang=આહવા|ડાંગ;Vaghai=વઘઈ|ડાંગ
Amod=આમોદ|ભરૂચ;Ankleshwar=અંકલેશ્વર|ભરૂચ;Baruch Vagara=વાગરા|ભરૂચ;Bharuch=ભરૂચ|ભરૂચ;Hasot=હાંસોટ|ભરૂચ;Hasot(Elav)=ઈલાવ|ભરૂચ;Jambusar=જંબુસર|ભરૂચ;Jambusar(Kaavi)=કાવી|ભરૂચ;Jhagadiya=ઝઘડિયા|ભરૂચ;Valia=વાલિયા|ભરૂચ;Valia(Nethrang)=નેત્રંગ|ભરૂચ
Kapadvanj=કપડવંજ|ખેડા;Kathlal=કઠલાલ|ખેડા;Kheda=ખેડા|ખેડા;Matar=માતર|ખેડા;Matar(Limbasi)=લીંબાસી|ખેડા;Mehmadabad=મહેમદાવાદ|ખેડા;Mehmadabad(Veg ,market)=મહેમદાવાદ v|ખેડા;Nadiad=નડિયાદ|ખેડા;Nadiyad(Chaklasi)=ચકલાસી|ખેડા;Nadiyad(Piplag)=પીપળગ|ખેડા;Thasara=ઠાસરા|ખેડા;Thasara(Dokar)=ડાકોર|ખેડા
Balasinor=બાલાસિનોર|મહીસાગર;Virpur=વીરપુર|મહીસાગર;Khanpur=ખાનપુર|મહીસાગર;Lunavada=લુણાવાડા|મહીસાગર;Lunavada(Kobamba)=કોઠંબા|મહીસાગર;Santrampur=સંતરામપુર|મહીસાગર
Bardoli=બારડોલી|સુરત;Bardoli(Kadod)=કડોદ|સુરત;Bardoli(Madhi)=મઢી|સુરત;Kosamba=કોસંબા|સુરત;Kosamba(Vankal)=વાંકલ|સુરત;Kosamba(Zangvav)=ઝંખવાવ|સુરત;Mahuva=મહુવા (સુરત)|સુરત;Mahuva(Anaval)=અનાવલ|સુરત;Mandvi=માંડવી (સુરત)|સુરત;S.Mandvi=માંડવી (સુરત)|સુરત;Surat=સુરત|સુરત
Kukarmunda=કુકરમુંડા|તાપી;Nizar=નિઝર|તાપી;Songadh=સોનગઢ|તાપી;Songadh(Badarpada)=સોનગઢ, બાદરપાડા|તાપી;Songadh(Umrada)=સોનગઢ, ઉમરડા|તાપી;Uchhal=ઉચ્છલ|તાપી;Valod=વાલોડ|તાપી;Valod(Buhari)=બુહારી|તાપી;Vyara(Paati)=વ્યારા, પાટી|તાપી;Vyra=વ્યારા|તાપી
Becharaji=બહુચરાજી|મહેસાણા;Kadi=કડી|મહેસાણા;Kadi(Kadi cotton Yard)=કડી (કપાસ)|મહેસાણા;Mehsana=મહેસાણા|મહેસાણા;Mehsana(Jornang)=જોરણંગ|મહેસાણા;Mehsana(Mehsana Veg)=મહેસાણા v|મહેસાણા;Unava=ઉનાવા|મહેસાણા;Unjha=ઊંઝા|મહેસાણા;Vadnagar=વડનગર|મહેસાણા;Vadnagar(Kheralu)=ખેરાલુ|મહેસાણા;Vijapur=વિજાપુર|મહેસાણા;Vijapur(Gojjariya)=ગોઝારિયા|મહેસાણા;Vijapur(Kukarvada)=કુકરવાડા|મહેસાણા;Vijapur(Ladol)=લાડોલ|મહેસાણા;Vijapur(Vegetable)=વિજાપુર v|મહેસાણા;Visnagar=વિસનગર|મહેસાણા
Bhanvad=ભાણવડ|દેવભૂમિ દ્વારકા;Jam Khambalia=ખંભાળિયા|દેવભૂમિ દ્વારકા;Bhatiya=ભાટિયા|દેવભૂમિ દ્વારકા
Dhrol=ધ્રોલ|જામનગર;Jam Jodhpur=જામજોધપુર|જામનગર;Jamnagar=જામનગર|જામનગર;Jodiya=જોડિયા|જામનગર;Kalawad=કાલાવડ|જામનગર;Lalpur=લાલપુર|જામનગર
Bhavnagar=ભાવનગર|ભાવનગર;Gariyadar=ગારિયાધાર|ભાવનગર;Mahuva(Station Road)=મહુવા|ભાવનગર;Palitana=પાલિતાણા|ભાવનગર;Taleja=તળાજા|ભાવનગર
Bhesan=ભેંસાણ|જૂનાગઢ;Junagadh=જૂનાગઢ|જૂનાગઢ;Junagadh(Veg,Yard, Junagadh)=જૂનાગઢ v|જૂનાગઢ;Keshod=કેશોદ|જૂનાગઢ;Malia Hatina=માળિયા હાટીના|જૂનાગઢ;Manavdar=માણાવદર|જૂનાગઢ;Mangrol=માંગરોળ|જૂનાગઢ;Vanthli=વંથલી|જૂનાગઢ;Visavadar=વિસાવદર|જૂનાગઢ
Kodinar(Dollasa)=ડોળાસા|ગીર સોમનાથ;Kodinar=કોડીનાર|ગીર સોમનાથ;Talala=તાલાલા|ગીર સોમનાથ;Talalagir=તાલાલા|ગીર સોમનાથ;Una=ઊના|ગીર સોમનાથ;Veraval=વેરાવળ|ગીર સોમનાથ
Bilimora=બીલીમોરા|નવસારી;Bilimora(Gandevi)=ગણદેવી|નવસારી;Chikhali=ચીખલી|નવસારી;Navsari=નવસારી|નવસારી;Vansda=વાંસદા|નવસારી;Vansda(Limzar)=લીમઝર|નવસારી;Chikli(Khorgam)=ખેરગામ|નવસારી
Bodeliu=બોડેલી|છોટા ઉદેપુર;Hadad=હાંડોદ|છોટા ઉદેપુર;Jetpur-Pavi=જેતપુર પાવી|છોટા ઉદેપુર;Kalediya=કલેડિયા|છોટા ઉદેપુર;Modasar=મોડાસર|છોટા ઉદેપુર;Panvad=પાનવડ|છોટા ઉદેપુર;Tejgarh=તેજગઢ|છોટા ઉદેપુર;Chhota Udaipur=છોટા ઉદેપુર|છોટા ઉદેપુર;Kawant=કવાંટ|છોટા ઉદેપુર;Nasvadi=નસવાડી|છોટા ઉદેપુર
Chansama=ચાણસ્મા|પાટણ;Harij=હારીજ|પાટણ;Patan=પાટણ|પાટણ;Patan(Veg,Yard Patan)=પાટણ v|પાટણ;Radhanpur=રાધનપુર|પાટણ;Sami=સમી|પાટણ;Siddhpur=સિદ્ધપુર|પાટણ;Varahi=વારાહી|પાટણ
Dabhoi(Kayavarohan)=કાયાવરોહણ|વડોદરા;Daboi=ડભોઈ|વડોદરા;Karjan=કરજણ|વડોદરા;Padra=પાદરા|વડોદરા;Savli=સાવલી|વડોદરા;Savli(Desar)=ડેસર|વડોદરા;Savli(Samlaya)=સામલાયા|વડોદરા;Shinor=શિનોર|વડોદરા;Vadodara=વડોદરા|વડોદરા;Vadodara(Navapura)=વડોદરા, નવાપુરા|વડોદરા;Vadodara(Sayajipura)=વડોદરા, સયાજીપુરા|વડોદરા;Vagodiya=વાઘોડિયા|વડોદરા
Dharampur(veg)=ધરમપુર v|વલસાડ;Pardi=પારડી|વલસાડ;Pardi(Motavagachiya)=મોટા વાઘછીપા|વલસાડ;Pardi(Rohinee)=રોહિણા|વલસાડ;Pardi(Ugvada)=ઉદવાડા|વલસાડ;Pardi(Vapi)=વાપી|વલસાડ;Valsad=વલસાડ|વલસાડ;Valsad(Dungari)=ડુંગરી|વલસાડ
Chotila=ચોટીલા|સુરેન્દ્રનગર;Chotial(Veg,Yard)=ચોટીલા v|સુરેન્દ્રનગર;Chotila(Veg,Yard Chotila)=ચોટીલા v|સુરેન્દ્રનગર;Dasada Patadi=પાટડી|સુરેન્દ્રનગર;Dhragradhra=ધ્રાંગધ્રા|સુરેન્દ્રનગર;Lakhtar=લખતર|સુરેન્દ્રનગર;Limdi=લીંબડી|સુરેન્દ્રનગર;Muli=મૂળી|સુરેન્દ્રનગર;Sayala=સાયલા|સુરેન્દ્રનગર;Vadhvan=વઢવાણ|સુરેન્દ્રનગર
Dahod=દાહોદ|દાહોદ;Dahod(Garbada)=ગરબાડા|દાહોદ;Dahod(Himalaya)=હિમાલા|દાહોદ;Dahod(Jesavada)=જેસાવાડા|દાહોદ;Dahod(Veg. Market)=દાહોદ v|દાહોદ;Davgadbaria(Piplod)=પીપલોદ|દાહોદ;Devgadhbaria=દેવગઢ બારિયા|દાહોદ;Jhalod=ઝાલોદ|દાહોદ;Limkheda=લીમખેડા|દાહોદ;Zalod(Sanjeli)=સંજેલી|દાહોદ;Zalod(Zalod)=ઝાલોદ|દાહોદ;Santrampur(Fathaepura)=ફતેપુરા|દાહોદ
Dediyapada=ડેડિયાપાડા|નર્મદા;Garudeshwal=ગરુડેશ્વર|નર્મદા;Rajpipla=રાજપીપળા|નર્મદા;Selemba=સેલંબા|નર્મદા;Tilakwada=તિલકવાડા|નર્મદા
Dehgam=દહેગામ|ગાંધીનગર;Dehgam(Rekhiyal)=રખિયાલ|ગાંધીનગર;Kalol=કલોલ|ગાંધીનગર;Kalol(Veg,Market,Kalol)=કલોલ v|ગાંધીનગર;Mansa=માણસા|ગાંધીનગર;Mansa(Manas Veg Yard)=માણસા v|ગાંધીનગર;Radheja=રાંધેજા|ગાંધીનગર;Randheja(Chiloda)=ચિલોડા|ગાંધીનગર;Randheja(Veg.Market Gandhinagar)=ગાંધીનગર v|ગાંધીનગર
Derol=ડેરોલ|પંચમહાલ;Derol(Vejalpur)=વેજલપુર|પંચમહાલ;Godhra=ગોધરા|પંચમહાલ;Godhra Kakanpur=કાંકણપુર|પંચમહાલ;Godhra(Timbaroad)=ટીંબા રોડ|પંચમહાલ;Gogamba=ઘોઘંબા|પંચમહાલ;Halol=હાલોલ|પંચમહાલ;Morva Hafad=મોરવા હડફ|પંચમહાલ;Shehra=શહેરા|પંચમહાલ
Dhoraji=ધોરાજી|રાજકોટ;Gondal=ગોંડલ|રાજકોટ;Gondal(Veg.market Gondal)=ગોંડલ v|રાજકોટ;Jasdan=જસદણ|રાજકોટ;Jamkandorna=જામકંડોરણા|રાજકોટ;Jasdan(Vichhiya)=વીંછિયા|રાજકોટ;Jetpur(Dist.Rajkot)=જેતપુર|રાજકોટ;Rajkot=રાજકોટ|રાજકોટ;Rajkot(Veg.Sub Yard)=રાજકોટ v|રાજકોટ;Upleta=ઉપલેટા|રાજકોટ
Kutiyana=કુતિયાણા|પોરબંદર;Porbandar=પોરબંદર|પોરબંદર'''
J={}
norm=lambda s:re.sub(r'[^a-z]','',re.sub(r'\bapmc\b','',s.lower()))
YARD={norm(a):b.replace(' v|',' (શાકમાર્કેટ)|').split('|') for x in re.split(r'[;\n]',Y) for a,b in [x.split('=')]}
J.update(YARD.values())
# crop in the data=name|usual price a quintal (the middle of Gujarat's yards on 26 Dec 2026), only used to catch slips when few yards report the crop. The first line is crops, the second vegetables and fruit
C='''Cotton=કપાસ|9000;Groundnut=મગફળી|7000;Cummin Seed(Jeera)=જીરું|23000;Wheat=ઘઉં|2800;Castor Seed=એરંડા|7200;Sesamum(Sesame,Gingelly,Til)=તલ|13500;Corriander seed=ધાણા|10500;Bengal Gram(Gram)(Whole)=ચણા|6900;Kabuli Chana(Chickpeas-White)=કાબુલી ચણા|8000;Red gram/Arhar/Tur(whole)=તુવેર|8000;Black Gram(Urd Beans)(Whole)=અડદ|8000;Green Gram(Moong)(Whole)=મગ|7800;Soyabean=સોયાબીન|6800;Bajra(Pearl Millet/Cumbu)=બાજરી|2500;Jowar(Sorghum)=જુવાર|4500;Maize=મકાઈ|2300;Paddy(Common)=ડાંગર|2200;Paddy(Fine/Superfine/Grade A)=ડાંગર (ઝીણી)|2400;Rice=ચોખા|3500;Guar Seed(Cluster Beans Seed)=ગુવારનું બી|6000;Mustard=રાયડો|6500;Methi Seeds=મેથી|7000;Ajwan=અજમો|14000;Soanf=વરિયાળી|13000;Isabgul(Psyllium)=ઇસબગુલ|13500;Suva(Dill Seed)=સુવા|9500;Ground Nut Seed=સીંગદાણા|8800;Groundnut(Split)=સીંગ ફાડા|8200;Dry Chillies=સૂકાં મરચાં|20000;Chili Red=લાલ મરચાં|20000;Garlic=લસણ|7500;Cotton Seed=કપાસિયા|3800;Moath Dal=મઠ|8500;Mataki=મઠ|8500;Kulthi(Horse Gram)=કળથી|5000;Rajgir=રાજગરો|9000;Sanai/Sunhemp=શણ|5000;Turmeric=હળદર|12000;Sunflower=સૂરજમુખી|6200;Tobacco=તમાકુ|7000
Onion=ડુંગળી|1200;Potato=બટાકા|1150;Tomato=ટામેટાં|1225;Brinjal=રીંગણ|1750;Bhindi(Ladies Finger)=ભીંડા|4000;Cabbage=કોબીજ|750;Cauliflower=ફુલાવર|1500;Green Chilli=લીલાં મરચાં|3000;Capsicum=કેપ્સિકમ|3500;Bottle gourd=દૂધી|1700;Bitter gourd=કારેલાં|3000;Guar=ગુવાર|6000;Cluster beans=ગુવાર|6000;Cowpea(Veg)=ચોળી|4500;Lemon=લીંબુ|4000;Cucumbar(Kheera)=કાકડી|2800;Long Melon(Kakri)=કાકડી (લાંબી)|2800;Coriander(Leaves)=કોથમીર|1800;Methi(Leaves)=મેથીની ભાજી|2500;Spinach=પાલક|1500;Carrot=ગાજર|1500;Raddish=મૂળા|1300;Beetroot=બીટ|1200;Ginger(Green)=આદું|5500;Sweet Potato=શક્કરિયાં|1500;Drumstick=સરગવો|4500;Pointed gourd(Parval)=પરવળ|6000;Little gourd(Kundru)=ટીંડોળાં|2500;Tinda=ટીંડા|2500;Sponge gourd=ગલકાં|2700;Ridgeguard(Tori)=તુરિયાં|4500;Pumpkin=કોળું|1200;Elephant Yam(Suran)/Amorphophallus=સૂરણ|2200;Yam(Ratalu)=રતાળું|3500;Pegeon Pea(Arhar Fali)=તુવેર સીંગ|3000;Gram Raw(Chholia)=લીલા ચણા|2000;Pea Pod/Pea Cod/हरी मटर=વટાણા|2500;Green Peas=વટાણા|2500;Peas Wet=વટાણા|2500;Indian Beans(Seam)=વાલોળ|2000;Surat Beans(Papadi)=પાપડી|3000;French Beans(Frasbean)=ફણસી|4000;Onion Green=લીલી ડુંગળી|2000;Mint(Pudina)=ફુદીનો|2000;Banana=કેળાં|1500;Banana - Green=કાચાં કેળાં|1500;Papaya=પપૈયાં|1000;Pomegranate=દાડમ|8000;Guava=જામફળ|2500;Chikoos(Sapota)=ચીકુ|3500;Apple=સફરજન|9000;Orange=સંતરાં|4500;Mousambi(Sweet Lime)=મોસંબી|3750;Grapes=દ્રાક્ષ|9000;Pineapple=અનાનસ|4000;Water Melon=તરબૂચ|1500;Karbuja(Musk Melon)=ટેટી|2500;Seetapal=સીતાફળ|4000;Ber(Zizyphus/Borehannu)=બોર|2500;Tender Coconut=લીલું નાળિયેર|3500;Mango(Raw-Ripe)=કેરી|6000;Mango=કેરી|6000'''
CROP={norm(a):(b.split('|')[0],int(b.split('|')[1]),g) for g,l in enumerate(C.split('\n')) for x in l.split(';') for a,b in [x.split('=')]}
# varieties worth naming; every other one ("Other", "Local", the crop's own name) is shown without a word
V={norm(a):b for a,b in {'Lokwan':'લોકવન','Lokwan Gujrat':'લોકવન','Sharbati':'શરબતી, ટુકડા','Rajasthan Tukdi':'ટુકડી','Bansi':'બંસી','White':'સફેદ','Black':'કાળા','Red':'લાલ','Jowar ( White)':'સફેદ','Jowar (Yellow)':'પીળી','White (whole)':'સફેદ','Desi (Whole)':'દેશી','Chana Kabuli':'કાબુલી','Bold':'જાડી','G20':'ઝીણી, જી 20','Nasik':'નાસિક','Desi':'દેશી','Deshi':'દેશી','Hybrid':'હાઇબ્રિડ','Deshi Red':'દેશી લાલ','Deshi White':'દેશી સફેદ','White (SAFED)':'સફેદ','Banana - Ripe':'પાકાં','A-1, Green':'ધાણી','Yellow':'પીળા'}.items()}
def ist(): return datetime.now(timezone.utc)+timedelta(hours=5,minutes=30)
def rows():
    k=os.environ['MANDI_KEY'].strip(); o=[]
    while True:
        q=urllib.parse.urlencode({'api-key':k,'format':'json','limit':1000,'offset':len(o),'filters[state.keyword]':'Gujarat'})
        for t in range(3):
            # their server answers curl at once and leaves Python's own name waiting
            try: j=json.loads(urllib.request.urlopen(urllib.request.Request(URL+q,headers={'User-Agent':'curl/8.5.0 BharatSetuNews'}),timeout=45).read()); break
            except Exception as e: err=type(e).__name__; time.sleep(4)
        else: raise RuntimeError('mandi data: '+err) # never the address: it holds the key
        r=j.get('records') or []; o+=r
        if not r or len(o)>=int(j.get('total') or 0): return o
def good(raw,today):
    """{yard: {'d': date, 'r': [[crop, variety, lowest, highest, usual], ...]}} with only the prices that can be right."""
    L=[]; un=set()
    for x in raw:
        c=CROP.get(norm(x['commodity'])); y=YARD.get(norm(x['market']))
        if not y: un.add('yard '+x['market'])
        if not c: un.add('crop '+x['commodity'])
        try: d=datetime.strptime(x['arrival_date'],'%d/%m/%Y').strftime('%Y-%m-%d'); a,b,m=(float(x[k]) for k in('min_price','max_price','modal_price'))
        except (ValueError,TypeError): continue
        if y and c and d<=today: v=V.get(norm(x['variety']),''); L.append((y,c,'' if v and v in c[0] else v,d,a,b,m))
    mid={}
    for l in L: mid.setdefault(l[1][0],[]).append(l[6])
    out=[]; ok=[]; far=[]
    for l in L:
        y,c,v,d,a,b,m=l; n=mid[c[0]]; ref,k=(statistics.median(n),2.5) if len(n)>=4 else (c[1],4)
        f=not ref/k<=m<=ref*k; (ok if 0<a<=m<=b and b<=6*a and not f else out).append(l)
        if f: far.append(l)
    # two slips of one yard in the same group mean that the yard wrote another unit: leave that whole group out
    low={}
    for l in out:
        if l in far: low.setdefault((l[0][0],l[1][2]),[]).append(l)
    skip={k for k,v in low.items() if len(v)>1}; o={}
    for l in ok:
        y,c,v,d,a,b,m=l
        if (y[0],c[2]) in skip: out.append(l); continue
        o.setdefault(y[0],{}).setdefault(d,{}).setdefault((c[0],v,c[2]),[]).append((a,b,m))
    r={}
    for y,ds in o.items():
        d=max(ds); r[y]={'d':d,'j':J[y],'r':[[c,v,round(min(p[0] for p in q)/5),round(max(p[1] for p in q)/5),round(q[0][2]/5) if len(q)==1 else 0]+([1] if g else []) for (c,v,g),q in ds[d].items()]}
    return r,out,un
# Gondal's main yard is not in the government's data; its own page has the day's prices, for 20 kg. name there=crop here|variety|usual price a quintal|1 for vegetables
GU='https://apmcgondal.scmsolution.in/Daily_Rate.aspx'
G={a:b.split('|') for a,b in (x.split('=') for x in 'કપાસ=કપાસ||9000|;ઘઉં લોકવન=ઘઉં|લોકવન|2800|;ઘઉં ટુકડા=ઘઉં|ટુકડા|2800|;મગફળી જીણી=મગફળી|ઝીણી|7000|;મગફળી જાડી=મગફળી|જાડી|7000|;સિંગ ફાડીયા=સીંગ ફાડા||8200|;એરંડા / એરંડી=એરંડા||7200|;તલ કાળા=તલ|કાળા|15000|;તલ - તલી=તલ|સફેદ|13500|;જીરૂ=જીરું||23000|;ક્લંજી=કલોંજી||21000|;ધાણા=ધાણા||10500|;ધાણી=ધાણા|ધાણી|12000|;ડુંગળી લાલ=ડુંગળી|લાલ|1100|1;ડુંગળી સફેદ=ડુંગળી|સફેદ|1200|1;લસણ સુકું=લસણ||7500|;અડદ=અડદ||8000|;તુવેર=તુવેર||8000|;રાયડો=રાયડો||6500|;રાય=રાઈ||6500|;મેથી=મેથી||6500|;કાંગ=કાંગ||2500|;સુરજમુખી=સૂરજમુખી||6200|;મરચા=સૂકાં મરચાં||20000|;મરચા સૂકા પટ્ટો=સૂકાં મરચાં|પટ્ટો|22000|;સફેદ ચણા=ચણા|સફેદ|8300|;ચણા=ચણા||7000|;ઇસબગુલ=ઇસબગુલ||13500|;બાજરો=બાજરી||2300|;જુવાર=જુવાર||5500|;મકાઇ=મકાઈ||2600|;મગ=મગ||7800|;મઠ=મઠ||8500|;વાલ=વાલ||7200|;ચોળા / ચોળી=ચોળા||9000|;સોયાબીન=સોયાબીન||7200|;ગોગળી=ગોગળી||6300|;વટાણા=વટાણા|સૂકા|2700|;સુવાદાણા=સુવા||8000|;અજમો=અજમો||14000|;વરિયાળી=વરિયાળી||13000|;સીંગદાણા=સીંગદાણા||8800|'.split(';'))}
def table(page,day):
    """The rows of Gondal's page, if it shows the day that was asked for."""
    if not re.search(r'type="date"[^>]*value="'+day+'"',page): return []
    o={}
    for r in re.findall(r'<tr[^>]*>(.*?)</tr>',page,re.S):
        c=[html.unescape(re.sub('<[^>]+>','',x)).strip() for x in re.findall(r'<td[^>]*>(.*?)</td>',r,re.S)]
        if len(c)!=5: continue
        g=G.get(re.sub(r'\s+',' ',c[1]))
        if not g: print('Gondal, unknown crop:',c[1]); continue
        try: a,b,m=(float(x.replace(',','')) for x in c[2:])
        except ValueError: continue
        if 0<a<=m<=b and b<=6*a and int(g[2])/20<=m<=int(g[2])*4/5: o[g[0],g[1]]=[g[0],g[1],round(a),round(b),round(m)]+([1] if g[3] else [])
        else: print('Gondal, left out:',c[1:])
    return list(o.values())
def gondal(old,today):
    """{'ગોંડલ': {...}} with the newest of the last four days that is not stored yet; {} when there is none."""
    import http.cookiejar
    op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar())); op.addheaders=[('User-Agent','BharatSetuNews/1.0 (https://gujaratbharatsetu-blip.github.io/Bharat-Setu-video/)')]
    p=op.open(GU,timeout=30).read().decode('utf-8','replace'); f=dict((n,html.unescape(v)) for n,v in re.findall(r'<input type="hidden" name="([^"]+)"[^>]*value="([^"]*)"',p))
    have=((old.get('y') or {}).get('ગોંડલ') or {}).get('d','')
    for n in range(4):
        d=(datetime.strptime(today,'%Y-%m-%d')-timedelta(days=n)).strftime('%Y-%m-%d')
        if d<have: break
        q=urllib.parse.urlencode({**f,'ctl00$ContentPlaceHolder1$txt_date':d,'ctl00$ContentPlaceHolder1$btn_show':'ભાવ જોવો'}).encode(); r=table(op.open(GU,data=q,timeout=30).read().decode('utf-8','replace'),d)
        if r: return {'ગોંડલ':{'d':d,'j':'રાજકોટ','r':r}}
    return {}
def fetch(old=None,today=None):
    """Each source on its own: when one cannot be read, the other's prices still arrive and the old ones stay with their date."""
    today=today or ist().strftime('%Y-%m-%d'); old=old or {}; new,out,un,bad={},[],set(),0
    try: new,out,un=good(rows(),today)
    except Exception as e: print('government data:',type(e).__name__,e if 'mandi data' in str(e) else ''); bad+=1
    try: new.update(gondal(old,today))
    except Exception as e: print('Gondal:',type(e).__name__); bad+=1
    if bad==2: raise RuntimeError('no source could be read')
    return merge(old,new,today),out,un
def merge(old,new,today):
    m=dict((old or {}).get('y') or {}); lim=(datetime.strptime(today,'%Y-%m-%d')-timedelta(days=KEEP)).strftime('%Y-%m-%d')
    for y,v in new.items():
        if y not in m or v['d']>=m[y]['d']: m[y]=v
    return {'y':{y:v for y,v in m.items() if v['d']>lim}}
if __name__=='__main__':
    j,out,un=fetch(); print(len(j['y']),'yards',sum(len(v['r']) for v in j['y'].values()),'prices, left out',len(out),sorted(un))
