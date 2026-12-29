# Vijpadi (Savarkundla) part 2: PI's message during reconstruction, 29 Dec 2026
Owner chose highlight A and gave the reporter: રસીદ સુમરા, અમરેલી જિલ્લા પત્રકાર. No comic songs (murder story).
voice.mp3 = highlight + body up to "...એની તપાસ થશે?" (the generator cut it at 122 s); voice2.mp3 = last question, reporter line, Short question.

હાઈલાઈટ: હાથમાં દોરડાં, માથાં નીચાં, સામે આખું ગામ! વીજપડીની દીકરીના હત્યાકેસના આરોપીઓને પોલીસે રસ્તા પર કાયદાનો પાઠ ભણાવ્યો. પણ આ પાઠ વિશે પોલીસના પોતાના વડાનો હુકમ શું કહે છે? જુઓ પૂરો અહેવાલ.

Body: place and murder (Shilpaben Solanki, 20, Bhamar road, in front of brother and sister); father Bijalbhai's complaint against Avej alias JD Sumra and Ejaz alias Ajju; both caught within hours by Savarkundla Rural police; reconstruction, accused roped with folded hands before a crowd, PI Jayesh Chaudhary's message (bite, source video 57.15-71.25 s); proverb "ન્યાયમાં દેર છે, અંધેર નથી"; DGP Dr K.L.N. Rao's circular of 12 May 2026 (no public parading, no making accused sit, no forced apology, no beating in public; disciplinary action); murder punishment (BNS 103(1): death or life imprisonment and fine) is for the court; question to the Home Department and Amreli police.

Short question (voice2): રસ્તા પર સજા? કાયદો કોના હાથમાં છે?

## Facts and sources
- Murder details, names: GSTV, Agra Gujarat News (22 Dec 2026), own part 1 video (23 Dec 2026; murder on 21 Dec)
- Both accused arrested: Gujarat Samachar video headline
- DGP circular 12 May 2026: english.gujaratsamachar.com (13 May 2026). It allows handcuffs in murder cases, so handcuffs are not criticised
- Not confirmed: FIR sections, accused ages
## Build
tools/vijpadi_pi_sandesh: voice.wav and voice2.wav by tools/voice_clean.sh; source clip as src.mp4 and re-encoded at 30 fps as v.mp4 (assets/photos/vijpadi_pi_sandesh/); frames f30.png, f46.png (ffmpeg -ss 30/46 from v.mp4); ps.jpg = assets/places/amreli/savarkundla_rural_police_station.jpg; sw.jpg = swarnim sankul. k.py 169; thumb.py (cut-out polygon is in this file's history: trio from f30); short.py yt|ig. Reusable: panel() rows card in k.py
