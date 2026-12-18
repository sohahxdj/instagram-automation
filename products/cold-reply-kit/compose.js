// Composes marketing images (Payhip gallery + landing visuals) from the 3D
// studio renders. Usage: node compose.js <rendersDir>
const fs = require("fs");
const path = require("path");
const { chromium } = require("playwright");

const R = process.argv[2];
const OUT = path.join(__dirname, "dist", "images");
fs.mkdirSync(OUT, { recursive: true });
const img = (n) => "data:image/png;base64," + fs.readFileSync(path.join(R, `st_${n}.png`)).toString("base64");

const FONTS = `<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;1,400&family=Cormorant+Garamond:ital,wght@0,500;1,500&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">`;
const CSS = `*{margin:0;padding:0;box-sizing:border-box}
body{font-family:Inter,sans-serif;color:#2b1d1f;overflow:hidden}
.c{position:relative;overflow:hidden;background:#f6ece6}
.blob{position:absolute;border-radius:50%;filter:blur(60px)}
.arch{position:absolute;border-radius:999px 999px 0 0;background:linear-gradient(180deg,#f4cfd4,#f7e2e2)}
.grain{position:absolute;inset:0;opacity:.18;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='200'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/%3E%3C/filter%3E%3Crect width='200' height='200' filter='url(%23n)' opacity='.5'/%3E%3C/svg%3E")}
.kick{font-size:20px;letter-spacing:.42em;text-transform:uppercase;color:#9c6b6f}
h1,h2{font-family:'Playfair Display',serif;font-weight:600;line-height:1.02;letter-spacing:-.01em}
em{font-family:'Cormorant Garamond',serif;font-style:italic;font-weight:500}
.pill{display:inline-block;border:1.5px solid #2b1d1f2e;border-radius:99px;padding:14px 26px;font-size:20px;letter-spacing:.14em;text-transform:uppercase;background:#ffffffaa;backdrop-filter:blur(6px)}
.badge{position:absolute;width:190px;height:190px;border-radius:50%;background:#2b1d1f;color:#f6ece6;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;box-shadow:0 24px 50px -18px #2b1d1f99}
.badge b{font-family:'Playfair Display',serif;font-size:58px;line-height:1}
.badge span{font-size:15px;letter-spacing:.22em;text-transform:uppercase;margin-top:6px;color:#e5b9be}
.r{position:absolute;object-fit:contain;filter:drop-shadow(0 40px 50px rgba(91,47,53,.18))}
.call{position:absolute;background:#fffaf7;border-radius:22px;padding:18px 24px;box-shadow:0 22px 50px -24px #5b2f3577;font-size:22px;line-height:1.35;max-width:330px}
.call small{display:block;font-size:14px;letter-spacing:.26em;text-transform:uppercase;color:#9c6b6f;margin-bottom:6px}
.mark{position:absolute;bottom:44px;left:0;right:0;text-align:center;font-size:17px;letter-spacing:.6em;color:#9c8a8b}`;
const page = (w, h, body) => `<html><head>${FONTS}<style>${CSS}</style></head><body><div class="c" style="width:${w}px;height:${h}px">${body}<div class="grain"></div></div></body></html>`;
const bg = (w, h) => `<div class="blob" style="width:${w * .8}px;height:${w * .8}px;right:-${w * .2}px;top:-${w * .25}px;background:#f5c9cf"></div><div class="blob" style="width:${w * .6}px;height:${w * .6}px;left:-${w * .25}px;bottom:-${w * .2}px;background:#efe0d6"></div>`;

const S = 1600;
const designs = {
  // ---------- Payhip gallery (square) ----------
  "payhip_01_cover": [S, S, `${bg(S, S)}
    <div class="arch" style="width:980px;height:1180px;left:310px;bottom:0"></div>
    <div style="position:absolute;top:110px;left:0;right:0;text-align:center">
      <div class="kick">She.Became.Her</div>
      <h1 style="font-size:132px;margin-top:22px">The Cold <em style="font-size:1.12em">Reply</em> Kit</h1>
      <p style="font-size:30px;margin-top:20px;color:#5a4446">What to text when he goes quiet, comes back, or keeps you guessing.</p>
    </div>
    <img class="r" src="${img("cover")}" style="width:1080px;left:260px;top:390px">
    <div class="badge" style="right:150px;top:430px"><b>120</b><span>replies</span></div>
    <div style="position:absolute;bottom:90px;left:0;right:0;display:flex;gap:16px;justify-content:center">
      <span class="pill">3 tones</span><span class="pill">26 wallpapers</span><span class="pill">Instant download</span></div>`],

  "payhip_02_inside": [S, S, `${bg(S, S)}
    <div style="position:absolute;top:100px;left:0;right:0;text-align:center"><div class="kick">Everything inside</div>
    <h2 style="font-size:96px;margin-top:18px">One kit. <em>Every 11pm.</em></h2></div>
    <img class="r" src="${img("flatlay")}" style="width:1500px;left:50px;top:250px">
    <div style="position:absolute;bottom:80px;left:90px;right:90px;display:grid;grid-template-columns:repeat(4,1fr);gap:16px">
      ${[["120", "replies in the Vault"], ["10", "real situations"], ["30", "day tracker"], ["26", "premium wallpapers"]].map(([n, t]) => `<div style="background:#fffaf7;border-radius:24px;padding:24px;text-align:center;box-shadow:0 20px 40px -24px #5b2f3566"><div style="font-family:'Playfair Display';font-size:64px">${n}</div><div style="font-size:19px;color:#5a4446">${t}</div></div>`).join("")}
    </div>`],

  "payhip_03_vault": [S, S, `${bg(S, S)}
    <div style="position:absolute;top:110px;left:110px;width:620px"><div class="kick">The Reply Vault</div>
    <h2 style="font-size:104px;margin-top:20px">Pick the situation.<br><em>Pick your tone.</em></h2>
    <p style="font-size:30px;line-height:1.5;margin-top:28px;color:#5a4446">120 short, calm replies. Copy one, send it once, put the phone down.</p></div>
    <img class="r" src="${img("vault")}" style="width:1300px;right:-260px;bottom:-40px">
    <div class="call" style="left:110px;top:900px"><small>Soft</small>When you still care and want to stay kind.</div>
    <div class="call" style="left:150px;top:1060px;background:#2b1d1f;color:#f6ece6"><small style="color:#e5b9be">Queen</small>When you need respect and a clear line.</div>
    <div class="call" style="left:110px;top:1220px"><small>Vanish</small>When you're done and want to close the door with grace.</div>`],

  "payhip_04_printables": [S, S, `${bg(S, S)}
    <div class="arch" style="width:1200px;height:1000px;left:200px;bottom:0;background:linear-gradient(180deg,#2b1d1f,#3a2729)"></div>
    <div style="position:absolute;top:100px;left:0;right:0;text-align:center"><div class="kick">Printables</div>
    <h2 style="font-size:98px;margin-top:18px">Keep it <em>by your bed.</em></h2></div>
    <img class="r" src="${img("prints")}" style="width:1480px;left:60px;top:330px">
    <div style="position:absolute;bottom:80px;left:0;right:0;display:flex;gap:16px;justify-content:center">
      <span class="pill">30-day no-contact tracker</span><span class="pill">72-hour pause plan</span><span class="pill">Send-check</span></div>`],

  "payhip_05_wallpapers": [S, S, `${bg(S, S)}
    <div style="position:absolute;top:100px;left:0;right:0;text-align:center"><div class="kick">26 premium lock-screen wallpapers</div>
    <h2 style="font-size:98px;margin-top:18px">See it before <em>you text him.</em></h2></div>
    <img class="r" src="${img("walls")}" style="width:1500px;left:50px;top:300px">`],

  "payhip_06_how": [S, S, `<div style="position:absolute;inset:0;background:#2b1d1f"></div>
    <div class="blob" style="width:900px;height:900px;right:-300px;top:-300px;background:#6b3a42;opacity:.6"></div>
    <div style="position:absolute;top:140px;left:130px;right:130px;color:#f6ece6">
      <div class="kick" style="color:#e5b9be">How it works</div>
      <h2 style="font-size:110px;margin:24px 0 70px">Calm first.<br><em>Reply second.</em></h2>
      ${[["01", "His message lands.", "Don't reply yet. Open the Vault instead."], ["02", "Find the situation.", "Ghosted, \"wyd\" at 11pm, back after weeks, and 7 more."], ["03", "Pick a tone. Send once.", "Soft, Queen or Vanish. Then put the phone down."]].map(([n, t, d]) => `<div style="display:flex;gap:40px;padding:34px 0;border-top:1px solid #ffffff22"><div style="font-size:22px;letter-spacing:.3em;color:#e5b9be;padding-top:14px">${n}</div><div><div style="font-family:'Playfair Display';font-size:52px">${t}</div><div style="font-size:28px;opacity:.75;margin-top:8px">${d}</div></div></div>`).join("")}
    </div><div class="mark" style="color:#8f7c7d">SHE.BECAME.HER</div>`],

  // ---------- Landing visuals ----------
  "landing_banner": [2000, 1000, `${bg(2000, 1000)}<img class="r" src="${img("flatlay")}" style="height:980px;left:50%;transform:translateX(-50%);top:10px">`],
  "landing_vault": [1200, 1500, `${bg(1200, 1500)}<div class="arch" style="width:900px;height:1150px;left:150px;bottom:0"></div><img class="r" src="${img("vault")}" style="width:1350px;left:-75px;top:100px">`],
  "landing_prints": [1200, 1500, `${bg(1200, 1500)}<div class="arch" style="width:900px;height:1150px;left:150px;bottom:0;background:linear-gradient(180deg,#2b1d1f,#3a2729)"></div><img class="r" src="${img("prints")}" style="width:1400px;left:-100px;top:100px">`],
  "landing_walls": [1200, 1500, `${bg(1200, 1500)}<div class="arch" style="width:900px;height:1150px;left:150px;bottom:0"></div><img class="r" src="${img("walls")}" style="width:1400px;left:-100px;top:100px">`],
  "landing_cover": [1200, 1500, `${bg(1200, 1500)}<div class="arch" style="width:900px;height:1150px;left:150px;bottom:0"></div><img class="r" src="${img("cover")}" style="width:1150px;left:25px;top:180px">`],
};

(async () => {
  const b = await chromium.launch();
  for (const [name, [w, h, body]] of Object.entries(designs)) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.setContent(page(w, h, body), { waitUntil: "networkidle" });
    await p.waitForTimeout(400);
    await p.screenshot({ path: path.join(OUT, `${name}.jpg`), type: "jpeg", quality: 90 });
    await p.close();
  }
  await b.close();
  console.log("done", OUT);
})();
