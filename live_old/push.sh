cd /home/claude/pub
F=--force
for f in $(cat list.txt); do git add $f; git commit -qm "Live bulletin part $f"; ok=0; for i in 1 2 3; do timeout 200 git push $F origin live-bulletin 2>&1 && ok=1 && break; sleep 4; done; echo "$f ok=$ok"; F=; done
git add list.txt; git commit -qm "Live bulletin playlist"; git push origin live-bulletin 2>&1 && echo ALLDONE
