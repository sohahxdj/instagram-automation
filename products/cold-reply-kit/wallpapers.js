// 20 designed lock-screen wallpapers (1170x2532). Same type system as the
// AI wallpapers: serif line, italic line, centered at ~55% height, brand mark at 91%.
const W = 1170, H = 2532;

// [line 1, line 2 (italic), style]
const LIST = [
  ["Mixed signals are", "a clear answer.", "silkBlush"],
  ["Peace looks", "good on me.", "arch"],
  ["I don't explain my boundaries.", "I keep them.", "night"],
  ["Choose the ones", "who choose you.", "sunset"],
  ["Effort is attractive.", "Excuses are not.", "ink"],
  ["Phone down.", "Standards up.", "silkDark"],
  ["If he wanted to,", "he would.", "archDark"],
  ["Softness is", "not weakness.", "sunsetPeach"],
  ["Closure is something", "I give myself.", "inkLilac"],
  ["Not everything", "deserves a reply.", "night"],
  ["Calm is my", "superpower.", "arch"],
  ["I closed the door.", "On purpose.", "silkDark"],
  ["My energy", "is expensive.", "silkBlush"],
  ["Healing,", "not hiding.", "sunset"],
  ["Less explaining.", "More living.", "ink"],
  ["I trust the version of me", "that walked away.", "archDark"],
  ["Wait for the one who", "doesn't make you wait.", "sunsetPeach"],
  ["Detach. Breathe.", "Rise.", "night"],
  ["Let them", "miss you.", "inkLilac"],
  ["She became", "her.", "silkBlush"],
];


function satin(colors, seed) {
  // layered sine-wave bands with gradients, blurred = satin folds
  let paths = "";
  for (let i = 0; i < 9; i++) {
    const y0 = -300 + i * 340, amp = 220 + ((i * 53 + seed * 31) % 140), ph = (i * 0.9 + seed) % 6.28;
    let d = `M -200 ${y0}`;
    for (let x = -200; x <= W + 200; x += 60) d += ` L ${x} ${(y0 + Math.sin(x / 260 + ph) * amp + x * 0.35).toFixed(1)}`;
    d += ` L ${W + 200} ${H + 400} L -200 ${H + 400} Z`;
    paths += `<path d="${d}" fill="url(#s${i % 2})" opacity="${0.55 + (i % 3) * 0.15}"/>`;
  }
  return `<svg style="position:absolute;inset:0" width="${W}" height="${H}" xmlns="http://www.w3.org/2000/svg">
    <defs><linearGradient id="s0" x1="0" y1="0" x2="0.3" y2="1"><stop offset="0" stop-color="${colors[0]}"/><stop offset=".45" stop-color="${colors[1]}"/><stop offset="1" stop-color="${colors[2]}"/></linearGradient>
    <linearGradient id="s1" x1="0" y1="0" x2="0.2" y2="1"><stop offset="0" stop-color="${colors[2]}"/><stop offset=".5" stop-color="${colors[3]}"/><stop offset="1" stop-color="${colors[1]}"/></linearGradient>
    <filter id="b"><feGaussianBlur stdDeviation="16"/></filter></defs>
    <rect width="100%" height="100%" fill="${colors[2]}"/><g filter="url(#b)">${paths}</g></svg>`;
}

const grain = `<svg style="position:absolute;inset:0;width:100%;height:100%;opacity:.16;mix-blend-mode:overlay" xmlns="http://www.w3.org/2000/svg"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="3" stitchTiles="stitch"/></filter><rect width="100%" height="100%" filter="url(#g)"/></svg>`;

// Background layers per style. dark: whether text is light.
const STYLES = {
  silkBlush: { dark: false, bg: (seed) => satin(["#fff6f4", "#f6d6da", "#ecbcc3", "#fbe8e8"], seed) },
  silkDark: { dark: true, bg: (seed) => satin(["#4a3437", "#1c1415", "#0e0a0b", "#2e2224"], seed) },
  arch: { dark: false, bg: `
    <div style="position:absolute;inset:0;background:#f4ebe5"></div>
    <div style="position:absolute;left:135px;right:135px;top:520px;bottom:0;border-radius:450px 450px 0 0;background:linear-gradient(180deg,#f1c9cf,#f7e1df)"></div>
    <div style="position:absolute;left:175px;right:175px;top:560px;bottom:0;border-radius:410px 410px 0 0;border:2px solid #c9a37a66;border-bottom:0"></div>
    <div style="position:absolute;left:50%;top:760px;width:220px;height:220px;margin-left:-110px;border-radius:50%;background:radial-gradient(circle,#fffaf6,#f6d9d6)"></div>` },
  archDark: { dark: true, bg: `
    <div style="position:absolute;inset:0;background:#1a1314"></div>
    <div style="position:absolute;left:135px;right:135px;top:520px;bottom:0;border-radius:450px 450px 0 0;background:linear-gradient(180deg,#3b2a2d,#231a1b)"></div>
    <div style="position:absolute;left:175px;right:175px;top:560px;bottom:0;border-radius:410px 410px 0 0;border:2px solid #d9b08a55;border-bottom:0"></div>
    <div style="position:absolute;left:50%;top:760px;width:220px;height:220px;margin-left:-110px;border-radius:50%;background:radial-gradient(circle,#f2c6cc,#b67a84);box-shadow:0 0 160px 40px #f2c6cc33"></div>` },
  sunset: { dark: false, bg: `
    <div style="position:absolute;inset:0;background:linear-gradient(180deg,#cdbfe6 0%,#e7c6dd 38%,#f6cfd2 60%,#f8ddd0 74%,#e9c3c8 75%,#d8b3c4 100%)"></div>
    <div style="position:absolute;left:50%;top:1640px;width:360px;height:360px;margin-left:-180px;border-radius:50%;background:radial-gradient(circle,#fff1e8,#f8cfc6 70%);filter:blur(2px);clip-path:inset(0 0 55% 0)"></div>
    <div style="position:absolute;left:0;right:0;top:1895px;height:2px;background:#ffffff88"></div>` },
  sunsetPeach: { dark: false, bg: `
    <div style="position:absolute;inset:0;background:linear-gradient(180deg,#f7e6da 0%,#f6d3c9 45%,#efb9b8 72%,#e3a5ad 100%)"></div>
    <div style="position:absolute;left:50%;top:1480px;width:520px;height:520px;margin-left:-260px;border-radius:50%;background:radial-gradient(circle,#fff6ef 0%,#ffe2d6 55%,transparent 72%)"></div>` },
  ink: { dark: false, bg: `
    <div style="position:absolute;inset:0;background:#f7ede8"></div>
    <svg style="position:absolute;inset:0" width="${W}" height="${H}" xmlns="http://www.w3.org/2000/svg">
      <filter id="w" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".0016 .004" numOctaves="4" seed="SEED"/><feDisplacementMap in="SourceGraphic" scale="520"/><feGaussianBlur stdDeviation="34"/></filter>
      <g filter="url(#w)">
        <ellipse cx="260" cy="1700" rx="520" ry="380" fill="#efb7c0"/><ellipse cx="980" cy="1250" rx="420" ry="300" fill="#f3c9cf"/>
        <ellipse cx="620" cy="2250" rx="640" ry="300" fill="#e7a8b3"/><ellipse cx="900" cy="500" rx="380" ry="220" fill="#f6dcd9"/>
      </g></svg>` },
  inkLilac: { dark: false, bg: `
    <div style="position:absolute;inset:0;background:#f3eef6"></div>
    <svg style="position:absolute;inset:0" width="${W}" height="${H}" xmlns="http://www.w3.org/2000/svg">
      <filter id="w" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".0018 .0042" numOctaves="4" seed="SEED"/><feDisplacementMap in="SourceGraphic" scale="560"/><feGaussianBlur stdDeviation="36"/></filter>
      <g filter="url(#w)">
        <ellipse cx="300" cy="1550" rx="500" ry="360" fill="#d9c6ea"/><ellipse cx="950" cy="2100" rx="460" ry="330" fill="#f0c6d4"/>
        <ellipse cx="700" cy="700" rx="420" ry="260" fill="#e8dcf1"/>
      </g></svg>` },
  night: { dark: true, bg: `
    <div style="position:absolute;inset:0;background:radial-gradient(120% 70% at 50% 100%,#3a2427 0%,#1a1213 55%,#0e0a0b 100%)"></div>
    <div style="position:absolute;left:50%;top:640px;width:300px;height:300px;margin-left:-150px;border-radius:50%;background:radial-gradient(circle at 40% 40%,#fff4ef,#f2c6cc 60%,#d99aa5);box-shadow:0 0 220px 60px #f2c6cc2e"></div>
    ${Array.from({ length: 70 }, (_, i) => { const x = (i * 137.5) % W, y = (i * 211.3) % 1500; const s = 1.5 + (i % 3); return `<div style="position:absolute;left:${x}px;top:${y}px;width:${s}px;height:${s}px;border-radius:50%;background:#fff;opacity:${0.25 + (i % 5) / 10}"></div>`; }).join("")}` },
};

function html(l1, l2, style, seed, FONTS) {
  const st = STYLES[style];
  const fg = st.dark ? "#F6ECE6" : "#2B1D1F";
  const long = (l1 + l2).length > 40;
  return `<html><head>${FONTS}<style>*{margin:0;padding:0}body{width:${W}px;height:${H}px;overflow:hidden}</style></head><body>
  <div style="position:relative;width:${W}px;height:${H}px;overflow:hidden">
    ${typeof st.bg === "function" ? st.bg(seed) : st.bg.replaceAll("SEED", String(seed))}
    ${grain}
    <div style="position:absolute;left:105px;right:105px;top:${H * 0.55}px;transform:translateY(-50%);text-align:center;color:${fg};text-shadow:0 2px 30px ${st.dark ? "#0006" : "#fff8"}">
      <div style="font-family:'Playfair Display',serif;font-weight:600;font-size:${long ? 76 : 92}px;line-height:1.15">${l1}</div>
      <div style="font-family:'Cormorant Garamond',serif;font-style:italic;font-weight:500;font-size:${long ? 92 : 108}px;line-height:1.15;margin-top:6px">${l2}</div>
    </div>
    <div style="position:absolute;left:0;right:0;top:${H * 0.91}px;text-align:center;font-family:Inter,sans-serif;font-size:26px;letter-spacing:.5em;color:${fg};opacity:.5">SHE.BECAME.HER</div>
  </div></body></html>`;
}

module.exports = { LIST, html, W, H };
