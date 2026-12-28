#!/bin/sh
# Bharat Setu live v2: sends ready-made slots without re-encoding. New names in list2.txt play first.
U=https://raw.githubusercontent.com/gujaratbharatsetu-blip/Bharat-Setu-video/live-bulletin
V=https://github.com/gujaratbharatsetu-blip/Bharat-Setu-video/releases/download/live
W=/tmp/w; rm -rf $W; mkdir -p $W; cd $W || exit 1
get(){ curl -fsSL --retry 5 -m 120 "$U/$1?x=$(date +%s)"; }
touch played
# only between 09:55 and 23:00 Indian time
M=$(( ($(date +%s)+19800)%86400/60 )); if [ -z "$TESTOUT" ] && { [ $M -lt 595 ] || [ $M -ge 1380 ]; }; then echo "outside live hours"; exit 0; fi
stop_at(){ get stop_at.txt 2>/dev/null | tr -cd 0-9; }
END=${END:-$(stop_at)}; [ -n "$END" ] || END=$(( $(date +%s)+10800 ))
[ "$(date +%s)" -lt "$END" ] || { echo "no live today"; exit 0; }
S=$(get start_at.txt 2>/dev/null | tr -cd 0-9); [ -z "$TESTOUT" ] && [ -n "$S" ] && [ "$(date +%s)" -lt $((S-900)) ] && { echo "too early, live starts at $(date -d @$S)"; exit 0; }
echo "stop at $(date -d @$END)"
( n=0; last=
  while :; do
    while [ "$(ls | grep -c '\.ts$')" -ge ${AHEAD:-3} ]; do sleep 1; done
    get list2.txt > l.new 2>/dev/null && [ -s l.new ] && mv l.new l
    f=$(grep -vxFf played l | head -1)
    [ -n "$f" ] || { : > played; [ "$(wc -l < l)" -gt 1 ] && echo "$last" >> played; f=$(grep -vxFf played l | head -1); }
    if curl -fsSL --retry 5 -m 300 -o p.tmp "$V/$f"; then mv p.tmp $n.ts; n=$((n+1)); last=$f; echo "queued $f" >&2; else sleep 3; fi
    echo "$f" >> played
  done ) &
DL=$!
until [ -f 1.ts ]; do sleep 1; done
# sched.txt: "HHMM file file": these files play together between two stories, at the first change after that Indian time
mkdir -p sch
min(){ echo $(( ($(date +%s)+19800)%86400/60 )); }
( while :; do
    get sched.txt > sch/l.new 2>/dev/null && mv sch/l.new sch/l
    [ -f sch/l ] && while read -r t fs; do
      case "$t" in [0-2][0-9][0-5][0-9]) ;; *) continue;; esac
      d=$(( (1${t%??}-100)*60+1${t#??}-100-$(min) )); [ $d -le 4 ] && [ $d -ge -${LATE:-10} ] && [ ! -e sch/$t ] && [ ! -e sch/$t.done ] || continue
      rm -rf sch/$t.p; mkdir -p sch/$t.p; i=1; ok=1
      for f in $fs; do curl -fsSL --retry 5 -m 200 -o sch/$t.p/$i.ts "$V/$f" || ok=; i=$((i+1)); done
      [ -n "$ok" ] && mv sch/$t.p sch/$t && echo "ready $t $fs" >&2
    done < sch/l
    sleep ${POLL:-40}
  done ) &
SCH=$!
due(){ for q in sch/[0-9][0-9][0-9][0-9]; do [ -d "$q" ] || continue; t=${q#sch/}; x=$(( $(min)-(1${t%??}-100)*60-1${t#??}+100 )); [ $x -ge 0 ] || continue
    if [ $x -le 12 ]; then echo "quiz $t" >&2; for z in $q/*.ts; do cat $z || return 1; done; fi; mv $q $q.done; rm -f $q.done/*; return 0; done; }
feed(){ n=$(ls | grep '\.ts$' | sort -n | head -1); n=${n%.ts}
  while :; do while [ ! -f $n.ts ]; do sleep 0.2; done; due || return; cat $n.ts || return; rm -f $n.ts; n=$((n+1)); done; }
OUT="${TESTOUT:-rtmps://a.rtmps.youtube.com:443/live2/$STREAM_KEY}"
echo "LIVE START v2"
( while sleep 20; do echo "$(date +%T) $(grep -E '^(out_time|speed)=' pr 2>/dev/null | tail -2 | tr '\n' ' ')"
  s=$(stop_at); [ -z "$TESTOUT" ] && [ -n "$s" ] && [ "$(date +%s)" -ge "$s" ] && { echo "STOP TIME"; pkill ffmpeg; }; done ) &
MON=$!
while [ $(date +%s) -lt $END ]; do
  L=$((END-$(date +%s)))
  feed | ffmpeg -hide_banner -loglevel error -nostats -progress pr -readrate 1 -f mpegts -i pipe:0 -map 0:v:0 -map 0:a:0 -t $L -c copy -bsf:a aac_adtstoasc -flvflags no_duration_filesize -f flv "$OUT" 2>&1 | sed 's#live2/[^ ]*#live2/***#g'
  s=$(stop_at); [ -n "$s" ] && END=$s
  sleep 1
done
kill $DL $MON $SCH 2>/dev/null; echo "FINISHED"
