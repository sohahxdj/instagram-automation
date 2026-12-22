# Daily reel run (Dr. Maha) — fires daily ~09:31 Algeria, everything ready before 12:00

Standing approval from the user: build + schedule without asking, then report in Gulf Arabic.
Source: `reels/scripts-bank/tiktok_scripts.md` (76 scripts, "## N"). Track usage in `reels/scripts-bank/used.txt` (one line per script: `N cartoon|text <dir> <date>`).

## Daily output: 6 cartoon + 6 text = 12 reels for the NEXT open day (one every 2 h, 00:00..22:00 alternating text/cartoon)
- Gemini TTS free tier = 10 requests/day (resets ~09:00 Algeria). 6 cartoons/day + 4 spare for retries. On 429 "per day": skip, build what fits, say so.

## Cartoon reel (from one script N)
1. Rewrite the raw script into 9–13 punctuated lines in `reels/cine23-<slug>/script.txt`, keeping her words; line 1 = hook (the shocking claim), keep the book line with «سيكولوجية السيطرة» near the end, last line «الرابط في البايو.»
   - Client stories in the scripts bank (e.g. «عميلاتي ريم») are REAL — user confirmed 2026-12-19; use them as written (don't add or invent new stories/numbers). Suggestive is fine, explicit is not. No price on screen.
2. Voice: `cd scratchpad && python3 tts.py gemini-3.8-flash-tts Leda <script> <dir>/voice_raw.wav` (no style prefix).
3. cfg entry in `scratchpad/cfg18.json` (copy `cine23-shahwa`, the user-APPROVED directed style 2026-12-19):
   - Background rotation, one per reel in order, cycling: white tint [250,248,244]/txt [18,16,16] → blue [28,78,160]/txt [255,255,255] → yellow [255,214,40]/txt [18,16,16] → maroon [110,20,36]/txt [255,255,255] → black [50,48,54]/txt [255,255,255] (keep black at 50,48,54 so the black abaya stays visible). On white-text backgrounds calligraphy/gauge labels auto-turn gold; don't use `"style":"dark"` word cards on black.
   - clash at t=0 (`hit` 0.0, woman shock/head jump, man varied) = visual hook on frame 0.
   - MANDATORY hand-written `dir` shot list (index = scene number, 0 = hook): EVERY sentence gets its own expressive scene — vary `cast` (both / w / m / cuw / cum), mood+pose per chunk that ACTS OUT the words, and at least one graphic per scene: `g` (vs / gauge / checks / bars / word ruqaa|bold|dark / arrow / flashword / icons) or `e` emojis. Never repeat the same cast+pose two scenes in a row.
   - Layout rules (checked on 2026-12-19): captions occupy y≈200–850. Graphics with characters → put graphic at y≥960 and characters at `"y":1720`; single character beside a gauge/vs → `"s":1.05,"y":1820`; CU ruqaa word y≈830 size 140.
4. Music: original score per topic (no downloaded music): `python3 studio/music_gen.py <mood> 70 scratchpad/aud/m_<slug>.wav <seed>` with mood = `dramatic` (betrayal, manipulation, red flags), `epic` (power, control, confidence, «خليه يلاحقك»), `sad` (heartbreak, loneliness, being used), `tense` (warning signs, jealousy, silent punishment); vary the seed per reel. Then `MUSICFILE=scratchpad/aud/m_<slug>.wav NOCOVER=1 bash scratchpad/b18.sh cine23-<slug>`
   - Before final render, render stills of every scene (`cd studio && VID=../reels/<dir> python3 flat_cine.py stills t...`) and LOOK: no graphic over captions or faces.
5. QA: `python3 studio/verify_reel.py <final.mp4> scratchpad/sheet_<slug>.png` must print OK, then LOOK at the sheet (text readable, no overlap, no black, product badge + book card at end). Fix and rebuild on any problem.

## Text reel — if `reels/text-batch3/READY_<today>.txt` exists, those 6 text reels are already built and QA'd: schedule them instead of building new ones.

## Text reel (✅❌ save-worthy, same dark-maroon structure, 5 s, Kalimat)
- Pick the boldest scripts; turn the content into a checklist people save: title (hook question) / `---` / one short line / ❌ lines / ✅ lines / one punch line / book line «بكتابي «سيكولوجية السيطرة» بالبايو».
- The product name «سيكولوجية السيطرة» / «الهالة المسيطرة» in the book line is auto-rendered by text_reel.py on its own line in gold Ruqaa calligraphy inside a hand-drawn red circle (user request 2026-12-19) — always write it with «» so it gets detected. Text reels ONLY — cartoons keep their normal product scenes (user 2026-12-19).
- Emoji only at line start (✅ ❌ ⚠️ 💡 🚫 👈 🔥 📌); text_reel.py asserts this.
- `python3 studio/text_reel.py <txt> <mp4> 5`, then add music (ffmpeg atrim 0:5, afade out 4.5), then verify_reel.py + look at the png.
- Files in `reels/text-batch3/NN-<slug>.txt|mp4`.

## Upload + schedule
- Buffer upload_asset (file name/size) → curl PUT; confirm public URL HEAD 200 with matching size.
- TikTok (Metricool blogId 8996331, providers tiktok only): fixed caption, title = hook, videoCoverMilliseconds 100, isAigc true for cartoons / false for text. getScheduledPosts first; use the next fully free day.
- Instagram (Buffer channel 6b239244b77058c040f6bef6): CTA-first caption (CTA / hook+teaser / link line / hashtags — see summary rules). Buffer free plan caps at 10 scheduled posts: fill what fits, keep a send_later wave (~every 8 h) to add the rest in order.
- Log in `reels/text-batch1/buffer_schedule.txt` + `tiktok_metricool_schedule.txt`, commit (git add -f mp4/png), push to `claude/professional-script-audio-edit-e3dzdp`.
- Report in Gulf Arabic: what was built, QA result, what got scheduled where/when, anything skipped and why.

## Type-9 realistic (APPROVED style, 2026-12-19)
- User approved the realistic type-9 look for scripts-bank reels. Template dir: `reels/n9-s2-bard` (copy it per reel).
- Steps: write `voice/v1.txt` → `GEMINI_KEY_FILE=… HOOK_LAST=n bash tools/voice.sh Laomedeia 1.1` → ASR check → choose scenes in `tpl/scenes.json` ([word, mixkitID, offset, grade]) → patch cues with `scratchpad/patch9.py`-style config (H, CARD end, MID card, RISER, SWOOSH, DING, DIPS, GL, RED, BRK) → `bash build.sh $PWD/final.mp4` → `studio/verify_reel.py` (only the blackout stretch may be flagged).
- Scenes: Mixkit 5-digit IDs only (`assets.mixkit.co/videos/ID/ID-720.mp4`), first scene bold/shocking with grade 'f' (full colour), modest clothing, no too-dark clips (they cause black frames). Use the web-fetch agent to list Mixkit category pages (curl gets a 429 challenge).
- Product card: cut-out `tpl/product.png` (book + app, no background, drop shadow), shown mid-reel for 2.8 s and again at the end.
- Pexels needs an API key (none); don't use Canva unless the user asks.


## UPDATE 2026-12-20 — TikTok plan (supersedes the type-9 realistic section for TikTok)
- Realistic type-9 REJECTED for TikTok ("غير ناجح"). Cartoons dropped from TikTok (drafted in Metricool).
- TikTok = 4/day alternating: 10:00 text · 12:00 neon · 15:00 text · 18:00 neon (Algeria; Gulf +2).
- Text reels: keep exactly as they are (style + writing).
- Neon: black bg, white neon line-art drawn in code, red accent glow, top 2-line hook, fixed bottom 2-line title,
  55–65s Gulf voice, "technique" scripts ending «كتاب سيكولوجية السيطرة.. الرابط في البايو». Sample must be approved first.
- Instagram: keep current Buffer schedule; future IG = text reels + a new type the user will describe.

## NEON reels — APPROVED style (2026-12-21) — TikTok 12:00 & 18:00 Algeria (14:00 / 20:00 Gulf)
Reference builds: reels/neon-01-masafa (approved sample), reels/neon-02-ghumud.
Recipe (copy neon-02-ghumud folder → reels/neon-NN-<slug>):
1. Script (voice/v1.txt): original "technique" script, Gulf dialect, ~120 words → 53–62s. Provocative question → named technique
   («تكنيك ...») → mechanism + concrete example → ends «... في كتاب سيكولوجية السيطرة. الرابط في البايو.» No repeated topics (check reels/neon-*/).
2. Voice: TTS_STYLE="Read aloud the following Gulf Arabic (Khaleeji) script as a female storyteller in a highly energetic, dramatic and intense tone,
   full of emotion and suspense, engaging the listener directly, like a viral TikTok narrator. Emphasize the key words, use dramatic pauses before the reveals. Only speak the script:"
   python3 tools/gtts.py voice/v1.txt voice2/raw.wav Leda gemini-3.8-flash-tts   (retry on 503). Then ffmpeg chain (see neon-02 history): silenceremove, atempo 1.04–1.08, compressor → voice2/v.wav.
   Verify with tools/asr.py (must match script; style prompt must NOT be spoken). Align: tools/al.py → voice2/t.json; fix drifted words vs silencedetect; write voice2/w.js (WT/WS).
3. Page tpl/p.html = neon-02 template: replace hook (ONE shocking 2-line headline, red keyword), TOTAL (=voice+2s), the scene block (// B1 … before // ---------- product),
   mid-product window (~middle, 2s, top-left), end product time (= «الطريقة» word), CTA/ring/subtitle-hide time (= «كتاب» word).
   Scenes: ONE story scene per sentence/phrase, matching each word (stick figures, objects), white strokes + red key detail. Keep drawings inside y≈250–650.
   Subtitles bottom (auto, current word red). Hook top at 112px (top safe area empty for app UI). Clean Almarai font, no text glow.
   Glow filter MUST be userSpaceOnUse x=-700 y=-1000 w=1940 h=2960 (otherwise grouped/straight shapes get clipped).
4. Preview stills (scratch still.js) → fix overlaps → render 3 parallel renderT.js → tools/neonmix.py work/a.wav TOTAL voice2/v.wav <scene cuts> <hits> → ffmpeg crf17 + loudnorm -14.
5. Upload via Buffer upload_asset (file) + PUT → public S3 URL → Metricool createScheduledPost tiktok with fixed caption, title = hook line, isAigc true, videoCoverMilliseconds 1500.
6. Commit (git add -f final.mp4 voice2/v.wav), log in reels/text-batch1/tiktok_metricool_schedule.txt, push.

## 2026-12-21 — USER: «ارسل الفيديوهات هنا اجدولهم بنفسي لا تعمل على متريكول»
- Do NOT use Metricool for anything (no create/update/draft). Send TikTok videos to the user via SendUserFile with time, title and caption; she posts herself.
- NOTE: posts created earlier are still scheduled in Metricool (text reels Dec21–26 10:00/15:00, neon Dec21 12:00/18:00). Left untouched per user.

## 2026-12-21 — IG = TEXT REELS ONLY (user), daily auto task
- Task trig_01EnRPwm7zeWxMgqyk49BHKR fires 12:00 Algeria daily: write+build 5 new text reels for tomorrow and schedule on Buffer (Dr. Maha IG channel only) WITHOUT asking.
- Slots (Algeria / Gulf): 10:00/12:00, 14:00/16:00, 17:00/19:00, 20:00/22:00, 23:00/01:00. Skip slots within 1h of an existing post; respect Buffer cap 10.
- No realistic/neon on IG for now. No Metricool.

## TEXT REEL STRUCTURES (user 2026-12-21: «ليس فقط هيكل ❌✅ بل أيضاً مثل المثال»)
Same engine (studio/text_reel.py, maroon bg, white pill title). Rotate structures; daily 5 = 
- 2 × NUMBERED LONG (best performer: 02-la-tuqadmin 275.8K, 04-yilahiqha 45.6K on TikTok): title ending ":" or "!!", intro line, ١- ٢- ٣- each with 2–3 explanation lines, end "والطريقة الرابعة السرية... بكتابي «سيكولوجية السيطرة»". Templates: reels/text-batch2/04-yilahiqha.txt, 02-la-tuqadmin.txt
- 1 × STORY/ANALOGY → «الإجابة:» (text-batch2/03-yikhtafi-yirja3.txt) or CONTRAST (text-batch2/05-al-aghniya.txt)
- 1 × SHORT COUPLETS, no emoji (text-batch1/08-yitmana-radhak.txt — the example the user sent)
- 1 × ❌×3 / ✅×3 (text-batch4/01-ex.txt)
Never two of the same structure back-to-back. UPDATE: user wants strict ALTERNATION A (❌✅) / B (example-style: numbered, story, couplets).

## RE-POSTS of winners (user 2026-12-21)
- reels/winners.txt = top text reels. One repost/day at 17:00 Algeria (19:00 Gulf), >=7 days gap.
- NEVER the same video: redesign = reworded title + light line edits + new skin via `TR_THEME=black|navy|plum|emerald python3 studio/text_reel.py ...` (default maroon = original look). Rotate skins; save the edited txt under reels/reposts/.

## 2026-12-21 — IG DAILY PROGRAM (user): carousel → text reel A → carousel → text reel B
- Slots Algeria/Gulf: 10:00/12:00 C, 14:00/16:00 A (❌✅), 18:00/20:00 C, 21:00/23:00 B (example-style).
- Carousels: studio/carousel_tpl2.py (clone of the user's «لا تلاحقين الرجل البارد» carousel). New sets via reels/carousel-<slug>/set.json. Buffer: images in order, instagram type "post".
- Hooks from the user go to reels/carousel-hooks.txt (used first). No invented client names/numbers.

## قائمة أنواع المونتاج (2026-12-21)
- `brand/design-catalog/build.py` builds the numbered menu (20 types) the client picks from; when the user says a number or name, use that type. Names and source folders are in build.py.
- Style 15 (WhatsApp chat): do not invent client names in new ones.

## النوع 21: «كولاج سينمائي» (reference khyoot.studioo style — our own images/script)
Status: sample reels/collage-01-haiba sent to user, waiting for approval. User will send scripts → voice Leda → this style.
1. Images: WebSearch with allowed_domains pexels.com → photo id → https://images.pexels.com/photos/ID/pexels-photo-ID.jpeg?w=1600. Prefer statues, hands, objects (no recognisable model shown in a negative role). Make a contact sheet and look before choosing. Pinterest = not allowed (host blocked + other people's copyright).
2. Cut: `MODEL_CHECKSUM_DISABLED=1 CUT_MODEL=birefnet-general-lite python3 studio/collage/cutout.py outdir *.jpg` (pip install rembg; model BiRefNet-general-bb_swin_v1_tiny-epoch_232.onnx from rembg releases saved as ~/.u2net/birefnet-general-lite.onnx. The full birefnet runs out of memory).
3. Grade: studio/collage/grade.py (B&W high contrast / red duotone / baked shadows / backgrounds) — edit the asset list per reel.
4. Voice: fast TTS_STYLE "confident, magnetic female narrator of a fast-cut cinematic ad. Fast pace, no long pauses…"; target ~2.3 words/s. Align with al.py.
5. Page: copy reels/collage-01-haiba/tpl (p.html, scenes.js) + studio/collage/engine.js; one scene per phrase (1–3 s), S.word times = voice times. For whip-pans put item x,y = camera target × layer z. Font Marhey 700 with tatweel; big words auto-fit to 900px.
6. Audio: events.json (whoosh/boom/riser/tick/drop) → studio/collage/mix.py. Render: shoot.js ×4 in parallel (adaptive sub-frame motion blur) → blend.py.

### تحديث النوع 21 (الكولاج السينمائي): الطريقة السريعة
- الأصول المشتركة: `studio/collage/lib/` (engine.js + Marhey + img). كل ريلز = مجلد فيه `p.html` (نسخة من lib/page.html) و`scenes.js` و`script.txt` و`tts.txt` و`ev.txt`.
- الصوت: Leda فقط، **توليد واحد لكل سكربت**، النبرة بوسوم داخل السطر `[whispering close, warm]` (لا TTS_STYLE: ينطقه بصوت عالي). الحصة المجانية يومية لكل مشروع ولكل موديل (429 PerDay)، تتجدد 08:00 UTC؛ عند نفادها: `TTS_MODEL=gemini-3.8-flash-lite-tts` بنفس صوت Leda.
- `studio/collage/finish.sh reels/.../NN` يعمل كل شي: تنظيف الصوت، توقيت الكلمات، المؤثرات، الرندر.
- المشاهد تتوقت بالكلمة: `W(i)` = بداية الكلمة رقم i. مساعدات جاهزة: bub، tagBox، door، calendar، rain، heart، hilite، strike، circ، cracks، shardsBurst، bundle.
- أول فريم = صورة صادمة كاملة + الجملة ظاهرة (عين داخل جوال، رسالة على صحن، جبل فوق راسها، قناع بعيون حمر، باب داخل راسها).
- الذاكرة 15GB: لا تشغّل falign مع القص أو الرندر مع بعض. falign ≈ 12GB.
- **الموسيقى (طلب المستخدم، ثابت):** لا موسيقى مولّدة بالكود ولا رنات/تكات طفولية. نختار من `studio/collage/music/` حسب مزاج السكربت (حزن، غموض، دراما، حماس، أمل) ونغيّرها من فيديو لآخر: في events.json `"music":"688","music_at":4`. المكسر `mix2.py`، وتبديل الصوت فقط بدون رندر: `remux.sh`. تنطبق على النيون أيضاً. مقطوعات إضافية من mixkit.co فقط (رخصة مجانية للسوشال).

## 2026-12-22 — النوع 21 معتمد رسمياً + برنامج تيك توك الجديد
- الجدول والمخزون: `reels/tiktok-queue.md` (21 → نصي → 21 → نصي). المهمة اليومية 11:53 بالجزائر ترسل الأربعة. النيون متوقف.
- **الغلاف إلزامي لكل فيديو** (طلب المستخدم): غلاف صادم مدموج بأول 5 فريمات. أضف مدخل باسم المجلد في `studio/collage/lib/covers.js` ثم `studio/collage/cover.sh <مجلد>` (آخر خطوة بعد remux). للنصي: `reels/tiktok-ready/t-<اسم>/final.mp4` + مدخل `t-<اسم>`.
- الصوت: إذا خلصت حصة TTS جرب موديل ثاني (`TTS_MODEL=gemini-3.8-flash-lite-tts`) بنفس Leda. **افحص بالتفريغ** لأن lite أحياناً ينطق تعليمات النبرة الإنجليزية (صار في 07 و09): قص الجزء من raw.wav بـ aselect وأعد voice.sh + falign.
- معاينة المشاهد: `node studio/collage/stills.js file://.../p.html <outdir> auto`. مساعدات المحرك الجديدة: ttl, pcam, rays, sun, ringBg, finger, spiral, plaster, bars, clock, ac, tick؛ والأشرطة والفقاعات تنضبط تلقائياً داخل الشاشة.

## 2026-12-22 — TYPE 21 IMAGES (user): صور جديدة كل دفعة، جريئة، غامضة، درامية
- Every new batch of type-21 reels gets a NEW cast of images (Pexels, licence ids into credits.txt). Never reuse the marble `head`/`man2` busts or the previous batch's plates as the lead image. Look: noir, faces hidden (veil, blindfold, hat, shadow), silhouettes, animals (raven), full-bleed dark plates + red.
- Batch 13-18 cast: `studio/collage/assets_noir.py` (lace, raven, dial, veilst, listen, noface, tux, plates p_*). Helpers `full`, `low`, `moon`, `fly`, `ring` in engine.js.
- Voice quota out → `studio/collage/voices.sh dirs…` (tries each Leda model once), then `studio/collage/batch.sh dirs…` finishes everything. Resets 08:00 UTC.

## 2026-12-22 — IG = SAME PROGRAM AS TIKTOK (user) — supersedes the carousel program
- 4 reels/day: 10:00 type 21 · 12:00 text · 18:00 type 21 · 20:00 text (Algeria; Gulf +2). Type 21 = same row as `reels/tiktok-queue.md`. Carousels stopped (hooks kept in reels/carousel-hooks.txt).
- Text slot: TikTok's text reel unless it ran on IG in the last 7 days → use another one. Every reel has a burned cover; Buffer thumbnailOffset 100.

## 2026-12-22 — MOVED (user): Dr. Maha work now lives in the private repo `sohahxdj/dr-maha-studio` (main). Do not add new Dr. Maha files here.
