cp /tmp/tb/push.json /tmp/pj 2>/dev/null; rm -rf /tmp/tb; cp -r /home/claude/web/pub/website /tmp/tb; cp /tmp/pj /tmp/tb/push.json; cd /tmp/tb; python3 update.py --pages /tmp/tb
