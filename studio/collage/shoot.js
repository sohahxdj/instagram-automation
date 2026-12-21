// node shoot.js url outdir k n   -> renders frames i%n==k with adaptive sub-frames (real motion blur); names 00012_3.jpg
const { chromium } = require('playwright'); const path = require('path');
(async () => { const [, , url, out, k, n, from = 0, to = 1e9] = process.argv; const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto(url); await p.waitForTimeout(1500); await p.evaluate(() => document.fonts.ready); const T = await p.evaluate(() => TOTAL), F = Math.ceil(T * 30); let c = 0;
  for (let i = +from; i < Math.min(F, +to); i++) { if (i % n != k) continue; const t = i / 30, sh = .6 / 30; const m = await p.evaluate(([t, d]) => motion(t, d), [t, sh]); const N = Math.max(1, Math.min(12, Math.ceil(m / 9)));
    for (let j = 0; j < N; j++) { await p.evaluate(t => render(t), t + sh * j / N); await p.screenshot({ path: path.join(out, `${String(i).padStart(5, '0')}_${String(j).padStart(2, '0')}.jpg`), type: 'jpeg', quality: 96 }); c++; } }
  console.log('done', k, c); await b.close(); })();
