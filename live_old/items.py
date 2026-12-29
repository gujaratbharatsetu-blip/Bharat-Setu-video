R='/home/claude/repo/'
V=R+'videos/2026-12-'
# key, file, date, place, red line, grey line, sad(original logo)
I=[
('bhayavadar',V+'25-bhayavadar-raktdan/BharatSetu_Bhayavadar_Raktdan_16x9.mp4',25,'ભાયાવદર, ઉપલેટા','દીકરી ગઈ, પણ આજેય','જીવ બચાવે છે!',1),
('dipdo',V+'25-rajkot-zoo-dipdo/rajkot_zoo_dipdo_16x9.mp4',25,'રાજકોટ','ઝૂમાં ઘૂસ્યો દીપડો!','બહાર કેમ નથી જતો?',0),
('navagam',V+'25-navagam-khataro/long_16x9.mp4',25,'નવાગામ, રાજકોટ','ખટારો ગટરમાં!','પહેલાં કોણ પડ્યું હતું?',0),
('choki',V+'25-choki-sorath/choki_sorath_16x9.mp4',25,'ચોકી સોરઠ, જૂનાગઢ','લગ્ન બાકી, કરિયાવર હાજર!','દીકરીઓ કેટલી?',0),
('akhilesh',V+'25-rajkot-akhilesh/long_16x9.mp4',25,'રાજકોટ','ખલનાયક કોણ?','અખિલેશ યાદવનો જવાબ',0),
('patang',R+'jetpur_patang_dori_16x9.mp4',25,'બાપુની વાડી, જેતપુર','પતંગ કોઈનો,','ટાંકા ગૌરવને!',1),
('ladi',V+'24-jetpur-ladi-road/1_YouTube_Long_Jetpur_LadiRoad_16x9.mp4',24,'લાદી રોડ, જેતપુર','નળ ખોલો તો લાલ પાણી!','સાહેબ, એક ગ્લાસ?',0),
('babra',V+'24-babra-truck-scooter/BharatSetu_Babra_Truck_Scooter_16x9.mp4',24,'બાબરા, અમરેલી','વળાંકમાં ટક્કર!','દયારામ સર્કલે શું થયું?',1),
('jafpani',V+'24-jafrabad-pani/BharatSetu_Jafrabad_Pani_16x9.mp4',24,'જાફરાબાદ, અમરેલી','15 દિવસે પાણી!','હવે નળમાં પાણી કે હવા?',0),
('ig',V+'24-jamnagar-ig-visit/BharatSetu_Jamnagar_IG_Visit_16x9.mp4',24,'જામનગર','ઓચિંતી એન્ટ્રી!','IG નિર્લિપ્ત રાય જામનગરમાં',0),
('manthan',V+'24-rajkot-manthan-bhakti/BharatSetu_Rajkot_Manthan_Bhakti_16x9.mp4',24,'રાજકોટ','ભક્તિએ હાઈકોર્ટમાં શું કહ્યું?','પ્રેમલગ્નમાં ટ્વિસ્ટ',0),
('hadka',V+'24-rajkot-hadka/BharatSetu_Rajkot_Hadka_16x9.mp4',24,'સોખડા, રાજકોટ','દાટેલાં હાડકાં વેચાયાં?','સોખડામાં ગંભીર આક્ષેપ',0),
('khada',V+'24-dhoraji-khada/BharatSetu_Dhoraji_Khada_16x9.mp4',24,'વોર્ડ 1, ધોરાજી','ખાડામાં કાર,','ઊંઘમાં તંત્ર!',0),
('netra',V+'24-jafrabad-netracamp/BharatSetu_Jafrabad_NetraCamp_16x9.mp4',24,'જાફરાબાદ, અમરેલી','આંખનું ઓપરેશન મફત!','પણ મોટું ઓપરેશન આવે તો?',0),
('dungar',V+'24-dungar-snehmilan/BharatSetu_Dungar_Snehmilan_16x9.mp4',24,'ડુંગર, રાજુલા','35 વર્ષે ફરી ક્લાસમાં!','માથાં કોની સામે ઝૂક્યાં?',0),
('shiyalbet',V+'24-shiyalbet-pani/BharatSetu_Shiyalbet_Pani_16x9.mp4',24,'શિયાળબેટ, જાફરાબાદ','પાઇપલાઇન ખોવાઈ ગઈ!','શિયાળબેટ તરસ્યું',0),
('panchvati',V+'24-jetpur-panchvati/BharatSetu_Jetpur_Panchvati_16x9.mp4',24,'પંચવટી સોસાયટી, જેતપુર','રસ્તા પર નદી!','4 દિવસથી લાઈન તૂટેલી',0),
('ajidem',V+'24-ajidem-lanch/BharatSetu_Ajidem_Lanch_16x9.mp4',24,'આજીડેમ, રાજકોટ','કલમ ન લગાડવાના ₹5 લાખ?','પોલીસ કર્મચારી ક્યાં?',0),
('chhatadiya',V+'23-chhatadiya/BharatSetu_Chhatadiya_16x9.mp4',23,'છતડીયા, ધારી','આખું ગામ પોલીસ સ્ટેશને!','ઝઘડો કોની વચ્ચે?',0),
('timbi',V+'23-timbi-gauchar/BharatSetu_Timbi_Gauchar_16x9.mp4',23,'ટીંબી, જાફરાબાદ','ગૌચર ગાયનું, રાજ બાવળનું!','પત્ર કોણે લખ્યો?',0),
('vijpadi',V+'23-vijpadi-hatya/BharatSetu_Vijpadi_ClearFace_16x9.mp4',23,'વીજપડી, સાવરકુંડલા','રાત્રે ધમકી, સવારે હત્યા!','વીજપડીમાં શું થયું?',1),
('mayur',V+'23-mayur-changani-jamin/BharatSetu_Mayur_Changani_Jamin_16x9.mp4',23,'મહુવા, ભરૂચ','ખેડૂતપુત્ર મયુરને જામીન!','ફરિયાદી કોણ?',0),
('rcc',V+'23-rajula-rcc-road/BharatSetu_Rajula_RCC_Road_16x9.mp4',23,'રાજુલા, અમરેલી','₹80 લાખનો રોડ,','પણ કામ પૂરું?',0),
('sinhbal',V+'23-jasadhar-sinhbal/BharatSetu_Jasadhar_Sinhbal_16x9.mp4',23,'જસાધાર, ગીર સોમનાથ','ખોળામાં સિંહબાળ,','પછી આવ્યું તેડું!',0),
('gondal',V+'23-gondal-cm/BharatSetu_Gondal_CM_16x9.mp4',23,'ગોંડલ, રાજકોટ','એક કપડું, બે કાયદા?','ગોંડલમાં CM ભૂપેન્દ્ર પટેલ',0),
]
D=V+'25-'
NEW=[
('atul',V+'26-jetpur-atul-gohil/1_YouTube_Long_Jetpur_Atul_Gohil_16x9.mp4',26,'નવાગઢ, જેતપુર','ચાલતા ચાલતા ઢળી પડ્યા!','41 વર્ષના અતુલભાઈ ગોહિલ',1),
('putlu',D+'dhoraji-putlu/1_YouTube_Long_Dhoraji_Putlu_16x9.mp4',25,'ધોરાજી, રાજકોટ','વકીલનું પૂતળું ભડભડ!','જેલ ગયા, તો બહાર કેમ?',0),
('settlement',D+'ajidem-settlement/1_YouTube_Long_AjiDem_16x9.mp4',25,'આજી ડેમ, રાજકોટ','સેટલમેન્ટની દુકાન?','યુવકનો આક્ષેપ',0),
('jaliya',D+'jaliya-talav/1_YouTube_Long_Jaliya_Talav_16x9.mp4',25,'જાળીયા, ગારિયાધાર','પરમિટ માંગી, મળ્યો પાઇપ?','ફરિયાદમાં ગંભીર આરોપ',0),
('bagdana',D+'bagdana-rasta/Bagdana_Rasta_16x9.mp4',25,'બગદાણા, મહુવા','ભક્તો તૈયાર,','રસ્તો ક્યારે?',0),
('battery',D+'amreli-police-hq-gadi/amreli_police_hq_gadi_16x9.mp4',25,'અમરેલી','ગાડીની બેટરી ગાયબ?','ડ્રાઈવરનો આક્ષેપ',0),
('velakot',D+'velakot-dipdo/velakot_dipdo_16x9.mp4',25,'વેળાકોટ, ગીર ગઢડા','આંગણામાં દીપડો!','પાંજરું ક્યારે આવ્યું?',0),
]
OLD=[x for x in I if x[2]>=24]
I=NEW
