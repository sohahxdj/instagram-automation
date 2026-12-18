// Batch 2 for @she.became.her: 7 text reels, 2 carousels, 2 quote posts.
// Usage: node render.js   -> writes PNG frames/slides + MP4 reels into ./out
const fs = require("fs");
const path = require("path");
const { execSync } = require("child_process");
const { chromium } = require("playwright");

const OUT = path.join(__dirname, "out");
fs.mkdirSync(OUT, { recursive: true });
const AI = path.join(__dirname, "../../products/cold-reply-kit/assets/ai-wallpapers");
const dataUri = (f) => "data:image/jpeg;base64," + fs.readFileSync(path.join(AI, f)).toString("base64");

const FONTS = `<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;1,400&family=Cormorant+Garamond:ital,wght@0,500;1,500&family=Montserrat:wght@500&display=swap" rel="stylesheet">`;
const PINK = ["#f6d6d8", "#2b1d1f"], BLACK = ["#141213", "#f3ece6"], CREAM = ["#f3ece6", "#2b1d1f"];

function page(w, h, [bg, fg], body, { photo, size = 46 } = {}) {
  const back = photo
    ? `<div style="position:absolute;inset:-30px;background:url(${dataUri(photo)}) center top/cover;transform:scale(2.15);transform-origin:50% 0%;filter:blur(5px) brightness(.5)"></div>`
    : `<div style="position:absolute;inset:0;background:radial-gradient(circle at 30% 18%,${bg === BLACK[0] ? "rgba(255,255,255,.08)" : "rgba(255,255,255,.4)"},transparent 60%)"></div>`;
  return `<html><head>${FONTS}<style>*{margin:0;padding:0;box-sizing:border-box}
  body{width:${w}px;height:${h}px;background:${bg};color:${photo ? "#f6ece6" : fg};font-family:'Playfair Display',serif;overflow:hidden;position:relative}
  .wrap{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:0 110px}
  p{font-size:${size}px;line-height:1.42;margin-bottom:30px}
  em{font-family:'Cormorant Garamond',serif;font-style:italic;font-size:1.12em}
  .h{font-size:74px;line-height:1.1;font-weight:600;margin-bottom:38px}
  .t{position:absolute;top:120px;left:0;right:0;text-align:center;font-family:Montserrat,sans-serif;font-size:22px;letter-spacing:7px;opacity:.7}
  .m{position:absolute;bottom:110px;left:0;right:0;text-align:center;font-family:Montserrat,sans-serif;font-size:20px;letter-spacing:9px;opacity:.6}
  .li{font-size:46px;line-height:1.35;margin:10px 0}
  .box{border-radius:22px;padding:28px 34px;margin:14px 0;font-size:38px;line-height:1.4;text-align:left;width:100%}
  .lbl{display:block;font-family:Montserrat,sans-serif;font-size:20px;letter-spacing:5px;margin-bottom:10px;opacity:.7}
  .n{font-family:Montserrat,sans-serif;font-size:22px;letter-spacing:6px;opacity:.6;margin-bottom:22px}
  </style></head><body>${back}<div class="wrap">${body}</div><div class="m">SHE.BECAME.HER</div></body></html>`;
}

const R = [1080, 1920], P = [1080, 1350];
const items = [];
const reel = (name, theme, body, opts) => items.push({ name, size: R, theme, body, opts, reel: true });
const post = (name, theme, body, opts) => items.push({ name, size: P, theme, body, opts });

// ---------------- REELS ----------------
reel("r01_30s_standards", PINK, `
  <p class="h">My standards in my 30s are <em>embarrassingly simple.</em></p>
  <p>I don't need flowers. I need you to text back the same day.</p>
  <p>I don't need a 5-star dinner. I need a man who can say "I was wrong" without a TED talk about his childhood.</p>
  <p>If your love language is "wyd" at 11pm, babe, I'm asleep. <em>With my silk bonnet. And my peace.</em></p>`, { size: 44 });

reel("r02_quiet_love", BLACK, `
  <p class="h">If you ever see me in love again, <em>know it was quiet.</em></p>
  <p>No chasing. No decoding. No crying in the shower at 3am.</p>
  <p>He showed up on a Tuesday the same way he did on a Saturday.</p>
  <p>That's it. <em>That's the whole fairytale.</em></p>`);

reel("r03_send_friend_goes_back", PINK, `
  <div class="n">SEND THIS TO HER</div>
  <p class="h" style="font-size:64px">To the friend who keeps going back:</p>
  <p>I'm not mad at you. I just need you to remember how you sounded the last time you called me at 2am.</p>
  <p>Same man. Same promises. Different month.</p>
  <p><em>You deserve a love you don't have to recover from.</em></p>`, { size: 44 });

reel("r04_picture_this", BLACK, `
  <p class="h" style="font-size:64px">Picture this:</p>
  <p>It's a Sunday in 2027. You wake up without checking who viewed your story.</p>
  <p>Your coffee's warm. Your phone is quiet. The person you used to wait for is just a name you scroll past.</p>
  <p>And you're happier than you've ever been.</p>
  <p><em>Send this to yourself to claim it.</em></p>`, { photo: "01_i_dont_chase.jpg", size: 44 });

reel("r05_stop", CREAM, `
  <p class="h">Stop.</p>
  <p>Stop explaining yourself to people committed to misunderstanding you.</p>
  <p>Stop replying in 30 seconds when he took 3 days.</p>
  <p>Stop calling it chemistry when it's anxiety.</p>
  <p><em>Start reading the message, putting the phone down, and finishing your dinner.</em></p>`, { size: 44 });

reel("r06_hyper_independent", PINK, `
  <p class="h" style="font-size:62px">Things that make a hyper-independent woman <em>fall in love:</em></p>
  <p class="li">"I already booked it."</p>
  <p class="li">"Text me when you get home."</p>
  <p class="li">"You don't have to carry this alone."</p>
  <p class="li">"I'm outside."</p>
  <p class="li">"I remembered."</p>
  <p style="margin-top:30px"><em>Consistency. Just consistency.</em></p>`);

reel("r07_grief_old_me", BLACK, `
  <p class="h" style="font-size:66px">Nobody talks about missing <em>who you were</em> when you loved him.</p>
  <p>She was so patient. So forgiving. So available.</p>
  <p>I miss her sometimes.</p>
  <p>But I'm proud she finally <em>stopped waiting by the phone.</em></p>`, { photo: "06_not_replying.jpg" });

// ---------------- CAROUSEL 1: 7 texts that mean he's not serious ----------------
const texts = [
  ["\"wyd\" at 11pm", "You're an option after his plans fell through.", "\"Heading to bed. Talk tomorrow?\""],
  ["\"Sorry, been busy\"", "Busy is a schedule. He scheduled you last.", "\"No worries. I've been busy too.\""],
  ["\"I'm not ready for anything serious\"", "Believe him the first time.", "\"Thanks for being honest. I am. Take care.\""],
  ["\"You're overthinking it\"", "Your question was clear. His answer wasn't.", "\"Maybe. I'd still like a clear answer.\""],
  ["\"Hey stranger\"", "He left without a word and wants a warm welcome.", "\"Hey. Doing well, hope you are too.\""],
  ["\"Let's see where it goes\"", "It goes exactly where he wants. Nowhere.", "\"I already know where I want it to go.\""],
  ["\"I miss you\" (no plan attached)", "Missing you is a feeling. Choosing you is an action.", "\"Then what are you going to do about it?\""],
];
post("c1_01_cover", PINK, `<div class="t">SAVE THIS FOR LATER</div>
  <p class="h" style="font-size:84px">7 texts that mean <em>he's not serious.</em></p>
  <p>(And exactly what to send back.)</p><div class="n" style="margin-top:40px">SWIPE →</div>`);
texts.forEach(([t, mean, reply], i) => post(`c1_0${i + 2}_text${i + 1}`, i % 2 ? BLACK : CREAM, `
  <div class="n">${String(i + 1).padStart(2, "0")} / 07</div>
  <p class="h" style="font-size:66px">${t}</p>
  <div class="box" style="background:${i % 2 ? "#ffffff10" : "#ffffff"};"><span class="lbl">WHAT IT MEANS</span>${mean}</div>
  <div class="box" style="background:${i % 2 ? "#f3ece6" : "#2b1d1f"};color:${i % 2 ? "#2b1d1f" : "#f3ece6"}"><span class="lbl">SEND THIS</span>${reply}</div>`));
post("c1_09_cta", BLACK, `
  <p class="h" style="font-size:70px">Want the reply for <em>every</em> situation?</p>
  <p>120 calm replies. 10 situations. 3 tones.</p>
  <p>Comment <em style="font-size:1.5em">COLD</em><br>and I'll send you the free guide.</p>`);

// ---------------- CAROUSEL 2: things a healed woman doesn't do anymore ----------------
const healed = [
  ["She doesn't check if he watched her story.", "Her attention costs something now."],
  ["She doesn't send the paragraph.", "One sentence. Then silence."],
  ["She doesn't chase closure.", "She gives it to herself."],
  ["She doesn't explain her boundaries twice.", "She just keeps them."],
  ["She doesn't confuse anxiety with chemistry.", "Calm feels like home now."],
];
post("c2_01_cover", BLACK, `<div class="t">SEND THIS TO HER</div>
  <p class="h" style="font-size:86px">Things a woman who healed <em>doesn't do anymore.</em></p><div class="n" style="margin-top:30px">SWIPE →</div>`);
healed.forEach(([a, b], i) => post(`c2_0${i + 2}_point${i + 1}`, i % 2 ? CREAM : PINK, `
  <div class="n">${String(i + 1).padStart(2, "0")}</div><p class="h" style="font-size:72px">${a}</p><p><em>${b}</em></p>`));
post("c2_07_end", BLACK, `<p class="h" style="font-size:72px">She's not cold.<br><em>She's done.</em></p><p>Save this for the day you need to remember.</p>`);

// ---------------- QUOTES ----------------
post("q01_comfortable", PINK, `<p class="h" style="font-size:100px">He's not confused.<br><em>He's comfortable.</em></p>`);
post("q02_forget_phone", BLACK, `<p class="h" style="font-size:64px">Be with someone who makes you <em>forget to check your phone,</em></p><p>not someone who makes you check it every five minutes.</p>`);

(async () => {
  const b = await chromium.launch();
  for (const it of items) {
    const [w, h] = it.size;
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.setContent(page(w, h, it.theme, it.body, it.opts), { waitUntil: "networkidle" });
    await p.waitForTimeout(300);
    const png = path.join(OUT, it.name + ".png");
    await p.screenshot({ path: png });
    await p.close();
    if (it.reel) {
      const words = it.body.replace(/<[^>]+>/g, " ").split(/\s+/).filter(Boolean).length;
      const dur = Math.max(10, Math.min(22, Math.round(words / 3.2) + 3)); // time to read once
      execSync(`ffmpeg -y -loglevel error -loop 1 -i "${png}" -f lavfi -i anullsrc=r=44100:cl=stereo -t ${dur} -vf "scale=1188:2112,zoompan=z='min(1+0.0004*on,1.06)':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=30,format=yuv420p" -c:v libx264 -crf 20 -c:a aac -shortest "${png.replace(".png", ".mp4")}"`);
      console.log(it.name, dur + "s");
    }
  }
  await b.close();
})();
