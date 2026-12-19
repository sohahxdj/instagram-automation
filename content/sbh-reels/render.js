// Footage reels in the "aspirational quote" format:
// dark graded stock footage, small centered serif statement, top-right handle + music credit,
// end card with IG logo + handle. Footage: Pexels (free licence). Music: Kevin MacLeod CC BY 4.0.
// usage: node render.js specs.json   (spec: {id,text,sub,clips:[{file,ss}],music,credit,dur})
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs'), path = require('path');
const ROOT = __dirname, MUSIC = path.join(ROOT, '../music');
const HANDLE = '@SHE.BECAME_HER', W = 1080, H = 1920, END = 2.8;

const FONTS = `<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,400;8..60,500&family=Oswald:wght@500;600&display=swap" rel="stylesheet">`;
const IG = (stroke) => `<svg viewBox="0 0 100 100" width="100%" height="100%"><defs><linearGradient id="g" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#feda75"/><stop offset=".3" stop-color="#fa7e1e"/><stop offset=".55" stop-color="#d62976"/><stop offset=".8" stop-color="#962fbf"/><stop offset="1" stop-color="#4f5bd5"/></linearGradient></defs>
<rect x="8" y="8" width="84" height="84" rx="24" fill="none" stroke="${stroke}" stroke-width="8"/><circle cx="50" cy="50" r="19" fill="none" stroke="${stroke}" stroke-width="8"/><circle cx="73" cy="27" r="5.5" fill="${stroke}"/></svg>`;
const esc = s => s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
const base = `*{margin:0;padding:0;box-sizing:border-box}html,body{width:${W}px;height:${H}px;background:transparent}`;

function overlayHTML(s) {
  return `<!doctype html><html><head>${FONTS}<style>${base}
  .top{position:absolute;right:76px;top:452px;text-align:right;color:#fff}
  .ig{width:62px;height:62px;margin-left:auto;margin-bottom:22px}
  .h{font-family:Oswald;font-weight:600;font-size:34px;letter-spacing:.5px;line-height:1}
  .c{font-family:'Source Serif 4';font-size:27px;opacity:.82;margin-top:10px}
  .t{position:absolute;left:0;right:0;top:${s.top||760}px;display:flex;justify-content:center}
  .t p{width:${s.width||640}px;text-align:center;color:#fff;font-family:'Source Serif 4';font-weight:500;font-size:${s.size||56}px;line-height:1.24;text-shadow:0 2px 14px rgba(0,0,0,.45)}
  .t p.sub{margin-top:46px;font-size:${Math.round((s.size||56)*.82)}px;opacity:.95}
  .wm{position:absolute;left:0;right:0;top:1440px;text-align:center;color:#fff;opacity:.55;font-family:'Source Serif 4';font-size:20px;letter-spacing:5px}
  </style></head><body>
  <div class="top"><div class="ig">${IG('#fff')}</div><div class="h">${HANDLE}</div><div class="c">${esc(s.credit)}</div></div>
  <div class="t"><div><p>${esc(s.text).replace(/\n/g,'<br>')}</p>${s.sub?`<p class="sub">${esc(s.sub).replace(/\n/g,'<br>')}</p>`:''}</div></div>
  <div class="wm">SHE.BECAME_HER</div></body></html>`;
}
function endHTML(color) {
  return `<!doctype html><html><head>${FONTS}<style>${base}
  .e{position:absolute;left:0;right:0;top:800px;display:flex;flex-direction:column;align-items:center;color:#fff}
  .ig{width:178px;height:178px}.h{font-family:Oswald;font-weight:600;font-size:52px;margin-top:34px;letter-spacing:.5px}
  </style></head><body><div class="e"><div class="ig">${IG(color?'url(#g)':'#fff')}</div><div class="h">${HANDLE}</div></div></body></html>`;
}
async function shot(page, html, out) {
  await page.setContent(html, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.screenshot({ path: out, omitBackground: true });
}
const dur = f => parseFloat(execFileSync('ffprobe',['-v','error','-show_entries','format=duration','-of','csv=p=0',f]).toString());

async function main() {
  const specs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const br = await chromium.launch(); const page = await br.newPage({ viewport: { width: W, height: H } });
  const ov = path.join(ROOT,'overlays');
  await shot(page, endHTML(false), path.join(ov,'end_white.png'));
  await shot(page, endHTML(true), path.join(ov,'end_color.png'));
  for (const s of specs) {
    const ovp = path.join(ov, s.id + '.png'); await shot(page, overlayHTML(s), ovp);
    const D = s.dur, body = D - END + 0.4;                 // footage runs under end card too
    const seg = (D) / s.clips.length;
    const args = ['-y']; let fc = '';
    s.clips.forEach((c, i) => {
      args.push('-ss', String(c.ss||0), '-t', String(seg+0.05), '-i', path.join(ROOT,'clips',c.file));
      fc += `[${i}:v]scale=${W}:${H}:force_original_aspect_ratio=increase,crop=${W}:${H},fps=30,setsar=1,trim=duration=${seg.toFixed(3)},setpts=PTS-STARTPTS[v${i}];`;
    });
    const n = s.clips.length;
    args.push('-loop','1','-t',String(D),'-i',ovp, '-loop','1','-t',String(D),'-i',path.join(ov,'end_white.png'),
              '-loop','1','-t',String(D),'-i',path.join(ov,'end_color.png'), '-i', path.join(MUSIC, s.music + '.mp3'));
    const st = (D-END).toFixed(2);
    fc += s.clips.map((_,i)=>`[v${i}]`).join('') + `concat=n=${n}:v=1:a=0,` +
      `eq=brightness=-0.07:contrast=1.05:saturation=0.78,vignette=PI/4.2,` +
      `drawbox=x=0:y=0:w=iw:h=ih:color=black@0.28:t=fill,format=yuva420p[bg];` +
      `[bg][${n}:v]overlay=0:0[a1];` +
      `color=c=black:s=${W}x${H}:d=${D},format=yuva420p,colorchannelmixer=aa=0.72,fade=t=in:st=${st}:d=0.6:alpha=1[dim];` +
      `[a1][dim]overlay=0:0[a2];` +
      `[${n+1}:v]format=rgba,fade=t=in:st=${(+st+0.35).toFixed(2)}:d=0.35:alpha=1[ew];[a2][ew]overlay=0:0[a3];` +
      `[${n+2}:v]format=rgba,fade=t=in:st=${(+st+1.05).toFixed(2)}:d=0.45:alpha=1[ec];[a3][ec]overlay=0:0,format=yuv420p[v];` +
      `[${n+3}:a]atrim=start=${s.mss||0},asetpts=PTS-STARTPTS,afade=t=in:d=0.4,afade=t=out:st=${(D-1.2).toFixed(2)}:d=1.2,loudnorm=I=-16:TP=-1.5[a]`;
    const out = path.join(ROOT,'out', s.id + '.mp4');
    args.push('-filter_complex', fc, '-map','[v]','-map','[a]','-t',String(D),
      '-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ar','44100','-movflags','+faststart', out);
    execFileSync('ffmpeg', args, { stdio: ['ignore','ignore','inherit'] });
    console.log('ok', out, dur(out).toFixed(2)+'s');
  }
  await br.close();
}
main().catch(e => { console.error(e); process.exit(1); });
