"""Assets and cases of the MLAs who are not ministers (diary.json, key b). Run by profile.py.
Source: ADR, "Details of Winning Candidates, Gujarat Assembly Elections 2022" (from the leaders' own affidavits), and ADR's report on the 2024 by-elections.
A case is described only by the sections written in the affidavit; the labels below say what a section is about, the same words for everybody."""
import re
SEATS='''Abdasa,Mandvi,Bhuj,Anjar,Gandhidham,Rapar,Vav,Tharad,Dhanera,Danta,Vadgam,Palanpur,Deesa,Deodar,Kankrej,Radhanpur,Chanasma,Patan,Sidhpur,Kheralu,Unjha,Visnagar,Becharaji,Kadi,Mahesana,Vijapur,Himatnagar,Idar,Khedbrahma,Bhiloda,Modasa,Bayad,Prantij,Dahegam,Gandhinagar South,Gandhinagar North,Mansa,Kalol-Gandhinagar,Viramgam,Sanand,Ghatlodia,Vejalpur,Vatva,Ellisbridge,Naranpura,Nikol,Naroda,Thakkarbapa Nagar,Bapunagar,Amraiwadi,Dariapur,Jamalpur-Khadia,Maninagar,Danilimda,Sabarmati,Asarwa,Daskroi,Dholka,Dhandhuka,Dasada,Limbdi,Wadhwan,Chotila,Dhrangadhra,Morbi,Tankara,Wankaner,Rajkot East,Rajkot West,Rajkot South,Rajkot Rural,Jasdan,Gondal,Jetpur,Dhoraji,Kalavad,Jamnagar Rural,Jamnagar North,Jamnagar South,Jamjodhpur,Khambhalia,Dwarka,Porbandar,Kutiyana,Manavadar,Junagadh,Visavadar,Keshod,Mangrol,Somnath,Talala,Kodinar,Una,Dhari,Amreli,Lathi,Savarkundla,Rajula,Mahuva,Talaja,Gariadhar,Palitana,Bhavnagar Rural,Bhavnagar East,Bhavnagar West,Gadhada,Botad,Khambhat,Borsad,Anklav,Umreth,Anand,Petlad,Sojitra,Matar,Nadiad,Mehmedabad,Mahudha,Thasra,Kapadvanj,Balasinor,Lunawada,Santrampur,Shehra,Morva Hadaf,Godhra,Kalol-Panchmahals,Halol,Fatepura,Jhalod,Limkheda,Dahod,Garbada,Devgadhbaria,Savli,Vaghodia,Chhota Udaipur,Jetpur (St),Sankheda,Dabhoi,Vadodara City,Sayajigunj,Akota,Raopura,Manjalpur,Padra,Karjan,Nandod,Dediapada,Jambusar,Vagra,Jhagadia,Bharuch,Ankleshwar,Olpad,Mangrol (ST),Mandvi (St),Kamrej,Surat East,Surat North,Varachha Road,Karanj,Limbayat,Udhna,Majura,Katargam,Surat West,Choryasi,Bardoli,Mahuva (St),Vyara,Nizar,Dangs,Jalalpore,Navsari,Gandevi,Bansda,Dharampur,Valsad,Pardi,Kaprada,Umbergaon'''.split(',')
# total assets of the family, rupees (the 2022 winner of each seat)
A='''Mansa:6612881500 Sidhpur:3726534801 Rajkot_South:1757899705 Dwarka:1155897789 Vaghodia:1119839741 Jamnagar_North:973559222 Dhanera:634652537 Daskroi:614789929 Lathi:581385657 Surat_North:540715015 Bhavnagar_Rural:535208999 Rajula:530573482 Anand:469691951 Unjha:447020795 Kheralu:396214872 Manjalpur:338632127 Jetpur:331944084 Danilimda:326421734 Dabhoi:320714941 Dhrangadhra:313558116 Nikol:290662637 Sanand:219977022 Kutiyana:209403859 Gandhinagar_North:207482027 Kamrej:196975964 Vejalpur:190467908 Shehra:185942503 Junagadh:184072178 Majura:174274927 Bayad:164002899 Vagra:163450840 Visnagar:157384495 Vijapur:153924584 Godhra:134347638 Tharad:130604700 Talala:124739689 Kalol-Gandhinagar:123244200 Mahesana:116434230 Thasra:115870787 Nadiad:110800206 Pardi:109351751 Sayajigunj:107702383 Rajkot_West:100509572 Rajkot_East:97941686 Choryasi:95186681 Savarkundla:94500686 Morbi:92358032 Mandvi:90696946 Sabarmati:86157636 Akota:85628880 Bhavnagar_West:85281993 Himatnagar:85227967 Mangrol_(ST):84506704 Dhoraji:84216405 Ghatlodia:82280688 Khambhat:77489356 Khedbrahma:77472386 Dariapur:77399439 Udhna:69179013 Maninagar:69107735 Una:66739093 Bapunagar:65050412 Bhuj:63392215 Halol:62477641 Dholka:60745643
Khambhalia:59358379 Naranpura:58497729 Kodinar:56335891 Surat_East:56333105 Deesa:56139365 Tankara:53138832 Chanasma:51573555 Katargam:50679368 Olpad:49145155 Chhota_Udaipur:48853609 Mahudha:48252085 Gadhada:48086662 Ankleshwar:47887600 Patan:46040087 Keshod:45569640 Rapar:45256151 Modasa:44374986 Gondal:41484633 Sankheda:40255121 Jamnagar_Rural:39980419 Porbandar:39691720 Raopura:38918575 Kankrej:38530623 Gandevi:38117827 Savli:37920977 Dhari:37524314 Thakkarbapa_Nagar:37434000 Wankaner:37285320 Nandod:36953667 Amreli:35690630 Karjan:34661172 Jalalpore:34488225 Umbergaon:32866468 Balasinor:31747621 Ellisbridge:31521981 Valsad:31404528 Chotila:30711771 Gandhinagar_South:30079485 Jamnagar_South:29846873 Rajkot_Rural:27989092 Asarwa:27590844 Dharampur:26665354 Jamjodhpur:26347474 Jhalod:26150903 Mahuva:24793723 Jasdan:24413639 Anklav:24223978 Bhiloda:23544236 Sojitra:23044667 Umreth:22968947 Idar:22950295 Santrampur:22690045 Karanj:22300638 Somnath:22131827 Bardoli:21655555 Limbdi:21347937 Limbayat:21066861 Jhagadia:20417879 Vadodara_City:20037590 Mahuva_(St):20018546
Dangs:19913199 Surat_West:19838118 Bansda:19821514 Kaprada:19335482 Navsari:18946056 Petlad:18722728 Bharuch:18600244 Dhandhuka:18390581 Kalavad:15629762 Wadhwan:15222987 Jamalpur-Khadia:15174149 Vatva:14478101 Lunawada:14025357 Varachha_Road:13489258 Abdasa:13023913 Fatepura:12758096 Dahod:12714012 Mangrol:12550000 Prantij:12187141 Dahegam:12000979 Matar:11637704 Limkheda:11451198 Danta:11288630 Mandvi_(St):10780874 Kapadvanj:10574489 Naroda:10445884 Jambusar:9999593 Anjar:9931399 Manavadar:9611654 Devgadhbaria:9285295 Dasada:9135468 Palitana:8972311 Amraiwadi:8695913 Botad:8517847 Mehmedabad:8458062 Kadi:7776038 Padra:7022038 Borsad:6792021 Radhanpur:6660000 Kalol-Panchmahals:6650000 Vav:6550147 Visavadar:6497524 Viramgam:6148480 Dediapada:6087000 Morva_Hadaf:5626527 Gandhidham:5021150 Palanpur:4901972 Nizar:4696210 Bhavnagar_East:4305247 Talaja:4080522 Deodar:3781239 Vadgam:3548064 Becharaji:3384190 Jetpur_(St):2744881 Garbada:2152826 Gariadhar:1903940 Vyara:1856590'''
# declared cases: seat|cases|sections of all of them together|other laws
C='''Viramgam|22|504 506 435 395 337 427 143 147 332 124A 115 153A 505 323 188 171F 145 149 153 341 186 452 192 193 353 294B 151 121A 148|GP
Vadgam|10|294 323 353 354 153A 295A 504 505 153 188 117 143 147 341 149 452 192 332 146 186 427|IT,GP,RL,DP
Bansda|5|143 147 148 149 151 152 153A 186 228 307 332 337 341 352 353 427 440 323 504 506 395 450 436 447|DP,GP
Shehra|1|166 366 376 342 354 323 384 511 170 223 468 419 506|PC
Patan|9|507 506 465 467 468 469 500 509 504 307 143 454 457 380 354A 279 323 304|AT,GP
Dediapada|8|354A 506 188 186 505 269 323 504 143 147 427 452 153A 397 148 149 353|IT,DM,GP
Gandhinagar South|6|452 504 193 506 143 341 188|GP
Bhavnagar Rural|3|x|
Jhalod|3|143 147 148 149 323 324 506 333 337 427 187 504 507|
Bharuch|2|147 148 149 323 427 326 143 324 504 506|GP
Daskroi|1|420 465 466 467|
Bayad|1|143 140 148 149 452 435 420 323 504 506|GP
Umreth|3|452 380 427 188 506 323 504|
Dhanera|2|420 406|TX
Rajkot East|1|143 147 149 329 332 353|
Padra|1|143 147 148 149 452 336 323 504 506|AT
Lathi|1|323 354 452 504 506|
Karanj|1|465 468 471 201|
Kutiyana|2|201 224 225A|AR,TD
Balasinor|1|143 147 149 186 332|DP
Ellisbridge|1|143 147 323 341 504 506|
Dabhoi|1|143 147 323 332 336 337 353 186 427|DP
Vejalpur|1|143 147 323 341 504 506|
Kaprada|1|323 504 506|
Rajula|1|507 506 504|
Wankaner|1|186 332 504 506|
Una|1|307 504|
Vav|1|306 506|
Visavadar|1|324 323|
Bhavnagar West|4|x|
Danilimda|2|500 143 341 290 188|GP
Jamalpur-Khadia|2|143 341 290 188 147 149 186|GP,DP
Jamnagar Rural|1|499 500 501 502|
Vijapur|1|500|
Thasra|1||PR
Sanand|1||RL
Majura|1|x|
Porbandar|1|x|
Somnath|1|143 147 148 149|
Visnagar|1|x|'''
# seats whose MLA changed after December 2022. None: his or her affidavit is not in the two reports, so nothing is shown.
BYE={'Vijapur':(144013985,2024),'Manavadar':(9912932,2024),'Khambhat':(71852843,2024),'Vaghodia':(1537602591,2024),'Kadi':(3420583,2025),'Manjalpur':(515283376,2026),'Visavadar':None,'Umreth':None}
# age, debts and education: ADR, "Sitting MLAs from 28 State Assemblies", 18 Dec 2026. seat:age:debts:education (codes as in profile.py; L can read and write)
D="""Dhanera:50:184667946:10 Daskroi:74:8167734:10 Lathi:43:41601070:12 Surat_North:67:34942639:L Rajula:58:53557367:10 Anand:57:11332931:10 Unjha:66:146000592:G+ Kheralu:58:24999083:G+ Jetpur:41:183243263:12 Danilimda:53:0:G+ Dabhoi:62:137987187:D Dhrangadhra:48:79085542:10 Nikol:49:22955513:12 Sanand:37:3681401:12 Gandhinagar_North:39:15550070:PG Vejalpur:51:114110275:PG Kutiyana:50:3808441:8 Junagadh:50:23594927:12
Bayad:47:29869651:PG Vagra:64:6126066:10 Vijapur:66:54617815:G+ Godhra:68:0:12 Tharad:52:1592233:PG Talala:63:8984847:G Kalol-Gandhinagar:54:2985980:8 Mahesana:57:29547098:G+ Thasra:50:9141203:G Nadiad:61:8955454:G Sayajigunj:43:0:PG Rajkot_West:53:9004530:PG Rajkot_East:50:15989530:8 Choryasi:50:1709732:12 Savarkundla:50:27982598:PG
Mandvi:54:5989452:PG Sabarmati:59:0:PHD Akota:49:0:10 Himatnagar:68:202491:G+ Mangrol_(ST):51:41767352:G Dhoraji:70:6036778:PHD Khedbrahma:56:300000:G+ Dariapur:59:0:G Khambhat:45:254289:10 Udhna:60:251550:8 Maninagar:63:7743626:PG Una:59:16452595:12 Bapunagar:54:10622295:12 Bhuj:66:1024000:5 Halol:58:0:G+ Dholka:63:590000:G Khambhalia:57:282478:10 Naranpura:60:2315297:12 Surat_East:61:0:12 Tankara:63:15127538:10 Chanasma:52:5362079:12
Katargam:55:6041990:10 Olpad:52:18909886:12 Chhota_Udaipur:51:1870887:12 Gadhada:52:119600:G Patan:53:3083190:PHD Keshod:63:0:L Rapar:55:5078665:8 Modasa:68:23941403:10 Gondal:54:750000:10 Sankheda:66:5109721:10 Jamnagar_Rural:60:2528068:G+ Raopura:59:2987818:PG Kankrej:50:1850000:12 Savli:43:3043470:12 Dhari:58:11639519:G Thakkarbapa_Nagar:54:455900:10 Wankaner:63:0:5 Nandod:54:4180000:PG Karjan:53:1250000:12 Jalalpore:63:7856310:10 Umbergaon:71:1500000:8 Balasinor:72:690470:G+ Ellisbridge:63:0:G+ Valsad:64:538758:PG Chotila:62:3000000:10 Gandhinagar_South:47:1481514:12 Jamnagar_South:44:14817413:12
Rajkot_Rural:47:1602000:G Dharampur:55:0:G Jamjodhpur:38:1490155:10 Jhalod:52:2721519:12 Mahuva:64:2000000:8 Anklav:46:1543928:D Sojitra:53:0:12 Idar:70:1500000:G Karanj:55:5448166:12 Somnath:42:1263359:G Bardoli:51:2577012:10 Limbdi:58:0:10 Limbayat:46:4332129:G Jhagadia:46:3000000:8 Mahuva_(St):65:1300000:8 Dangs:48:4412692:10 Surat_West:57:3401428:G+ Bansda:46:1275000:PG Kaprada:58:457000:8 Navsari:55:1790784:D Bharuch:60:0:10 Dhandhuka:63:2131564:8 Santrampur:51:5378000:PHD Lunawada:61:497432:G Mangrol:64:0:10
Kalavad:64:3379200:G Wadhwan:50:1450000:G Jamalpur-Khadia:56:0:10 Prantij:44:0:G Dahegam:51:666000:G+ Vatva:64:3120721:10 Varachha_Road:59:1025000:8 Abdasa:58:1580000:L Dahod:40:228677:G+ Matar:53:0:L Limkheda:42:2807516:PG Danta:53:1500000:8 Mandvi_(St):55:2749374:G+ Kapadvanj:35:813000:12 Naroda:29:4624247:G+ Jambusar:50:7170000:PG Manavadar:62:352000:12 Devgadhbaria:67:0:10 Dasada:51:1290574:D Palitana:50:0:12 Amraiwadi:54:2000000:PG Botad:45:2803689:G+ Mehmedabad:46:0:G Padra:44:27000:G+ Radhanpur:67:960000:L Kalol-Panchmahals:59:695000:10 Viramgam:29:200000:G Dediapada:34:0:G
Morva_Hadaf:39:0:12 Gandhidham:34:530090:G Palanpur:51:265421:G Bhavnagar_East:47:0:G Talaja:48:0:10 Deodar:60:1005953:12 Vadgam:42:0:G+ Kadi:65:46000:G Becharaji:60:381000:G Jetpur_(St):47:0:G Garbada:47:0:8 Gariadhar:39:0:8 Vyara:49:0:PG Mansa:64:2338556900:10 Sidhpur:61:125949471:G Rajkot_South:57:86587916:5 Vaghodia:56:383906411:10 Dwarka:66:17486700:L Manjalpur:62:0:10"""
L=[('376','બળાત્કાર'),('307','હત્યાનો પ્રયાસ'),('304','સાપરાધ મનુષ્યવધ'),('306','આપઘાતની દુષ્પ્રેરણા'),('395 397','ધાડ કે લૂંટ'),('384','ખંડણી'),('366','અપહરણ'),('354 354A 509','મહિલા પર હુમલો કે છેડતી'),('124A 121A','રાજદ્રોહ અને સરકાર સામે કાવતરું'),('406 419 420','છેતરપિંડી અને વિશ્વાસઘાત'),('465 466 467 468 469 471','બનાવટી દસ્તાવેજ'),('380 454 457','ચોરી અને ઘરફોડ'),('435 436','આગ લગાડવી'),('332 333 353','સરકારી કર્મચારી પર હુમલો'),('323 324 326 329 336 337 352','મારામારી'),('140 143 145 146 147 148 149 151 152','ગેરકાયદે ટોળું અને તોફાન'),('153 153A 295A 505','ઉશ્કેરણી'),('447 450 452','ઘરમાં કે જગ્યામાં ઘૂસવું'),('341 342','ગેરકાયદે રોકવું'),('504 506 507','ધમકી અને અપમાન'),('427 440','તોડફોડ અને નુકસાન'),('499 500 501 502','બદનક્ષી'),('192 193','ખોટા પુરાવા'),('201','પુરાવાનો નાશ'),('223 224 225A','કસ્ટડીમાંથી ભાગવું કે ભગાડવું'),('166 170','સરકારી હોદ્દાનો દુરુપયોગ'),('186 187 188','સરકારી હુકમ કે કામમાં અડચણ'),('294 294B','અશ્લીલ ભાષા'),('290','જાહેર ઉપદ્રવ'),('269','ચેપ ફેલાય એવી બેદરકારી'),('279','બેફામ વાહન'),('171F','ચૂંટણીનો ગુનો')]
LAW={'PC':'ભ્રષ્ટાચાર નિવારણ કાયદો','AT':'એટ્રોસિટી કાયદો','AR':'હથિયાર કાયદો','TD':'ટાડા કાયદો','DP':'જાહેર મિલકત નુકસાન કાયદો','PR':'દારૂબંધી કાયદો','RL':'રેલવે કાયદો','GP':'પોલીસ કાયદો','DM':'આપત્તિ વ્યવસ્થાપન કાયદો','IT':'આઈટી કાયદો','TX':'આવકવેરા કાયદો'}
MINOR={'115','117','228','511'}  # abetment, attempt and contempt sections that only go with another one
# what the affidavit lists as convictions, and what courts have decided since (source in brackets)
X={'Viramgam':['1 કેસમાં 2018માં સજા થઈ હતી (વિસનગર). સુપ્રીમ કોર્ટે એપ્રિલ 2022માં એના પર સ્ટે આપ્યો.','ફેબ્રુઆરી 2025માં ગુજરાત સરકારે પાટીદાર આંદોલનના 9 કેસ પાછા ખેંચ્યાનું જાહેર કર્યું.'],
'Vadgam':['2 કેસમાં 2022માં સજા થઈ હતી. એમાંથી મહેસાણા રેલીના કેસમાં સેશન્સ કોર્ટે 29 માર્ચ 2023ના રોજ નિર્દોષ છોડ્યા.','2016 અને 2017ના બીજા 2 કેસમાં પણ અમદાવાદની કોર્ટે નિર્દોષ છોડ્યા (નવેમ્બર 2023 અને જાન્યુઆરી 2024).'],
'Patan':['યુનિવર્સિટીનાં મહિલા અધ્યાપકની ફરિયાદ (જાતીય સતામણી, ધમકી, બદનક્ષી) ગુજરાત હાઈકોર્ટે ઑક્ટોબર 2021માં રદ કરી હતી.'],
'Kutiyana':['1 કેસમાં 20 એપ્રિલ 2022ના રોજ 1 વર્ષ 6 મહિનાની સજા થઈ હતી (રાજકોટની કોર્ટ). એની સામે અપીલ કરી છે.'],
'Dabhoi':['આ કેસમાં 27 સપ્ટેમ્બર 2000ના રોજ 1 વર્ષની સજા થઈ હતી (વડોદરાની કોર્ટ). સોગંદનામા પ્રમાણે હાઈકોર્ટમાં અપીલ બાકી હતી.'],
'Dediapada':['આ સોગંદનામા પછીનો કેસ: વન વિભાગના કર્મચારીઓ પર હુમલો અને ખંડણીના 2023ના કેસમાં જૂન 2026માં 7 વર્ષની સજા થઈ. હાઈકોર્ટમાં અપીલ કરી છે.']}
def what(sec,law):
    s=sec.split(); o=[]; used=set()
    for k,t in L:
        h=[x for x in k.split() if x in s]
        if h: o.append(f"{t} ({', '.join(h)})"); used|=set(h)
    assert set(s)-used<=MINOR,(set(s)-used)
    return o+[LAW[x] for x in law.split(',') if x]
def rows(ministers):
    a={k.replace('_',' '):int(v) for k,v in (x.rsplit(':',1) for x in A.split())}; assert set(a)==set(SEATS) and len(SEATS)==182,(set(a)^set(SEATS))
    c={x.split('|')[0]:x.split('|') for x in C.split('\n')}; assert len(c)==40 and set(c)<=set(SEATS)
    avg=sum(a.values())/182/1e7; rich=sum(v>=1e7 for v in a.values()); print('MLAs 2022: average crore',round(avg,3),'crorepatis',rich,'with cases',len(c)); assert int(avg*100)==1641 and rich==151
    from profile_words import E
    d={x[0].replace('_',' '):x for x in (y.rsplit(':',3) for y in D.split())}; assert set(d)<=set(SEATS),(set(d)-set(SEATS))
    miss=[]; o={}
    for n,s in enumerate(SEATS,1):
        i=f'm{n}'
        if i in ministers or s in BYE and not BYE[s]: continue
        v,y=BYE.get(s,(a[s],2022)); q=c.get(s) if s not in BYE or s=='Vijapur' else None
        o[i]={'a':v,'w':y,'k':int(q[1]) if q else 0,**({'q':what(q[2],q[3])} if q else {}),**({'x':X[s]} if s in X else {}),'s':'ADR, ડિસેમ્બર 2026'}
        if s in d: o[i].update(g=int(d[s][1]),d=int(d[s][2]),e=E[d[s][3]])
        else: miss.append(s)
        if s=='Shehra': o[i].pop('q'); o[i]['c']=['ADR ના ડિસેમ્બર 2026ના રિપોર્ટમાં આ સોગંદનામું સ્પષ્ટ ન હોવાથી ગણાયું નથી, એટલે કેસની વિગત અહીં મૂકી નથી.']; o[i]['s']='ADR, 2022'; o[i]['g']=72 # born 1 June 1950 (PRS gives the same age)
    print('without age and education:',miss)
    return o
