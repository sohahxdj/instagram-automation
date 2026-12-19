// Batch 3 for @she.became.her: 7 text reels, 2 carousels, 2 quote posts.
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


// ---------------- 2026 CAROUSEL TEMPLATE ----------------
// Structure: 1 hook (tension + visual anchor) -> 2 truth (strong on its own, IG re-serves slide 2)
// -> one idea per slide (<= 20 words, chat bubbles) -> recap (save-worthy) -> CTA (send/save + COLD).
// Every slide: segmented progress bar, counter, swipe cue on the right edge.
const TH = {
  cream: { bg: "#f3ece6", fg: "#2b1d1f", sub: "#8a6b6e", his: "#e6dcd6", hisFg: "#2b1d1f", you: "#2b1d1f", youFg: "#f6ece6" },
  pink: { bg: "#f6d6d8", fg: "#2b1d1f", sub: "#8a5b60", his: "#ffffff", hisFg: "#2b1d1f", you: "#2b1d1f", youFg: "#f6ece6" },
  ink: { bg: "#141213", fg: "#f3ece6", sub: "#c9a6aa", his: "#2c2627", hisFg: "#f3ece6", you: "#f6d6d8", youFg: "#2b1d1f" },
};
function slide(t, i, n, inner) {
  const bars = Array.from({ length: n }, (_, k) => `<i style="flex:1;height:5px;border-radius:9px;background:${t.fg};opacity:${k <= i ? 0.85 : 0.18}"></i>`).join("");
  return `<html><head>${FONTS}<style>*{margin:0;padding:0;box-sizing:border-box}
  body{width:1080px;height:1350px;background:${t.bg};color:${t.fg};font-family:'Playfair Display',serif;position:relative;overflow:hidden}
  em{font-family:'Cormorant Garamond',serif;font-style:italic;font-weight:500;font-size:1.1em}
  .top{position:absolute;top:56px;left:80px;right:80px;display:flex;gap:8px}
  .cnt{position:absolute;top:84px;right:80px;font:500 20px Montserrat;letter-spacing:4px;opacity:.55}
  .tag{position:absolute;top:84px;left:80px;font:500 20px Montserrat;letter-spacing:6px;opacity:.6}
  .in{position:absolute;left:96px;right:150px;top:170px;bottom:150px;display:flex;flex-direction:column;justify-content:center}
  .h{font-size:92px;line-height:1.04;font-weight:600;letter-spacing:-1px}
  .h2{font-size:70px;line-height:1.1;font-weight:600}
  .p{font-size:40px;line-height:1.45;color:${t.sub};margin-top:26px}
  .lbl{font:500 20px Montserrat;letter-spacing:5px;color:${t.sub};margin:34px 0 14px}
  .b{max-width:80%;border-radius:38px;padding:26px 34px;font:400 38px/1.35 -apple-system,'Inter',sans-serif;margin:6px 0}
  .his{background:${t.his};color:${t.hisFg};border-bottom-left-radius:10px;align-self:flex-start}
  .you{background:${t.you};color:${t.youFg};border-bottom-right-radius:10px;align-self:flex-end}
  .row{display:flex;flex-direction:column}
  .why{font-size:44px;line-height:1.3;margin-top:44px;font-style:italic;font-family:'Cormorant Garamond',serif}
  .swipe{position:absolute;right:0;top:50%;transform:translateY(-50%);width:84px;height:150px;border-radius:80px 0 0 80px;background:${t.fg};color:${t.bg};display:flex;align-items:center;justify-content:center;font:500 44px Montserrat;opacity:.9}
  .m{position:absolute;bottom:70px;left:0;right:0;text-align:center;font:500 20px Montserrat;letter-spacing:9px;opacity:.5}
  .ck{display:flex;gap:22px;align-items:flex-start;font-size:40px;line-height:1.3;margin:16px 0}
  .ck b{flex:none;width:44px;height:44px;border-radius:12px;border:3px solid ${t.fg};font:600 28px Montserrat;display:flex;align-items:center;justify-content:center;margin-top:4px}
  </style></head><body><div class="top">${bars}</div>${i === 0 ? '<div class="tag">SAVE THIS</div>' : `<div class="cnt">${i + 1}/${n}</div>`}
  <div class="in">${inner}</div>${i < n - 1 ? '<div class="swipe">›</div>' : ""}<div class="m">SHE.BECAME.HER</div></body></html>`;
}
const decks = [];
function deck(id, spec) {
  const s = [];
  s.push(["pink", `<div class="row"><div class="b his">${spec.hookText}</div></div><div class="h" style="margin-top:48px">${spec.hook}</div><div class="p">${spec.hookSub}</div>`]);
  s.push(["ink", `<div class="lbl">THE TRUTH</div><div class="h2">${spec.truth}</div><div class="p">${spec.truthSub}</div>`]);
  spec.items.forEach(([title, his, you, why], k) => s.push([k % 2 ? "cream" : "pink", `<div class="lbl">${spec.itemLabel} ${k + 1}</div><div class="h2" style="font-size:62px">${title}</div>
    <div class="row" style="margin-top:40px">${his ? `<div class="b his">${his}</div>` : ""}${you ? `<div class="b you">${you}</div>` : ""}</div>${why ? `<div class="why">${why}</div>` : ""}`]));
  s.push(["cream", `<div class="lbl">SCREENSHOT THIS</div><div class="h2" style="font-size:64px;margin-bottom:26px">${spec.recapTitle}</div>${spec.recap.map((r) => `<div class="ck"><b>✓</b><span>${r}</span></div>`).join("")}`]);
  s.push(["ink", `<div class="h2" style="font-size:76px">${spec.cta}</div><div class="p" style="margin-top:34px">Send this to the friend who needs it.</div>
    <div class="p" style="margin-top:20px;color:${TH.ink.fg}">Comment <em style="font-size:1.6em">COLD</em> for my free guide:<br>5 calm replies for when he comes back.</div>`]);
  s.forEach(([th, inner], i) => decks.push({ name: `${id}_${String(i + 1).padStart(2, "0")}`, html: slide(TH[th], i, s.length, inner) }));
}

deck("c3", {
  hookText: "hey you 🙂 (3 days later)", hook: "5 signs he's <em>breadcrumbing</em> you.", hookSub: "Number 4 is the one nobody wants to admit.",
  truth: "Crumbs feel like hope. <em>They're actually his schedule.</em>", truthSub: "He gives just enough to keep you waiting. Here's how to see it:",
  itemLabel: "SIGN",
  items: [
    ["He watches every story, never asks you out.", "🔥", null, "Watching is free. Choosing costs effort."],
    ["One text a week. Just enough.", "thinking about you", "That's sweet. I'm free Thursday if you'd like to see me.", "Make him turn words into a plan."],
    ["Plans are always \"soon\".", "we should hang out soon", "Let me know when you have a real day in mind.", "Soon with no date is a polite no."],
    ["He shows up when you start moving on.", "you've been quiet lately", null, "He can feel you leaving. Keep leaving."],
    ["You feel more anxious than happy.", null, null, "That feeling is the answer you keep asking for."],
  ],
  recapTitle: "If he's breadcrumbing:", recap: ["Match his effort, not your hope", "Ask for a plan, not a feeling", "Stop posting for one viewer", "Let silence answer silence"],
  cta: "Crumbs are not a meal. <em>You're allowed to want the whole thing.</em>",
});
deck("c4", {
  hookText: "why are you being like this", hook: "5 boundaries that <em>changed my love life.</em>", hookSub: "With the exact words, so you can use them tonight.",
  truth: "A boundary isn't a wall. <em>It's what you do when they cross the line.</em>", truthSub: "You don't need permission. You need a sentence.",
  itemLabel: "BOUNDARY",
  items: [
    ["No late-night texts.", "u up?", "Going to sleep. Call me tomorrow if you want to talk.", null],
    ["No explaining why I'm not interested.", "but why not??", "I'm just not feeling it. Take care.", null],
    ["No situationship past 3 months.", "let's not put labels on it", "I want something clear. If you don't, that's okay.", null],
    ["No competing for attention.", null, null, "If he's choosing between us, I'm already gone."],
    ["No going back to someone who left without a word.", "hey stranger", "I've moved on, but I wish you well.", null],
  ],
  recapTitle: "Save your 5 sentences:", recap: ["\"Call me tomorrow.\"", "\"I'm just not feeling it.\"", "\"I want something clear.\"", "\"I've moved on. I wish you well.\""],
  cta: "Which boundary do you need most? <em>Tell me 1 to 5.</em>",
});
deck("c5", {
  hookText: "I've never felt this way before 🥺", hook: "Things that look like love <em>but aren't.</em>", hookSub: "Read this before you fall for the first one.",
  truth: "Real love is calm. <em>If it feels like a rollercoaster, it's probably the ride, not the person.</em>", truthSub: "Here's what we mistake for love:",
  itemLabel: "NOT LOVE",
  items: [
    ["Texting all day for a week, then silence.", "good morning beautiful ☀️", null, "That's a spark, not a foundation."],
    ["Big feelings on date two.", "I've never met anyone like you", null, "Intensity is not intimacy."],
    ["Jealousy.", "who's that guy in your photo?", null, "Care asks. Control demands."],
    ["Making up after every fight.", null, null, "The cycle is the problem, not the fight."],
    ["Missing him while he's next to you.", null, null, "Love shouldn't feel like waiting."],
  ],
  recapTitle: "Real love looks like:", recap: ["Consistency over intensity", "Plans over promises", "Calm over chaos", "Effort you don't have to ask for"],
  cta: "Real love is <em>boring</em> in the best way.",
});

// ---------------- QUOTES ----------------
post("q03_closure", BLACK, `<p class="h" style="font-size:80px">You don't need closure from someone who <em>never gave you clarity.</em></p>`);
post("q04_audition", PINK, `<p class="h" style="font-size:86px">The right person won't make you <em>audition</em> for love.</p>`);
post("q05_silence", CREAM, `<p class="h" style="font-size:96px">Silence is an answer.<br><em>Read it.</em></p>`);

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
  for (const d of decks) {
    const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
    await p.setContent(d.html, { waitUntil: "networkidle" });
    await p.waitForTimeout(250);
    await p.screenshot({ path: path.join(OUT, d.name + ".png") });
    await p.close();
  }
  await b.close();
})();
