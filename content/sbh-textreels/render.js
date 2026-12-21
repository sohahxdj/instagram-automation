// Text reels for @she.became_her: black or soft-pink background, centered serif text, small handle under it, mood music.
// Usage: node render.js [ids...]   (texts.txt holds "N." blocks)
const fs = require("fs"), path = require("path"), { execSync } = require("child_process");
const { chromium } = require("playwright");
const OUT = path.join(__dirname, "out"), MUSIC = path.join(__dirname, "../music");
fs.mkdirSync(OUT, { recursive: true });

// id: [theme, track]  theme b = black, p = pink
const PLAN = {
 1:["p","Inspired"],2:["p","Touching_Moments_Two_-_Higher"],3:["b","Heartbreaking"],4:["b","Crossing_the_Chasm"],5:["p","Lightless_Dawn"],
 6:["b","Sad_Trio"],7:["p","Long_Note_Four"],8:["b","Volatile_Reaction"],9:["p","Hero_Theme"],10:["b","Rising_Game"],
 11:["p","Heartwarming"],12:["b","Five_Armies"],13:["p","Inspired"],14:["p","Gymnopedie_No_1"],15:["p","Wholesome"],
 16:["b","Heroic_Age"],17:["b","Despair_and_Triumph"],18:["b","Hero_Theme"],19:["b","Strength_of_the_Titans"],20:["b","Volatile_Reaction"],
 21:["p","Touching_Moments_Two_-_Higher"],22:["p","Heartwarming"],23:["b","Epic_Unease"],24:["b","Despair_and_Triumph"],25:["p","Brightly_Fancy"],
 26:["p","Wholesome"],27:["b","Deliberate_Thought"],28:["b","Dark_Times"],29:["p","Brightly_Fancy"],30:["b","Lightless_Dawn"],
 31:["p","Dreamy_Flashback"],32:["b","Sad_Trio"],33:["p","Long_Note_Four"],34:["b","Five_Armies"],35:["p","Touching_Moments_Two_-_Higher"],
 36:["p","Heartwarming"],37:["b","Heartbreaking"],38:["b","Epic_Unease"],39:["b","Impact_Prelude"],40:["p","Inspired"],
 41:["p","Brightly_Fancy"],42:["b","Deliberate_Thought"],43:["p","Ethereal_Relaxation"],44:["b","Crossing_the_Chasm"],45:["b","Rising_Game"],
 46:["p","Wholesome"],47:["p","Dreamy_Flashback"],48:["p","Gymnopedie_No_1"],49:["b","Heroic_Age"],50:["p","Brightly_Fancy"],51:["b","Lightless_Dawn"],
};
const TH = {
 b: { bg: "radial-gradient(circle at 50% 35%,#2a2728 0%,#171516 70%)", fg: "#f3ede9", hd: "rgba(243,237,233,.55)" },
 p: { bg: "linear-gradient(180deg,#fbeef3 0%,#f6dbe5 55%,#f3d2de 100%)", fg: "#2a1f24", hd: "rgba(42,31,36,.5)" },
};
const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;");
const raw = fs.readFileSync(path.join(__dirname, "texts.txt"), "utf8").replace(/\r/g, "");
const blocks = {};
raw.split(/\n(?=\d+\.\n)/).forEach((b) => { const m = b.match(/^(\d+)\.\n([\s\S]*)$/); if (m) blocks[+m[1]] = m[2].trim(); });

(async () => {
  const want = process.argv.slice(2).map(Number);
  const ids = Object.keys(blocks).map(Number).filter((i) => !want.length || want.includes(i));
  const br = await chromium.launch();
  const p = await br.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const id of ids) {
    const [th, track] = PLAN[id], t = TH[th], text = blocks[id];
    const html = `<html><head><link href="https://fonts.googleapis.com/css2?family=Lora:wght@500;600&family=Montserrat:wght@500&display=swap" rel="stylesheet"><style>
    *{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;background:${t.bg};color:${t.fg};font-family:Lora,serif;display:flex;align-items:center;justify-content:center}
    #w{width:840px;text-align:center;margin-top:-60px}#t{font-weight:600;line-height:1.36;white-space:pre-line;letter-spacing:-.2px}
    #h{margin-top:46px;font:500 25px Montserrat,sans-serif;letter-spacing:1.5px;color:${t.hd}}</style></head>
    <body><div id="w"><div id="t">${esc(text)}</div><div id="h">@she.became_her</div></div></body></html>`;
    await p.setContent(html, { waitUntil: "networkidle" });
    // fit: largest font (max 60px) whose block stays within 1320px tall
    const fs_ = await p.evaluate(() => { const t = document.getElementById("t"), w = document.getElementById("w");
      for (let s = 60; s >= 26; s--) { t.style.fontSize = s + "px"; if (w.offsetHeight <= 1320) return s; } return 26; });
    const name = `tr${String(id).padStart(2, "0")}`, png = path.join(OUT, name + ".png");
    await p.screenshot({ path: png });
    const words = text.split(/\s+/).length, dur = Math.max(8, Math.min(75, Math.round(words / 3.3) + 4));
    execSync(`ffmpeg -y -loglevel error -loop 1 -framerate 30 -i "${png}" -stream_loop -1 -i "${path.join(MUSIC, track + ".mp3")}" -t ${dur} ` +
      `-filter_complex "[1:a]afade=t=in:d=0.6,afade=t=out:st=${dur - 1.5}:d=1.5,loudnorm=I=-15:TP=-1.5[a]" -map 0:v -map "[a]" ` +
      `-c:v libx264 -tune stillimage -crf 20 -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -movflags +faststart "${path.join(OUT, name + ".mp4")}"`);
    console.log(name, th, track, fs_ + "px", dur + "s");
  }
  await br.close();
})();
