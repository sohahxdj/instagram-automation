// Free lead-magnet guide: "5 Calm Replies for When He Comes Back".
// Phone-format PDF (5.625in x 10in), 9 pages, with a clickable call to the paid
// Cold Reply Kit on every page. Also renders the Payhip cover for the free product.
// Usage: node free.js   (run build.js first: it uses dist/wallpapers and dist/images)
const fs = require("fs");
const path = require("path");
const { chromium } = require("playwright");

const C = JSON.parse(fs.readFileSync(path.join(__dirname, "content.json"), "utf8"));
const OUT = path.join(__dirname, "dist");
const LANDING = "https://she-became-her-kit.vercel.app";
const LANDING_TXT = "she-became-her-kit.vercel.app";
const CHECKOUT = "https://payhip.com/buy?s=1&cart_links%5B%5D=tk438&qty%5Btk438%5D=1";
const HANDLE = "@she.became_her";

const uri = (p) => `data:image/${p.endsWith(".png") ? "png" : "jpeg"};base64,${fs.readFileSync(p).toString("base64")}`;
const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;");
const ch = (id) => C.chapters.find((c) => c.id === id);

const FONTS = `<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;1,400&family=Cormorant+Garamond:ital,wght@0,500;1,500&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">`;
const W = "5.625in", H = "10in";
const CSS = `
*{margin:0;padding:0;box-sizing:border-box}
@page{size:${W} ${H};margin:0}
body{font-family:Inter,sans-serif;color:#2b1d1f;-webkit-print-color-adjust:exact;print-color-adjust:exact}
a{color:inherit;text-decoration:none}
.serif{font-family:'Playfair Display',serif}
em{font-family:'Cormorant Garamond',serif;font-style:italic;font-weight:500}
.page{position:relative;width:${W};height:${H};overflow:hidden;break-after:page;padding:46px 34px 0;background:#f6ece6}
.kick{font-size:9px;letter-spacing:.34em;text-transform:uppercase;color:#9c6b6f}
.num{font-family:'Playfair Display';font-size:64px;line-height:1;color:#e8c4c8}
.card{background:#fff;border-radius:16px;padding:16px 18px;box-shadow:0 8px 22px rgba(80,40,40,.08)}
.send{background:#2b1d1f;color:#f6ece6;border-radius:18px;padding:20px 20px}
.send .kick{color:#d9a9ae}
.dont{border:1.5px dashed #d8b8bb;border-radius:14px;padding:12px 16px;font-size:12px;color:#8a6b6e}
.lock{position:relative;border-radius:16px;background:#fbeff0;border:1px solid #efd3d6;padding:14px 16px;overflow:hidden}
.lock .blur{filter:blur(4.5px);opacity:.75;font-family:'Playfair Display';font-size:12.5px;line-height:1.9}
.lock .over{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;background:rgba(251,239,240,.35)}
.pill{display:inline-block;background:#2b1d1f;color:#f6ece6;border-radius:99px;padding:9px 16px;font-size:10.5px;font-weight:600;letter-spacing:.06em}
.foot{position:absolute;left:0;right:0;bottom:0;height:74px;background:#2b1d1f;color:#f6ece6;display:flex;align-items:center;justify-content:space-between;padding:0 22px}
.foot .l{font-size:11px;line-height:1.45}
.foot .l b{font-family:'Playfair Display';font-weight:600;font-size:14.5px;color:#fff}
.foot .r{background:#f6d6d8;color:#2b1d1f;border-radius:99px;padding:10px 15px;font-size:11px;font-weight:600;white-space:nowrap}
.pg{position:absolute;bottom:84px;right:34px;font-size:8.5px;letter-spacing:.3em;color:#b39a9c}
`;

const foot = (n) => `</div>
  <a href="${LANDING}" class="foot">
    <div class="l"><b>Want all 120 replies?</b><br>The Cold Reply Kit · ${LANDING_TXT}</div>
    <div class="r">Get it · $12 →</div>
  </a>
  <div class="pg">${String(n).padStart(2, "0")} / 09</div>`;

// The 5 situations in the free guide: one reply each, the rest shown locked.
const PICKS = [
  { id: "ghosted", tone: "Vanish", i: 1, dont: "Hello?? Did I do something wrong? Why are you ignoring me?" },
  { id: "wyd", tone: "Queen", i: 1, dont: "Nothing much, wbu? 😊  (sent 30 seconds later)" },
  { id: "comeback", tone: "Queen", i: 1, dont: "OMG hi!! I missed you so much, where have you been?" },
  { id: "missyou", tone: "Queen", i: 0, dont: "I miss you too 🥺 can we talk tonight?" },
  { id: "overreacting", tone: "Queen", i: 0, dont: "You're right, I'm sorry. I'm being too much again..." },
];

function cover() {
  const wp = uri(path.join(OUT, "wallpapers", "05_more_than_crumbs.jpg"));
  return `<section class="page" style="background:linear-gradient(165deg,#f7dde0 0%,#f6ece6 60%)"><div style="zoom:1.2">
    <div class="kick">Free guide · She.Became.Her</div>
    <h1 class="serif" style="font-size:40px;line-height:1.05;margin:18px 0 12px;font-weight:600">5 calm replies<br><em style="font-size:46px">for when he comes back</em></h1>
    <p style="font-size:12.5px;line-height:1.6;opacity:.8;max-width:330px">No chasing. No paragraphs. No over-explaining. Just the words, ready to copy, for the five texts that steal your peace.</p>
    <div style="display:flex;gap:14px;align-items:flex-end;margin-top:26px">
      <img src="${wp}" style="width:150px;height:300px;object-fit:cover;border-radius:24px;border:5px solid #1b1718;box-shadow:0 18px 40px rgba(60,20,30,.25)">
      <div style="flex:1">
        ${PICKS.map((p, k) => `<div style="font-size:11.5px;padding:7px 0;border-bottom:1px solid #e9d3d3"><span style="color:#c48a90;font-weight:600">0${k + 1}</span>&nbsp;&nbsp;${esc(ch(p.id).title)}</div>`).join("")}
      </div>
    </div>
    <a href="${LANDING}" class="card" style="display:block;margin-top:26px;background:#fff8f7">
      <div class="kick" style="font-size:8px">Inside this guide</div>
      <div style="font-size:11.5px;line-height:1.55;margin-top:6px">5 replies from <b>The Cold Reply Kit</b>. The full kit has <b>120 replies</b> for <b>10 situations</b>, in 3 tones, plus <b>26 lock-screen wallpapers</b>. <span style="color:#9c6b6f;text-decoration:underline">See it here →</span></div>
    </a>
    ${foot(1)}
  </section>`;
}

function howTo() {
  const tones = Object.entries(C.tones);
  return `<section class="page"><div style="zoom:1.3">
    <div class="kick">Before you reply</div>
    <h2 class="serif" style="font-size:30px;line-height:1.1;margin:12px 0 22px;font-weight:600">The 3 rules of <em style="font-size:34px">a calm reply</em></h2>
    ${[
      ["Wait.", "Never reply in the first hour. The urge to answer fast is the anxiety talking, not you."],
      ["Pick your tone.", "Decide who you want to be in this moment before you choose the words."],
      ["Send once. Then stop.", "One message. No follow-up, no \"?\", no paragraph. Phone face down."],
    ].map(([t, d], k) => `<div style="display:flex;gap:16px;margin-bottom:18px"><div class="num" style="font-size:40px;width:34px">${k + 1}</div><div><div class="serif" style="font-size:17px;font-weight:600">${t}</div><div style="font-size:12px;line-height:1.55;opacity:.8;margin-top:4px">${d}</div></div></div>`).join("")}
    <div class="kick" style="margin:10px 0 10px">The 3 tones in the full kit</div>
    ${tones.map(([t, d]) => `<div class="card" style="padding:11px 16px;margin-bottom:8px;display:flex;gap:12px;align-items:center"><div class="serif" style="width:62px;font-weight:600;font-size:14px">${t}</div><div style="font-size:11px;opacity:.8;line-height:1.45">${esc(d)}</div></div>`).join("")}
    <p style="font-size:11px;line-height:1.55;margin-top:14px;color:#8a6b6e">This guide gives you <b>one</b> reply per situation. The Cold Reply Kit gives you <b>12</b>: four in each tone, so you always have the one that fits.</p>
    ${foot(2)}
  </section>`;
}

function situation(p, k) {
  const c = ch(p.id);
  const reply = c.replies[p.tone][p.i];
  const locked = Object.entries(c.replies).flatMap(([t, rs]) => rs.map((r) => [t, r])).filter(([t, r]) => r !== reply).slice(0, 6);
  return `<section class="page"><div style="zoom:1.2">
    <div style="display:flex;justify-content:space-between;align-items:flex-start">
      <div class="num">0${k + 1}</div><div class="kick" style="margin-top:10px">Situation ${k + 1} of 5</div>
    </div>
    <h2 class="serif" style="font-size:30px;line-height:1.1;margin:8px 0 8px;font-weight:600">${esc(c.title)}</h2>
    <p style="font-size:12px;opacity:.75;line-height:1.5">${esc(c.when)}</p>
    <p class="serif" style="font-size:14.5px;line-height:1.45;margin:14px 0 18px"><em style="font-size:17px">"${esc(c.rule)}"</em></p>
    <div class="dont"><b style="letter-spacing:.2em;font-size:8.5px">DON'T SEND</b><br><span style="text-decoration:line-through;text-decoration-color:#c48a90">${esc(p.dont)}</span></div>
    <div class="send" style="margin-top:12px">
      <div class="kick" style="font-size:8.5px">Send this · ${p.tone} tone</div>
      <div class="serif" style="font-size:19px;line-height:1.35;margin-top:8px">"${esc(reply)}"</div>
      <div style="font-size:9.5px;opacity:.6;margin-top:10px">Copy it as is. Send once. Put the phone down.</div>
    </div>
    <a href="${LANDING}" class="lock" style="display:block;margin-top:14px">
      <div class="blur">${locked.map(([t, r]) => `${t} · "${esc(r)}"`).join("<br>")}</div>
      <div class="over"><div class="serif" style="font-size:14px;font-weight:600">+11 more replies for this moment</div><div style="font-size:10px;margin:4px 0 9px;opacity:.75">Soft · Queen · Vanish, inside The Cold Reply Kit</div><span class="pill">Unlock all 120 · $12</span></div>
    </a>
    <a href="${LANDING}" style="display:block;margin-top:14px">
      <div class="kick" style="font-size:8px;margin-bottom:7px">Also inside the kit · 5 more situations</div>
      <div style="display:flex;flex-wrap:wrap;gap:5px">${C.chapters.filter((x) => !PICKS.some((q) => q.id === x.id)).map((x) => `<span style="border:1px solid #d8b8bb;border-radius:99px;padding:4px 9px;font-size:9.5px">${esc(x.title)}</span>`).join("")}</div>
    </a>
    ${foot(k + 3)}
  </section>`;
}

function pause() {
  const steps = C.pause_plan;
  return `<section class="page"><div style="zoom:1.3">
    <div class="kick">Bonus</div>
    <h2 class="serif" style="font-size:30px;line-height:1.1;margin:12px 0 8px;font-weight:600">The <em style="font-size:34px">72-hour pause</em></h2>
    <p style="font-size:12px;opacity:.75;line-height:1.55;margin-bottom:18px">What to do between his text and your reply, so you answer from calm, not panic. Here are the first 3 steps.</p>
    ${steps.slice(0, 3).map(([t, d]) => `<div class="card" style="margin-bottom:10px"><div class="kick" style="font-size:8.5px">${esc(t)}</div><div style="font-size:12.5px;line-height:1.5;margin-top:5px">${esc(d)}</div></div>`).join("")}
    <a href="${LANDING}" class="lock" style="display:block;margin-top:6px">
      <div class="blur">${steps.slice(3).map(([t, d]) => `${esc(t)} · ${esc(d)}`).join("<br>")}</div>
      <div class="over"><div class="serif" style="font-size:14px;font-weight:600">+${steps.length - 3} more steps</div><div style="font-size:10px;margin:4px 0 9px;opacity:.75">The full plan + a 30-day tracker are in the kit</div><span class="pill">Get the full plan →</span></div>
    </a>
    ${foot(8)}
  </section>`;
}

function offer() {
  const prod = uri(path.join(OUT, "images", "payhip_01_cover.jpg"));
  const walls = ["01_i_dont_chase.jpg", "12_phone_down_standards_up.jpg", "17_calm_is_my_superpower.jpg", "25_let_them_miss_you.jpg"].map((f) => uri(path.join(OUT, "wallpapers", f)));
  const qr = uri(path.join(__dirname, "assets", "qr_landing.png"));
  return `<section class="page" style="background:linear-gradient(170deg,#f7dde0,#f6ece6 55%);padding-top:34px"><div style="zoom:1.1">
    <div class="kick">You've got 5. Here are the other 115.</div>
    <h2 class="serif" style="font-size:30px;line-height:1.08;margin:10px 0 14px;font-weight:600">The Cold Reply Kit</h2>
    <a href="${LANDING}"><img src="${prod}" style="width:100%;height:205px;object-fit:cover;border-radius:18px;box-shadow:0 14px 34px rgba(60,20,30,.18)"></a>
    <div style="margin:14px 0 10px">
      ${[
        ["120 replies", "for 10 situations, each in Soft, Queen and Vanish"],
        ["Made for your phone", "open it at 11pm, copy, send, done"],
        ["30-day tracker + 72-hour plan", "printables to keep you steady"],
        ["26 lock-screen wallpapers", "your standards, every time you pick up the phone"],
      ].map(([a, b]) => `<div style="font-size:11.5px;line-height:1.45;padding:5px 0;border-bottom:1px solid #ead6d6"><b>✓ ${a}</b> · <span style="opacity:.78">${b}</span></div>`).join("")}
    </div>
    <div style="display:flex;gap:6px;margin-bottom:12px">${walls.map((w) => `<img src="${w}" style="flex:1;height:96px;object-fit:cover;border-radius:10px">`).join("")}</div>
    <div style="display:flex;gap:12px;align-items:center">
      <div style="flex:1">
        <a href="${CHECKOUT}" style="display:block;text-align:center;background:#2b1d1f;color:#f6ece6;border-radius:14px;padding:13px 0;font-weight:600;font-size:13px">Get the full kit · $12 →</a>
        <a href="${LANDING}" style="display:block;text-align:center;font-size:10.5px;margin-top:7px;color:#9c6b6f;text-decoration:underline">See everything inside: ${LANDING_TXT}</a>
        <div style="font-size:9.5px;opacity:.65;text-align:center;margin-top:6px">Instant download · PayPal or card · 14-day refund</div>
      </div>
      <img src="${qr}" style="width:78px;height:78px;border-radius:8px">
    </div>
    </div><div style="position:absolute;bottom:18px;left:0;right:0;text-align:center;font-size:8.5px;letter-spacing:.35em;color:#9c8a8b">SHE.BECAME.HER · ${HANDLE.toUpperCase()}</div>
  </section>`;
}

function guideHTML() {
  return `<html><head>${FONTS}<style>${CSS}</style></head><body>
  ${cover()}${howTo()}${PICKS.map(situation).join("")}${pause()}${offer()}
  </body></html>`;
}

// Payhip cover for the free product (1600x1600, same size as the paid product images)
function payhipCover() {
  const walls = ["05_more_than_crumbs.jpg", "03_silence_is_an_answer.jpg"].map((f) => uri(path.join(OUT, "wallpapers", f)));
  return `<html><head>${FONTS}<style>${CSS}
  body{width:1600px;height:1600px;background:radial-gradient(circle at 30% 30%,#f7dde0,#f3ece6 70%);display:flex;align-items:center;padding:0 120px;gap:70px}
  </style></head><body>
    <div style="flex:1">
      <div class="kick" style="font-size:24px">Free guide</div>
      <div class="serif" style="font-size:118px;line-height:1.02;font-weight:600;margin:28px 0 18px">5 calm replies</div>
      <div><em style="font-size:110px;line-height:1.05">for when he<br>comes back</em></div>
      <div style="font-size:32px;line-height:1.5;margin-top:40px;opacity:.8">Copy. Send once. Keep your peace.</div>
      <div style="display:flex;gap:16px;margin-top:46px">${["Free PDF", "Made for your phone", "Instant download"].map((t) => `<span style="border:2px solid #c48a90;border-radius:99px;padding:14px 28px;font-size:24px;font-weight:500">${t}</span>`).join("")}</div>
      <div style="font-size:22px;letter-spacing:.45em;margin-top:70px;color:#9c8a8b">SHE.BECAME.HER</div>
    </div>
    <div style="position:relative;width:520px;height:1100px">
      <img src="${walls[1]}" style="position:absolute;left:0;top:120px;width:380px;height:820px;object-fit:cover;border-radius:56px;border:12px solid #1b1718;transform:rotate(-7deg);opacity:.9;box-shadow:0 40px 80px rgba(60,20,30,.25)">
      <img src="${walls[0]}" style="position:absolute;right:0;top:60px;width:400px;height:860px;object-fit:cover;border-radius:58px;border:12px solid #1b1718;box-shadow:0 50px 90px rgba(60,20,30,.3)">
    </div>
  </body></html>`;
}

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.setContent(guideHTML(), { waitUntil: "networkidle" });
  await page.waitForTimeout(500);
  await page.pdf({ path: path.join(OUT, "FREE_5_Calm_Replies_Guide.pdf"), preferCSSPageSize: true, printBackground: true });
  const shot = await browser.newPage({ viewport: { width: 1600, height: 1600 } });
  await shot.setContent(payhipCover(), { waitUntil: "networkidle" });
  await shot.waitForTimeout(400);
  fs.mkdirSync(path.join(OUT, "images"), { recursive: true });
  await shot.screenshot({ path: path.join(OUT, "images", "payhip_free_cover.jpg"), type: "jpeg", quality: 92 });
  await browser.close();
  console.log("done");
})();
