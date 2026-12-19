// node renderp.js url outdir start end  (frames [start,end) ; end=-1 => all)
const { chromium } = require('playwright'); const path=require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 540, height: 960 }, deviceScaleFactor: 2 });
  await p.goto(process.argv[2]); await p.waitForTimeout(1200); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(800);
  const total = await p.evaluate(() => TOTAL); const fps = 30, n = Math.ceil(total * fps);
  const s=+process.argv[4], e=(+process.argv[5]<0?n:Math.min(n,+process.argv[5]));
  for (let i = s; i < e; i++) { await p.evaluate(t => render(t), i / fps);
    await p.screenshot({ path: path.join(process.argv[3], String(i).padStart(5,'0') + '.png'), type: 'png', omitBackground: true }); }
  console.log('frames', n); await b.close(); })();
