for k in $1; do python3 r.py v 1080 $((k*300)) $(( (k+1)*300 < 1983 ? (k+1)*300 : 1983 )) 2>&1 | grep -E "^E|Traceback|Error" ; done
