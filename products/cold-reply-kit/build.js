// Builds the Cold Reply Kit deliverables: phone-format PDF vault, printable PDF,
// lock-screen wallpapers, free lead-magnet guide, and a zip for Payhip.
// Usage: node build.js   (outputs into ./dist)
const fs = require("fs");
const path = require("path");
const { execSync } = require("child_process");
const { chromium } = require("playwright");

const C = JSON.parse(fs.readFileSync(path.join(__dirname, "content.json"), "utf8"));
const OUT = path.join(__dirname, "dist");
fs.mkdirSync(path.join(OUT, "wallpapers"), { recursive: true });

const FONTS = `<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;1,400&family=Cormorant+Garamond:ital,wght@0,500;1,500&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">`;
const BASE = `
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:Inter,sans-serif;color:#2b1d1f;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.serif{font-family:'Playfair Display',serif}
em{font-family:'Cormorant Garamond',serif;font-style:italic}
.page{position:relative;overflow:hidden;page-break-after:always;break-after:page}
.kicker{font-size:10px;letter-spacing:.32em;text-transform:uppercase;color:#9c6b6f}
.mark{position:absolute;bottom:22px;left:0;right:0;text-align:center;font-size:8px;letter-spacing:.4em;color:#9c8a8b}
`;
const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;");
const TONE_STYLE = {
  Soft: "background:#fbeff0;border-color:#efd3d6",
  Queen: "background:#2b1d1f;color:#f6ece6;border-color:#2b1d1f",
  Vanish: "background:#fff;border-color:#e4d9d4",
};

// ---------- 1) Phone-format vault (5.625in x 10in) ----------
function vaultHTML() {
  const W = "5.625in", H = "10in";
  const cover = `
  <section class="page" style="width:${W};height:${H};background:linear-gradient(160deg,#f7dde0,#efe4dc 60%,#f6ece6);display:flex;flex-direction:column;justify-content:center;padding:0 44px">
    <div class="kicker">She.Became.Her</div>
    <h1 class="serif" style="font-size:52px;line-height:1.02;margin:18px 0 18px;font-weight:600">The Cold<br><em style="font-size:1.15em;font-weight:500">Reply</em> Kit</h1>
    <p style="font-size:14px;line-height:1.6;max-width:300px">${esc(C.subtitle)}</p>
    <div style="margin-top:34px;display:flex;gap:8px;flex-wrap:wrap">
      ${["120 replies", "3 tones", "72-hour pause plan", "send-check"].map((t) => `<span style="font-size:10px;letter-spacing:.12em;text-transform:uppercase;border:1px solid #2b1d1f33;border-radius:99px;padding:7px 12px">${t}</span>`).join("")}
    </div>
    <div class="mark">FOR PERSONAL USE · SHE.BECAME.HER</div>
  </section>`;

  const how = `
  <section class="page" style="width:${W};height:${H};background:#f6ece6;padding:60px 44px">
    <div class="kicker">Start here</div>
    <h2 class="serif" style="font-size:32px;margin:12px 0 18px">How to use this kit</h2>
    <ol style="font-size:13px;line-height:1.7;padding-left:18px">
      <li>His message lands. <b>Don't reply yet.</b></li>
      <li>Find the situation in the contents below.</li>
      <li>Choose your tone. Copy one reply. Change a word if you want.</li>
      <li>Send it once. No follow-up paragraph.</li>
      <li>Put the phone down. The kit already did the thinking.</li>
    </ol>
    <h3 class="serif" style="font-size:20px;margin:30px 0 12px">The three tones</h3>
    ${Object.entries(C.tones).map(([k, v]) => `<div style="border:1px solid;border-radius:14px;padding:12px 16px;margin-bottom:10px;${TONE_STYLE[k]}"><b style="font-size:12px;letter-spacing:.2em;text-transform:uppercase">${k}</b><div style="font-size:12.5px;margin-top:4px;opacity:.85">${esc(v)}</div></div>`).join("")}
    <h3 class="serif" style="font-size:20px;margin:26px 0 10px">Contents</h3>
    <div style="columns:2;font-size:12px;line-height:1.9">${C.chapters.map((c, i) => `<div>${String(i + 1).padStart(2, "0")} · ${esc(c.title)}</div>`).join("")}<div>11 · 72-hour pause plan</div><div>12 · Before you hit send</div></div>
    <div class="mark">SHE.BECAME.HER</div>
  </section>`;

  const chapters = C.chapters.map((c, i) => `
  <section class="page" style="width:${W};height:${H};background:#fffaf7;padding:46px 36px">
    <div class="kicker">Situation ${String(i + 1).padStart(2, "0")}</div>
    <h2 class="serif" style="font-size:30px;margin:8px 0 4px">${esc(c.title)}</h2>
    <p style="font-size:12px;opacity:.7">${esc(c.when)}</p>
    <p style="margin:12px 0 16px;font-size:15px;line-height:1.4"><em>${esc(c.rule)}</em></p>
    ${Object.entries(c.replies).map(([tone, list]) => `
      <div style="border:1px solid;border-radius:14px;padding:11px 15px;margin-bottom:9px;${TONE_STYLE[tone]}">
        <div style="font-size:9.5px;letter-spacing:.28em;text-transform:uppercase;opacity:.75;margin-bottom:5px">${tone}</div>
        ${list.map((r) => `<div style="font-size:12.6px;line-height:1.45;padding:4px 0;border-top:1px dashed rgba(127,100,100,.22)">${esc(r)}</div>`).join("")}
      </div>`).join("")}
    <div class="mark">THE COLD REPLY KIT · ${String(i + 1).padStart(2, "0")}</div>
  </section>`).join("");

  const plan = `
  <section class="page" style="width:${W};height:${H};background:#2b1d1f;color:#f6ece6;padding:56px 40px">
    <div class="kicker" style="color:#d9a9ae">11 · The 72-hour pause plan</div>
    <h2 class="serif" style="font-size:30px;margin:10px 0 8px">Calm first. <em>Reply second.</em></h2>
    <p style="font-size:12.5px;opacity:.75;margin-bottom:20px">This plan isn't about making him chase. It's about giving your nervous system time to catch up with your standards.</p>
    ${C.pause_plan.map(([h, t]) => `<div style="display:flex;gap:14px;padding:11px 0;border-top:1px solid #ffffff22"><b style="min-width:86px;font-size:11px;letter-spacing:.1em;color:#d9a9ae">${h}</b><span style="font-size:12.8px;line-height:1.5">${esc(t)}</span></div>`).join("")}
    <div class="mark" style="color:#8f7c7d">SHE.BECAME.HER</div>
  </section>`;

  const check = `
  <section class="page" style="width:${W};height:${H};background:#f7dde0;padding:60px 44px">
    <div class="kicker">12 · Before you hit send</div>
    <h2 class="serif" style="font-size:30px;margin:10px 0 22px">Seven questions.<br><em>Ten seconds.</em></h2>
    ${C.checklist.map((q) => `<div style="display:flex;gap:12px;align-items:flex-start;margin-bottom:15px;font-size:14px;line-height:1.45"><span style="width:18px;height:18px;border:1.5px solid #2b1d1f;border-radius:5px;flex:none;margin-top:2px"></span>${esc(q)}</div>`).join("")}
    <p class="serif" style="margin-top:34px;font-size:20px;line-height:1.35">If one answer made you pause,<br><em>the message can wait.</em></p>
    <div class="mark">SHE.BECAME.HER</div>
  </section>`;

  return `<html><head>${FONTS}<style>${BASE}@page{size:${W} ${H};margin:0}</style></head><body>${cover}${how}${chapters}${plan}${check}</body></html>`;
}

// ---------- 2) Printables (US Letter) ----------
function printablesHTML() {
  const W = "8.5in", H = "11in";
  const tracker = `
  <section class="page" style="width:${W};height:${H};background:#fff;padding:64px 60px">
    <div class="kicker">Printable</div>
    <h1 class="serif" style="font-size:40px;margin:10px 0 6px">30-Day <em>No-Contact</em> Tracker</h1>
    <p style="font-size:13px;opacity:.7;margin-bottom:26px">Color a day each night you chose yourself. Write one word for how you felt.</p>
    <div style="display:grid;grid-template-columns:repeat(5,1fr);gap:12px">
      ${Array.from({ length: 30 }, (_, i) => `<div style="border:1.5px solid #e5c9cc;border-radius:14px;height:98px;padding:10px;position:relative"><b class="serif" style="font-size:20px;color:#c48a90">${i + 1}</b><div style="position:absolute;bottom:10px;left:10px;right:10px;border-bottom:1px solid #eee"></div></div>`).join("")}
    </div>
    <p class="serif" style="margin-top:26px;font-size:17px;text-align:center"><em>Day 30 is not the end. It's the first day you stopped counting.</em></p>
    <div class="mark">SHE.BECAME.HER</div>
  </section>`;
  const plan = `
  <section class="page" style="width:${W};height:${H};background:#fbf4f1;padding:70px 64px">
    <div class="kicker">Printable</div>
    <h1 class="serif" style="font-size:38px;margin:10px 0 24px">The 72-Hour <em>Pause</em> Plan</h1>
    ${C.pause_plan.map(([h, t]) => `<div style="display:flex;gap:18px;padding:16px 0;border-top:1px solid #e9d6d3"><span style="width:20px;height:20px;border:1.5px solid #2b1d1f;border-radius:5px;flex:none"></span><b style="min-width:120px;font-size:13px;letter-spacing:.08em;color:#9c6b6f">${h}</b><span style="font-size:15px;line-height:1.55">${esc(t)}</span></div>`).join("")}
    <div class="mark">SHE.BECAME.HER</div>
  </section>`;
  const check = `
  <section class="page" style="width:${W};height:${H};background:#f7dde0;padding:90px 80px">
    <div class="kicker">Printable · stick it near your bed</div>
    <h1 class="serif" style="font-size:44px;margin:12px 0 34px">Before you <em>hit send</em></h1>
    ${C.checklist.map((q) => `<div style="display:flex;gap:16px;margin-bottom:22px;font-size:19px;line-height:1.45"><span style="width:24px;height:24px;border:2px solid #2b1d1f;border-radius:6px;flex:none;margin-top:3px"></span>${esc(q)}</div>`).join("")}
    <div class="mark">SHE.BECAME.HER</div>
  </section>`;
  return `<html><head>${FONTS}<style>${BASE}@page{size:${W} ${H};margin:0}</style></head><body>${tracker}${plan}${check}</body></html>`;
}

// ---------- 3) Free guide (lead magnet, 5 replies) ----------
function freeHTML() {
  const W = "5.625in", H = "10in";
  const picks = [
    ["He went quiet", C.chapters[0].replies.Vanish[1]],
    ['"wyd" at 11pm', C.chapters[1].replies.Queen[0]],
    ["He's back after weeks", C.chapters[3].replies.Soft[0]],
    ['"I miss you"', C.chapters[4].replies.Queen[0]],
    ['"You\'re overreacting"', C.chapters[5].replies.Queen[0]],
  ];
  return `<html><head>${FONTS}<style>${BASE}@page{size:${W} ${H};margin:0}</style></head><body>
  <section class="page" style="width:${W};height:${H};background:linear-gradient(160deg,#f7dde0,#f6ece6);padding:60px 40px">
    <div class="kicker">Free guide · She.Became.Her</div>
    <h1 class="serif" style="font-size:36px;line-height:1.08;margin:14px 0 10px">5 replies for when <em>he goes quiet</em></h1>
    <p style="font-size:12.5px;opacity:.75;margin-bottom:22px">Short. Calm. No paragraph. Copy, send once, put the phone down.</p>
    ${picks.map(([s, r], i) => `<div style="background:#fff;border-radius:16px;padding:14px 16px;margin-bottom:10px;box-shadow:0 6px 20px rgba(80,40,40,.07)"><div class="kicker" style="font-size:9px">${String(i + 1).padStart(2, "0")} · ${esc(s)}</div><div class="serif" style="font-size:16px;margin-top:6px">"${esc(r)}"</div></div>`).join("")}
    <div style="margin-top:20px;background:#2b1d1f;color:#f6ece6;border-radius:16px;padding:18px">
      <div class="serif" style="font-size:18px">Want the other 115?</div>
      <div style="font-size:12px;opacity:.8;margin-top:6px;line-height:1.5">The Cold Reply Kit: 120 replies for 10 situations in 3 tones, the 72-hour pause plan, printables and 26 lock-screen wallpapers. $12, instant download.</div>
      <div style="font-size:11px;letter-spacing:.2em;margin-top:10px;color:#d9a9ae">LINK IN BIO · @SHE.BECAME.HER</div>
    </div>
  </section></body></html>`;
}

// ---------- 4) Wallpapers (1170x2532) ----------
function wallpaperHTML(text, dark) {
  const bg = dark ? "#141213" : "linear-gradient(170deg,#f7dde0,#f3e6df)";
  const fg = dark ? "#f6ece6" : "#2b1d1f";
  const [a, b] = text.split(". ");
  return `<html><head>${FONTS}<style>${BASE}</style></head><body>
  <div style="width:1170px;height:2532px;background:${bg};color:${fg};display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 140px">
    <div style="height:900px"></div>
    <div class="serif" style="font-size:92px;line-height:1.12;font-weight:600">${esc(b ? a + "." : text)}</div>
    ${b ? `<div style="font-size:104px;margin-top:20px"><em>${esc(b)}</em></div>` : ""}
    <div style="margin-top:auto;margin-bottom:220px;font-size:26px;letter-spacing:.5em;opacity:.5">SHE.BECAME.HER</div>
  </div></body></html>`;
}

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  const pdf = async (html, file) => {
    await page.setContent(html, { waitUntil: "networkidle" });
    await page.waitForTimeout(400);
    await page.pdf({ path: path.join(OUT, file), preferCSSPageSize: true, printBackground: true });
  };
  await pdf(vaultHTML(), "1_Cold_Reply_Vault.pdf");
  await pdf(printablesHTML(), "2_Printables_Tracker_Plan_Checklist.pdf");
  await pdf(freeHTML(), "FREE_5_Replies_Guide.pdf");

  // Wallpapers: 6 AI-art originals + 20 designed = 26
  const WP = require("./wallpapers.js");
  const wdir = path.join(OUT, "wallpapers");
  fs.rmSync(wdir, { recursive: true, force: true });
  fs.mkdirSync(wdir, { recursive: true });
  const ai = fs.readdirSync(path.join(__dirname, "assets", "ai-wallpapers")).sort();
  ai.forEach((f) => fs.copyFileSync(path.join(__dirname, "assets", "ai-wallpapers", f), path.join(wdir, f)));
  const wp = await browser.newPage({ viewport: { width: WP.W, height: WP.H } });
  for (const [i, [l1, l2, style]] of WP.LIST.entries()) {
    await wp.setContent(WP.html(l1, l2, style, i + 3, FONTS), { waitUntil: "networkidle" });
    await wp.waitForTimeout(250);
    const n = String(ai.length + i + 1).padStart(2, "0");
    const slug = (l1 + " " + l2).toLowerCase().replace(/[^a-z ]/g, "").trim().split(/\s+/).slice(0, 4).join("_");
    await wp.screenshot({ path: path.join(wdir, `${n}_${slug}.jpg`), type: "jpeg", quality: 93 });
  }
  await browser.close();

  fs.writeFileSync(path.join(OUT, "READ_ME_FIRST.txt"),
`THE COLD REPLY KIT  ·  She.Became.Her

Inside:
 1_Cold_Reply_Vault.pdf  ->  120 replies, 10 situations, 3 tones. Made for your phone.
 2_Printables_...pdf     ->  30-day no-contact tracker, 72-hour pause plan, before-you-send checklist.
 wallpapers/             ->  26 premium lock-screen wallpapers (set one tonight).

Tip: save the Vault PDF to your phone's Books / Files app so it's one tap away at 11pm.

For personal use only. This kit is self-help, not therapy or medical advice.
Questions: DM @she.became_her on Instagram.
`);
  execSync(`cd "${OUT}" && rm -f Cold_Reply_Kit.zip && zip -qr Cold_Reply_Kit.zip 1_Cold_Reply_Vault.pdf 2_Printables_Tracker_Plan_Checklist.pdf wallpapers READ_ME_FIRST.txt`);
  console.log("done");
})();
