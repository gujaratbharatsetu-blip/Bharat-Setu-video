# Live bulletin: how it runs (28 Dec 2026)
- Hours 16:00-22:30 IST. Railway service `live` starts by cron 15:55 IST, runs server2.sh; stop_at.txt / start_at.txt hold the times.
- list2.txt: stories in playing order (made by tv/auto.py in the action "Live new videos"). sched.txt: quiz, talks and promo at fixed times.
- The action may not start by itself in time: from 14:20 IST start "Live new videos" by hand if today's stories are missing from list2.txt.
- A new long YouTube video enters by itself if its 16:9 file lies in main under videos/<date>-<name>/ with a name from its title or the same length.
- Look: tv/tv4.py. Raise REV there to have every story drawn again, then restart the action.
- Quiz: tv/quiz/bank.json (day = date); built 14:20 IST. A question is never used twice.
- Podcast promo: promo/bethak/bethak.ts, in sched.txt 1658, 1858, 2058.
- Studio (next day's broadcast) needs the owner's Chrome. No purchase and no channel change without his yes.
