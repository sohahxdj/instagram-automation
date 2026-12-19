// Batch 4 for @she.became_her: 3 carousels (2026 template), 2 text reels, 3 quotes.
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

// ---------------- REELS (music added after render) ----------------
reel("r08_stopped_waiting", BLACK, `<p class="h" style="font-size:78px">POV: you finally <em>stopped waiting</em> for his text.</p>
  <p>Your phone is on silent.</p><p>Your coffee is still warm.</p><p>And for the first time in months, <em>your mind is quiet.</em></p>`);
reel("r09_too_much", PINK, `<p class="h" style="font-size:80px">You were never <em>too much.</em></p>
  <p>You were too much for someone who wanted to give too little.</p><p>The right one won't ask you to shrink.</p><p><em>Send this to the friend who keeps apologising for her feelings.</em></p>`);

deck("c6", {
  hookText: "read 11:42 pm", hook: "How to stop <em>overthinking</em> his text.", hookSub: "A 5-step reset for the next time your mind starts spinning.",
  truth: "You can't think your way to his intentions. <em>His actions already told you.</em>", truthSub: "Here's what to do instead of rereading it ten times:",
  itemLabel: "STEP",
  items: [
    ["Name what you actually feel.", null, null, "\"I feel anxious because I want clarity.\" Not \"he hates me\"."],
    ["Read it once. Then close the chat.", "ok", null, "Rereading doesn't add meaning. It adds anxiety."],
    ["Ask the one question that matters.", null, "Do you want to see me this week?", "A clear question gets a clear answer, or a clear silence."],
    ["Give it 24 hours.", null, null, "Most \"emergencies\" in your head look different in daylight."],
    ["Do something that's only yours.", null, null, "A walk. A shower. A friend. Your nervous system needs proof you're safe."],
  ],
  recapTitle: "Next time your mind spins:", recap: ["Name the feeling", "Read it once, close the chat", "Ask one clear question", "Wait 24 hours"],
  cta: "Overthinking is just <em>love with nowhere to go.</em> Give it back to yourself.",
});
deck("c7", {
  hookText: "I booked the table for Friday 🙂", hook: "Signs he's <em>actually serious</em> about you.", hookSub: "Green flags are quieter than red ones. Learn to notice them.",
  truth: "Serious men are <em>easy to read.</em>", truthSub: "If you have to decode him, that's your answer. Here's what clear looks like:",
  itemLabel: "GREEN FLAG",
  items: [
    ["He makes plans with a day and a time.", "Saturday, 7pm? I'll pick you up.", null, "Not \"soon\". Not \"we'll see\"."],
    ["He texts back like a normal person.", "sorry, long day! how was yours?", null, "Not instantly. Just consistently."],
    ["He remembers the small things.", "how did the interview go?", null, "Attention is the first form of love."],
    ["He's the same in person and over text.", null, null, "No hot and cold. No guessing which version shows up."],
    ["Your friends like who you are around him.", null, null, "You don't have to defend him. You glow, and they see it."],
  ],
  recapTitle: "Serious looks like:", recap: ["Plans with a date", "Consistency over intensity", "He remembers", "You feel calm, not anxious"],
  cta: "Don't settle for decoding. <em>Wait for the one who's clear.</em>",
});
deck("c8", {
  hookText: "typing… (to your ex, 1:13 am)", hook: "Read this <em>before</em> you text your ex tonight.", hookSub: "Save it now. Open it at 1am.",
  truth: "You don't miss him. <em>You miss feeling chosen.</em>", truthSub: "That feeling is real. Texting him won't give it back. This might:",
  itemLabel: "INSTEAD",
  items: [
    ["Write the text in your Notes app.", null, "I miss you. Do you ever think about us?", "Write it all. Don't send it. Read it tomorrow."],
    ["Ask: what am I hoping he'll say?", null, null, "Then ask: has he ever said it when it mattered?"],
    ["Text a friend instead.", null, "I want to text him. Talk me out of it 😭", "Real friends answer at 1am."],
    ["Look at why it ended, not how it started.", null, null, "Nostalgia edits out the parts that hurt you."],
    ["Go to sleep. Decide in daylight.", null, null, "Nothing good was ever sent at 1am."],
  ],
  recapTitle: "The 1am rule:", recap: ["Write it, don't send it", "Text a friend first", "Remember why it ended", "Decide in daylight"],
  cta: "You made it through the night. <em>That's the whole win.</em>",
});

// ---------------- QUOTES ----------------
post("q06_consistency", CREAM, `<p class="h" style="font-size:92px">Consistency is <em>the most underrated</em> love language.</p>`);
post("q07_peace", BLACK, `<p class="h" style="font-size:92px">If it costs you your peace, <em>it's too expensive.</em></p>`);
post("q08_choose", PINK, `<p class="h" style="font-size:84px">Stop choosing people who <em>have to think about</em> choosing you.</p>`);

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
