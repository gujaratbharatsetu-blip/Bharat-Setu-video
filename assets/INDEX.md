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
