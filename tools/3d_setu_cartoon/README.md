# 3D સેતુ: કાર્ટૂન લૂક (30 Dec 2026)
Look he approved: black ink outlines, flat pastel colours, key object in red, yellow arrows, Gujarati label chips low in the frame. Free, no AI video.
- pub/kit.js: toon shader, geometry builder, canvas textures. pub/city.js: road, buildings, shops, trees, bridge deck, pier. pub/veh.js: car, taxi, rickshaw, truck, bus. pub/main.js: ink outline pass, shots, chips, arrows, sun, cracks (timeline in window.frame).
- Test frames: mkdir -p st seg; python3 r.py s 720 1 3 5 (writes st/). Video: python3 r.py v 1080 <first frame> <last frame> (30 fps, writes seg/), two processes in parallel; about 2 minutes for 16 s. Join with ffmpeg concat and add mix.wav from snd.py (run inside this folder; reuses ../3d_setu_patang/snd.py).
- Next: rounder car bodies. The expansion is drawn much larger than real; say so in the script.
- Sample: videos/2026-12-30-cartoon-namuno/ (16 s, no voice).
