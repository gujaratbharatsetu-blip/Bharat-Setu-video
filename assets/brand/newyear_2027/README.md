# New Year logo (final, approved by the owner 30 Dec 2026)
Use in every new video, top-right, instead of the plain logo:
- until 31 Dec 2026: `logo_toli_both.webm` in 16:9 AND 9:16
- 1 to 7 Jan 2027: `logo_toli_welcome.webm` in 16:9 AND 9:16
- from 8 Jan 2027: the original `assets/brand/bharat_setu_logo.png`
- accident, death or grief stories: always the original logo

All are transparent VP9, 24 fps, 30 s loops (cartoons act for the first 11 s, then only logo and board).
In 9:16 also use `logo_toli_*` (490 px wide at x=572, y=112): on 30 Dec 2026 the owner objected that the two cartoons were missing.
Decode WITH alpha: `ffmpeg -stream_loop -1 -c:v libvpx-vp9 -i logo_toli_both.webm ...` (without `-c:v libvpx-vp9` before `-i` the background is black).
Size in a 1920x1080 video: 490x296 at x=1422, y=8.
In a 1080x1920 Short or Instagram video (owner asked for both cartoons there too): 510x308 at x=560, y=195; the white place card must be only 500 wide (x 30 to 530, y 205 to 455, shrink the place name to fit) and nothing else above y 520 on the right.
`logo_board_*` (no cartoons) is a spare. The `logo_board_*` files are 588x592.
Stills: `Final_Logo_ByeBye2026.png`, `Final_Logo_Welcome2027.png`. Sample: `Final_NewYear_Logo.mp4`.
Builder: `tools/newyear_logo/ai/logo2027.py` (test: `python3 logo2027.py test`), `boards.py`, sound `s2027.py`; needs `ny.py`, `big.py`, `duo2.mp4`.
