for k in $1; do python3 r.py v 1080 $((k*200)) $(( (k+1)*200 < 2130 ? (k+1)*200 : 2130 )); done
