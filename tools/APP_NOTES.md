# ભારત સેતુ એપ, વેબસાઇટ, એડમીન: working notes (29 Dec 2026)

Read this first in a new chat about the app. No keys, names or phone numbers belong in this file: the repo is public.

## Addresses and repos
- App: https://app.bharatsetunews.com = this repo, folder `website/`. A push to `main` runs `.github/workflows/website.yml` and publishes to `gh-pages` in 2-3 minutes; it also runs by itself through the day and picks up new YouTube videos.
- Website (channel information, no news): https://bharatsetunews.com = repo `bharat-setu-app` (`index.src.html`, `build.py`).
- Admin app: https://gujaratbharatsetu-blip.github.io/admin/ = repo `admin`; its code is `website/malik/app.js` here.
- Several chats push to `main`: always fetch, rebase, push. Do not touch `live.yml` for app work.

## Google Apps Script (Google account of the channel, u/1; never the salon account u/0)
- "Bharat Setu Login": source `tools/login/Code.gs`. Live is Version 11 (28 Dec 2026, 07:42). Changing the file here does nothing until it is pasted into the project, saved, and deployed: Deploy > Manage deployments > pencil > **New version** > Deploy. Check that the version number went up. Fetch the code by commit hash.
- Google Play reviewer test login (31 Dec 2026): `reviewer()` in Code.gs makes a made-up number and code, kept in Script properties and in the private sheet tab "Google ટેસ્ટ". The owner types them into Play Console > Sign-in details. Never write them here.
- "Bharat Setu Stats": source `tools/stats/Code.gs`, runs every 5 minutes.
- Do not open Project settings: the secret keys are shown there. Names and numbers are only in the private sheet and the admin app.
- Limits: 100 OTPs a day, 4 per number (`DAY_MAX`, `NUM_MAX`).

## Decisions of the owner (28 Dec 2026)
- Phone browser: news opens only in the installed app (`GATE1`, `GPAGES`, `APP` in `website/index.html`). Forms, voting, cards, podcast and reporters' pages stay open. "અત્યારે સમાચાર જુઓ" appears only where the browser cannot install. Chrome offers installation after one touch and 30 seconds, hence the countdown.
- Reference IDs (BS101...) for the installing team: made in the admin app with name, mobile and an OTP sent to that person. Counted after 72 hours. Closed = not opened for 3 days (`HRS`, `OFF`). **Nothing about money, rates or salary in the app.** Only for the web link, never for Play Store installs (Google forbids paid installs).
- Admin, "કોણે લૉગિન કર્યું": in use / closed / logged out, and when the app was last opened (`mark`, `pstate`).
- 3D સેતુ: pink section, tab and page. A video joins by itself if its YouTube title or description has "3D સેતુ", "3D એનિમેશન" or #3DAnimation (`D3` in `website/update.py`; single ids in `D3ID`).
- Uttarayan card: not liked, off (`UTON=0`). New Year card is on.

## Open
- Village report card "મારા ગામનું રિપોર્ટ કાર્ડ": switched on by the owner on 29 Dec 2026 (`GAMON=1`). Link to share: https://app.bharatsetunews.com/#gam . A district average is shown only from 5 answers. Not yet tested with a real login.
- 3D સેતુ ideas offered, no answer yet: open without login, "તમને શું જાણવું છે?" button to WhatsApp, a question before the video, a "નવો" mark.
- App announcement post (`assets/app/BharatSetu_App_Post.png`, builder `tools/app-post/`): not approved, do not post.
- Play Store: on 29 Dec 2026 Google sent the identity papers back: "accepted document" and "current address that matches your account's address". The owner uploads new ones himself (Play Console > Verify your identity > Get started > Try again). Next: phone verification (owner), create app, 12 testers for 14 days, then production. Countries: all except EEA and UK (Non-trader). The owner is to collect 15-20 Gmail addresses of testers; keep them out of this repo.
- SMS balance at StartMessaging was low (about 29 OTPs); the owner recharges it.
- Not tested by Claude: a real OTP, installation on a real phone, the inside of the admin app with real data.

## Tests
`tools/app-tests/`: copy to /tmp, run `build.sh`, then the Python files (Playwright, mock server, invented numbers). `ca.py` all pages in app and browser, `cf.py` search, buttons and login, `ck.py` install page, `cq.py` offline, `co.py` admin, `lr2.js` login script. "problems 6" from `t23.py` and the last line of `cg2.py` are known and harmless.
