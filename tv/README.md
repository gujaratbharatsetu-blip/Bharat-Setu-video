# PAUSED after 29 Dec 2026
The owner stopped the daily live (29 Dec 2026) until the channel has 1 lakh subscribers. "Live new videos" and "Live quiz" are switched off in Actions; "Live quiz winner" and the Railway schedule are switched off after tonight's live. stop_at.txt lies in the past, so nothing starts by itself.
To start again, on his word only: new broadcast and live_id.txt, start_at.txt, stop_at.txt, enable the three workflows, set the Railway cron to 25 13 * * *.

## Results so far (YouTube Studio)
| Day | Broadcast | Length | Views | Views/hour |
|---|---|---|---|---|
| 26 Dec | see Studio, Live tab | 7:53 | 534 | 68 |
| 27 Dec | see Studio, Live tab | 11:40 | 579 | 50 |
| 28 Dec | JBubx_g6_UI | 6:34 | 258 | 39 |
| 29 Dec | dMuTIxKf9zU | 19:00-22:00 | 148 at 21:07 | about 70 |

Peak 3 viewers on 28 Dec, 4 on 29 Dec. Average view 0:57 on 29 Dec. About half of the live's viewers came from the Shorts feed. The channel itself had 3.48 lakh views on 28 Dec, almost all from Shorts.
Quiz: 29 Dec question 1 (highest mountain) was answered and is used up; question 2 (Ranki Vav) got no answer. Not asked again since 28 Dec: statue, grah, garvi.
Winner names: a name that the script cannot read goes into tv/quiz/fixed.json.
Other folders: weekly/ (weekly top-news video), toon/ (cartoon team and sample films), promo/bethak (podcast promo), live_old/ (first version of the live).

# Live bulletin: how it runs (28 Dec 2026)
- Hours 16:00-22:30 IST. Railway service `live` starts by cron 15:55 IST, runs server2.sh; stop_at.txt / start_at.txt hold the times.
- list2.txt: stories in playing order (made by tv/auto.py in the action "Live new videos"). sched.txt: quiz, talks and promo at fixed times.
- The action may not start by itself in time: from 14:20 IST start "Live new videos" by hand if today's stories are missing from list2.txt.
- A new long YouTube video enters by itself if its 16:9 file lies in main under videos/<date>-<name>/ with a name from its title or the same length.
- Look: tv/tv4.py. Raise REV there to have every story drawn again, then restart the action.
- Quiz: tv/quiz/bank.json (day = date); built 14:20 IST. A question is never used twice.
- Podcast promo: promo/bethak/bethak.ts, in sched.txt 1658, 1858, 2058.
- Studio (next day's broadcast) needs the owner's Chrome. No purchase and no channel change without his yes.

## Live of 29 Dec 2026: 19:00-22:00 IST (owner's yes, 28 Dec)
Same first three questions as on 28 Dec, because nobody answered them (bank.json, h = hour). To do after tonight's live has ended (22:30), never while it runs:
1. sched_2026-12-29.txt -> sched.txt; start_at.txt 1798551000 (19:00), stop_at.txt 1798561800 (22:00).
2. Railway cron "25 13 * * *" (18:55 IST), then redeploy only while no live is on.
3. Studio: schedule the broadcast for 19:00, new id into live_id.txt, thumbnail and title.
4. 29 Dec: from 14:20 "Live quiz", from 17:20 "Live new videos", from 18:30 "Live quiz winner"; start by hand if they have not.
