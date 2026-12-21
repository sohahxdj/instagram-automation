// Batch 6 for @she.became_her (US day Dec 23): 3 carousels (2026 template) + 3 quotes. Reels are footage reels in ../sbh-reels.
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

deck("c12", {
  hookText: "Merry Christmas 🎄 hope you're good", hook: "If he texts you <em>on the holidays</em> after months of silence.", hookSub: "Read this before you reply. Holiday texts hit different, on purpose.",
  truth: "A holiday text is <em>not an apology.</em>", truthSub: "It's low effort, high reward for him. Here's how to keep your peace:",
  itemLabel: "STEP",
  items: [
    ["Notice the timing.", "happy holidays!! ❤️", null, "Holidays, birthdays, New Year's. Nostalgia is doing the work, not change."],
    ["Don't reply the same night.", null, null, "Sleep on it. Tomorrow you'll read it with your own eyes, not your lonely ones."],
    ["If you reply, keep it closed.", null, "Thank you, you too. Take care.", "Polite. Short. No question mark, no open door."],
    ["If he wants to \"catch up\":", "we should catch up soon", "I'm good where I am. Happy holidays.", "You don't owe anyone a reunion for the season."],
    ["Spend the energy on your people.", null, null, "Call the friend who showed up all year. That's who gets your holidays."],
  ],
  recapTitle: "Holiday text survival:", recap: ["It's nostalgia, not change", "Wait until morning", "Reply closed or not at all", "Give your time to who stayed"],
  cta: "Your peace is the gift <em>you give yourself this year.</em>",
});
deck("c13", {
  hookText: "you've changed", hook: "5 signs you're <em>shrinking</em> to keep him.", hookSub: "You didn't lose yourself overnight. It happened one small yes at a time.",
  truth: "Love should make you more <em>you,</em> not less.", truthSub: "Check yourself honestly:",
  itemLabel: "SIGN",
  items: [
    ["You rehearse texts before sending them.", null, null, "If you're editing yourself to stay safe, something isn't safe."],
    ["You stopped mentioning what you need.", null, "it's fine, don't worry about it", "Needs don't disappear. They turn into resentment."],
    ["Your friends hear less from you.", null, null, "A good partner adds to your life. He doesn't replace it."],
    ["You laugh off things that hurt.", "you're too sensitive lol", "Actually, that comment hurt me.", "Your feelings are information, not a flaw."],
    ["You can't remember your last solo plan.", null, null, "Book one thing this week that's only yours."],
  ],
  recapTitle: "Come back to yourself:", recap: ["Say the text as you mean it", "Name one need out loud", "Call a friend this week", "Make a plan just for you"],
  cta: "The right one won't need <em>a smaller version of you.</em>",
});
deck("c14", {
  hookText: "so what are you looking for?", hook: "5 questions to ask <em>before</em> you get attached.", hookSub: "Early answers save months of guessing.",
  truth: "Asking early isn't too much. <em>It's self-respect.</em>", truthSub: "Ask these in the first few dates:",
  itemLabel: "QUESTION",
  items: [
    ["What are you looking for right now?", null, "So what are you hoping to find on here?", "Listen to the answer. Not the version you hope he meant."],
    ["How did your last relationship end?", null, null, "You're not judging his past. You're checking if he owns his part."],
    ["What does a good week look like for you?", null, null, "It shows you if there's room in his life for someone."],
    ["How do you handle conflict?", null, "When something bothers you, what do you usually do?", "\"I just go quiet\" is a preview."],
    ["What do you do when you like someone?", null, null, "If his answer is effort, watch for effort."],
  ],
  recapTitle: "Ask early:", recap: ["What he's looking for", "How the last one ended", "If he has room for you", "How he handles conflict"],
  cta: "Clarity early <em>beats heartbreak later.</em>",
});

// ---------------- QUOTES ----------------
post("q12_holiday", BLACK, `<p class="h" style="font-size:90px">A holiday text <em>is not an apology.</em></p>`);
post("q13_shrink", PINK, `<p class="h" style="font-size:90px">If you have to shrink to fit, <em>it doesn't fit.</em></p>`);
post("q14_soft", CREAM, `<p class="h" style="font-size:86px">Soft heart. Strong boundaries. <em>You can be both.</em></p>`);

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
