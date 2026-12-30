# 3D સેતુ, કાર્ટૂન લૂક: ટ્રકનું પૈડું હવામાં કેમ? (30 Dec 2026, 73 s)
Newest cartoon-look builder; start the next cartoon-look 3D Short from this folder.
- pub/main.js: 29 shots cut to the voice (pub/words.json), chips, arrows, cover(). pub/big.js: truck with lift axle, air bags, sacks, person (think/point), cot, dashboard. pub/city.js: long street. pub/veh.js: rounder cars, rickshaw, bus. pub/kit.js: shader and geometry tools. pub/text.js: end card.
- Voice: ElevenLabs v4, Bhavesh Bhai UHwU6ReRgTsCs68KHc6C, 485 credits. align.py (wav2vec2 word timing), trim.py, snd.py (effects + music + closing voice).
- Render: python3 r.py s 540 <seconds> for stills (needs st/ and seg/ folders); run.sh in two parallel processes, about 18 minutes at 1080.
- Facts: 31 t with the lift axle down and 18.5 t up are gross weights of Tata Signa 3118.T (deccanherald.com/brandspot/tata-signa-3118t-power-and-efficiency-for-optimum-profitability-1023274.html).
- New Year logo version (30 Dec 2026): frames carry no logo now; lay logo_toli_both.webm over with ffmpeg (490 px at 572,112, until 67.45 s) as in 3d_setu_train. Weight cards sit at y 556/728 to stay clear of it.
