# 3D Setu: lift video (28 Dec 2026)
Fast method: three.js filmed frame by frame in headless Chromium, about 20 min for 60 s on 2 cores.
1. `characters/exp.py` (needs `pip install bpy scikit-image scipy`) writes `pub/ch.bin` + `ch.json`: full-body Tiku and Jivabapa, several faces and poses. Paths in the scripts point to /home/claude/...; adjust them.
2. Copy `three.module.js`, `logo.png` and the Anek Gujarati woff2 files from `tools/3d_setu_sudarshan/pub` into `pub/`.
3. `trim.py` tightens the voice (Bhavesh Bhai, ElevenLabs UHwU6ReRgTsCs68KHc6C) and remaps word times; shots in `pub/main.js` are cut to those words.
4. `python3 r.py s 810 <seconds...>` draws stills into st/; `run.sh` renders 180-frame parts into seg/; `snd.py` makes mix.wav (closing voice from assets/brand); join with ffmpeg.
`tanker_blender/`: slow, film-quality Blender Cycles tanker scene (27-40 s per frame), unused so far.
