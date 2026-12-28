# 3D સેતુ (થ્રીડી સેતુ): Sudarshan Setu, 28 Dec 2026
Cinematic 3D knowledge video, 9:16, 65.6 s. YouTube Short: https://youtube.com/shorts/xoNnhiiwZ3U
Made in three.js, filmed frame by frame in headless Chrome. No AI video, no credits except the voice (479, already spent).

- `voice/hetal_raw.mp3`: Hetalben (ElevenLabs V21AuwyJQVJVwbJNnUjK). REUSE, do not generate again. `words.json`: time of every word.
- `pub/main.js`: camera shots, sea, sky, post effects, `SEQ` (cuts, matched to the voice), 3D map, inside-view scene.
- `pub/bridge.js`: reusable models: cable-stayed bridge, car, bus, truck, traffic, boats, shore, houses, trees.
- `pub/text.js`: headings, word-by-word captions, logo, watermark, white end card. `pub/caps.json`: caption timing.
- `pub/sky.jpg` (made by `sky.c`), `pub/wn.png`, `wn2.png` (water), `pub/coast.json` (real Okha-Beyt coastline, datameet/maps).
- Font: Anek Gujarati (OFL). three.js (MIT).

Run, in a folder holding these files with `st/`, `seg2/`, `out/` made first:
1. stills: `python3 r.py s 1080 1.5 13 27`  2. film: `python3 r.py r 1080 0 984` and `984 1968` (about 20 minutes)
3. sound: `python3 snd.py` writes mix.wav  4. join seg2 files with ffmpeg concat and add mix.wav
`cover.py` = cover, `plate.py` = WhatsApp plate (expects this repo at /home/claude/repo).

Facts used: main span 500 m, total 2.32 km, pylons 129.985 m, Rs 979 crore, solar 1 MW, only boats before (PMO release, Business Standard, Wikipedia). "40 storeys" is an estimate.
