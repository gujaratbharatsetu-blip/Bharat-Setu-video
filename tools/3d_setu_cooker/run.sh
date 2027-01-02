mkdir -p seg end_ig end_yt
one(){ f=$(printf seg/%05d.mp4 $1); [ -f $f ] || python3 r.py v 1080 $1 $2 2>&1 | grep -E "^E|Traceback|Error"; }
export -f one
for k in $(seq 0 9); do echo $((k*200)) $(( (k+1)*200 < 1835 ? (k+1)*200 : 1835 )); done | xargs -P 2 -n 2 bash -c 'one $0 $1'
for v in ig yt; do q=""; [ $v = yt ] && q="&yt=1"; [ -f end_$v/01835.mp4 ] || { Q="$q" python3 r.py v 1080 1835 2022 2>&1 | grep -E "^E|Traceback|Error"; mv seg/01835.mp4 end_$v/; }; done
echo ALLDONE
