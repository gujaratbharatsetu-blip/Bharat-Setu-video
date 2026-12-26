#!/bin/sh
# Bharat Setu live bulletin. Needs STREAM_KEY (set by the owner in Railway). HOURS = length of the live.
U=https://raw.githubusercontent.com/gujaratbharatsetu-blip/Bharat-Setu-video/live-bulletin
W=/tmp/w; rm -rf $W; mkdir -p $W; cd $W || exit 1
HOURS=${HOURS:-3}; SECS=${SECS:-$((HOURS*3600))}
START=$(date +%s); END=$((START+SECS))
LIST=${LIST:-$(curl -fsSL --retry 5 $U/list.txt)}
[ -n "$LIST" ] || { echo "no list"; exit 1; }
# keep up to three files ready ahead of the player
( n=0; while :; do for f in $LIST; do
    while [ "$(ls | grep -c '\.ts$')" -ge 4 ]; do sleep 1; done
    until curl -fsSL --retry 5 -o p.tmp "$U/$f"; do sleep 3; done
    mv p.tmp $n.ts; n=$((n+1))
  done; done ) &
DL=$!
until [ -f 2.ts ]; do sleep 1; done
feed(){ n=$(ls | grep '\.ts$' | sort -n | head -1); n=${n%.ts}
  while :; do while [ ! -f $n.ts ]; do sleep 0.2; done; cat $n.ts || return; rm -f $n.ts; n=$((n+1)); done; }
if [ -n "$STREAM_KEY" ]; then OUT="rtmps://a.rtmps.youtube.com:443/live2/$STREAM_KEY"; FMT=flv; echo "LIVE START"
else OUT=-; FMT=null; END=$((START+75)); echo "TEST MODE (no STREAM_KEY)"
  nc -w 5 -z a.rtmps.youtube.com 443 && echo "youtube 443 OK" || echo "youtube 443 BLOCKED"; fi
( while sleep 20; do echo "$(date +%T) $(grep -E '^(out_time|speed)=' pr 2>/dev/null | tail -2 | tr '\n' ' ')"; done ) &
MON=$!
while [ $(date +%s) -lt $END ]; do
  L=$((END-$(date +%s)))
  feed | ffmpeg -hide_banner -loglevel error -nostats -progress pr -readrate 1 -f mpegts -i pipe:0 -map 0:v:0 -map 0:a:0 -t $L \
   -c:v libx264 -preset ${PRESET:-veryfast} -b:v 4000k -maxrate 4500k -bufsize 8000k -pix_fmt yuv420p -r 30 -g 60 -keyint_min 60 -sc_threshold 0 \
   -c:a aac -b:a 128k -ar 44100 -ac 2 -af aresample=async=1000 -f $FMT "$OUT" 2>&1 | sed 's#live2/[^ ]*#live2/***#g'
  sleep 2
done
kill $DL $MON 2>/dev/null; echo "FINISHED"
