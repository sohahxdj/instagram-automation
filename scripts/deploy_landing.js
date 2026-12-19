// Rebuild sbh-kit-landing/public/m from all content/sbh-*/out media, vite build, deploy dist to Vercel (production).
// run: NODE_USE_ENV_PROXY=1 node scripts/deploy_landing.js   (api.vercel.com auth is injected by the proxy)
const fs = require('fs'), path = require('path'), crypto = require('crypto'), { execSync } = require('child_process');
const ROOT = path.join(__dirname, '..'), SITE = path.join(ROOT, 'sbh-kit-landing'), M = path.join(SITE, 'public/m');
const PROJECT = 'prj_VvSARGpr8zr8P6MI8n2bpOfyRjPs', API = 'https://api.vercel.com', H = { Authorization: 'Bearer proxy-injected' };
fs.mkdirSync(M, { recursive: true });
for (const d of fs.readdirSync(path.join(ROOT, 'content')).filter(d => d.startsWith('sbh-'))) {
  const out = path.join(ROOT, 'content', d, 'out'); if (!fs.existsSync(out)) continue;
  for (const f of fs.readdirSync(out)) {
    if (f.startsWith('_')) continue; const src = path.join(out, f);
    if (/\.png$/.test(f)) { const dst = path.join(M, f.replace(/\.png$/, '.jpg')); if (!fs.existsSync(dst)) execSync(`ffmpeg -v error -y -i "${src}" -q:v 2 "${dst}"`); }
    else if (/\.(jpg|mp4)$/.test(f) && !(/\.mp4$/.test(f) && d.startsWith('sbh-batch') && !/_music\.mp4$/.test(f))) fs.copyFileSync(src, path.join(M, f));
  }
}
execSync('npx vite build', { cwd: SITE, stdio: 'inherit' });
const walk = (d, b = '') => fs.readdirSync(d, { withFileTypes: true }).flatMap(e => e.isDirectory() ? walk(path.join(d, e.name), b + e.name + '/') : [b + e.name]);
(async () => {
  const dist = path.join(SITE, 'dist'), files = [];
  for (const rel of walk(dist)) {
    const buf = fs.readFileSync(path.join(dist, rel)), sha = crypto.createHash('sha1').update(buf).digest('hex');
    const r = await fetch(`${API}/v2/files`, { method: 'POST', headers: { ...H, 'Content-Type': 'application/octet-stream', 'x-vercel-digest': sha, 'Content-Length': String(buf.length) }, body: buf });
    if (!r.ok) throw new Error(`upload ${rel}: ${r.status} ${await r.text()}`);
    files.push({ file: rel, sha, size: buf.length });
  }
  const r = await fetch(`${API}/v13/deployments`, { method: 'POST', headers: { ...H, 'Content-Type': 'application/json' },
    body: JSON.stringify({ name: 'she-became-her-kit', project: PROJECT, target: 'production', files, projectSettings: { framework: null } }) });
  let dep = await r.json(); if (!r.ok) throw new Error(JSON.stringify(dep));
  console.log('deployment', dep.id, files.length, 'files');
  while (!['READY', 'ERROR', 'CANCELED'].includes(dep.readyState)) {
    await new Promise(s => setTimeout(s, 5000)); dep = await (await fetch(`${API}/v13/deployments/${dep.id}`, { headers: H })).json();
  }
  console.log(dep.readyState); if (dep.readyState !== 'READY') process.exit(1);
})().catch(e => { console.error(e); process.exit(1); });
