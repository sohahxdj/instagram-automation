// node covers.js -> covers/v1.png … (1080×1920 reel covers; the 3:4 grid crop keeps the middle 1080×1440)
const { chromium } = require('playwright'); const path = require('path');
const C = {
  v1: { scene: 'officeDays2', cam: [565, 730, 1.75], lines: ['ليش تعجبه زميلته…', 'حتى لو انتي أحلى؟'], mark: 'arrow(400,440,735,585)' },
  v2: { scene: 'doorway', p: 0, cam: [545, 760, 1.5], lines: ['ليش عينه تروح', 'لغيرك؟'], mark: 'arrow(420,420,770,690)' },
  v3: { scene: 'dinner', cam: [740, 740, 2.0], lines: ['خفّة دمك…', 'ما تفرق معه أبدًا'], mark: 'ring(880,690,88)' },
  v4: { scene: 'confess', t: 3, cam: [540, 740, 1.9], lines: ['مين يقول «أحبك»', 'أول؟ 😳'], mark: 'ring(750,712,86)' },
  v5: { scene: 'giveAll2', p: 1, cam: [600, 790, 1.9], lines: ['تبينه يتعلق فيك؟', 'وقفي تسوين له كل شي'], fs2: 88, mark: 'ring(540,760,88)' },
  v6: { scene: 'qDeep', t: 3, cam: [540, 740, 1.9], lines: ['٣٦ سؤال…', 'تقرّب أي اثنين'], mark: 'arrow(330,500,480,700)' },
};
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', e => console.error('ERR', e.message));
  await p.goto('file://' + path.join(__dirname, 'covers.html')); await p.evaluate(() => document.fonts.ready);
  const only = process.argv[2];
  for (const [id, o] of Object.entries(C)) { if (only && only !== id) continue;
    await p.evaluate(([o, mark]) => { o.mark = mark ? eval(mark) : ''; window.cover(o); }, [o, o.mark]);
    await p.waitForTimeout(100); await p.screenshot({ path: path.join(__dirname, id + '.png') }); }
  console.log('done'); await b.close();
})();
