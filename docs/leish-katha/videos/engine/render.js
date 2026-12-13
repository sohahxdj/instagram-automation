#!/usr/bin/env node
// Renders a «ليش كذا؟» video from scripts.json.
// usage:
//   node render.js v1                       -> silent preview with estimated timing
//   node render.js v1 --voice ../voices     -> uses v1_01.mp3, v1_02.mp3 … (or v1.mp3 split on pauses) and muxes the voice
//   node render.js v1 --stills              -> one PNG per segment, to check the design quickly
//   options: --out file.mp4  --fps 30  --music bg.mp3 (optional, mixed quietly under the voice)
const { chromium } = require('playwright');
const { spawn, execFileSync } = require('child_process');
const fs = require('fs'), path = require('path');

const args = process.argv.slice(2);
const id = args[0];
const opt = k => { const i = args.indexOf('--' + k); return i >= 0 ? (args[i + 1] && !args[i + 1].startsWith('--') ? args[i + 1] : true) : null; };
const fps = +(opt('fps') || 30);
const here = __dirname;
const data = JSON.parse(fs.readFileSync(path.join(here, '..', 'scripts.json'), 'utf8'));
const video = data.videos.find(v => v.id === id);
if (!video) { console.error('unknown video id', id); process.exit(1); }
const out = opt('out') || path.join(here, '..', 'out', `${id}${opt('voice') ? '' : '-preview'}.mp4`);
fs.mkdirSync(path.dirname(out), { recursive: true });

const dur = f => parseFloat(execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).toString());
const GAP = 0.35, TAIL = 1.2;

// ---- timing ----
let voiceFiles = null;
const vdir = opt('voice');
if (vdir && vdir !== true) {
  const per = video.segments.map((_, i) => ['mp3', 'wav', 'm4a'].map(e => path.join(vdir, `${id}_${String(i + 1).padStart(2, '0')}.${e}`)).find(fs.existsSync));
  if (per.every(Boolean)) voiceFiles = per;
  else {
    const one = ['mp3', 'wav', 'm4a'].map(e => path.join(vdir, `${id}.${e}`)).find(fs.existsSync);
    if (!one) { console.error('voice files not found in', vdir); process.exit(1); }
    // split one file on pauses ≥0.45s into exactly N parts
    const tmp = path.join(path.dirname(out), `.${id}_split`); fs.mkdirSync(tmp, { recursive: true });
    const err = require('child_process').spawnSync('ffmpeg', ['-i', one, '-af', 'silencedetect=n=-38dB:d=0.2', '-f', 'null', '-']).stderr.toString();
    const sil = [...err.matchAll(/silence_start: ([\d.]+)[\s\S]*?silence_end: ([\d.]+) \| silence_duration: ([\d.]+)/g)].map(m => ({ s: +m[1], e: +m[2], d: +m[3] }));
    const N = video.segments.length, total = dur(one);
    // pick the N-1 pauses that best match where each line should end (by text length), favouring longer pauses
    const c = sil.filter(x => x.s > 0.2 && x.e < total - 0.2), M = c.length;
    if (M < N - 1) { console.error(`found ${M + 1} parts but script has ${N} lines; record with clearer pauses or one file per line`); process.exit(1); }
    // compare in voiced time (pauses removed) so long "…" pauses don't skew the targets
    const L = video.segments.map(x => (x.tts || x.text).replace(/[\s…،.؟?!]/g, '').length), sum = L.reduce((a, b) => a + b, 0);
    const V = t => t - sil.reduce((acc, x) => acc + Math.max(0, Math.min(t, x.e) - x.s), 0), VT = V(total);
    let cum = 0; const B = L.slice(0, -1).map(l => (cum += l, VT * cum / sum));
    const mid = j => (c[j].s + c[j].e) / 2, E = L.map(l => VT * l / sum), Vm = c.map((_, j) => V(mid(j)));
    // each line's voiced length should match its text length; long pauses are preferred as cut points
    const seg = (k, a, b) => ((b - a) - E[k]) ** 2 / Math.max(E[k], 1);
    const dp = [], bk = [];
    for (let k = 0; k < N - 1; k++) { dp.push([]); bk.push([]); for (let j = 0; j < M; j++) {
      const own = 0.15 * (Vm[j] - B[k]) ** 2 - 1.5 * c[j].d;
      if (k === 0) { dp[k][j] = seg(0, 0, Vm[j]) + own; continue; }
      let best = Infinity, bi = -1; for (let i = 0; i < j; i++) { const v = dp[k - 1][i] + seg(k, Vm[i], Vm[j]); if (v < best) { best = v; bi = i; } }
      dp[k][j] = best + own; bk[k][j] = bi; } }
    let j = 0, bestEnd = Infinity; for (let x = 0; x < M; x++) { const v = dp[N - 2][x] + seg(N - 1, Vm[x], VT); if (v < bestEnd) { bestEnd = v; j = x; } }
    const pick = []; for (let k = N - 2; k >= 0; k--) { pick.unshift(j); j = bk[k][j]; }
    const cuts = pick.map(i => c[i]);
    console.log('line cuts at', cuts.map(x => ((x.s + x.e) / 2).toFixed(2)).join(' '));
    const bounds = [0, ...cuts.map(c => (c.s + c.e) / 2), total];
    voiceFiles = [];
    for (let i = 0; i < N; i++) {
      const f = path.join(tmp, `${i + 1}.wav`);
      execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', one, '-ss', '' + bounds[i], '-to', '' + bounds[i + 1], '-af', 'silenceremove=start_periods=1:start_threshold=-40dB,areverse,silenceremove=start_periods=1:start_threshold=-40dB,areverse', f]);
      voiceFiles.push(f);
    }
  }
}
let t = 0;
const segments = video.segments.map((s, i) => {
  const words = s.text.split(/\s+/).length;
  const speech = voiceFiles ? dur(voiceFiles[i]) : Math.max(1.6, words * 0.42 + 0.3);
  const len = speech + (i === video.segments.length - 1 ? TAIL : GAP);
  const seg = { ...s, start: t, end: t + len, speech };
  t += len; return seg;
});
const total = t;
console.log(`${id}: ${segments.length} segments, ${total.toFixed(1)}s${voiceFiles ? ' (voice timing)' : ' (estimated timing)'}`);

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.join(here, 'player.html'));
  await p.evaluate(() => document.fonts.ready);
  await p.evaluate(tl => window.setup(tl), { segments, total, cta: data.cta, handle: data.handle });
  const stage = await p.$('#stage');

  if (opt('trans')) { // frames inside each transition, for checking camera moves
    const dir = path.join(path.dirname(out), `${id}-trans`); fs.mkdirSync(dir, { recursive: true });
    for (let i = 1; i < segments.length; i++) for (const d of [0.15, 0.35, 0.5, 0.7]) {
      await p.evaluate(T => window.seek(T), segments[i].start + d);
      await stage.screenshot({ path: path.join(dir, `${String(i + 1).padStart(2, '0')}-${d}.jpg`), type: 'jpeg', quality: 70 });
    }
    console.log('trans ->', dir); await b.close(); return;
  }
  if (opt('stills')) {
    const dir = path.join(path.dirname(out), `${id}-stills`); fs.mkdirSync(dir, { recursive: true });
    for (let i = 0; i < segments.length; i++) {
      const s = segments[i];
      await p.evaluate(T => window.seek(T), s.start + (s.end - s.start) * 0.8);
      await stage.screenshot({ path: path.join(dir, `${String(i + 1).padStart(2, '0')}.jpg`), type: 'jpeg', quality: 80 });
    }
    console.log('stills ->', dir); await b.close(); return;
  }

  const silent = out.replace(/\.mp4$/, '.silent.mp4');
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', '' + fps, '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'medium', '-crf', '20', silent], { stdio: ['pipe', 'inherit', 'inherit'] });
  const N = Math.ceil(total * fps); const t0 = Date.now();
  for (let f = 0; f < N; f++) {
    await p.evaluate(T => window.seek(T), f / fps);
    const buf = await stage.screenshot({ type: 'jpeg', quality: 88 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (f % 150 === 0) process.stdout.write(`\r  frame ${f}/${N}  ${((Date.now() - t0) / 1000).toFixed(0)}s`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close();
  console.log(`\r  frames done in ${((Date.now() - t0) / 1000).toFixed(0)}s`);

  if (!voiceFiles) { fs.renameSync(silent, out); console.log('->', out); return; }
  // ---- audio: place each line at its segment start ----
  const inputs = [], filters = [];
  voiceFiles.forEach((f, i) => { inputs.push('-i', f); filters.push(`[${i + 1}:a]adelay=${Math.round(segments[i].start * 1000)}|${Math.round(segments[i].start * 1000)},aformat=channel_layouts=stereo[a${i}]`); });
  let mix = voiceFiles.map((_, i) => `[a${i}]`).join('') + `amix=inputs=${voiceFiles.length}:normalize=0[voice]`;
  const music = opt('music');
  if (music && music !== true) { inputs.push('-stream_loop', '-1', '-i', music); filters.push(`[${voiceFiles.length + 1}:a]volume=0.12,atrim=0:${total}[bg]`); mix += `;[voice][bg]amix=inputs=2:normalize=0[aout]`; } else mix += ';[voice]anull[aout]';
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', silent, ...inputs, '-filter_complex', filters.join(';') + ';' + mix, '-map', '0:v', '-map', '[aout]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', '' + total, out]);
  fs.unlinkSync(silent);
  console.log('->', out);
})();
