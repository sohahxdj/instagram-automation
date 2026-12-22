// Dramatic 1080x1920 cover per voice-over reel (key text inside the centre 1080x1350 grid crop). usage: node cover.js <videoDir>...
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path'); const { execFileSync } = require('child_process');
const COV = {
 sv02:["HE TEXTS|JUST [ENOUGH]","to keep you hooked","PSYCHOLOGY"], sv03:["\"HEY|[STRANGER]\"","what your first reply decides","HE CAME BACK"],
 sv04:["CALM WOMEN|[WIN]","every argument. here's why","SCIENCE"], sv05:["STOP|[EXPLAINING]","yourself to him","READ THIS"],
 sv06:["THE [90]|SECOND RULE","before you text him back","NEUROSCIENCE"], sv07:["\"WYD\" AT|[11PM]","is not interest","WAKE UP CALL"],
 sv08:["\"YOU'RE|[OVERREACTING]\"","how to answer a gaslighter","RED FLAG"], sv09:["[MIRROR]|HIS ENERGY","the reciprocity rule","PSYCHOLOGY"],
 sv10:["MIXED SIGNALS|ARE AN [ANSWER]","stop decoding him","HARD TRUTH"], sv11:["THE LAST|TEXT [EVER]","you'll need to send him","CLOSURE"]};
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const dir of process.argv.slice(2)) {
    const D = path.resolve(dir), id = path.basename(D), [h, sub, tag] = COV[id] || JSON.parse(fs.readFileSync(D + '/video.json')).cover; const T = JSON.parse(fs.readFileSync(D + '/timing.json'));
    const PICK = {sv02:'mk39789',sv03:'mk43570',sv04:'mk43884',sv05:'mk25145',sv06:'mk52039',sv07:'mk44785',sv08:'mk24380',sv09:'mk32623',sv10:'mk37021',sv11:'mk1116'};
    const clip = path.join(__dirname, '../../sbh-reels/clips', (PICK[id] || 'mk52039') + '.mp4'), bgjpg = D + '/_cover_bg.jpg';
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-ss', '2', '-i', clip, '-frames:v', '1', '-vf', 'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,hue=s=0,eq=contrast=1.35:brightness=-0.02,colorbalance=rs=0.08:bs=0.03', '-q:v', '2', bgjpg]);
    const bg = 'data:image/jpeg;base64,' + fs.readFileSync(bgjpg).toString('base64');
    const lines = h.split('|').map(l => l.replace(/\[(.*?)\]/g, '<em>$1</em>')); const long = Math.max(...h.split('|').map(l => l.replace(/[\[\]]/g, '').length));
    const fs_ = Math.min(230, Math.floor(1700 / Math.max(6, long)));
    await p.setContent(`<html><head><link href="https://fonts.googleapis.com/css2?family=Anton&family=Playfair+Display:ital,wght@1,700&family=Inter:wght@700;800&display=swap" rel="stylesheet"><style>
*{margin:0;padding:0}body{width:1080px;height:1920px;overflow:hidden;background:#000;position:relative}.bg{position:absolute;inset:0;background:url(${bg}) center/cover;filter:brightness(1.05)}
.g{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 48%,rgba(0,0,0,.25),rgba(0,0,0,.7) 80%),linear-gradient(rgba(255,45,85,.12),rgba(0,0,0,.15))}
.n{position:absolute;inset:0;opacity:.22;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='200'%3E%3Cfilter id='f'%3E%3CfeTurbulence baseFrequency='.9'/%3E%3C/filter%3E%3Crect width='200' height='200' filter='url(%23f)'/%3E%3C/svg%3E")}
.tag{position:absolute;top:470px;left:50%;transform:translateX(-50%) rotate(-3deg);background:#ff2d55;color:#fff;font:800 38px Inter;letter-spacing:9px;padding:14px 34px}
.h{position:absolute;top:580px;left:40px;right:40px;text-align:center;font-family:Anton;font-size:${fs_}px;line-height:.98;color:#fff;text-transform:uppercase;text-shadow:0 10px 0 rgba(0,0,0,.5),0 0 60px rgba(0,0,0,.8)}
.h em{font-style:normal;color:#ff2d55}
.s{position:absolute;top:${580 + lines.length * fs_ * 0.98 + 50}px;width:100%;text-align:center;font:italic 700 66px 'Playfair Display';color:#fff;text-shadow:0 4px 30px #000}
.bar{position:absolute;left:0;right:0;top:${580 + lines.length * fs_ * 0.98 + 18}px;margin:0 auto;width:180px;height:10px;background:#ff2d55}
.hd{position:absolute;bottom:300px;width:100%;text-align:center;font:800 30px Inter;letter-spacing:4px;color:rgba(255,255,255,.8)}
</style></head><body><div class="bg"></div><div class="g"></div><div class="n"></div><div class="tag">${tag}</div><div class="h">${lines.join('<br>')}</div><div class="bar"></div><div class="s">${sub}</div><div class="hd">@SHE.BECAME_HER</div></body></html>`, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: `${D}/${id}_cover.jpg`, type: 'jpeg', quality: 90 }); fs.unlinkSync(bgjpg); console.log('cover', id);
  }
  await b.close();
})();
