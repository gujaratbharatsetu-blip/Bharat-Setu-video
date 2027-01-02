for k in 3 4 5 6 7 8 9 10; do python3 r.py v 1080 $((k*200)) $(( (k+1)*200 < 2201 ? (k+1)*200 : 2201 )) 2>&1 | grep -E "^E|Traceback|Error"; done
mkdir -p end_ig end_yt
for v in ig yt; do q=""; [ $v = yt ] && q="&yt=1"; Q="$q" python3 r.py v 1080 2201 2382 2>&1 | grep -E "^E|Traceback|Error"; mv seg/02201.mp4 end_$v/; done
echo ALLDONE
