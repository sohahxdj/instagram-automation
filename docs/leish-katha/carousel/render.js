// node render.js [deck]  -> gottman: slides/NN.png, others: <deck>/NN.png (1080×1350, Instagram carousel 4:5)
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const deck = process.argv[2] || 'gottman';
(async () => {
  const out = path.join(__dirname, deck === 'gottman' ? 'slides' : deck); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  p.on('pageerror', e => console.error('ERR', e.message));
  await p.goto('file://' + path.join(__dirname, 'carousel.html') + '?d=' + deck); await p.evaluate(() => document.fonts.ready);
  const n = await p.evaluate(() => window.draw(0));
  for (let i = 0; i < n; i++) { await p.evaluate(i => window.draw(i), i); await p.waitForTimeout(150);
    await (await p.$('#s')).screenshot({ path: path.join(out, `${String(i + 1).padStart(2, '0')}.png`) }); }
  console.log(n, 'slides ->', out); await b.close();
})();
