U=https://raw.githubusercontent.com/gujaratbharatsetu-blip/Bharat-Setu-video/live-bulletin
feed(){ while :; do for f in $(cat /tmp/list); do cat "off/$f" || return; done; done; }
feed | ffmpeg -hide_banner -loglevel warning -stats -fflags +genpts -f mpegts $RE -i pipe:0 -map 0:v:0 -map 0:a:0 -t $T -c:v libx264 -preset veryfast -b:v 4000k -maxrate 4500k -bufsize 8000k -pix_fmt yuv420p -r 30 -g 60 -keyint_min 60 -sc_threshold 0 -c:a aac -b:a 128k -ar 44100 -ac 2 -af aresample=async=1000 -f flv "$OUT"
