cd /home/claude/pub
git add server2.sh stop_at.txt; git commit -qm "Live server v2"
python3 -c "
import sys;sys.path.insert(0,'/home/claude/live')
from run2 import *
l=[]
for g in GROUPS:
    l+=['h_'+k for k in g if k not in('jafpani','manthan','bhayavadar')]+['s_'+k for k in g]
open('/home/claude/live/v2/order.txt','w').write('\n'.join(n+'.ts' for n in l)+'\n')"
while :; do
  left=0
  for f in $(cat ../live/v2/order.txt); do
    [ -f $f ] && continue
    [ -f ../live/v2/s/$f ] || { left=1; continue; }
    cp ../live/v2/s/$f $f; git add $f; git commit -qm "slot $f"
    for i in 1 2 3 4; do timeout 200 git push -q origin live-bulletin && break; sleep 4; done
    : > l2; for x in $(cat ../live/v2/order.txt); do [ -f $x ] && echo $x >> l2; done
    [ -f extra.txt ] && cat extra.txt l2 > l3 && mv l3 l2
    mv l2 list2.txt; git add list2.txt; git commit -qm "list2"; git push -q origin live-bulletin; echo "$(date +%T) pushed $f"
  done
  [ $left = 0 ] && break; sleep 5
done; echo PUBDONE
