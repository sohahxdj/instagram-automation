# Daily reel run (Dr. Maha) — fires daily ~09:31 Algeria, everything ready before 12:00

Standing approval from the user: build + schedule without asking, then report in Gulf Arabic.
Source: `reels/scripts-bank/tiktok_scripts.md` (76 scripts, "## N"). Track usage in `reels/scripts-bank/used.txt` (one line per script: `N cartoon|text <dir> <date>`).

## Daily output: 6 cartoon + 6 text = 12 reels for the NEXT open day (one every 2 h, 00:00..22:00 alternating text/cartoon)
- Gemini TTS free tier = 10 requests/day (resets ~09:00 Algeria). 6 cartoons/day + 4 spare for retries. On 429 "per day": skip, build what fits, say so.

## Cartoon reel (from one script N)
1. Rewrite the raw script into 9–13 punctuated lines in `reels/cine23-<slug>/script.txt`, keeping her words; line 1 = hook (the shocking claim), keep the book line with «سيكولوجية السيطرة» near the end, last line «الرابط في البايو.»
   - Client stories in the scripts bank (e.g. «عميلاتي ريم») are REAL — user confirmed 2026-12-19; use them as written (don't add or invent new stories/numbers). Suggestive is fine, explicit is not. No price on screen.
2. Voice: `cd scratchpad && python3 tts.py gemini-3.8-flash-tts Leda <script> <dir>/voice_raw.wav` (no style prefix).
3. cfg entry in `scratchpad/cfg18.json` (copy `cine23-shahwa`): rotate tint yellow [255,214,40]/txt [18,16,16] → teal [20,112,122]/white → charcoal [66,62,70]/white; clash at t=0 (`hit` 0.0, woman shock/head jump, man varied) = visual hook on frame 0; pick shock emojis by topic.
4. `MUSICFILE=scratchpad/aud/kalimat.mp3 NOCOVER=1 bash scratchpad/b18.sh cine23-<slug>`
5. QA: `python3 studio/verify_reel.py <final.mp4> scratchpad/sheet_<slug>.png` must print OK, then LOOK at the sheet (text readable, no overlap, no black, product badge + book card at end). Fix and rebuild on any problem.

## Text reel (✅❌ save-worthy, same dark-maroon structure, 5 s, Kalimat)
- Pick the boldest scripts; turn the content into a checklist people save: title (hook question) / `---` / one short line / ❌ lines / ✅ lines / one punch line / book line «بكتابي «سيكولوجية السيطرة» بالبايو».
- Emoji only at line start (✅ ❌ ⚠️ 💡 🚫 👈 🔥 📌); text_reel.py asserts this.
- `python3 studio/text_reel.py <txt> <mp4> 5`, then add music (ffmpeg atrim 0:5, afade out 4.5), then verify_reel.py + look at the png.
- Files in `reels/text-batch3/NN-<slug>.txt|mp4`.

## Upload + schedule
- Buffer upload_asset (file name/size) → curl PUT; confirm public URL HEAD 200 with matching size.
- TikTok (Metricool blogId 8996331, providers tiktok only): fixed caption, title = hook, videoCoverMilliseconds 100, isAigc true for cartoons / false for text. getScheduledPosts first; use the next fully free day.
- Instagram (Buffer channel 6b239244b77058c040f6bef6): CTA-first caption (CTA / hook+teaser / link line / hashtags — see summary rules). Buffer free plan caps at 10 scheduled posts: fill what fits, keep a send_later wave (~every 8 h) to add the rest in order.
- Log in `reels/text-batch1/buffer_schedule.txt` + `tiktok_metricool_schedule.txt`, commit (git add -f mp4/png), push to `claude/professional-script-audio-edit-e3dzdp`.
- Report in Gulf Arabic: what was built, QA result, what got scheduled where/when, anything skipped and why.
