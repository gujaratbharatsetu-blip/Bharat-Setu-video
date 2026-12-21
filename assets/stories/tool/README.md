# BHARAT SETU daily Surat stories
Render: `python3 assets/stories/tool/make_stories.py DATA.json OUTDIR 1,2,4` (last argument picks cards: 1 suprabhat, 2 indhan, 3 bajar, 4 choghadiya). Needs playwright chromium.
`data_story.json` is the sample; copy it and replace EVERY value for the new day. All on-screen text is Gujarati.
- `iso` (YYYY-MM-DD) drives the choghadiya; `date`, `day`, `month`, `weekday` are the printed date.
- `morning`: tithi at sunrise, tithi_note, samvat, rashi (moon), sunrise/sunset HH:MM for SURAT, tmax/tmin whole degrees for SURAT, `special` ("" if nothing verified).
- `fuel.rows`: name, unit, price, date of the price. CNG and LPG show the date since which the price has been in force.
- `market`: blocks idx / metal / fx; delete a block that could not be verified. Changes start with + or -.
Card 3 for the morning run: idx = ["બજાર ખૂલ્યું","9:15 AM",...].
Output images go to assets/stories/YYYY-MM-DD/ on branch `daily-stories`; the raw.githubusercontent.com link is used for posting.
