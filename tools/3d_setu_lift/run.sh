for k in $1; do python3 r.py v 810 $((k*180)) $(( (k+1)*180 < 1803 ? (k+1)*180 : 1803 )); done
