# BHARAT SETU image library (reuse before generating new)

| File | What it shows | Style | Made for |
|---|---|---|---|
| mughal-bhag1/babur.jpg | Babur, Mughal miniature portrait (public domain, British Museum) | real painting | Mughal ભાગ 1 |
| mughal-bhag1/px_crown.jpg | 13-year-old Akbar being crowned in a garden, courtiers bowing | Pixar 3D | Mughal ભાગ 1 |
| mughal-bhag1/px_humrun.jpg | Humayun fleeing on horseback across a desert at sunset | Pixar 3D | Mughal ભાગ 1 |
| mughal-bhag1/px_army.jpg | Mughal cavalry coming down from snowy Afghan mountains | Pixar 3D | Mughal ભાગ 1 |
| mughal-bhag1/px_baburyoung.jpg | 11-year-old Babur on a big throne in Fergana | Pixar 3D | Mughal ભાગ 1 |
| mughal-bhag1/px_kabul.jpg | Babur on a hill above Kabul looking east | Pixar 3D | Mughal ભાગ 1 |
| mughal-bhag1/px_panipat.jpg | Battle of Panipat: cannons vs war elephants | Pixar 3D | Mughal ભાગ 1 |
| mughal-bhag1/px_baburold.jpg | Old Babur alone in an Agra garden at sunset | Pixar 3D | Mughal ભાગ 1 |
| mughal-bhag1/px_shersha.jpg | Sher Shah Suri victorious on a rearing horse | Pixar 3D | Mughal ભાગ 1 |
| mughal-bhag1/px_amarkot.jpg | Amarkot fort at night, newborn baby (Akbar) in a royal tent | Pixar 3D | Mughal ભાગ 1 |
| mughal-bhag1/px_stairs.jpg | Library stairs with fallen turban and books, oil lamp | Pixar 3D | Mughal ભાગ 1 |
| mughal-bhag1/px_surat.jpg | Busy 16th-century Surat port, pilgrims and merchants | Pixar 3D | Mughal ભાગ 1 |
| mughal-bhag1/px_court.jpg | Akbar's court with Birbal, Tansen, Todar Mal | Pixar 3D | Mughal ભાગ 1 |
| mughal-bhag1/px_english.jpg | English ship and traders landing at Surat (early 1600s) | Pixar 3D | Mughal ભાગ 1 |
| mughal-bhag1/px_shahjahan.jpg | Old Shah Jahan looking at the Taj Mahal from Agra Fort | Pixar 3D | Mughal ભાગ 1 |

## People
- `assets/people/hirabhai_solanki_mla_rajula_jafrabad.jpg`: Hirabhai Solanki, MLA Rajula-Jafrabad (portrait, black shirt), from user, Dec 2026
- `assets/people/hirabhai_solanki_mla_2.jpg`: Hirabhai Solanki, office photo with tea cup (avoid for complaint stories)

## Brand
- `assets/brand/bharat_setu_logo.png`: original BHARAT SETU logo (never alter)
- `assets/brand/BharatSetu_Intro_CleanWhite_9x16.mp4` / `_16x9.mp4`: approved logo intro (clean white, red line, logo rises, sponsor ad slot below), 4.9 s, with music + welcome voice
- `assets/brand/welcome_voice.wav`: reusable voice line "નમસ્કાર, ભારત સેતુ ન્યૂઝમાં આપનું સ્વાગત છે" (Ritesh), starts at 1.45 s in the intro
- `assets/brand/s3music.wav`: clean intro music (pluck chord + soft note)
- `tools/intro_cleanwhite.py`: renderer for the intro; set AD (sponsor image) or AD_TXT to change the ad slot
- **FINAL INTRO (always use):** `assets/brand/BharatSetu_RedIntro_9x16.mp4` / `_16x9.mp4` (4.3 s: original red sting, tone first, welcome voice at 0.35 s). Raw parts: `RedLogo_9x16.mp4`, `RedLogo_16x9.mp4`, `redlogo.wav` (tone, use at volume 0.55), `welcome_voice.wav`.
- The clean-white intro files above are rejected; do not use them.
- `assets/brand/closing_voice.wav`: reusable closing line "તમારા વિસ્તારના સ્થાનિક સમાચાર જોવા માટે અત્યારે જ ફોલો કરો ભારત સેતુ ન્યુઝને" (Ritesh voice); append after the reporter line instead of generating it

## Generated (AI, symbolic, 13 Dec 2026 top-5 bulletin) — reuse, do not regenerate
Each is labelled "પ્રતીકાત્મક તસવીર" in video. Generated with Seedream via ElevenLabs (credits already spent).
- `assets/generated/2026-12-13-top5/botad_sewage_plant_locked_symbolic.png`: locked, idle municipal sewage plant with padlocked gate (Botad story; reuse for any sewage/plant-closure story)
- `assets/generated/2026-12-13-top5/surat_manja_parcels_symbolic.png`: Surat warehouse, boxes of manja spools, two police constables out of focus (Chalthan / manja seizure stories; face-blur if reused)
- `assets/generated/2026-12-13-top5/cold_foggy_morning_symbolic.png`: foggy cold morning with roadside fire and tea stall (weather / winter stories)

## Graphics and thumbnails (14 Dec 2026)
- `assets/graphics/gujarat_map_navy.png`: Gujarat outline map, navy fill, 1397x1120; Jetpur pin at about (550, 711) px; reuse for any Gujarat location pin
- `assets/thumbnails/jetpur_murder_thumbnail_16x9.jpg` / `jetpur_murder_cover_9x16.jpg`: Jetpur Helipad ground murder story (accused Riyaz Kadri), reporter Nayan Ravrani
- `assets/thumbnails/jetpur_daru_post_4x5.jpg` / `jetpur_daru_story_9x16.jpg`: Jetpur liquor raid news card (₹5.83 lakh, 2 arrested, 10 absconding), source Jetpur City Police press note 13 Dec 2026
- `assets/thumbnails/rajula_snehmilan_thumbnail_16x9.jpg` / `rajula_snehmilan_cover_9x16.jpg`: Rajula-Jafrabad Congress Sneh Milan (Paresh Dhanani face), 14 Dec 2026
- `assets/thumbnails/sultanpur_ganja_thumbnail_16x9.jpg` / `sultanpur_ganja_cover_9x16.jpg`: Sultanpur (Gondal) SOG ganja seizure, accused Jivanbhai Babariya (police photo), 108 g ganja vs ₹20,000 bike, 15 Dec 2026
- `assets/thumbnails/amreli_ashva_thumbnail_16x9.jpg` / `amreli_ashva_cover_9x16.jpg`: Amreli police horse purchase camp (11 horses, up to ₹4.25 lakh), reporter Rasid Sumra, 15 Dec 2026

## Generated (AI, symbolic, 15 Dec 2026) — reuse, do not regenerate
Label "પ્રતીકાત્મક તસવીર" in video. Seedream 5 Pro via ElevenLabs.
- `assets/generated/2026-12-15-junagadh/checkdam_repair_symbolic.jpg`: rural Saurashtra check dam with fresh cement repair, sand bags, shovel (check dam / irrigation / water-works stories)
- `assets/generated/2026-12-15-junagadh/govt_office_files_cash_symbolic.jpg`: old govt office desk, files tied with red tape, rubber stamp, ₹500 notes under a file (bribery / corruption / ACB stories)
- `assets/thumbnails/junagadh_lanch_thumbnail_16x9.jpg` / `junagadh_lanch_cover_9x16.jpg`: Junagadh Panchayat-Irrigation officer Rajeshkumar Chavda ₹10,000 bribe story, 15 Dec 2026

## Dhoraji stray dogs (saved 15 Dec 2026, reuse, do not regenerate)
Label "પ્રતીકાત્મક ગ્રાફિક" in video.
- `assets/generated/2026-12-12-dhoraji-dogs/stray_dogs_angry_symbolic.jpg`: pack of angry street dogs at sunset, Pixar 3D
- `assets/generated/2026-12-12-dhoraji-dogs/school_children_scared_dogs_symbolic.jpg`: scared school children, street dogs behind, Pixar 3D
- `assets/generated/2026-12-12-dhoraji-dogs/palika_officer_sleeping_symbolic.jpg`: officer asleep at desk, dogs chasing people outside, Pixar 3D
- `assets/thumbnails/dhoraji_shwan_cctv_thumbnail_16x9.jpg` / `dhoraji_shwan_cctv_cover_9x16.jpg`: Dhoraji CCTV dog attack on girl beside mother, reporter Nayan Ravrani
- `assets/rail/cartoon_20942.jpg` (with text) / `cartoon_20942_raw.png` (no text): colour editorial cartoon of an overcrowded sleeper coach, helpless passenger with ticket and phone, empty TTE chair, RPF constable writing and walking off; no real faces; reuse for any train-crowding / RailMadad story
- `assets/rail/satire_card_20942_s3.jpg`: real-photo satire card, train 20942 (crowd, S3 board, RPF jawan)
- 2026-12-17: videos/2026-12-17/train20942_news_9x16.mp4 (ટ્રેન 20942 ન્યૂઝ, 9:16), assets/thumbnails/train20942_cover_9x16.jpg, train20942_thumbnail_16x9.jpg (RPF જવાન ચહેરો)
- 2026-12-17: videos/2026-12-17/train20942_news_16x9.mp4 (YouTube long)
- 2026-12-17: videos/2026-12-17-jafrabad-zinga/ (જાફરાબાદ ઝીંગા, US વેપાર કરાર, 9:16 + 16:9), assets/thumbnails/jafrabad_zinga_thumbnail_16x9.jpg, jafrabad_zinga_cover_9x16.jpg (હમીરભાઈ સોલંકી, કનૈયાલાલ સોલંકી)
- 2026-12-17: videos/2026-12-17-rajula-okha-bus/ (રાજુલા-ઓખા સ્લીપર બસ, 9:16 + 16:9 + _yt), assets/thumbnails/rajula_okha_bus_thumbnail_16x9.jpg, rajula_okha_bus_cover_9x16.jpg (હીરાભાઈ સોલંકી + બસ)
- 2026-12-18: videos/2026-12-18-rajkot-dumper/ (રાજકોટ સાત હનુમાન રોંગ સાઈડ ડમ્પર અકસ્માત, 9:16 + 16:9), assets/thumbnails/rajkot_dumper_thumbnail_16x9.jpg, rajkot_dumper_cover_9x16.jpg (ઘટનાસ્થળ, પસાર થતા વ્યક્તિ + ડમ્પર; ચહેરો ડ્રાઈવર નથી), reporter Nayan Ravrani
- 2026-12-18: videos/2026-12-18-dhoraji-mahi/ (ધોરાજીની માહી અંટાળા, NCC એર વિંગ રાષ્ટ્રીય કેમ્પ, 9:16 + 16:9), assets/thumbnails/dhoraji_mahi_thumbnail_16x9.jpg, dhoraji_mahi_cover_9x16.jpg; assets/people/mahi_antala_ncc_dhoraji.jpg (Mahi Antala in NCC uniform, from user)

## Plastic (polymer) note story, 19 Dec 2026 — reuse
- `assets/people/sanjay_malhotra_rbi_governor_cutout.png`: RBI Governor Sanjay Malhotra, background removed (from user photo)
- `assets/stock/unsplash/`: free Unsplash photos (rupee notes, coins, cotton field/boll, plastic bottles/river, Indian men on phones, washing machine; `counting.jpg` shows US dollars, avoid for India stories)
- `assets/thumbnails/plastic_note_thumbnail_16x9.jpg` / `plastic_note_cover_9x16.jpg`: white official style (Ahmedabad-Media-like layout, BHARAT SETU branding)
- `assets/thumbnails/derdi_hamlo_thumbnail_16x9.jpg` / `derdi_hamlo_cover_9x16.jpg`: Derdi Dhar Awas Yojana (Jetpur) attack on family, 2 injured referred to Junagadh, reporter Nayan Ravrani, 19 Dec 2026

- `assets/thumbnails/jetpur_kankiya_thumbnail_16x9.jpg` / `jetpur_kankiya_cover_9x16.jpg`: Jetpur Kankiya Plot murder (Faizal Pathan, 30, near HDFC Bank), police jeep + ambulance frames, no face photo (user asked not to use the victim photo), reporter Nayan Ravrani, 19 Dec 2026

## Kagvadar peacock story, 19 Dec 2026
- `videos/2026-12-19-kagvadar-mor/` (કાગવદર, વીણા એનર્જી પવનચક્કી લાઈનમાં મોરનું મોત, 9:16 + 16:9 + 16:9_yt), reporter Rasid Sumra
- `assets/thumbnails/kagvadar_mor_thumbnail_16x9.jpg` / `kagvadar_mor_cover_9x16.jpg` (સ્થાનિક રહીશનો ચહેરો + મૃત મોર, "૪ મહિના = ૪ મોર")
- `tools/news_build_kagvadar.py`, `news_audio_kagvadar.py`, `news_thumb_kagvadar.py`: full locked-format renderer (hook, body graphics with map pin, number card, route card, stamps, question card, demand chips, bite tags, reporter card, ticker), synthesized SFX (whoosh/ding/pop/stamp) and music bed; reuse as the template for the next story
- `tools/fonts/`: Noto Sans Gujarati 700/900 and Hind Vadodara 600/700 (Gujarati + Latin digits merged)
- End card: last 5.3 s of the previous video (e.g. Derdi Hamlo) reused as is, with `closing_voice.wav`

## Vadhera Agniveer welcome, 19 Dec 2026
- `videos/2026-12-19-vadhera-agniveer/` (વઢેરા, જાફરાબાદ: અગ્નિવીર ધર્મેશભાઈ બાંભણિયાનું ભવ્ય સ્વાગત, 9:16 88.5 s + 16:9_yt), reporter Rasid Sumra; clip audio muted (DJ film songs, copyright)
- `assets/people/dharmesh_bambhaniya_agniveer_vadhera.jpg`: Dharmeshbhai Bambhaniya, Agniveer, in uniform (frame from reporter's clip)
- `assets/thumbnails/vadhera_agniveer_thumbnail_16x9.jpg` / `vadhera_agniveer_cover_9x16.jpg`
- `tools/news_build_vadhera.py`: renderer with person card, flag icon, phone icon card (adds to the Kagvadar template)
- Note: the "→" sign is not in the Gujarati fonts (renders as a box); use "+" or draw arrows

## Dhoraji garbage allegation, 19 Dec 2026 (white-card theme, like the plastic-note story)
- `videos/2026-12-19-dhoraji-kachro/` (ધોરાજી નગરપાલિકા, કચરાના નામે ₹32 લાખનો કથિત આક્ષેપ, AAP/ASAP નેતા ધાર્મિક માથુકિયા; 9:16 + 16:9, 99.6 s), reporter Nayan Ravrani
- `assets/people/dharmik_mathukiya_asap.jpg`: Dharmik Mathukiya, ASAP state president (frame from his statement video)
- `assets/thumbnails/dhoraji_kachro_thumbnail_16x9.jpg` / `dhoraji_kachro_cover_9x16.jpg`: white official thumbnail style (grey line, red-outlined key pill, navy tilted pill, person, red bottom bar, logo in white box)
- `tools/news_build_whitecards.py`: renderer with the white-card theme (list_card with coloured header + tick/cross rows, calc_card for allegation arithmetic, source_card for "side not known"); `tools/news_thumb_whitetheme.py`: white thumbnail template

## Visavadar MLA office fire, 21 Dec 2026
- `videos/2026-12-21-visavadar-office-aag/` (વિસાવદર, જૂનાગઢ: ધારાસભ્ય ગોપાલ ઇટાલિયાના કાર્યાલયમાં આગ અને ચોરી; 9:16 + 16:9, 88.2 s), no reporter named; sources: AAP press note, police statement
- `assets/thumbnails/visavadar_aag_thumbnail_16x9.jpg` / `visavadar_aag_cover_9x16.jpg`
- `tools/news_build_visavadar.py`: renderer with icon panels (fuse, door, petrol, fire, pc, file, cctv, police), 16:9 clip-left/cards-right layout, end card; `tools/news_audio_visavadar.py`, `tools/news_thumb_visavadar.py`

## Posters
- `assets/posters/mitra_card_post_4x5.jpg` / `mitra_card_story_9x16.jpg`: ડિજિટલ મીડિયા મિત્ર કાર્ડ, Surat team, 21 Dec 2026

- `assets/brand/BharatSetu_YouTube_Banner.jpg`: YouTube channel banner 2560x1440, slogan "જનતાનો અવાજ, સત્તા સુધીનો સેતુ" (21 Dec 2026); drawn by `tools/youtube_banner.py`
- `tools/news_build_visavadar.py`: renderer with icon panels (fuse, door, petrol, fire, pc, file, cctv, police), 16:9 clip-left/cards-right layout, end card; `tools/news_audio_visavadar.py`, `tools/news_thumb_visavadar.py`

## Jafrabad triple accident, 21 Dec 2026
- `videos/2026-12-21-jafrabad-triple-accident/` (જાફરાબાદ, સામા કાંઠા: ટ્રક અને બે બાઈકનો ટ્રિપલ અકસ્માત, 1 મોત, 2 ઈજાગ્રસ્ત; 9:16 + 16:9, 67 s), reporter Rasid Sumra
- `assets/thumbnails/jafrabad_triple_thumbnail_16x9.jpg` / `jafrabad_triple_cover_9x16.jpg`
- `tools/news_build_jafrabad.py` (icons: ambulance, truck, tractor, bike, hospital; toll cards), `news_audio_jafrabad.py`, `news_thumb_jafrabad.py`

## Hemal-Dudhala highway accident, 21 Dec 2026
- `videos/2026-12-21-hemal-dudhala-accident/` (જાફરાબાદ, હેમાળ-દુધાળા: કાર-બાઈક અકસ્માત, 2 મોત; 9:16 + 16:9, 82 s), reporter Rasid Sumra
- `assets/thumbnails/hemal_dudhala_thumbnail_16x9.jpg` / `hemal_dudhala_cover_9x16.jpg`
- `tools/news_build_hemal.py` (icons: car, man, woman; bite section), `news_audio_hemal.py`, `news_thumb_hemal.py`

## Rajkot Sahajanand Vatika dharna, 22 Dec 2026
- `videos/2026-12-22-rajkot-sahajanand-vatika/` (રાજકોટ, કાલાવડ રોડ: સહજાનંદ વાટિકા સોસાયટીના રહેવાસીઓના ધરણા; 9:16 + 16:9, 78 s), reporter Indrajit Sayariya
- `assets/thumbnails/rajkot_sahajanand_thumbnail_16x9.jpg` / `rajkot_sahajanand_cover_9x16.jpg` (white style, cut-out person)
- `tools/news_build_rajkot_vatika.py` (icons: road, drop, light, cal, neta; 9:16 footage 1400 px high with pan, logo and chips lowered), `news_audio_rajkot_vatika.py`, `news_thumb_rajkot_vatika.py`

## Rajkot vehicle-text ban, Gujarat High Court, 22 Dec 2026
- `videos/2026-12-22-rajkot-vahan-lakhan-hc/` (રાજકોટ: વાહનો પરના લખાણના પ્રતિબંધને હાઈકોર્ટમાં પડકાર; 9:16 + 16:9, 88 s), reporter Indrajit Sayariya; YouTube long: https://youtu.be/A0D4CZJ6I8k
- `assets/people/nidatt_barot_rajkot_cutout.png`, `rajdeepsinh_jadeja_rajkot_congress_cutout.png`: background removed (from reporter's clips)
- `assets/stock/unsplash/`: hornok (truck back, "Horn OK Please"), truckgr (truck front), bikesahm (bikes at signal), traffic (Mumbai street), gavel (court), puddle (wet broken road); label "પ્રતીકાત્મક તસવીર"
- `tools/news_build_rajkot_vahan.py` (car_img + CarWipe: car rear with text being erased; needs `news_silence_map.py` as tm.py), `news_audio_rajkot_vahan.py`, `news_thumb_rajkot_vahan.py`

## Babra APMC chairman election, 22 Dec 2026
- `videos/2026-12-22-babra-apmc/` (બાબરા, અમરેલી: APMC ચેરમેન જગદીશભાઈ નાકરાણી; 9:16 + 16:9, 84 s), no reporter named
- `assets/thumbnails/babra_apmc_thumbnail_16x9.jpg` / `babra_apmc_cover_9x16.jpg`; `assets/people/jagdish_nakrani_babra_apmc_cutout.png` (from user)
- `tools/news_build_babra.py` (icons: chair, safe, farmer, ticket, book, vote; counter card, seats card), `news_audio_babra.py`, `news_thumb_babra.py`

## Upleta president vs media, 22 Dec 2026 (NEW THEME, reuse for every video)
- `tools/news_build_newtheme_upleta.py` / `tools/news_thumb_newtheme_upleta.py`: renderer for the theme (white headline cards, logo without box, moving watermark, red-white bottom bar)
- `assets/thumbnails/upleta_pramukh_thumbnail_16x9.jpg` / `upleta_pramukh_cover_9x16.jpg`, reporter Nayan Ravrani
- `assets/people/varshaben_gajera_upleta_cutout.png`: Varshaben Gajera, Upleta Nagarpalika president, background removed

## Jafrabad BJP karobari meeting, 22 Dec 2026
- `videos/2026-12-22-jafrabad-karobari/` (જાફરાબાદ, અમરેલી; 9:16, 90 s), reporter Babubhai Vadhel (બાબુભાઈ વાઢેળ)
- `assets/thumbnails/jafrabad_karobari_thumbnail_16x9.jpg` / `jafrabad_karobari_cover_9x16.jpg`
- `assets/people/bharatbhai_mer_cutout.png`: Bharatbhai Mer, Baxi Panch Morcha vice president, background removed
- `tools/jafrabad_theme/`: full renderer for this theme (`jb.py`, `gfx.py`, `build.py` for 9:16 + 16:9, `cues.json`, `gujmap.png`)
- `tools/jafrabad_theme/short.py`: HIGHLIGHT YouTube Short (about 23 s) with the approved "પૂરો વીડિયો જુઓ" end card (long-video thumbnail, pulsing play button, red pill, moving arrows)
- `tools/jafrabad_theme/short10.py yt|ig`: 10-second highlight for YouTube / Instagram (approved design, 23 Dec 2026)

## Kumbhariya (Rajula) lions CCTV, 23 Dec 2026
- `videos/2026-12-23-kumbhariya-lion/`: 9:16, 16:9 (68 s), 10 s highlights for YouTube and Instagram; reporter Imran Shaikh (ઇમરાન શેખ, જાફરાબાદ)
- `assets/thumbnails/kumbhariya_lion_thumbnail_16x9.jpg` / `kumbhariya_lion_cover_9x16.jpg`
- `assets/graphics/asiatic_lion_roar_cutout.png`: Asiatic lion, mouth open, background removed. Photo: Vivek Doshi on Unsplash. Always label "ફાઇલ ફોટો"
- `tools/kumbhariya_lion/k.py 916|169|yt|ig`: one renderer for all four videos, with tracking red ring, CCTV chip, animal counter card

## Rajkot Bhagvatipara bridge crash (23 Dec 2026)
- `assets/thumbnails/rajkot_bhagvatipara_thumbnail_16x9.jpg` / `rajkot_bhagvatipara_cover_9x16.jpg`: rickshaw and Creta collision, reporter Indrajit Sayriya
- `tools/rajkot_bhagvatipara/r.py`: builder; `road()` is a reusable animated wrong-side collision graphic (label it "પ્રતીકાત્મક ગ્રાફિક")
- `assets/people/bhupendra_patel_cm_remote_cutout.png`: CM Bhupendra Patel holding the red remote, cut-out from own Gondal footage, 23 Dec 2026
- `assets/thumbnails/gondal_cm_thumbnail_16x9.jpg`, `assets/thumbnails/gondal_cm_cover_9x16.jpg`: Gondal statue unveiling story

## Jasadhar lion cubs (Gir Somnath), 23 Dec 2026
- `videos/2026-12-23-jasadhar-sinhbal/`: 9:16, 16:9 (83 s), 11 s highlights for YouTube and Instagram; reporter Rasid Sumra (રસીદ સુમરા)
- `assets/thumbnails/jasadhar_sinhbal_thumbnail_16x9.jpg` / `jasadhar_sinhbal_cover_9x16.jpg`
- `assets/people/danabhai_bharwad_sinhbal_cutout.png`: Danabhai Bharwad with two cubs, background removed (from user's clip)
- `assets/graphics/gir_lions/`: 6 Asiatic lion photos from Unsplash (photographer in the file name). Always label "ફાઇલ ફોટો"
- `tools/jasadhar_sinhbal/k.py 916|169|yt|ig`: photo-story renderer (fast zoom shots, clapper board, phone, notice with stamp, 3 teams, chairman card)
- `assets/people/hirabhai_solanki_cutout.png`: Hirabhai Solanki, MLA, background removed (from the user portrait), Dec 2026
- `assets/thumbnails/rajula_rcc_road_thumbnail_16x9.jpg`, `rajula_rcc_road_cover_9x16.jpg`: Rajula RCC road story, 23 Dec 2026
- `tools/rajula_rcc_road/`: builder for that story (names strip, jam and pending-list graphics)

## Mayur Changani bail (Bharuch, Mahuva), 23 Dec 2026
- `videos/2026-12-23-mayur-changani-jamin/`: 16:9 and 9:16 (100 s), 12 s highlights for YouTube and Instagram. Long video: https://youtu.be/qOjuw0kVvTA
- `assets/thumbnails/mayur_changani_thumbnail_16x9.jpg` / `mayur_changani_cover_9x16.jpg`; `assets/posters/mayur_changani_whatsapp_status_9x16.jpg`: WhatsApp status plate
- `assets/people/mayur_changani_cutout.png`: from the photo the user gave
- `assets/stock/unsplash/`: pylon, farmer and police photos (seen from behind). Always label "પ્રતીકાત્મક ફોટો"
- `tools/mayur_changani/m2.py 916|169|yt|ig`: renderer; `plate.py`: status plate

## Vijpadi (Savarkundla) case, 23 Dec 2026
- `videos/2026-12-23-vijpadi-hatya/`: 16:9 and 9:16 (91 s), 8.5 s highlights for YouTube and Instagram; reporter Rasid Sumra (રસીદ સુમરા)
- `assets/thumbnails/vijpadi_hatya_thumbnail_16x9.jpg` / `vijpadi_hatya_cover_9x16.jpg`, `assets/posters/vijpadi_hatya_whatsapp_plate.jpg` (WhatsApp status plate)
- `tools/vijpadi_hatya/k.py 916|169|yt|ig`: renderer with timeline card (rowcard); `thumb.py` also makes the WhatsApp plate

## Timbi (Jafrabad) gauchar land, 23 Dec 2026
- `assets/thumbnails/timbi_gauchar_thumbnail_16x9.jpg` / `timbi_gauchar_cover_9x16.jpg`; `assets/people/ghanshyam_bhalala_timbi_cutout.png`: Ghanshyambhai Bhalala, farmer leader, Timbi, background removed (from user photo)
- `assets/posters/timbi_gauchar_whatsapp_plate.jpg`: WhatsApp status plate
- `assets/stock/timbi_gauchar/`: Unsplash photos (cows, wild boar, thorn scrubland, thorns, Asiatic lion, leopard, farm land; photographer in the file name). Label "પ્રતીકાત્મક ફોટો", lion and leopard "ફાઇલ ફોટો"
- `tools/timbi_gauchar/k.py 169|916`: photo-story renderer (still photos with slow zoom, two bites with cutaways, letter hidden then revealed, demand list). `prep.py` masks the phone number and signature on the letter
- `videos/2026-12-23-timbi-gauchar/`: 16:9 (125 s), 11 s highlights for YouTube and Instagram
- YouTube long video: https://youtu.be/LZj_Z7zJZMs ; `short.py yt|ig`: 10 s highlight
- Credit line for the video: "અહેવાલ: ભારત સેતુ ન્યૂઝ ડેસ્ક" (no reporter named)

- assets/people/chhatadiya_gramjan_cutout.png: છતડીયા (ધારી) ગ્રામજન, બાઈટ આપનાર, કટ-આઉટ
- assets/thumbnails/chhatadiya_*.jpg, assets/posters/chhatadiya_whatsapp_plate.jpg: છતડીયા સ્ટોરી
- tools/chhatadiya/: છતડીયા વીડિયોના બિલ્ડર

## Rajkot Aji Dam / ACB bribe case, 24 Dec 2026
- `videos/2026-12-24-ajidem-lanch/`: 16:9 (120 s), 11 s highlights for YouTube and Instagram; credit "ભારત સેતુ ન્યૂઝ ડેસ્ક". Long video: https://youtu.be/KOBwKVwT2Zc
- `assets/thumbnails/ajidem_lanch_thumbnail_16x9.jpg` / `ajidem_lanch_cover_9x16.jpg`, `assets/posters/ajidem_lanch_whatsapp_plate.jpg`
- `assets/people/police_officer_back_symbolic_cutout.png`: policeman seen from behind, background removed (Unsplash). Always label "પ્રતીકાત્મક ફોટો"
- `assets/graphics/ajidem_police_station_sign.png`: Aji Dam police station sign, Rajkot (from user)
- `tools/ajidem_lanch/`: photo-story renderer (menu card, bar jump, 1064 card, stamp)

## Jetpur Panchvati Society water line, 24 Dec 2026
- `videos/2026-12-24-jetpur-panchvati/`: 16:9 and 9:16 (87 s), 9 s highlights for YouTube and Instagram; reporter Nayanbhai Ravrani. Long video: https://youtu.be/BUAyEqFVZQ0
- `assets/thumbnails/jetpur_panchvati_thumbnail_16x9.jpg` / `jetpur_panchvati_cover_9x16.jpg`, `assets/posters/jetpur_panchvati_whatsapp_plate.jpg`
- `tools/jetpur_panchvati/`: build scripts (Google before/after photos, satellite zoom, day counter, broken-line card)

## Shiyalbet (Jafrabad) drinking water, 24 Dec 2026
- `videos/2026-12-24-shiyalbet-pani/`: 16:9 and 9:16 (115 s), 11 s highlights for YouTube and Instagram; credit "સહ પત્રકાર" only (no name). Long video: https://youtu.be/uoeuHq1NJvc
- `assets/thumbnails/shiyalbet_pani_*`, `assets/posters/shiyalbet_pani_whatsapp_plate.jpg`
- `assets/people/manjuben_sarpanch_shiyalbet_cutout.png`: Manjuben, sarpanch of Shiyalbet, background removed
- `assets/stock/shiyalbet_pani/`: Unsplash photos (women with water pots, pipes in sea, dripping tap; photographer in the file name). Always label "પ્રતીકાત્મક ફોટો"
- `tools/shiyalbet_pani/`: builder; `drift.py` is the coast map with the pipeline drifting to Mahuva; map formula: x=36+(lon-68.12)*208.2, y=36+(24.71-lat)*228.3 on gujmap.png

## Dungar (Rajula) J. N. Mehta High School reunion, 24 Dec 2026
- `videos/2026-12-24-dungar-snehmilan/`: 16:9 and 9:16 (107 s), 12 s highlights for YouTube and Instagram. Long video: https://youtu.be/zLjRz3pNy7o
- `assets/thumbnails/dungar_snehmilan_*`, `assets/posters/dungar_snehmilan_whatsapp_plate.jpg`; credit "ભારત સેતુ ન્યૂઝ ડેસ્ક" (no reporter name)
- `assets/people/dungar_snehmilan_participant_cutout.png`: participant at the reunion, name not known; do not put a name on it
- `tools/dungar_snehmilan/`: builder (class timeline, chat card, name cards, Google/guru card)

## Rajkot Ashva Show, minister Jitu Vaghani on horse, 24 Dec 2026
- `assets/thumbnails/rajkot_ashva_show_*`, `assets/posters/rajkot_ashva_show_whatsapp_plate.jpg`; credit "ભારત સેતુ ન્યૂઝ ડેસ્ક"
- `assets/people/jitu_vaghani_horse_rajkot.png`: Jitu Vaghani on the white horse at Racecourse, Rajkot (from user's clip)
- `tools/rajkot_ashva_show/`: builder (rider counter, chair vs horse card, face-following 9:16 crop)
- people/hirabhai_solanki_cutout_2026-12-24.png: હીરાભાઈ સોલંકી, ધારાસભ્ય રાજુલા (ફાઇલ ફોટો, કટ-આઉટ)
- people/bharatbhai_mer_cutout_2026-12-24.png: ભરતભાઈ મેર, પ્રદેશ ભાજપ બક્ષીપંચ મોરચા ઉપપ્રમુખ (કટ-આઉટ, 24-12-2026)

## Dhoraji Ward 1 open pits, 24 Dec 2026
- `videos/2026-12-24-dhoraji-khada/`: 16:9 and 9:16 (68 s), 10 s highlights for YouTube and Instagram; reporter Indrajit Sayriya. Long video: https://youtu.be/bndiDuZdwFg
- `assets/thumbnails/dhoraji_khada_*`, `assets/posters/dhoraji_khada_whatsapp_plate.jpg`
- `assets/graphics/palika_officer_sleeping_car_in_pit.png` and `palika_officer_sleeping_cutout.png`: sleeping officer cartoon, with the stuck car in his window / background removed. Always label "પ્રતીકાત્મક ગ્રાફિક"
- `tools/dhoraji_khada/`: builder; `pipe()` = road being dug for a pipe, `burst()` = water main burst (both animated)

## Rajkot Sokhda cattle bones allegation, 24 Dec 2026
- `videos/2026-12-24-rajkot-hadka/`: 16:9 and 9:16 (88.6 s), 10.8 s highlights for YouTube and Instagram; reporter Indrajit Sayriya. Long video: https://youtu.be/kbdozceEP2Q
- `assets/thumbnails/rajkot_hadka_*`, `assets/posters/rajkot_hadka_whatsapp_plate.jpg`
- `assets/stock/rajkot_hadka/`: Unsplash photos (bones, backhoes, street cows, skull). Always label "પ્રતીકાત્મક ફોટો"
- `assets/graphics/cow_head_cutout.png`: cow head, background removed (Unsplash, Anmol Agarwal)
- `tools/rajkot_hadka/`: builder (`mk.py` writes `k.py`; `k.py 169|916|yt|ig`), route map with moving rickshaw, price card, stamp

## Rajkot Manthan-Bhakti love marriage, Gujarat High Court, 24 Dec 2026
- `videos/2026-12-24-rajkot-manthan-bhakti/`: 16:9 and 9:16 (127.6 s), 3 highlights (A 8.4 s, B 9.9 s, C 12 s), each for YouTube and Instagram; reporter Indrajit Sayriya
- `assets/thumbnails/rajkot_manthan_bhakti_*`, `assets/posters/rajkot_manthan_bhakti_whatsapp_plate.jpg`
- `assets/people/manthan_bhakti_rajkot_cutout.png`: couple, background removed (photo from user)
- `assets/audio/prem_geet_hath_taro_zalyo_chhe.mp3`: original Gujarati love song (ElevenLabs), 60 s; sung 5-15 s and 41-51 s, instrumental 16-40 s
- `assets/stock/manthan_bhakti/`: Unsplash photos (mehndi hands, ring, chairs, courtrooms, justice statue; photographer in the file name). Always label "પ્રતીકાત્મક ફોટો"
- `tools/manthan_bhakti/`: builder (`m.py 169|916`, `sh.py` for highlights, `th.py`); twist stamps, route map, song break with hearts

## Jamnagar range IG surprise visit, 24 Dec 2026
- `videos/2026-12-24-jamnagar-ig-visit/`: 16:9 and 9:16 (72 s), 11 s highlights for YouTube and Instagram; source: news desk (no reporter). Long video: https://youtu.be/fgVPhPQnIOk
- `assets/thumbnails/jamnagar_ig_visit_*`, `assets/posters/jamnagar_ig_visit_whatsapp_plate.jpg`
- `assets/people/jamnagar_police_officer_cutout_2026-12-24.png`: officer in peaked cap, cut from the user's clip
- `tools/jamnagar_ig_visit/`: builder (location checklist, team card, map pin on Jamnagar)

## Jafrabad water pipeline (Pipalikantha, Gayatri, Aghor Vadi), 24 Dec 2026
- `assets/thumbnails/jafrabad_pani_*`, `assets/posters/jafrabad_pani_whatsapp_plate.jpg`; reporter Rasid Sumra
- `assets/people/jafrabad_pani_trench_man_cutout.png`: man in blue cap at the trench, name not known; do not put a name on it
- `tools/jafrabad_pani/`: builder (`k.py 169|916`, `sh.py` = 3 highlights A 14 s, B 12 s, C 9 s; `cal()` = water calendar card, `grid()` = tick list)
- `videos/2026-12-24-jafrabad-pani/`: 16:9 and 9:16 (104 s), highlight A (14 s). Long video: https://youtu.be/zlEBW0caGN4

## Babra truck-scooter accident, Dayaram Circle, 24 Dec 2026
- `videos/2026-12-24-babra-truck-scooter/`: 16:9 and 9:16 (58 s), 10.5 s highlights for YouTube and Instagram; no reporter named in the source
- `assets/thumbnails/babra_truck_scooter_*`, `assets/posters/babra_truck_scooter_whatsapp_plate.jpg`
- `assets/graphics/babra_truck_cutout.png`: red truck, background removed, number plate blurred
- `assets/people/babra_accident_woman_cutout.png`: injured woman, use only for this story
- `tools/babra_truck_scooter/`: builder; `Turn` = animated top view of truck and scooter in a bend (label "પ્રતીકાત્મક ગ્રાફિક"); `plate_blur.py` blurs a yellow number plate

- `people/akhilesh_yadav_cutout_2026-12-24.png`: Akhilesh Yadav cut-out, own footage, Rajkot airport, 24 Dec 2026
- `thumbnails/rajkot_akhilesh_*`: thumbnail and cover; builder in `tools/rajkot_akhilesh`

## Choki Sorath samuh lagna, Bhaktidham Ashram, 24 Dec 2026
- `assets/thumbnails/choki_sorath_*`, `assets/posters/choki_sorath_whatsapp_plate.jpg`; reporter: Nayanbhai Ravrani
- `assets/people/vijaybapu_choki_sorath_cutout.png`: Mahant Vijaybapu, folded hands, background removed
- `videos/2026-12-25-choki-sorath/`: 16:9 (106 s) and 11 s highlight 9:16. Long video: https://youtu.be/EDBDn3wshRo
- `tools/choki_sorath_samuh_lagna/`: builder and voice; `date` card, `towns` chips, `girls` row. The invitation card shows phone numbers at the bottom: crop them out
## Jetpur Ladi Road red tap water, 24 Dec 2026
- `videos/2026-12-24-jetpur-ladi-road/`: 16:9 (110 s) and 11 s 9:16 highlight; reporter Chirag Solanki
- `assets/people/jayesh_radadiya_*`: Jayesh Radadiya, MLA Jetpur (from user; use label "ફાઇલ ફોટો")
- `assets/thumbnails/jetpur_ladi_road_*`; `tools/jetpur_ladi_road/`: builder (filling glass of red water, MLA cut-out, day and case counters)
- `assets/posters/jetpur_ladi_road_whatsapp_plate.jpg`; long video: https://youtu.be/GMIBfJ3w2Dk
## Jetpur kite string injury, 25 Dec 2026
- `assets/thumbnails/jetpur_patang_dori_thumbnail_16x9.jpg` / `jetpur_patang_dori_cover_9x16.jpg`, `assets/posters/jetpur_patang_dori_whatsapp_plate.jpg`, `assets/people/gaurav_makwana_jetpur_cutout.png`; reporter Chirag Solanki
- `tools/jetpur_patang_dori/`: build scripts; `kite.py` is a reusable illustrated scene (boy walking, kite string drops on the hand)

## Christmas greeting (AI generated, 25 Dec 2026): reuse, do not regenerate
- `assets/generated/2026-12-25-christmas/`: `1_star.jpg` Bethlehem star, `2_nativity.jpg` baby Jesus with Mary and Joseph, `3_church.jpg` candle prayer in church, `4_santa.jpg` Santa with lantern and gift, `5_tree.jpg` family at Christmas tree and church (all 1152x2048)
- `assets/audio/bharatsetu_christmas_theme_2026.mp3`: own instrumental theme, 36 s
- `assets/posters/4_WhatsApp_Plate_Natal.jpg`: WhatsApp status plate; renderer in `tools/christmas_2026/`
- `assets/brand/BharatSetu_Logo_MerryChristmas_SantaHat.png`: Christmas-only logo (transparent, Santa hat on mic, strip says "મેરી ક્રિસમસ"); use only at Christmas, the original logo stays `bharat_setu_logo.png`
- `assets/generated/2026-12-25-christmas/santa_hat_real.png`: photoreal Santa hat, transparent background
- `assets/brand/BharatSetu_SantaLogo_NoBackground.mov` (alpha, 4.8 s seamless loop, 30 fps) and `BharatSetu_SantaLogo_GreenScreen.mp4`: animated Christmas corner logo, 3D Santa dancing on the logo; in 9:16 use 330 px wide at top-right (x=738, y=112). Christmas only
- `assets/generated/2026-12-25-christmas/santa_dance.mp4`: 3D Santa dancing on green screen, 6 s loop

## "કેમ છો, ક્રિસમસ!" song video (AI generated, 25 Dec 2026): reuse, do not regenerate
- `assets/generated/2026-12-25-christmas-gujarat/santa_*.jpg`: 3D Santa at Gir (lion, chhakdo), Somnath beach, Statue of Unity (sou), Ahmedabad kites, Vadodara garba, Surat khavsa, Rajkot ghughra, Kutch rann camel, church finale; `santa_garba_clip.mp4` 4 s dance clip
- `assets/audio/BharatSetu_Song_Kem_Chho_Christmas.mp3`: own Gujarati Christmas song, 64 s (vocals from about 19 s)

## LOGO RULE 25-30 Dec 2026
- Every post from 25 Dec to 30 Dec 2026 (inclusive) uses the Christmas logo instead of `bharat_setu_logo.png`; from 31 Dec go back to the original.
- Videos: overlay `assets/brand/BharatSetu_SantaLogo_NoBackground.mov` (loop it, `-stream_loop -1`), 330 px wide, top-right. 9:16: x=738, y=112. 16:9: x=1560, y=24.
- Photos, thumbnails, covers, plates: `assets/brand/BharatSetu_Logo_MerryChristmas_SantaHat.png`.
- `assets/brand/BharatSetu_WhatsApp_DP_Christmas.jpg`: 1080x1080 profile photo with Santa and Christmas logo, safe for a round crop (25-30 Dec 2026)

## Navagam (Rajkot) truck in drain, 25 Dec 2026
- `assets/thumbnails/navagam_khataro_*`, `assets/posters/navagam_khataro_whatsapp_plate.jpg`; stills from own footage: `assets/stock/navagam_khataro_truck.png`, `navagam_khataro_sacks.png`; reporter Indrajit Sayriya, with his post on the card
- `tools/navagam_khataro/`: builder with the animated Santa logo (25-30 Dec only), upright clip on a wide frame, accident counters
- `videos/2026-12-25-navagam-khataro/`: 16:9 (84 s) and 10 s highlight 9:16. Long video: https://youtu.be/97vZpvB2mhI

## Rajkot zoo leopard, 25 Dec 2026
- `assets/stock/rajkot_zoo_dipdo/`: Gir leopard (kmh4321), Pradyuman Park deer and pond (Piyush Tripathi), park road (Prem.joshi6125), all Wikimedia Commons CC BY-SA 4.0: credit in the description, label "ફાઇલ તસવીર"; leopard cut-out from the Geoff Brooks photo
- `assets/people/rakesh_hirpara_rajkot_zoo_cutout.png`: Dr Rakesh Hirpara, zoo superintendent, own footage; reporter Indrajit Sayriya
- `tools/rajkot_zoo_dipdo/`: photo-story builder with night torch search, paw prints and cage counter; `assets/thumbnails/rajkot_zoo_dipdo_*`, `assets/posters/rajkot_zoo_dipdo_whatsapp_plate.jpg`
- `videos/2026-12-25-rajkot-zoo-dipdo/`: 16:9 (115 s) and 11 s highlight 9:16. Long video: https://youtu.be/tLgFRukdLTE

## Bhayavadar blood donation camp, 25 Dec 2026
- `assets/people/rajendrasinh_chudasama_dig_junagadh_cutout.png`: Rajendrasinh Chudasama, DIG Junagadh Range, cut-out from own footage; reporter Nayan Ravrani
- `tools/bhayavadar_raktdan/`: builder with original logo (memorial story), petals portrait, blood drop filling to a count, two full bites with cutaways; `assets/thumbnails/bhayavadar_raktdan_*`, `assets/posters/bhayavadar_raktdan_whatsapp_plate.jpg`
- `videos/2026-12-25-bhayavadar-raktdan/`: 16:9 (3:17) and 9 s highlight 9:16. Long video: https://youtu.be/a9Qp5Rp7_G4

## Rajkot Aji Dam Chokdi, viral TRB checking video, 25 Dec 2026
- `assets/thumbnails/ajidem_trb_*`, `assets/posters/ajidem_trb_whatsapp_plate.jpg`; reporter Indrajit Sayriya. The TRB identity is the citizen's claim, not confirmed: do not reuse the man's picture for other stories
- `assets/people/brajesh_kumar_jha_rajkot_cp_cutout.png`: Brajesh Kumar Jha, Rajkot City Police Commissioner, background removed (photo from user)
- `tools/ajidem_trb/`: builder (`k.py 169`, `short.py`), number-plate tracking blur (`plates.py`), callouts, commissioner road graphic, rule list with crosses
- `tools/ahmedabad_civil_chharo/`: builder (`build.py 169`, `scenes.py`): Rajasthan+Gujarat route map with ambulance, animated lungs/airway, bicycle wheel with bearing, X-ray with question mark, white item panels; `voice.mp3`

- `assets/people/brajesh_kumar_jha_rajkot_cp_cutout.png`: Brajesh Kumar Jha, Rajkot City Police Commissioner, background removed (photo from user)
- `tools/ajidem_trb/`: builder (`k.py 169`, `short.py`), number-plate tracking blur (`plates.py`), callouts, commissioner road graphic, rule list with crosses
- `tools/ahmedabad_civil_chharo/`: builder (`build.py 169`, `scenes.py`): Rajasthan+Gujarat route map with ambulance, animated lungs/airway, bicycle wheel with bearing, X-ray with question mark, white item panels; `voice.mp3`

## Velakot (Gir Gadhada) leopard attack, 25 Dec 2026
- `assets/thumbnails/velakot_dipdo_*`, `assets/posters/velakot_dipdo_whatsapp_plate.jpg`; reporter Rajak Naya (Gir Somnath). Original logo (injured child), hospital footage blurred
- `tools/velakot_dipdo/`: builder with route card, past-attacks list, cage-vs-leopard cards; leopard photos reused from `assets/stock/`
- `videos/2026-12-25-velakot-dipdo/`: 16:9 (96 s) and 10 s highlight 9:16. Long video: https://youtu.be/KAHRUPHP4iY

## Amreli Police HQ vehicle, missing battery allegation, 25 Dec 2026
- YouTube long video: https://youtu.be/EPlKN3TZi6o ; reporter Rasid Sumra
- `assets/thumbnails/amreli_police_hq_gadi_*`, `assets/posters/amreli_police_hq_gadi_whatsapp_plate.jpg`
- `assets/people/vishal_purohit_amreli_driver_cutout.png`: driver Vishal Purohit, background removed
- `tools/amreli_police_hq_gadi/`: builder (`build.py st` preview, `build.py go snd|1|2`; `short.py`; `plate.py`). `sc.py` has reusable drawings: goods truck, padlock, CCTV camera, police HQ gate, night clock, missing-items list, day counter, Supreme Court card, speech bubble. Label "ગ્રાફિક્સ"

## Jaliya (Gariadhar, Bhavnagar) pond soil dispute, 25 Dec 2026
- `assets/thumbnails/jaliya_talav_thumbnail_16x9.jpg` / `jaliya_talav_cover_9x16.jpg`; long video: https://youtu.be/spUMfGgWCF0 ; `assets/people/rameshchandra_parmar_jaliya_cutout.png`: Rameshchandrabhai Parmar, panchayat member, complainant, background removed (use only for this story); credit "ભારત સેતુ ન્યૂઝ ડેસ્ક"
- `assets/posters/jaliya_talav_whatsapp_plate.jpg`; `videos/2026-12-25-jaliya-talav/`: 16:9 (112 s) and 10 s highlight 9:16
- `tools/jaliya_talav/`: builder with original logo; `dig.py` = reusable animated night scene of a backhoe loading a tractor trolley in a pond (label "ગ્રાફિક્સ")

## Bagdana broken roads (Mahuva, Bhavnagar), 25 Dec 2026
- `assets/thumbnails/bagdana_rasta_*`, `assets/posters/bagdana_rasta_whatsapp_plate.jpg`; `assets/people/kanaksinh_gohil_monpar_cutout.png`, `raghavbhai_shiyal_cutout.png` (cropped above the mic logos); reporter Abbas Ravjani, Bagdana
- `tools/bagdana_rasta/`: builder with original logo (saint's place), `mic_blur.py` tracking blur for mic logos, `track.py` ring that follows a pothole, 250-people counter, two-road graphic with potholes, days-left calendars, ready/not-ready checklist
- `videos/2026-12-25-bagdana-rasta/`: 16:9 (125 s) and 11 s highlight 9:16. Long video: https://youtu.be/ttNTQFU8pdg

## Rajkot Aji Dam police station, viral settlement allegation, 25 Dec 2026
- `videos/2026-12-25-ajidem-settlement/`: 16:9 (133 s) and 10 s highlight 9:16; reporter Nayan Ravrani. Long video: https://youtu.be/1JVL2GwSrKY
- `assets/thumbnails/ajidem_settlement_*`, `assets/posters/ajidem_settlement_whatsapp_plate.jpg`. Allegations are unverified: do not reuse the youth's picture for other stories
- `tools/ajidem_settlement/`: builder (`build.py st|snd|p1|p2`, `short.py`, `thumb.py`): split screen for portrait clips, "settlement store" shop, receipt, ₹ counter, balance scale, zero-tolerance bus, commissioner checklist

- `assets/thumbnails/dhoraji_putlu_*`, `assets/posters/dhoraji_putlu_whatsapp_plate.jpg`, `assets/people/jayesh_chaudhary_dhoraji_cutout.png` (community leader, Dhoraji), `videos/2026-12-25-dhoraji-putlu/`; reporter Indrajit Sayriya; `tools/dhoraji_putlu/`: builder (year calendar running back, file going round a circle)

## Jafrabad lok dayro (Koli Samaj Sankul, Rajula), 25 Dec 2026
- `assets/music/lokdayro_instrumental_90s.mp3`: dayro music bed (harmonium, tabla, dholak, no singing), 90 s, made with ElevenLabs; reuse for any dayro, fair or festive story, do not regenerate
- `assets/thumbnails/jafrabad_lokdayro_*`, `assets/posters/jafrabad_lokdayro_whatsapp_plate.jpg`; reporter Rasid Sumra (Amreli district reporter)
- `tools/jafrabad_lokdayro/`: builder (`build.py 169`, `short10.py yt`, `thumb.py`): three-clip split for tall footage, RBI note with ban ring, 84 lamps, building rising floor by floor. Long video: https://youtu.be/isSbO495qg8
- **CHANNEL TUNE (chosen by the owner, 26 Dec 2026):** `assets/brand/BharatSetu_Dhun_Vansali.mp3` (flute, 3.4 s). Used in the app with notifications; made by `tools/tune/tunes.py` (number 7).

## Jetpur (Navagadh) Atul Gohil heart attack, 26 Dec 2026
- `assets/music/sad_bansuri_tanpura_75s.mp3`: original sad flute and tanpura bed, 75 s, made in code (`tools/jetpur_atul_gohil/music.py`, 0 credits); reuse for any sad or memorial story
- `assets/thumbnails/jetpur_atul_gohil_*`, `assets/posters/jetpur_atul_gohil_whatsapp_plate.jpg`, `assets/people/atul_gohil_jetpur_cutout.png` (deceased: use only for this story); reporter Chirag Solanki, Jetpur
- `tools/jetpur_atul_gohil/`: builder with original logo, ECG and heart graphic, 108 card, garlanded tribute; `short.py` = YouTube Short with the new ending (question card, thumbnail, red pill, curved arrow to the link, own closing line `end.mp3`), `ig.py` = Instagram ending
- `videos/2026-12-26-jetpur-atul-gohil/`: 16:9 (63 s), 10 s Short, 9.5 s Instagram. Long video: https://youtu.be/yMxOacWmSoI

## Dhoraji municipality garbage, Rs 32 lakh proposal, 26 Dec 2026 (part 2 of the 19 Dec story, https://www.youtube.com/watch?v=wehPgEesdT4)
- `assets/thumbnails/dhoraji_kachro_bhag2_*`, `assets/posters/dhoraji_kachro_bhag2_whatsapp_plate.jpg`; reporter Nayan Ravrani (પત્રકાર)
- `assets/people/dharmik_mathukiya_cutout.png` (AAP leader), `assets/people/vitthal_hirpara_dhoraji_cutout.png` (former BJP city minister, Dhoraji): backgrounds removed, photos from user. Photo captioned "Dinesh K Vohra - News Time" was NOT used: not confirmed as the Dhoraji Congress president Dinesh Vora
- `videos/2026-12-26-dhoraji-kachro/`: 16:9 (102 s), Short, Instagram and X highlights 9:16. Long video: https://youtu.be/dIwGVPrGSvc
- `tools/dhoraji_kachro_bhag2/`: builder (`build.py st|go`, `short.py yt|ig`, `thumb.py`), `voice.mp3`; reusable graphics: rupee counter, municipal register, general meeting hands, balance scale, garbage = gold, blank answer form
- assets/rajkot_vyo_katha/: Harsh Sanghvi cut-out, ashirvad photo, thumbnail, covers and plate (Rajkot VYO katha, 26 Dec 2026)
- `assets/graphics/mandir_chhatra_gold.png`, `talwar_sword.png`, `rupee_notes.png`: drawn graphics (temple chhatra, sword, rupee notes), transparent; reuse in any temple or theft story
- `assets/people/mota_pithadiya_cctv_isam_cutout.png`: unidentified man from the Mota Pithadiya temple CCTV (24 Dec 2026), for this story only
- `assets/posters/mota_pithadiya_whatsapp_plate.jpg`, `tools/mota_pithadiya_mandir_chori/`: Mota Pithadiya temple theft story, plate and full build scripts

- `assets/people/jaimin_pathak_liliya_cutout.png`: advocate Jaimin Pathak (Liliya), cut-out from his bite, 26 Dec 2026
- `assets/stock/liliya_khado_{water,tape,warn,pull}.jpg`: Liliya Mota pit, bike and rescue photos (plates blurred), 26 Dec 2026; builder in `tools/liliya_khado/`

## Morzar (Dhari, Amreli) two lions on CCTV, 26 Dec 2026
- `assets/thumbnails/morzar_sinh_*`, `assets/posters/morzar_sinh_whatsapp_plate.jpg`; credit "ભારત સેતુ ન્યૂઝ ડેસ્ક" (owner asked for no reporter name)
- `tools/morzar_sinh/`: builder (`k.py 169|yt|ig`, `thumb.py`), `voice.mp3`; reusable: numbered tracking rings, pixelated "?" mystery mask, 394/497 lion split bar, 891 counter
- `assets/thumbnails/liliya_khado_{thumb,cover}.jpg`, `assets/posters/liliya_khado_whatsapp_plate.jpg`: Liliya Mota pit story, 26 Dec 2026

## Ghodavadi Nes (Gir Gadhada) lion cubs case, part 2, 26 Dec 2026
- Long video: https://youtu.be/dazJWSfJcN0 ; part 1: https://youtu.be/LKhI2TKxIBc ; reporter Rajak Naya (Gir Somnath). Bail decision due Monday 28 Dec (part 3). Accused, not convicted: keep the word "આરોપી"; surname is Ratadiya (રાતડીયા), not Bharwad
- `videos/2026-12-26-ghodavadi-bhag2/`: 16:9 (132 s), 11 s Short, 10 s Instagram; `assets/thumbnails/ghodavadi_bhag2_*`, `assets/posters/ghodavadi_bhag2_whatsapp_plate.jpg`
- `tools/ghodavadi_bhag2/`: builder (`k.py 169|yt|ig`, `thumb.py`); reusable: calendar with stamp, case-step cards, question and answer bubbles, phone with REC, chair vs common man

## Gondal school photo session in the cold, 26 Dec 2026
- `assets/thumbnails/gondal_school_thandi_thumbnail_16x9.jpg`, `gondal_school_thandi_cover_9x16.jpg`, `gondal_school_thandi_whatsapp_plate.jpg`: parent cut-out, school building (school not named)
- `tools/gondal_school_thandi/`: builder with ringing phone, shivering children and photo-frame graphics; reuse in school or cold-weather stories

## Babarkot (Jafrabad, Amreli) lion teased with a stick, 26 Dec 2026
- `assets/thumbnails/babarkot_sinh_*`, `assets/posters/babarkot_sinh_whatsapp_plate.jpg`; reporter Rasid Sumra (રિપોર્ટર, અમરેલી). The man in the clip is unidentified: use only for this story
- `videos/2026-12-26-babarkot-sinh/`: 16:9 (89 s), 12 s Short, 10 s Instagram. Long video: https://youtu.be/SdehxzGYcjk
- `tools/babarkot_sinh/`: builder (`k.py 169|yt|ig`, `thumb.py`), `voice.mp3`; reusable: phone with REC and hearts, "this or that" card, 3-step case card, 1 to 7 years counter. Map pin for Jafrabad coast is (692,896)

## Rajula (Amreli) ganja case, rickshaw and CCTV chase, 26 Dec 2026
- `assets/thumbnails/rajula_ganjo_*`, `assets/posters/rajula_ganjo_whatsapp_plate.jpg`; reporter Rasid Sumra (રિપોર્ટર). Accused, not convicted: keep the word "આરોપી", use the picture only for this story. Weight is not stated (source figure did not match the value)
- `tools/rajula_ganjo/`: builder (`mk.py` writes `k.py`; `k.py 169|yt|ig`, `thumb.py`), `voice.mp3`; reusable: Una to Rajula rickshaw route map, rupee counters, tracking ring, `riksha.jpg` (name and plate blurred). Rajula map pin (726,864), Una (643,911)

## Mahuva: Karmadiya-Bagdana road accident, 26 Dec 2026
- `videos/2026-12-26-mahuva-akasmat/`: 16:9 (75 s), 10 s Short, 10 s Instagram. Long video: https://youtu.be/vH_W_YMB9Ko
- `assets/thumbnails/mahuva_akasmat_*`, `assets/posters/mahuva_akasmat_whatsapp_plate.jpg`; reporter Abbas Ravjani, Mahuva taluka reporter
- `tools/mahuva_akasmat/`: real-footage-only builder (user asked for no cartoons), two-panel split for tall night clips, rear number-plate blur by keyframes; `short.py yt|ig`. Original logo (death story)
- `videos/2026-12-26-rajula-ganjo/`: 16:9 (83 s), 12 s Short, 11 s Instagram. Long video: https://youtu.be/EC1g5L9KnZ4

## 26 Dec 2026: "પત્રકાર જોઈએ છે" recruitment ad
- `assets/generated/2026-12-26-patrakar-joie-chhe/`: 5 AI-made symbolic photos, 2048x1536, reuse freely (label "પ્રતીકાત્મક તસવીર"): `khali_khurshi_mic_gam` (empty chair with mic in a village), `otle_charcha_vadilo` (village elders arguing on an otlo), `reporter_khado_road_back` (reporter from behind at a broken road), `reporters_male_female_mic` (man and woman reporters, BHARAT SETU mics), `card_rof_goggles_man` (man showing off a card)
- `assets/people/bharatsetu_reporters_symbolic_cutout.png`: the two reporters, background removed
- `assets/music/josh_dhol_beat_75s.mp3`: energetic dhol and beat bed (use at about 0.15). NOT for ordinary news: the owner disliked it in the Limkheda ration video (28 Dec 2026); use the usual quiet `bed()`
- `assets/thumbnails/patrakar_joie_chhe_*`, `assets/posters/patrakar_joie_chhe_whatsapp_plate.jpg`
- `tools/patrakar_joie_chhe/`: builder (`build.py h|v go`), `voice.mp3`; reusable: district map with count-up, team wall, press card, WhatsApp number panel, wall of thumbnails

## New Year 2027 (AI generated, 26 Dec 2026): reuse, do not regenerate
- `assets/generated/2026-12-26-newyear/family_2027.jpg`: Gujarati family cheering before glowing "2027", haveli, kites and fireworks (720x1280); used on the app opening screen until 2 Jan 2027

## Dhoraji (Rajkot) protest against the film KING, 26 Dec 2026
- `assets/dhoraji_king/`: film posters sent by the owner; `king_trailer_review_dpiff.jpg` carries the DPIFF logo, so do not use it in videos
- `assets/people/shahrukh_khan_king_cutout.png`, `assets/thumbnails/dhoraji_king_*`, `assets/posters/dhoraji_king_whatsapp_plate.jpg`; reporter Indrajit Sayriya (રિપોર્ટર)
- `videos/2026-12-26-dhoraji-king/`: 16:9 (103 s), 12 s Short, 11 s Instagram. Original logo
- `tools/dhoraji_king/`: builder (`k.py 169|yt|ig`, `thumb.py`), `voice.mp3`; reusable: film strip with scissors, step cards, "this or that" card. Dhoraji map pin (521,716)

## Dwarka SP photos (given by the user, 26 Dec 2026)
- `assets/people/jayrajsinh_vala_sp_dwarka_uniform.jpg`: Jayrajsinh Vala IPS, uniform, name plate visible (499x615); use this one in news
- `assets/people/jayrajsinh_vala_sp_dwarka_tea.jpg`: same officer per the user, holding a tea cup (400x400); not for complaint stories

## Morari Bapu photos (given by the user, 26 Dec 2026)
- `assets/people/morari_bapu_portrait.jpg`: calm portrait, best for news cards
- `assets/people/morari_bapu_speaking.jpg`: speaking, hand raised
- `assets/people/morari_bapu_katha_smiling.jpg`: at katha, smiling

## Kirtidan Gadhvi photo (given by the user, 26 Dec 2026)
- `assets/people/kirtidan_gadhvi_mic.jpg`: folk singer, at the microphone, yellow scarf (640x480)

## Dwarkadhish temple, Dwarka (given by the user, 26 Dec 2026)
- `assets/places/dwarkadhish_mandir_dwarka_gate.jpg`: outside view, shikhar with flag, main gate with name board, queue railings (960x1280, vertical)
- `assets/places/dwarka_mandir_crowd_police_source_unknown.webp`: devotees crowd and police among carved pillars, given by the user for the Dwarka story on 26 Dec 2026; source not known, looks like a video still, ask before using
- `tools/app_ad/`: BHARAT SETU app marketing ad (34 s, 9:16): `ad.html` (animation), `film.py wa|ig|yt START END`, `audio.py`, `voice.mp3` (reuse, do not regenerate), `s/` real app screens; final files in `videos/2026-12-26-app-ad/`; cover `assets/thumbnails/app_ad_cover_9x16.jpg`

## Dwarka temple rule, question to the SP, 27 Dec 2026
- `assets/people/morari_bapu_cutout.png`, `kirtidan_gadhvi_cutout.png`, `rahulbhai_dwarka_cutout.png`; `assets/thumbnails/dwarka_sp_savaal_16x9.jpg`
- `tools/dwarka_sp_savaal/`: builder (`k.py 169|yt|ig`), `voice.mp3`; reusable: moving/stopped clock, studio cards with cut-outs, side panel for vertical clips, original logo

## Dhoraji Good Governance Day, 27 Dec 2026
- `assets/people/atal_bihari_vajpayee_garland_portrait.jpg`: framed portrait with garland, from our own footage; `assets/places/dhoraji_bjp_karyalay.jpg`: Dhoraji city BJP office front
- `assets/thumbnails/dhoraji_sushasan_*`, `assets/posters/dhoraji_sushasan_whatsapp_plate.jpg`; reporter Nayan Ravrani, Rajkot district reporter
- `tools/dhoraji_sushasan/`: builder (`k.py 169|yt|ig`, `thumb.py`), `voice.mp3` (reuse, do not regenerate); reusable: three-point checklist, growing chair and shrinking man, two-side question card

## Kajli to Somnath old highway, 27 Dec 2026
- `assets/places/kajli_rasto_dhagla.jpg`, `kajli_rasto_traveller.jpg`: rubble across the road, own footage; `assets/thumbnails/kajli_rasto_*`, `assets/posters/kajli_rasto_whatsapp_plate.jpg`; reporter Rajak Naya, Gir Gadhada
- `tools/kajli_rasto/`: builder (`k.py 169|yt|ig`, `thumb.py`), `voice.mp3` (reuse, do not regenerate); reusable: two-road route sketch with car and rubble, crore counter, missing sign that turns into a diversion sign. Kajli map pin (518,896)

## Lathi cold wave, Bhavani Garden, 27 Dec 2026
- `assets/places/lathi_bhavani_garden_path.jpg`: garden path, morning; `lathi_tapnu_night.jpg`: people around a bonfire at night, own footage; `assets/people/ehmadbhai_shaikh_lathi_cutout.png`: trader Ehmadbhai Shaikh, background removed
- `assets/thumbnails/lathi_thandi_*`, `assets/posters/lathi_thandi_whatsapp_plate.jpg`; no reporter named in the source
- `tools/lathi_thandi/`: builder (`k.py 169|yt|ig`, `thumb.py`, `cut.py`), `voice.mp3` (reuse, do not regenerate); reusable: 60-walker crowd that fades to 8-10, ringing alarm and bed, day tiles with snowflakes, cold wave map. Lathi map pin (719,717)

## King film row, Ekaldham (Bharudia, Kutch), 27 Dec 2026
- `assets/people/yogi_devnath_bapu_*`: Mahant of Ekaldham, frame and cut-out from our own footage; `assets/places/ekaldham_bharudia_mandir*.jpg`: temple outside and inside, sent by the editor
- `assets/posters/king_film_*`: film company's posters and publicity pictures (not our own), sent by the editor
- `assets/thumbnails/king_ekaldham_*`, `assets/posters/king_ekaldham_whatsapp_plate.jpg`; reporter N. Vishwakarma, Kutch district reporter
- `tools/king_ekaldham/`: builder (`build.py`, `short.py yt|ig`, `page.py`, `plate.py`, `cut.py`), `voice.mp3` (reuse, do not regenerate; it speaks the old reporter name); reusable: film strip cut by scissors, two-panel question, timeline. Ekaldham map pin approx (515,305)
- `assets/places/fatepura_zalod_road_kaam_bike.jpg`: Fatepura (Dahod) Zalod road RCC work, workers digging, bike passing, from user, 27 Dec 2026
- `assets/people/jasvantsinh_bhabhor_mp_dahod.jpg`: Jasvantsinh Bhabhor, MP Dahod (portrait, white background), from user, 27 Dec 2026


## Kabrau anti-dowry sammelan (Bhachau, Kutch), 27 Dec 2026
- `assets/places/kabrau_sammelan_*.jpg`: stage, crowd, award, banner and organisers, own footage; `assets/thumbnails/kabrau_dahej_*`, `assets/posters/kabrau_dahej_whatsapp_plate.jpg`; reporter N. Vishwakarma, Kutch district reporter
- `tools/kabrau_dahej/`: builder (`k.py 169|yt|ig`, `thumb.py`), `voice.mp3` (reuse, do not regenerate); reusable: zero-donation card, growing dowry list, death counter with 16 candles. Kabrau map pin approx (473,374)

## Vankiya (Amreli) sand theft, woman sarpanch, 27 Dec 2026
- `assets/people/nayanaben_tatevadiya_sarpanch_vankiya_cutout.png`: sarpanch Nayanaben Tatevadiya, background removed
- `assets/places/vankiya_shetruji_loader_dumper.jpg`: loader filling a dumper, Shetruji riverbed (sand mining stories)
- `assets/thumbnails/vankiya_reti_chori_*`, `assets/posters/vankiya_reti_chori_whatsapp_plate.jpg`
- `tools/vankiya_reti_chori/`: builder (`k.py 169|yt|ig`, times after the mode = preview stills; `thumb.py`). Two portrait clips side by side fill 16:9; `panels()` makes emoji row cards
## Fatepura (Dahod) RCC road, 27 Dec 2026
- `assets/people/fatepura_gramjan_group_cutout.png`: villagers protesting, background removed; `jasvantsinh_bhabhor_cutout.png` (MP Dahod); `ramesh_katara_cutout.png` (MLA Fatepura, from the small app photo, use small only)
- `assets/thumbnails/fatepura_road_*`, `assets/posters/fatepura_road_whatsapp_plate.jpg`; reporter Kishor Dabgar, Dahod district reporter
- `tools/fatepura_road/`: builder (`k.py 169|yt|ig`, `thumb.py`, `seg.py` free local cut-outs), `voice.mp3` (reuse, do not regenerate); reusable: tick list card, leaders' two-person scene, CM statement card with stamp, road sketch with width. Fatepura map pin (1255,378)
- `videos/2026-12-27-fatepura-road/`: 16:9 (107 s), 14.5 s Short, 13 s Instagram

## Jafrabad medical camp, 27 Dec 2026
- `videos/2026-12-27-jafrabad-medical-camp/` (જાફરાબાદ, અમરેલી: સ્વ. કરણભાઈ ભગવાનભાઈ બારૈયાની સ્મૃતિમાં નિઃશુલ્ક મેડિકલ નિદાન કેમ્પ; 16:9 77 s, Short, Instagram, thumbnail, cover, WhatsApp plate), reporter Rasid Sumra
- `assets/photos/jafrabad_medical_camp/camp_1..5.jpg`: camp photos from the reporter; `assets/people/karanbhai_baraiya_banner_jafrabad.png`: camp banner with Late Karanbhai Baraiya's portrait
- `tools/jafrabad_medical_camp/`: builder (doctor grid card, tiles card, bill graphic with ₹0) and voice.mp3
- Published 27 Dec 2026: YouTube long https://youtu.be/p9ZVT2NwOhE ; Facebook https://www.facebook.com/1491212284078659/videos/2616819262127899 ; X via Buffer post 6b31207a3e18cd5004b6d2aa; Short and Instagram uploaded by the owner
- Name not confirmed: the gynaecologist is "રેતના સીસારા" in the reporter's text, the hospital board looks like "ચેતના"; the video says only "ડો. સીસારા". "કરણભાઈ" follows the camp banner (reporter's text had "કરશણભાઈ")

## Limdi (Dahod) poshdoda seizure, 27 Dec 2026, reporter Kishor Dabgar
- `videos/2026-12-27-limdi-poshdoda/` (long 114.8 s, Short 11.5 s, IG 10.4 s); `tools/limdi_poshdoda/k.py` has reusable scenes: road seen from above (chase, toll plaza), case counter, 50 kg law gauge, sender/receiver, chess
- `assets/people/limdi_police_poshdoda_team_accused_1.jpg`, `_2.jpg`: Limdi police team, two accused, Swift, sealed sacks (own photos). For this case only.

## Jetpur pollution pind-daan at Kerali (Bhadar river), 27 Dec 2026, reporter Chirag Solanki
- `videos/2026-12-27-jetpur-pradushan-pinddaan/`: long 16:9 (138.7 s), Short 12.9 s, Instagram 11.8 s, thumbnail, cover, WhatsApp plate
- `assets/photos/jetpur_pradushan_pinddaan/clip_*.jpg`: Bhadar river dark water with white foam (584), ritual frames (own footage); `assets/people/jetpur_pinddaan_priest_cutout.png`: use for this story only
- `tools/jetpur_pradushan_pinddaan/k.py`: reusable scenes: garlanded photo frame, factory-to-sea pipeline, Jetpur-Porbandar route map, under-the-sea with drawn whale shark, ZLD closed loop. `voice.mp3` + `tail.mp3`: reuse, do not regenerate

- `assets/brand/cta_youtube.wav`: Short ending voice "નીચેની લિંક પર ક્લિક કરો અને જુઓ પૂરો અહેવાલ" (3.1 s), reuse in every YouTube Short
- `assets/brand/cta_instagram.wav`: Reel ending voice "બાયોમાં આપેલી લિંક પર ક્લિક કરો અને જુઓ પૂરો અહેવાલ" (3.55 s), reuse in every Instagram video
- Ending builder and samples: `tools/ending_sample/ending.py` (`yt` or `ig`)

## YouTube thumbnail style, final (owner's choice, 28 Dec 2026)
- Every thumbnail: white left side with the text, real footage behind on the right, cut-out person in front. Call `white()` in `tools/thumb_white/thumb.py` (examples: `tools/jetpur_pradushan_pinddaan/thumb_white.py`, `tools/jafrabad_medical_camp/thumb_white.py`). If a cut-out does not fit, the same white layout with a plain photo is allowed: `tools/jafrabad_medical_camp/thumb.py`. Do not use `tools/thumb_new/thumb.py` (footage style).

## Government people and offices sent by the owner, 28 Dec 2026 (reuse in any story; check here before asking him for a photo)
- `assets/people/bhupendra_patel_cm_portrait.jpg`: Chief Minister Bhupendra Patel, white background, BJP scarf (state government, mines and minerals, revenue stories, all Gujarat)
- `assets/people/harsh_sanghavi_dycm_portrait.jpg`: Deputy CM Harsh Sanghavi, home department (police and crime stories, all Gujarat)
- `assets/places/gir_somnath/jilla_seva_sadan_gir_somnath.jpg`: Jilla Seva Sadan, Gir Somnath, district offices building (any Gir Somnath district story)
- `assets/places/gir_somnath/una_police_station.jpg`: Una police station, Gir Somnath (any Una taluka story). A man on the phone stands in the doorway: crop to the signboard, do not show him in crime stories

## Khapat soil mining allegation (Una, Gir Somnath), 28 Dec 2026, reporter Rajak Naya
- `assets/photos/khapat_mati/`: own clip (33 s; usable parts about 2-4 s, 9-10 s, 30-33 s) and still of tractor with loaded trolley. Allegation only, not proven

## Leaders' photos in the app (Gujarat Diary): look here first for any MLA or MP
- `website/neta/<id>.webp` (260x260, use as a small card only), names, seats and districts in `website/diary.json` ("f": 1 means a photo exists). Una: m93 Kalubhai Rathod; Somnath m90; Talala m91; Kodinar m92; CM m41

## King film, Anjar (Kutch) cinema visit, 28 Dec 2026, reporter N. Vishwakarma
- `videos/2026-12-28-anjar-king/`: long 16:9 (100.6 s), Short 14.7 s, Instagram 15.1 s, thumbnail, covers, WhatsApp plate
- `assets/people/anjar_hindu_yuva_sangathan_member_cutout.png`: man in saffron scarf from our own footage, name not known; use for this story only
- `tools/anjar_king/`: builder (`k.py`, `short.py yt|ig`, `thumb.py`, `cover.py`), source clips `sa.mp4` (Sanelite), `st.mp4` (Stellar), `voice.mp3` (reuse, do not regenerate); reusable: two portrait clips side by side in 16:9, two-panel cards, city problem tiles. Run in a folder with /home/claude/repo pointing to this repo and voice.wav made by tools/voice_clean.sh. Anjar map pin (434,411)
- `assets/people/bhupendra_patel_cm_cutout.png`, `assets/people/harsh_sanghavi_dycm_cutout.png`: background removed, 28 Dec 2026, reuse
- Khapat: `assets/thumbnails/khapat_mati_thumbnail_16x9.jpg`, `tools/khapat_mati/` (`thumb.py`, `preview.py` = sample frames). Owner's order: photos he sends first, app photos after
- Khapat finished: `videos/2026-12-28-khapat-mati/` (long 116.4 s, Short 13.2 s, Instagram 13.6 s, covers, WhatsApp plate). `tools/khapat_mati/`: `k.py`, `short.py yt|ig`, `cover.py`, `voice.mp3` (reuse, do not regenerate); before running make voice.wav with tools/voice_clean.sh and copy the clip as raw.mp4. Reusable: framed leader photo with red name strip (`lframe`), office roll call tiles, phone frame with the viral clip, earth leaving home in a trolley, tractor tracking with red ring, permission paper. Una pin (643,911)
- Khapat long video on YouTube: https://youtu.be/1MPcL5RUs5g (28 Dec 2026)
- Khapat Facebook reel: post 1491212284078659_122114091513574143 (28 Dec 2026)

## 3D સેતુ: Sudarshan Setu (Okha-Beyt Dwarka), 28 Dec 2026
- `videos/2026-12-28-sudarshan-setu/`: Short / Instagram 65.6 s, cover, WhatsApp plate. YouTube: https://youtube.com/shorts/xoNnhiiwZ3U
- `tools/3d_setu_sudarshan/`: 3D models (bridge, sea, sky, vehicles, boats, map), voice and builder; see its README. Reuse the models and the voice

## Nandgam (Bhachau, Kutch) tanker truck fire, 28 Dec 2026, reporter N. Vishwakarma
- `videos/2026-12-28-bhachau-truck-aag/`: long 16:9 (96.4 s), Short 13 s, Instagram 13.4 s, thumbnail, covers, WhatsApp plate
- `assets/photos/bhachau_truck_aag/`: burnt tanker front with smoke, reporter's clips `raw.mp4` (hose, two fire engines, pump) and `rawv.mp4`; own footage. `assets/people/bhachau_fire_hose_man_cutout.png`: man spraying water, name not known, this story only
- `tools/bhachau_truck_aag/`: `k.py`, `short.py yt|ig`, `thumb.py`, `thumb2.py`, `cover2.py`, `plate2.py` (these three put accused + PI Rana together), `voice.mp3` (reuse, do not regenerate). Before running: voice.wav by tools/voice_clean.sh, copy raw.mp4, rawv.mp4 and tanker_front_smoke.jpg as ph.jpg. Reusable: 10-truck grid where the fire could spread, six-name team tiles, newspaper cutting card. Nandgam/Bhachau map pin approx (495,366)

## Mohabatpara (Gir Somnath) lion on the canal, 28 Dec 2026, reporter Rajak Naya (જિલ્લા પત્રકાર, ગીર સોમનાથ)
- `videos/2026-12-28-mohabatpara-sinh/`: long 16:9 (100.3 s), Short 15.2 s, Instagram 15.7 s, thumbnail, covers, WhatsApp plate. Long video: https://youtu.be/42c6g70JROY. Facebook reel: post 1491212284078659_122114169849574143. X via Buffer post 6b32171371989f398803edb7
- `assets/photos/mohabatpara_sinh/`: own clips `a.mp4` (lion walking on the canal bank; avoid 6.0-6.9 s, a head passes) and `b.mp4` (lion walks towards the camera, turns into the bushes at 13.4 s), `lion_canal_still.png`
- Taluka NOT confirmed: two villages have this name (Gir Gadhada and Sutrapada talukas), so only the district is written and the map pin is approximate
- `tools/mohabatpara_sinh/`: `k.py`, `short.py yt|ig`, `thumb.py`, `track.py`, `voice.mp3` (reuse, do not regenerate). Before running: voice.wav by tools/voice_clean.sh, copy a.mp4 and b.mp4. Reusable: inspection tick list beside a clip, attendance register, 674/891 lion bars, phone with viral clip

## Jafrabad, Vivekanand Society (Vadhera road) two lions, 28 Dec 2026, bureau report
- `videos/2026-12-28-jafrabad-sinh-society/`: long 16:9 (99.1 s), Short 12.8 s, Instagram 13.2 s, thumbnail, covers, WhatsApp plate
- `assets/photos/jafrabad_sinh_society/`: own clips (one lion on the road; two lions and a passing vehicle), kill must stay blurred when used
- `tools/jafrabad_sinh_society/`: `trk.py`, `trk2.py`, `pre.py` (track and blur the kill; copy the clips as a.mp4 and b.mp4), `k.py`, `short.py yt|ig`, `thumb.py`, `thumb2.py`, `cover2.py`, `plate2.py` (these three put accused + PI Rana together), `voice.mp3` (reuse, do not regenerate). Reusable: lion count grid 67 to 94 (Rajula-Jafrabad-Nageshree coast, 2020 to 2025), welcome song tiles, phone with viral clip
- Jafrabad Vivekanand Society lions long video on YouTube: https://youtu.be/iTQsyRjPP6c (28 Dec 2026)
- Jafrabad Vivekanand Society lions Short on YouTube: https://youtube.com/shorts/Y07TMFfqMf4 (28 Dec 2026)

## Rajula cold wave: cattle at a bonfire, 108 staff, 28 Dec 2026, reporter Rasid Sumra (અમરેલી જિલ્લા રિપોર્ટર)
- `videos/2026-12-28-rajula-thandi/`: long 16:9 (107.9 s), Short 15.2 s, Instagram 15.6 s, thumbnail, covers, WhatsApp plate. YouTube: https://youtu.be/Pxc_FOTjiY4
- `assets/photos/rajula_thandi/`: own clips `a.mp4`, `b.mp4` (cattle at a roadside fire at night; in a.mp4 use from 3.0 s, vehicles pass before), `c.mp4` (108 staff at a fire, daylight), stills
- `tools/rajula_thandi/`: `k.py`, `short.py yt|ig`, `thumb.py`, `thumb2.py`, `cover2.py`, `plate2.py` (these three put accused + PI Rana together), `voice.mp3` (reuse, do not regenerate). Before running: voice.wav by tools/voice_clean.sh, copy a, b, c.mp4 and the foggy morning picture as fog.png. Reusable: mystery blur with question mark (`kmyst.py`), falling thermometer, city temperature bars, shivering blanket, 108 duty tiles
- Jafrabad Vivekanand Society lions: Facebook reel 2073684223310000 and X post (Buffer 6b321bed566862e1b5b516dd) done, 28 Dec 2026; Instagram posted by the owner himself
## Amreli samuh nikah (11 couples, Arabvada Masjid), 28 Dec 2026, no reporter name (owner's decision)
- `videos/2026-12-28-amreli-samuh-nikah/`: long 16:9 (94.7 s), Short 15.1 s, Instagram 15.5 s, thumbnail, covers, WhatsApp plate
- `assets/photos/amreli_samuh_nikah/`: two photos (marriage register blurred) and the original clips; own footage. `assets/people/amreli_samuh_nikah_groom_cutout.png`: groom with face covered by flowers, this story only
- Which man is Pir Sayyad Mehboobbapu Kadri Ahmadi is NOT confirmed: never put that name on a face
- `tools/amreli_samuh_nikah/`: `k.py 169`, `short.py yt|ig`, `thumb.py`, `thumb2.py`, `cover2.py`, `plate2.py` (these three put accused + PI Rana together), `voice.mp3` (reuse, do not regenerate). Before running: voice.wav by tools/voice_clean.sh, clips re-encoded at 30 fps as v<number>.mp4. Reusable in `sc.py`: wedding card in a safe, DJ speakers and neighbour's house, clock against instalment calendar, guest with speech bubble. Amreli map pin (681,746)
- Amreli samuh nikah long video on YouTube: https://youtu.be/-tcQGC51aXc (28 Dec 2026)
- Amreli samuh nikah Short on YouTube: https://youtube.com/shorts/GsyvXNWGFh0 (28 Dec 2026)
- Amreli samuh nikah Instagram reel: https://www.instagram.com/reel/DhfKBcXREzF/ (28 Dec 2026)
- Instagram captions: use exactly 5 hashtags. On 28 Dec 2026 a caption with 7 showed only the first 5 as links, the rest became plain words. Put #BharatSetuNews among the 5

## Sanjeli (Dahod) liquor truck, 28 Dec 2026, no reporter named in the source (Dahod LCB press note)
- `assets/photos/sanjeli_daru/`: `a.mp4` (26.8 s, 1280x720, NO sound; LCB team, accused, liquor boxes at Sanjeli police station; last second fades to black), `team_photo.jpg` (a finger covers the lower right corner: crop it), `pressnote.jpg` (facts: 393 boxes, 18,864 bottles, Rs 20,45,520; truck Rs 20,00,000; phone Rs 5,000; total Rs 40,50,520). For this case only. The men in the photo are not named one by one, so do not label them
- `assets/people/ravirajsinh_jadeja_sp_dahod_office.jpg`: Ravirajsinh Jadeja, SP Dahod, in uniform at his desk (name plate readable, large file: best one), from user, 28 Dec 2026. Reuse in any Dahod district police story; confirm he is still SP first
- `assets/people/ravirajsinh_jadeja_sp_dahod_award_collage.jpg`: small collage from the 2023 police award ceremony, from user, 28 Dec 2026 (low resolution, old event: small use only)
- `assets/places/dahod/sp_office_dahod_board.jpg`: signboard of the SP office, Dahod, with the building behind (588x372, small: use as a card, not full screen), from user, 28 Dec 2026. Reuse in any Dahod police story

## Bagdana (Mahuva, Bhavnagar) police inspection for the 50th punyatithi festival, 28 Dec 2026, reporter Abbas Ravjani (મહુવા તાલુકા પત્રકાર)
- `videos/2026-12-28-bagdana-police/`: long 16:9 (109 s), Short 14.2 s, Instagram 14.6 s, thumbnail, covers, WhatsApp plate
- `assets/photos/bagdana_police/`: 12 own clips (shrine and ashram, police convoy, SP car on the ground, police station) and one photo. `assets/people/bagdana_two_officers_cutout.png`: two officers, names NOT confirmed, never put a name on them and never use them beside the constable transfer
- `tools/bagdana_police/`: `k.py 169`, `short.py yt|ig`, `thumb.py`, `thumb2.py`, `cover2.py`, `plate2.py` (these three put accused + PI Rana together), `voice.mp3` (reuse, do not regenerate). Before running: voice.wav by tools/voice_clean.sh, clips re-encoded at 30 fps as v<number>.mp4, road/ clips beside them. Reusable in `sc.py`: parking lot quarrel, viral phone, transfer between two places, 250-people crowd grid, days-left calendar, CM frame. Bagdana map pin (833,810)
- Sanjeli finished, reporter કિશોર ડબગર, દાહોદ જિલ્લા પત્રકાર: `videos/2026-12-28-sanjeli-daru/` (long 138.3 s, Short 17.9 s, Instagram 18.4 s, thumbnail, covers, WhatsApp plate). `tools/sanjeli_daru/`: `k.py`, `short.py yt|ig`, `thumb.py`, `voice.mp3` + `tail.mp3` (reuse, do not regenerate; `voice.sh` joins them). Before running: copy a.mp4 and team_photo.jpg from assets/photos/sanjeli_daru, run voice.sh. Reusable: drawn truck with opening side panel and boxes, night road with police check, binocular view, leader frame with question rows, 11-against-1 count, "?" chain. eleven_v4 stops at 2 minutes: scripts over about 1,900 letters need two parts
- Bagdana police inspection long video on YouTube: https://youtu.be/ZgniDfLcHNw (28 Dec 2026)
- Bagdana police inspection Short on YouTube: https://youtube.com/shorts/aJH5ROD73Dk (28 Dec 2026)
- Bagdana police inspection Instagram reel: https://www.instagram.com/reel/DhfQMfcRdH7/ (28 Dec 2026)

## Limkheda (Dahod) ration dealers' memorandum, 28 Dec 2026, reporter Kishor Dabgar (દાહોદ જિલ્લા પત્રકાર)
- `videos/2026-12-28-limkheda-ration/`: long 16:9 (197.3 s), Short 16.5 s, Instagram 16.9 s, thumbnail, covers, WhatsApp plate
- `assets/photos/limkheda_ration/`: 15 own clips; `v860.mp4` is the bite of Ashish Shah (74.7 s), `v711.mp4` Mahesul Bhavan Limkheda building, `v709.mp4` mamlatdar chamber board, `v710.mp4` and `v716.mp4` handing over the memorandum
- `assets/people/ashish_shah_limkheda_cutout.png`: Ashish Shah, president of the Limkheda taluka Fair Price Shop Association (the man speaking in the bite), background removed, reuse in ration stories. `assets/people/ramanbhai_solanki_minister_cutout.png`: Ramanbhai Solanki, Food and Civil Supplies Minister (confirm he still is before reuse), from the app photo
- `assets/places/gandhinagar/swarnim_sankul_1.jpg`: Swarnim Sankul 1, Gandhinagar (state government offices), from user, 28 Dec 2026. Reuse in any state government story
- `tools/limkheda_ration/`: `k.py 169`, `short.py yt|ig`, `thumb.py`, `voice.mp3` and `tail.mp3` (reuse, do not regenerate; the first take stopped at 125 s, so `tail.mp3` holds the rest). Before running: voice.wav and tail.wav by tools/voice_clean.sh, clips re-encoded at 30 fps. Reusable in `sc.py`: ration shop with shutter and padlock, slow server phone with queue, letter flying to Gandhinagar, price change with arrow, 15 days against 13 months calendars, mango seed that sprouts. Limkheda map pin (1258,465)
- Sources for the old promise (Rs 1.50 to Rs 3 per kg, Nov 2025): deshgujarat.com, 4 Nov 2025
- Bagdana police inspection Facebook page reel: https://www.facebook.com/reel/1505277295046591 (post 1491212284078659_122114204535574143). The separate Facebook account got it through Instagram sharing (28 Dec 2026)
- Limkheda ration dealers long video on YouTube: https://youtu.be/_X8AF5X_FS8 (28 Dec 2026)
- Limkheda ration dealers Short on YouTube: https://youtube.com/shorts/NsUNEpPMmdw (28 Dec 2026)
- Limkheda ration dealers Instagram reel: https://www.instagram.com/reel/DhfULBWxxmp/ (28 Dec 2026)

## Upload checklist (how each check was done on 28 Dec 2026)
- YouTube long, in Studio (Chrome): playlist, tags, location, recording date, AI use, end screen (Import from latest video), one playlist card near the end. Save, reload and check
- YouTube Short: Related video = the long video, cover file, playlist, tags, location, recording date, AI use. No end screen or cards there
- Instagram: 5 hashtags only, location, cover, comments on
- Facebook: after posting the reel, open Edit reel and add the location and the cover (Choose a thumbnail, Upload); the posting tool sets neither
- Limkheda ration dealers: Facebook page reel https://www.facebook.com/reel/1543675158834674 and X post (Buffer 6b323fb4566862e1b5c31bf1) done, 28 Dec 2026
- Bagdana police inspection: all links, pending X text and how-to notes in `videos/2026-12-28-bagdana-police/links.md`
- Bagdana police inspection X post: https://x.com/BharatSetunews/status/2137503450036392422 (Buffer 6b3240d2566862e1b5c3786f, 28 Dec 2026)
- ElevenLabs eleven_v4: a script of about 2,100 Gujarati characters came back cut at 125 s (28 Dec 2026, Limkheda). Always check that the last words are there; voice only the missing tail

## Babarkot (Jafrabad, Amreli) lion teased with a stick, PART 2: arrest, 28 Dec 2026, no reporter name (owner's decision)
- Follow-up of `videos/2026-12-26-babarkot-sinh/` (part 1: https://youtu.be/SdehxzGYcjk). `videos/2026-12-28-babarkot-sinh-bhag2/`: long 16:9 (74.6 s), Short 14.4 s, Instagram 14.8 s, thumbnail, covers, WhatsApp plate
- `assets/photos/babarkot_sinh_bhag2/`: own clips `lion.mp4`, `off.mp4` (accused walked out of the forest office, NO sound), `group.jpg` (officers and accused). Officers' names NOT confirmed: never put a name on them. GSTV says the accused came to the office himself after a notice, so say "ધરપકડ", not "પકડાયો"
- `assets/people/babarkot_sinh_accused_masked_cutout.png`: accused with covered face, this story only; accused, not convicted
- `tools/babarkot_sinh_bhag2/`: `k.py 169`, `short.py yt|ig`, `thumb.py`, `thumb2.py`, `cover2.py`, `plate2.py` (these three put accused + PI Rana together), `voice.mp3` (reuse, do not regenerate). Before running: voice.wav by tools/voice_clean.sh, clips at 30 fps as lion.mp4 and off.mp4, part 1 long video as p1.mp4, bed.mp3 = assets/music/lokdayro_instrumental_90s.mp3, sank.jpg = assets/places/gandhinagar/swarnim_sankul_1.jpg. Reusable: part 1 recall frame with stamp, then/now photo pair, like/case song panels

## Kukma (Bhuj, Kutch) murder case, 28 Dec 2026, reporter credit "ભારત સેતુ બ્યુરો, ભુજ, કચ્છ" (owner's decision)
- `videos/2026-12-28-kukma-hatya/`: long 16:9 (117.8 s), Short 17.2 s, Instagram 17.7 s, thumbnail, covers, WhatsApp plate
- `assets/photos/kukma_hatya/`: own clips. g, a, b = LCB West Kutch team with the four accused; e = sealed evidence box and key; o = police statement (74 s). This case only. The seated men are not matched to names, and whose the white Swift is was not confirmed: label neither
- `assets/people/dr_vishwa_shah_west_kutch_police_cutout.png`: Dr. Vishwa Shah, West Kutch police (name from her name plate, post NOT confirmed)
- `tools/kukma_hatya/`: `gen.py` (writes k.py from scenes.py), `k.py`, `short.py yt|ig`, `thumb.py`, `thumb2.py`, `cover2.py`, `plate2.py` (these three put accused + PI Rana together), `voice.mp3` (reuse, do not regenerate). Before running: voice.wav by tools/voice_clean.sh, clips re-encoded at 30 fps. Reusable: top-view road bend with car, truck and police tape. Kukma map pin (380,387)
- Babarkot lion part 2 (arrest) long video on YouTube: https://youtu.be/dp3LQMoQWVg ; Short: https://youtube.com/shorts/QW8MBhu4qk0 (28 Dec 2026), both checked in Studio
- Babarkot lion part 2 Instagram reel: https://www.instagram.com/reel/Dhfa_uMxza0/ (28 Dec 2026; location added, our cover was not set at upload)
- Babarkot lion part 2: Facebook page reel https://www.facebook.com/reel/944071718734088 (cover set) and X post (Buffer 6b324c6b20fdbc280001b365) done, 28 Dec 2026
- Learned on Sanjeli, 28 Dec 2026: Instagram keeps only the first 5 hashtags, so give 5; Instagram place and caption can be edited in Chrome (post menu, Edit); a YouTube Short's own cover can be uploaded in Studio (Thumbnail, Upload file); end screen: "Import from latest video" gives the right boxes and time

## Bordi Samadhiyala (Jetpur, Rajkot) CC road fast, 28 Dec 2026, reporter Chirag Solanki
- `videos/2026-12-28-bordi-samadhiyala-cc-road/`: long 16:9 (143.5 s), Short 18.7 s, Instagram 19.1 s, thumbnail, covers, WhatsApp plate; captions and status in `links.md`
- `assets/photos/bordi_samadhiyala/`: own clips. 894 = bite of Devshibhai Rathod (83 s), 916/917/919 = him on the fast, 918/920 = Jetpur taluka panchayat office, 924 = his placard
- `assets/people/devshibhai_rathod_bordi_cutout.png`: this story only. `assets/places/rajkot/jetpur_taluka_panchayat_1.jpg`, `_2.jpg`. `assets/graphics/ghost_road_cartoon.png`: our own drawn ghost, transparent
- `tools/bordi_samadhiyala/`: `gen.py` (writes k.py), `k.py 169`, `short.py yt|ig`, `thumb.py`, `thumb2.py`, `cover2.py`, `plate2.py` (these three put accused + PI Rana together), `voice.mp3` (reuse, do not regenerate), `spook.wav`. Before running: voice.wav by tools/voice_clean.sh, clips at 30 fps as v<number>.mp4. Reusable: ghost rising from a cracked road (`gs.py`, both shapes, label ગ્રાફિક્સ), road X-ray block with dig, cement, dip and cracks, core-cutting, report with stamp, day counter, CM and Jetpur MLA side by side

## Mahuva (Bhavnagar) ration dealers' memorandum, 28 Dec 2026, reporter Abbas Ravjani (મહુવા તાલુકા પત્રકાર)
- `videos/2026-12-28-mahuva-ration/`: long 16:9 (117.9 s), Short 15.3 s, Instagram 15.7 s, thumbnail, covers, WhatsApp plate, links.md
- `assets/photos/mahuva_ration/`: 4 photos and 3 own clips in the Mahuva mamlatdar office; `v119_bite.mp4` is the leader's bite outside Taluka Seva Sadan, Mahuva
- `assets/people/nimuben_bambhaniya_1.jpg`, `_2.jpg`, `_3.jpg` (from user) and cut-outs `nimuben_bambhaniya_mos_cutout.png` (peach sari), `nimuben_bambhaniya_namaste_cutout.png` (party scarf): Nimuben Bambhaniya, Union MoS for food and consumer affairs, MP Bhavnagar
- `assets/people/mahuva_ration_aagevan_cutout.png`: the ration association leader who speaks in the bite (name not given)
- `tools/mahuva_ration/`: `k.py 169`, `short.py yt|ig`, `thumb.py`, `voice.mp3` and `rep.wav` (reuse, do not regenerate). New reusable scenes in `sm.py`: three calendar days, digital rupee phone to grain sacks, teeth/chickpeas/recharge joke, commission numbers, minister intro, 31 Dec to 1 Jan, CM and minister in front of Swarnim Sankul. Mahuva map pin (794,862)

## Jetpur ST bus and tempo accident (Dhaval School, Rajkot-Somnath highway), 28 Dec 2026, reporter Chirag Solanki (જેતપુર તાલુકા પત્રકાર)
- `videos/2026-12-28-jetpur-st-bus-akasmat/`: long 16:9 (109.3 s), Short 17.4 s, Instagram 17.8 s, thumbnail, covers, WhatsApp plate, links.md
- `assets/photos/jetpur_st_bus/`: own clips. v171, v175 = crashed bus front; v178 = its rear; v168 = tempo rear; v180, v176 = police; v166 = driver's bite (brake failure at 20.0-30.2 s); route_board.jpg. The bus in v170 is a DIFFERENT bus (number T1524), not the crashed one (T1810)
- `assets/people/kirankumar_st_driver_jetpur_cutout.png`: driver, this story only
- `tools/jetpur_st_bus/`: `k.py 169`, `short.py yt|ig`, `thumb.py`, `thumb2.py`, `cover2.py`, `plate2.py` (these three put accused + PI Rana together), `voice.mp3` (reuse, do not regenerate). Before running: voice.wav by tools/voice_clean.sh, clips re-encoded at 30 fps as v<number>.mp4. Reusable in `sc.py`: Diu to Rajkot route map with a moving bus, passenger count with injured marked, fare rise card, three-event timeline, Harsh Sanghavi question (transport department), brake check sheet
- Mahuva ration dealers links (28 Dec 2026): long https://youtu.be/DD_uPf_133E, Short https://youtube.com/shorts/jP0FNX9mLm8, Instagram https://www.instagram.com/reel/DhflWBpRwz8/, Facebook https://www.facebook.com/reel/1696506261881185, X https://x.com/BharatSetunews/status/2137540161026085044. All details filled in
- Jetpur ST bus accident long video on YouTube: https://youtu.be/poFFnHezSCQ (28 Dec 2026)

## Jhalod (Dahod) NH-113(56) land acquisition, 28 Dec 2026, reporter Kishor Dabgar
- `assets/people/nitin_gadkari_portrait.jpg`: Nitin Gadkari, Union road transport and highways minister (portrait, white background), from user, 28 Dec 2026. Reuse in any national highway story
- Jetpur ST bus accident Short on YouTube: https://youtube.com/shorts/sNDkHKB8avw (28 Dec 2026)
- `assets/places/dahod/jhalod_highway_khedut_bethak.jpg`: villagers and farmers sitting in a meeting under a tree, sent for the Jhalod NH-113(56) land story, from user, 28 Dec 2026 (large, good for full screen; exact village not confirmed)
- Jetpur ST bus accident Instagram reel: https://www.instagram.com/reel/DhfoeWvx9wd/ (28 Dec 2026)
- Jetpur ST bus accident: Facebook page reel https://www.facebook.com/reel/1480233054257963 and X post https://x.com/BharatSetunews/status/2137545435254247449 (28 Dec 2026)
- `assets/people/nitin_gadkari_cutout.png`: background removed, 28 Dec 2026. `assets/people/mukeshbhai_dangi_khedut_aagevan_cutout.png`: farmers' leader Mukeshbhai Dangi, pointing, Jhalod highway stories only
- `videos/2026-12-28-jhalod-highway/`: long 16:9 (163.2 s), Short 18.1 s, Instagram 18.4 s, thumbnail, covers, WhatsApp plate, links.md
- `assets/photos/jhalod_highway/`: own clips. 258 = bite with crowd behind; 428 = his speech in the hearing (3 min 36 s, good for a separate video); 264, 267-272 = hearing in the prant office, Jhalod (reuse as the office's inside)
- `tools/jhalod_highway/`: `k.py 169`, `short.py yt|ig`, `thumb.py`, voices. Before running: clean voice_1 and voice_2 by tools/voice_clean.sh and join (part 2 at 42.0 s) as voice.wav, clips at 30 fps as v<number>.mp4 (428 is used as v262). Reusable in `sj.py`: owner's board that turns, village boards on a road from above, road eating a field, land corridor, fast in front of an office, Gadkari and CM question. Jhalod map pin (1293,403)

## Govind Guru Limdi (Dahod) ration dealers' memorandum, 28 Dec 2026, reporter Kishor Dabgar
- `videos/2026-12-28-limdi-ration/`: long 140.4 s, Short 18.0 s, Instagram 18.4 s, thumbnail, covers, WhatsApp plate, links.md
- `assets/photos/limdi_ration/`: 5 own clips (v430 main bite, v431 slogans in the office, v432 handing over, v433 and v434 other bites); `avedan_office_unconfirmed.jpg` is another taluka's office, not confirmed which
- `assets/people/limdi_ration_dukandar_cutout.png`: the dealer with raised hand (name not confirmed)
- `tools/limdi_ration/`: `k.py 169`, `short.py yt|ig`, `gc.py`, `thumb2.py`, `voice.mp3` (reuse, do not regenerate). Before running: voice.wav by tools/voice_clean.sh, clips at 30 fps as vb1, vnara, vavedan, vb2, vb3. Reusable in `sl.py`: recharge phone, Rs per kg sum, balance scale proverb, song panels with lyrics and manjira, talks failed, 17,000 shops, grain or OTP. Limdi map pin (1291,451)

## Kutch Congress Sevadal "Seva Sathi" launch, 28 Dec 2026, reporter N. Vishwakarma (કચ્છ જિલ્લા પત્રકાર)
- `videos/2026-12-28-kutch-seva-sathi/`: long 16:9 (118.7 s), Short 16.2 s, Instagram 16.6 s, thumbnail, covers, WhatsApp plate, links.md
- `assets/photos/kutch_seva_sathi/`: pa = speech in the Kutch district Congress office, pb and pc = flag gathering, flag.mp4 (no sound), bite.mp4 (used 42.4-56.0 s). People are NOT matched to names: label nobody
- `assets/people/kutch_congress_neta_seva_sathi_cutout.png`: speaker in the office, name not confirmed, this story only
- `tools/kutch_seva_sathi/`: `k.py 169`, `short.py yt|ig`, `thumb.py`, `thumb2.py`, `cover2.py`, `plate2.py` (these three put accused + PI Rana together), `voice.mp3` (reuse, do not regenerate). Before running: voice.wav by tools/voice_clean.sh, clips at 30 fps, photos as pa/pb/pc.jpg, gv.jpg = assets/places/gandhinagar/swarnim_sankul_1.jpg. Reusable in `sc.py`: proverb that flips, founding-date pair, 30+ years counter to election card, two guide cards, swinging broom

## Amreli Congress 142nd foundation day, 28 Dec 2026, no reporter name (desk)
- `videos/2026-12-28-amreli-congress-sthapana/`: long 16:9 (111.6 s), Short 14.0 s, Instagram 14.3 s, thumbnail, covers, WhatsApp plate, links.md
- `assets/photos/amreli_congress_sthapana/`: 6 own photos (p1-p6) and 4 own clips; Amreli Congress office inside, reuse
- `assets/people/amreli_congress_nara_karyakar_cutout.png`: worker with raised fist, name not confirmed, this story only
- `tools/amreli_congress_sthapana/`: `k.py 169`, `short.py yt|ig`, `thumb.py`, `thumb2.py`, `cover2.py`, `plate2.py` (these three put accused + PI Rana together), `voice.mp3` (reuse, do not regenerate). Before running: copy p1-p6.jpg here, voice.wav by tools/voice_clean.sh, clips at 30 fps (bhashan=vb, vande_mataram=vg, nara_1=vn, nara_2=vr), long mp4 copied here for short.py. Reusable in `sc.py`: assembly chairs that pop in and slide away, proverb pair, government report card. Amreli map pin (681,746)
## Jesawada (Garbada, Dahod) bogus doctor, 29 Dec 2026, reporter Kishor Dabgar
- `videos/2026-12-29-jesawada-bogus-doctor/`: long 16:9 (157.1 s), Short 15.6 s, Instagram 15.9 s, thumbnail, covers, WhatsApp plate, captions.md, links.md, script.md. All posted 29 Dec 2026
- `assets/people/praful_pansheriya_health_minister_1.jpg` (portrait with department board), `_meeting.jpg` (meeting), `praful_pansheriya_health_minister_cutout.png`: Praful Pansheriya, Gujarat health minister, from user, 29 Dec 2026. Reuse in any health story; confirm he is still minister first
- `assets/people/jesawada_accused_kalidas_haldar_cutout.png`: accused, not convicted, this story only
- `assets/photos/jesawada_bogus_doctor/`: own clips and press note. Clinic clip is saved with bystanders' faces blurred; use only 0.8-5.6 s
- `tools/jesawada_bogus_doctor/`: `k.py 169`, `short.py yt|ig`, `thumb.py`, `thumb2.py`, `cover2.py`, `plate2.py` (these three put accused + PI Rana together), `voice.mp3` (reuse, do not regenerate). Before running: voice.wav by tools/voice_clean.sh, clinic clip as vcl.mp4, SOG clip as vsog.mp4, plus team.jpg, board.jpg, meet.jpg, minph.jpg from assets. Reusable in `sc.py`: degree frame with stamp, confidence meter, spinning swivel chair song, eye chart, who saw it and who did not, law book, sick law book, Rs scale, health minister question. Jesawada map pin (1299,487), approximate
- Amreli Congress foundation day: all links (YouTube, Short, Instagram, Facebook, X) in `videos/2026-12-28-amreli-congress-sthapana/links.md`, 29 Dec 2026, ALL DONE
- `assets/people/sj_rana_pi_sog_dahod.jpg`, `sj_rana_pi_sog_dahod_cutout.png`: PI S.J. Rana, SOG Dahod (named by the owner), 29 Dec 2026. `assets/places/dahod/jesawada_police_station_board.jpg`: Jesawada police station board
- Jesawada builder also needs voice2.wav (voice2.mp3 by voice_clean.sh) and jps.jpg (police station board). More reusable scenes in `sc.py`: two police forces compared, tiger in a paper cage, NMC Act book, complaint to court steps, PI and minister question

## assets/app (28 Dec 2026)
Samples and pictures of the app: announcement post (not approved), New Year card, install steps, 3D સેતુ, village report card, reference IDs, admin. Names and numbers in them are invented. See tools/APP_NOTES.md.

## Dwarka museum roof, 29 Dec 2026
- `assets/people/pal_ambaliya_congress_cutout.png`: Pal Ambaliya, Congress leader, from his own statement clip; reuse
- `assets/places/dwarka/bjp_dwarkesh_kamalam_front.jpg`, `_close.jpg`: BJP district office Shri Dwarkesh Kamalam, given by the user
- `assets/photos/dwarka_museum/`: statement clip and four symbolic 3D clips (building, roof falling inside, load test, roof from above), 1920x1080
- `tools/dwarka_museum/`: builder and voice.mp3, see README; finished files in `videos/2026-12-29-dwarka-museum/`

- surat_reel_yuvak_kan_pakad_cutout.png (assets/people): મોટા વરાછા લક્ઝરી કાર રીલ, કાન પકડેલો યુવક, 29 Dec 2026
- assets/photos/surat_luxury_car_reel/: ઉત્રાણ પોલીસ સ્ટેશન, ગાડીઓ, કાન પકડાવી માફી, 19 મૂળ ક્લિપ (footage/)

## Vijpadi (Savarkundla) part 2: PI's message during reconstruction, 29 Dec 2026, reporter રસીદ સુમરા, અમરેલી જિલ્લા પત્રકાર
- `videos/2026-12-29-vijpadi-pi-sandesh/`: long 16:9 (150.6 s), Short 17.3 s, Instagram 17.7 s, thumbnail, covers, WhatsApp plate, script.md (facts and sources)
- `assets/photos/vijpadi_pi_sandesh/vijpadi_reconstruction_pi_viral_video.mp4`: the viral clip the owner sent (360x640)
- `assets/places/amreli/savarkundla_rural_police_station.jpg`, `savarkundla_town_police_station.jpg`: from the owner, reuse for Savarkundla stories
- `assets/people/vijpadi_pi_chaudhary_with_accused_cutout.png`: PI Jayesh Chaudhary (Savarkundla Rural) with the two accused, cut from the clip; this case only. Not the same person as jayesh_chaudhary_dhoraji_cutout.png
- `tools/vijpadi_pi_sandesh/`: `k.py 169`, `short.py yt|ig`, `thumb.py`; `voice.mp3` + `voice2.mp3` (reuse, do not regenerate). Reusable: `panel()` in k.py (title bar with rows appearing one by one), `foot()` (vertical phone clip in a 16:9 frame). Vijpadi map pin (733,823)

## Vadhera (Jafrabad) seaweed farming, GHCL Foundation, 29 Dec 2026, news desk
- `videos/2026-12-29-vadhera-shevad-kheti/` (વઢેરા, જાફરાબાદ: દરિયાઈ શેવાળની ખેતી, 8 પરિવાર; 16:9 124 s, Short, Instagram, thumbnail, covers, WhatsApp plate, script.md)
- `assets/photos/vadhera_seaweed/`: h,i (group photos on the beach with bamboo rafts), j (tying seaweed), k (raft with seaweed in water), l (raft at sea), fisherman_cutout.png
- `tools/vadhera_seaweed/`: build.py, short.py, thumb.py, voice.mp3, raw clips (A,B,C vertical; d,e training hall; f,g beach)

## Bhavnagar (Kaliyabid) rent-car extortion, 29 Dec 2026
- `assets/photos/bhavnagar_khandani/*.mp4` (from user): 7 hospital clips of the injured Jigar Siddhpura, incl. his statement (1000315668)
- `assets/people/jigar_siddhpura_bhavnagar_round.png`: round portrait from his statement clip
## Gir Gadhada lion cubs case, part 3 (bail rejected), 29 Dec 2026
- `videos/2026-12-29-girgadhada-sinhbal-bhag3/`: 16:9 (143 s), 12 s Short and Instagram, thumbnail, cover, WhatsApp plate, links.md (facts)
- `tools/girgadhada_jamin/`: builder (`k.py`, `short.py yt|ig`, `thumb.py`, graphics in `gs.py`: order with stamp, timeline, duha card, minister question card); `pfit()` puts an upright clip on 16:9
- `assets/people/arjun_modhwadia_van_mantri.png`: Arjun Modhwadia, forest minister (from owner); `danabhai_ratadiya_chairman_portrait.jpg`: Danabhai Ratadiya, accused, chairman of the Social Justice Committee (from owner)
- `assets/places/gir_somnath/girgadhada_nyaymandir_court.jpg`, `girgadhada_court_board.jpg`, `taluka_seva_sadan_girgadhada.jpg`: Gir Gadhada court building, court board, Taluka Seva Sadan (from owner)
- `assets/photos/girgadhada_sinhbal_bhag3/`: court arch clip, viral lion cubs clip (own footage from owner)

## Upleta KING film protest, 29 Dec 2026
- `assets/people/rameshbhai_ramchandani_vhp_upleta_cutout.png`: Rameshbhai Ramchandani, vice-president VHP Upleta, cut out of the bite clip
- `tools/upleta_king/` (builder k.py, short.py, thumb.py, voice.mp3, the reporter's clips), `videos/2026-12-29-upleta-king/`, reporter Nayan Ravrani

## Gir Gadhada liquor car (Jhankhiya checkpost), 29 Dec 2026
- `assets/people/harsh_sanghavi_mic_speech_1.jpg`, `harsh_sanghavi_mic_speech_2.jpg`, `harsh_sanghavi_topi_wide.jpg`, `harsh_sanghavi_topi_portrait.jpg`: four photos sent by the owner for the Harsh Sanghavi (home department) question in liquor and crime stories; use these new ones first, then the older portrait
- `assets/places/gujarat/court_building_lawn_from_owner.jpg`: large court building with lawn and flag, sent by the owner for the part where law sections are spoken; reuse in any crime or law story, label "પ્રતીકાત્મક તસવીર"
- Owner's rule (29 Dec 2026): while sections and punishments are spoken, show a court photo full screen with a medium-size card, never a screen of numbers only
- `assets/photos/girgadhada_daru/`: `a.mp4` (14.6 s, 720x1280, no speech: police team, accused, car and bags in front of Gir Gadhada police station), `team_photo.jpg` (same scene, 1280x1252; sign at the top, accused seated in the middle, three blue bags, car GJ01KF7660). For this case only
- `assets/people/harsh_sanghavi_topi_cutout.png`: background removed from the topi portrait (29 Dec 2026), reuse in thumbnails
- Gir Gadhada liquor car finished, reporter રજાક નાયા, જિલ્લા પત્રકાર, ગીર સોમનાથ: `videos/2026-12-29-girgadhada-daru/` (long 107 s, Short 17.1 s, Instagram 17.5 s, thumbnail, covers, WhatsApp plate, script.md). `tools/girgadhada_daru/`: `k.py`, `thumb.py`, `short.py yt|ig`, `voice.mp3` (reuse, do not regenerate). Before running: copy a.mp4 and team_photo.jpg from assets/photos/girgadhada_daru, run `bash ../voice_clean.sh voice.mp3 voice.wav`. Reusable in `k.py`: `law()` and `lawcard()` (court photo full screen with one section card at a time), `itemcard()` (one seized item and its value over the photo), three-item value comparison, "names missing from the press note" chain, falling comic sting `comic()`

## Gir Gadhada ration short-weight complaint, 29 Dec 2026, reporter Rajak Naya
- `videos/2026-12-29-girgadhada-anaj/`: long 16:9 (137.9 s), Short, Instagram, thumbnail, covers, WhatsApp plate, script.md, links.md
- `tools/girgadhada_anaj/`: builder (`k.py`, `short.py yt|ig`, `thumb.py`), `voice.mp3` (reuse, do not regenerate), `blur.py`, blurred `shop.mp4`; reusable cards in `gs.py`: SMS phone against scales, helpline 1967, supply minister question, four-point check list

## ગોપાલપુર સ્ટેશન (ગાંધીધામ) — 30 Dec 2026
- `assets/people/ashwini_vaishnaw_1.jpg`, `_2.jpg`: રેલવે મંત્રી અશ્વિની વૈષ્ણવ
- `assets/people/trikam_chhanga.jpg`: રાજ્યમંત્રી ત્રિકમ છાંગા
- `assets/places/kutch/gopalpur_station_1-4.jpg`: ઉખડેલી ટાઇલ્સ (1,2), તૂટેલા ગેટ (3,4), 25 Dec 2026

- `assets/photos/morbi_mayor_pm/` : Morbi mayor Uttambhai Surani meeting the PM at Sansad Bhavan, group photo sent by the owner 30 Dec 2026 (reporter Nayanbhai Ravrani) and the 4:5 Instagram picture; builder `tools/morbi_mayor_plate/plate.py`

- photos/dushkal_sahay/isudan_cut.png: ઈસુદાન ગઢવી કટઆઉટ (વિડિયોમાંથી, 30 Dec 2026)
- news/2026-12-30-jhalod-ration/ : ઝાલોદ રેશન દુકાનદાર સ્ટોરી (ફાઈનલ વિડિયો, કવર, પ્લેટ, વોઈસ, બિલ્ડર, links.md)
- people/mla_mahesh_bhuria.jpg : ઝાલોદના ધારાસભ્ય મહેશ ભૂરિયા (યુઝરે આપેલો)


## દુધાળા દીપડો હુમલો (ધારી) — 30 Dec 2026
- `assets/people/jv_kakadiya_mla_dhari*`: ધારીના ધારાસભ્ય જે. વી. કાકડિયા (માલિકે મોકલેલ)
- `assets/people/pravin_mali_mos_forest*`: રાજ્યકક્ષાના વન મંત્રી પ્રવીણ માળી (માલિકે મોકલેલ)
- `tools/dudhala_dipdo/`: builder, voice, finished videos, thumbnail, covers, WhatsApp plate

## Dahod APMC Anganwadi (ICDS) oil tins, 30 Dec 2026, reporter કિશોર ડબગર, દાહોદ
- `assets/photos/dahod_icds_tel/`: 5 photos of the rickshaw and tins, plus source.txt
- `assets/people/surabhi_gautam_collector_dahod_portrait.jpg`, `..._office.jpg`: Collector Dahod Surabhi Gautam (named by the owner, 30 Dec 2026)
- `assets/places/dahod/apmc_dahod_building.jpg`, `jilla_seva_sadan_dahod_wide.jpg`, `jilla_seva_sadan_dahod_close.jpg`
- Script: highlight 2 chosen by the owner. Open: were the tins full and sealed or empty?

## સૈયદ રાજપરા ગટર (30 Dec 2026)
- `assets/photos/syed_rajpara_gatar/` — stills cut from the reporter clips

- `assets/people/lakhabhai_gohil_dudhala_cutout.png`: દુધાળાના લાખાભાઈ ગોહિલ (પોતાના વિડિયોમાંથી). વિડિયો v2 માં પત્રકાર રસીદ સુમરાનું નામ; ફાઇલ ફોટાની ક્રેડિટ ડિસ્ક્રિપ્શનમાં

## Jetpur Chinese kite string seizure, 30 Dec 2026
- `videos/2026-12-30-jetpur-chinese-dori/`: 16:9 long (137 s), YouTube Short, Instagram, covers, thumbnail, WhatsApp plate
- `assets/photos/jetpur_chinese_dori/c1.mp4, c3.mp4`: police station footage, 194 firkis on table (Jetpur City Police)
- `tools/jetpur_chinese_dori/`: k.py (long), s.py (yt|ig), cv.py, th.py, voice.mp3 (ElevenLabs, 944 credits, do not regenerate)
- Facts: 4 booked, 164 Mono Sky + 30 German Technology, Rs 77,600, PI A. D. Parmar, BNS 223/54, GP Act 131; no reporter (news desk)

## Bagdana ₹6,500 robbery complaint (Mahuva, Bhavnagar), 31 Dec 2026
- `assets/photos/bagdana_loot/`: 4 own clips, civilians already blurred (police station, spot reconstruction). Raw clips are deliberately not stored
- `tools/mahuva_loot/`: builder; `officer_up.png` police officer cutout (name not known, never label). One accused is a minor: never identify
- `videos/2026-12-31-bagdana-loot/`: long 98 s, Short 17 s, Instagram 17 s, thumbnail, covers, WhatsApp plate

## Birthday story cards, 1 Jan 2027 (Rajak Naya, N. Vishwakarma)
- `assets/posters/BharatSetu_Birthday_Rajak_Naya.jpg`, `BharatSetu_Birthday_N_Vishwakarma.jpg`: 1080x1920
- `assets/people/rajak_naya_full_red_shirt.jpg`: Rajak Naya full photo, red shirt (sent by owner 31 Dec 2026)
- `assets/posters/reference_birthday_style_vishwakarma.jpg`: birthday card style the owner wants (rich, colourful; not the plain style); builder `assets/posters/birthday_card_builder.py`
- `assets/posters/birthday_card_news_theme.py` (+ `birthday_cake_cutout.png`): channel-theme birthday story card (red intro look, district map, lower third), 31 Dec 2026
- `assets/posters/birthday_magazine_newspaper.py`: birthday magazine cover and newspaper story cards, the style the owner sent as reference (31 Dec 2026); font `tools/fonts/Rasa.ttf`
- posters/Magazine_*, Poster_*, Newspaper_* (Rajak Naya, N. Vishwakarma), 31 Dec 2026, builder posters/birthday_cards_v2.py
- posters/Heavy_Rajak_Naya.jpg, Heavy_N_Vishwakarma.jpg, 31 Dec 2026, builder posters/birthday_cards_heavy.py
- posters/Poem_Rajak_Naya.jpg, Poem_N_Vishwakarma.jpg (channel theme + original poem), 31 Dec 2026, builder posters/birthday_cards_poem.py
- posters/Ring_Rajak_Naya.jpg, Ring_N_Vishwakarma.jpg (gold glitter + ring theme), 31 Dec 2026, builder posters/birthday_cards_ring.py
- posters/Letter_Rajak_Naya.jpg, Letter_N_Vishwakarma.jpg (greeting letter), 1 Jan 2027, builder posters/birthday_cards_letter.py

## New Year 2027 letters to reporters (31 Dec 2026)
- `assets/posters/newyear_2027_letters/`: one letterhead greeting letter per reporter (8), combined PDF and builder `ny.py` (reusable letterhead)
- `assets/people/aslam_gaha_reporter.jpg`: Aslam Gaha (અસ્લમ ગાહા), associate reporter, Amreli; portrait on white, from user (1 Jan 2027)

## કાના તું તો ભારે (New Year 2027 Radha-Krishna duet, 1 Jan 2027)
- `videos/2027-01-01-kana-newyear/`: final 60 s 9:16 video, thumbnail, cover, logo board. AI visuals
- `tools/kana_newyear/`: build scripts
- YouTube https://youtube.com/shorts/gq-6gnMEzdk | Instagram https://www.instagram.com/reel/Dhn7au-xJVP/ | Facebook https://www.facebook.com/reel/4153355821634955 | X posted

## Jesar Shantinagar leopard attack (1 Jan 2027)
- `videos/2027-01-01-jesar-dipdo/`: reporter Aslam Gaha; 9:16 highlight (YouTube + Instagram), voice, builder, thumbnail, source clips. Long 16:9 video built.

## Official letterhead (confirmed by owner, 1 Jan 2027)
- Always use `assets/posters/newyear_2027_letters/ny.py` header/footer with the standard logo `assets/brand/bharat_setu_logo.png`. Do not swap in festival or New Year logos
- Viewers letter BSN/2027/09: `assets/posters/newyear_2027_viewers/` (build `hd.py`, 600 dpi)
- videos/2027-01-01-jesar-dipdo/: long 16:9 video built 1 Jan 2027 (71.8 s), builder long.py; not uploaded

## Khodiyana lions, 1 Jan 2027
- `assets/people/mahesh_kaswala_mla_savarkundla.jpg`, `..._cutout.png`: Mahesh Kaswala, MLA Savarkundla (from user)
- `videos/2027-01-01-khodiyana-sinh/` (ખોડિયાણા, સાવરકુંડલા: CCTVમાં 2 સાવજ; no reporter named), builder `tools/khodiyana_sinh/`
- assets/people/virendrasinh_jadeja_rapar_mla.jpg: વીરેન્દ્રસિંહ જાડેજા, ધારાસભ્ય, રાપર (તેમણે મોકલેલો, 1 Jan 2027)

## Lathi maize fraud, 1 Jan 2027
- `assets/people/sp_amreli_sanjay_kharat.jpg`: Sanjay Kharat, SP Amreli (from user)
- `assets/places/amreli/lathi_police_station_1.jpg`, `_2.jpg`: Lathi police station (from user)
- `videos/2027-01-01-lathi-makai/` (ફેસબુક મકાઈ છેતરપિંડી; ભારત સેતુ ન્યુઝ ડેસ્ક), builder `tools/lathi_makai/`

## ધોરાજી ટાઉનહોલ (1 જાન્યુઆરી 2027)
- people/padalia_mla_dhoraji.jpg, padalia_cut.png: ધારાસભ્ય ડૉ. મહેન્દ્ર પાડલિયા
- people/vaghela_chief_officer_banner_keshod2023.jpg, vaghela_cut.png: ચીફ ઓફિસર મુકેશ વાઘેલા (યુઝરે ઓળખ આપી; 2023નું કેશોદ બેનર)
- people/chavda_cut.png: પ્રશાંત ચાવડા (બાઈટમાંથી)
- people/dhoraji_2027-01-01_unnamed.jpg: યુઝરે આપેલો ફોટો, નામ જણાવ્યું નથી, વપરાયો નથી

## અમરાઈવાડી હત્યા (2 જાન્યુઆરી 2027)
- `people/anupamsinh_gahlaut_cp_surat_bg.jpg`, `_desk.jpg`, `_cp_cutout.png`: અનુપમસિંહ ગહલૌત, પોલીસ કમિશ્નર (યુઝરે આપેલા ફોટા)
- `places/ahmedabad/amraiwadi_police_station.png`: અમરાઈવાડી પોલીસ સ્ટેશન (યુઝરે આપેલો)
- `videos/2026-12-29-amraiwadi-hatya/`, builder `tools/amraiwadi_hatya/`
