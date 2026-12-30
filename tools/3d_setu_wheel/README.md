# 3D સેતુ, કાર્ટૂન લૂક: ટ્રેન સ્ટિયરિંગ વગર કેવી રીતે વળે? (30 Dec 2026, 71 s)
- scene.js holds all shots; build_main.py joins it with the shared shader/helpers of ../3d_setu_train/pub/main.js into pub/main.js.
- New here: curved track stage (S2), conical wheelset with flange (S3, setW(shift,angle)), road with pothole and car (S4).
- Voice: ElevenLabs v4, Bhavesh Bhai, 455 credits (voice/raw.mp3). align.py (wav2vec2, model in /home/claude/al/m from HF Harveenchadha/vakyansh-wav2vec2-gujarati-gnm-100), trim.py, snd.py.
- Render: bash run.sh "0 2 4 6 8 10" and "1 3 5 7 9" in parallel (about 18 min), concat seg/, overlay assets/brand/newyear_2027/logo_toli_both.webm (490 px at 572,112, until 65.5 s), add mix.wav.
