# Daily program (from 2026-12-22): 4 posts per day, IG reel + TikTok each
| Algiers | Saudi | Type | From |
|---|---|---|---|
| 12:00 | 14:00 | text reel | naw11/out/naw11-N.mp4 (title = first line of t/N.json) |
| 17:00 | 19:00 | chat | naw13/out/sN.mp4 (text in naw13/sN.json) |
| 19:30 | 21:30 | text reel | naw11/out/naw11-N.mp4 |
| 21:00 | 23:00 | collage | naw7/out/cN.mp4 (hook in naw7/c/hooks.json) |

Each night (00:20 trigger): schedule the NEXT day only, taking the first items from each list below, then remove them from this file and commit.
Steps per video: if the file is >30MB, compress first (`ffmpeg -i in -c:v libx264 -crf 24 -maxrate 6M -bufsize 12M -c:a copy out`), then upload_asset → curl PUT, then create_post on IG (6b238a7fb77058c040f6750d, metadata instagram reel shouldShareToFeed true) and TikTok (6b238bb8b77058c040f68491).
Buffer free plan = 10 scheduled per channel. Never touch channel 6b239244b77058c040f6bef6.

## Remaining stock (use in this order)
text: 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26
chat: s2 s3 s4 s5 s6 s7 s8 s9 s10
collage: c22 c23 c24 c25 c26 c27 c28 c29 c30
(text 7 and 8 are already uploaded to Buffer: assets 6b291b209fe2108b75460883 and 6b291b21d3c08b9d92a29065)

When a list has fewer than 3 days left: make more (text: write t/N.json like the others and run make.js + reel.sh; chat: naw13/sN.json + naw13/render.sh; collage: new script in naw7/c + voice.sh + naw7/tpl/render.sh).

## Captions
Text: «<title> 🤍 اقري للآخر 👀 توافقين؟ 👇 — صندوق الشوق 🎁 الرابط في البايو»
Chat: «لا تقولين «X».. قولي له وحدة من هذي 👇 والرابعة أقواهم 🔥 احفظيه 📌 — صندوق الشوق 🎁 ١٠٠ رسالة جاهزة مثلها.. الرابط في البايو»
Collage: «<hook> 😳 اسمعيه للآخر 👂 احفظيه 📌 — صندوق الشوق 🎁 الرابط في البايو»
IG hashtags: #صندوق_الشوق #الحياة_الزوجية #زوجي #نصائح_زوجية #بنات_السعودية #السعودية #اكسبلور #explore #ريلز #reels
TikTok: #صندوق_الشوق #الحياة_الزوجية #زوجي #نصائح_زوجية #السعودية #fyp #اكسبلور
