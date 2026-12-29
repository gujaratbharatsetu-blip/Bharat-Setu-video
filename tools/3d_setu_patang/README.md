# 3D સેતુ: પતંગની દોરી (29 Dec 2026)
Reuse this folder for the next 3D Short; it is the newest version (after tools/3d_setu_lift).
- pub/main.js: all shots, headings, cover. pub/world.js: village street, bike, kites, firki, melon, string, shop. pub/set.js: characters + lights. pub/post.js, text.js: look, captions, end card.
- pub/ch.bin.xz: the characters; run "xz -d -k pub/ch.bin.xz" first. To make new poses: characters/exp_dori.py + ch.py (pip bpy, scikit-image, scipy). three.module.js r170, fonts and logo.png are in pub/.
- Render: python3 r.py s 540 <seconds> for test frames; run.sh "0 2 4 6 8 10" and "1 3 5 7 9" in parallel (about 20 min), join seg/*.mp4, then add mix.wav from snd.py.
- Voice: ElevenLabs v4, Bhavesh Bhai UHwU6ReRgTsCs68KHc6C (419 credits for 1 minute). Word timing is free: wav2vec2 Harveenchadha/vakyansh-wav2vec2-gujarati-gnm-100 forced alignment.
- Rules: clean smooth faces, no pimples; no blood; string must go around the rod exactly.
