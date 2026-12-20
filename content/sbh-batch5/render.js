// Batch 5 for @she.became_her (US day Dec 22): 3 carousels (2026 template) + 3 quotes. Reels are footage reels in ../sbh-reels.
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
  </style></head><body>${back}<div class="wrap">${body}</div><div class="m">SHE.BECAME_HER</div></body></html>`;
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
  <div class="in">${inner}</div>${i < n - 1 ? '<div class="swipe">›</div>' : ""}<div class="m">SHE.BECAME_HER</div></body></html>`;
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

deck("c9", {
  hookText: "seen 2:14 pm", hook: "Why you chase the ones who <em>pull away.</em>", hookSub: "It's not that you love too much. It's a pattern, and patterns can change.",
  truth: "Distance feels like chemistry <em>when calm feels unfamiliar.</em>", truthSub: "Here's what's really happening, and what to do instead:",
  itemLabel: "PATTERN",
  items: [
    ["His silence feels urgent.", "sorry been busy", null, "Your body reads distance as danger. That's anxiety, not attraction."],
    ["You over-explain to get him back.", null, "I just mean I'd like to know where we stand, and it's totally fine if…", "Say it once. Let the answer be the answer."],
    ["The nice ones feel boring.", null, null, "Boring is often just safe. Give safe a second date."],
    ["You check his stories, not his actions.", null, null, "Watch what he does this week, not what he posts."],
    ["You call it fate when it's familiar.", null, null, "If it feels exactly like your past, it probably is."],
  ],
  recapTitle: "Break the chase:", recap: ["Anxiety isn't chemistry", "Say it once, then stop", "Give safe a chance", "Watch actions, not stories"],
  cta: "You don't need to earn love <em>by running after it.</em>",
});
deck("c10", {
  hookText: "new year, new me? 🙄", hook: "5 things to <em>stop doing</em> before 2027.", hookSub: "No vision board needed. Just less of what's draining you.",
  truth: "Glowing up is mostly <em>letting go.</em>", truthSub: "Leave these in 2026:",
  itemLabel: "STOP",
  items: [
    ["Replying in 30 seconds to someone who takes 3 days.", null, null, "Match energy. Or better, match your own standards."],
    ["Explaining your boundaries like a court case.", null, "No, that doesn't work for me.", "A boundary is a sentence, not an essay."],
    ["Checking if he watched your story.", null, null, "He's not the audience you're posting for."],
    ["Saying \"it's fine\" when it isn't.", null, "Actually, that hurt my feelings.", "Honest is not dramatic."],
    ["Calling it \"complicated\" when it's just unclear.", null, null, "Clear is kind. Unclear is a choice he's making."],
  ],
  recapTitle: "Leave in 2026:", recap: ["Instant replies to slow texters", "Essays instead of boundaries", "Story-checking", "\"It's fine\""],
  cta: "2027 doesn't need a new you. <em>Just a freer one.</em>",
});
deck("c11", {
  hookText: "I'm just not ready for a relationship right now", hook: "What to say when he's <em>\"not ready.\"</em>", hookSub: "Calm replies that keep your dignity and your peace.",
  truth: "\"Not ready\" is information, <em>not a puzzle.</em>", truthSub: "Believe him the first time. Then reply like this:",
  itemLabel: "REPLY",
  items: [
    ["If you want something serious:", null, "Thanks for being honest. I'm looking for something real, so I'll step back.", "Short, kind, final. No waiting room."],
    ["If he wants to keep \"hanging out\":", "we can still chill tho", "I'm good. I hope you find what you're looking for.", "Casual access is not a consolation prize."],
    ["If he says \"maybe later\":", "maybe in a few months?", "If that changes, you'll know where to find me. I won't be waiting.", "You can leave a door open without standing in it."],
    ["If you feel like begging:", null, null, "Write the plea in your Notes app. Send the calm one."],
    ["If he comes back in 3 weeks:", "hey, been thinking about you", "What's changed?", "Two words. Let him do the explaining."],
  ],
  recapTitle: "When he's \"not ready\":", recap: ["Believe him the first time", "Reply once, kindly", "No casual access", "If he returns: \"What's changed?\""],
  cta: "Ready men exist. <em>Make room for one.</em>",
});

// ---------------- QUOTES ----------------
post("q09_waiting", CREAM, `<p class="h" style="font-size:92px">Being chosen <em>doesn't feel like waiting.</em></p>`);
post("q10_unbothered", BLACK, `<p class="h" style="font-size:90px">Unbothered is just <em>healed,</em> seen from the outside.</p>`);
post("q11_schedule", PINK, `<p class="h" style="font-size:86px">Your peace is not something <em>he gets to schedule.</em></p>`);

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
