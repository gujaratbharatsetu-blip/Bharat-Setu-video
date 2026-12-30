for k in $1; do a=$((k*200)); b=$(((k+1)*200)); [ $b -gt 1767 ] && b=1767; python3 r.py v 1080 $a $b >/dev/null 2>&1; done
