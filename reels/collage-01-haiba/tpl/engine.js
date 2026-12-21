// Cinematic collage engine: pure function of time. Units: 1080x1920 px, origin = stage centre, y down.
const $ = (t, c, p) => { const e = document.createElement(t); if (c) e.className = c; if (p) p.appendChild(e); return e; };
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, k) => a + (b - a) * k;
const eo = x => 1 - Math.pow(1 - cl(x), 4), ei = x => Math.pow(cl(x), 3), eio = x => { x = cl(x); return x < .5 ? 8 * x ** 4 : 1 - Math.pow(-2 * x + 2, 4) / 2; };
const back = x => { x = cl(x); const c = 1.9; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2; };
const settle = (t, k = 4.2) => Math.exp(-k * Math.max(0, t)); // 1 -> 0, long exponential ease-out
const stage = document.getElementById('stage'), scenes = [];
// scene: {a,b,bg,cam(t)->{x,y,s,r},build(S)}
function scene(o) {
  const el = $('div', 'scene', stage); const S = { ...o, el, layers: [], items: [] };
  if (o.bg) { S.bgEl = $('div', 'bg', el); S.bgEl.style.backgroundImage = `url(img/${o.bg}.jpg)`; }
  S.layer = z => { const l = $('div', 'lay', el); const L = { el: l, z }; S.layers.push(L); return L; };
  const reg = (L, e, fn, base) => { S.items.push({ e, fn, base }); return e; };
  // free element; fn(t)->{x,y,s,sx,sy,r,o,b}
  S.add = (L, e, base, fn) => { L.el.appendChild(e); e.classList.add('it'); return reg(L, e, fn, base); };
  S.img = (L, n, x, y, w, fn, sh) => {
    if (sh !== 0) { const [dx, dy, op] = sh || [34, 44, .5]; const s = $('img'); s.src = `img/${n}_s.png`; s.style.width = w + 'px'; S.add(L, s, { x, y, dx, dy, o: op }, fn); }
    const i = $('img'); i.src = `img/${n}.png`; i.style.width = w + 'px'; return S.add(L, i, { x, y }, fn); };
  S.svg = (L, x, y, w, h, html, fn) => { const d = $('div'); d.innerHTML = `<svg width="${w}" height="${h}" viewBox="${-w / 2} ${-h / 2} ${w} ${h}" style="overflow:visible;display:block">${html}</svg>`; return S.add(L, d, { x, y }, fn); };
  // word that arrives with blur + slide + fade
  S.word = (L, txt, x, y, size, t0, cls = '', k = {}) => { const d = $('div', 'w ' + cls); d.innerHTML = txt; d.style.fontSize = size + 'px'; d.dataset.fit = k.fit || 900;
    const { dx = 0, dy = 46, d: dur = .26, r = 0, s0 = 1, wt } = k; if (wt) d.style.fontWeight = wt;
    return S.add(L, d, { x, y, r }, t => { const p = eo((t - t0) / dur), q = cl((t - t0) / (dur * .7)); return { x: dx * (1 - p), y: dy * (1 - p), o: q, b: 16 * (1 - p), s: lerp(s0, 1, p), ...(k.fn ? k.fn(t) : {}) }; }); };
  o.build && o.build(S); scenes.push(S); return S;
}
function draw(S, t) {
  const c = { x: 0, y: 0, s: 1, r: 0, ...S.cam(t) }; S.c = c;
  if (S.bgEl) S.bgEl.style.transform = `translate(${-c.x * .08 - 210}px,${-c.y * .08 - 240}px) rotate(${c.r * .3}deg) scale(${1.24 + (c.s - 1) * .4})`;
  for (const L of S.layers) { const s = Math.max(.01, 1 + (c.s - 1) * L.z); L.el.style.transform = `rotate(${c.r}deg) scale(${s}) translate(${-c.x * L.z}px,${-c.y * L.z}px)`; }
  for (const i of S.items) { const b = i.base, v = i.fn ? i.fn(t) : {}; const o = (v.o ?? 1) * (b.o ?? 1); const st = i.e.style;
    if (o <= .004) { st.visibility = 'hidden'; continue; } st.visibility = 'visible'; st.opacity = o;
    const s = (v.s ?? 1) * (b.s ?? 1); st.transform = `translate(${b.x + (v.x || 0) + (b.dx || 0) * s}px,${b.y + (v.y || 0) + (b.dy || 0) * s}px) translate(-50%,-50%) rotate(${(b.r || 0) + (v.r || 0)}deg) scale(${s * (v.sx ?? 1)},${s * (v.sy ?? 1)})`;
    const bl = (v.b || 0) + (b.b || 0); st.filter = bl > .4 ? `blur(${bl.toFixed(1)}px)` : ''; }
  const f = S.fx ? S.fx(t) : {}; let b = f.b || 0;
  if (S.pulseOut !== 0) b = Math.max(b, 12 * ei((t - (S.b - .1)) / .1)); if (S.pulseIn !== 0) b = Math.max(b, 12 * (1 - cl((t - S.a) / .12)));
  S.el.style.filter = b > .4 ? `blur(${b.toFixed(1)}px)` : ''; S.el.style.opacity = f.o ?? 1; S.el.style.clipPath = f.clip || '';
  S.update && S.update(t);
}
// liquid iris: wobbly polygon + glowing blurred rim
function iris(t, t0, d, cx = 540, cy = 960) { const p = cl((t - t0) / d); if (p >= 1) return {}; const R = 1300 * p ** 1.6; const pts = [];
  for (let i = 0; i < 90; i++) { const a = i / 90 * 6.2832, r = R * (1 + .07 * Math.sin(a * 5 + p * 9) + .045 * Math.sin(a * 9 - p * 14)); pts.push(`${(cx + r * Math.cos(a)).toFixed(1)}px ${(cy + r * Math.sin(a)).toFixed(1)}px`); }
  return { clip: `polygon(${pts})`, R, p }; }
const rim = document.getElementById('rim');
function render(t) {
  let irisP = null;
  for (const S of scenes) { const on = t >= S.a && t < S.b; S.el.style.display = on ? 'block' : 'none'; if (on) { draw(S, t); if (S.iris) { const q = iris(t, S.a, S.iris); if (q.R) irisP = q; } } }
  if (irisP) { rim.style.display = 'block'; rim.style.width = rim.style.height = irisP.R * 2 + 'px'; rim.style.opacity = 1 - irisP.p ** 3; } else rim.style.display = 'none';
  const f = Math.round(t * 30); document.getElementById('grain').style.backgroundPosition = `${(f * 191) % 512}px ${(f * 307) % 512}px`;
}
// px travelled on screen in dt -> number of motion-blur sub-frames
function motion(t, dt) { let m = 0; for (const S of scenes) if (t >= S.a && t < S.b) { const g = u => { const c = { x: 0, y: 0, s: 1, r: 0, ...S.cam(u) }; const r = c.r * Math.PI / 180, X = 500, Y = 850; const f = (x, y) => [c.s * (x * Math.cos(r) - y * Math.sin(r)) - c.x * c.s, c.s * (x * Math.sin(r) + y * Math.cos(r)) - c.y * c.s]; return [...f(X, Y), ...f(-X, -Y)]; };
    const A = g(t), B = g(t + dt); m = Math.max(m, Math.hypot(A[0] - B[0], A[1] - B[1]), Math.hypot(A[2] - B[2], A[3] - B[3]), (S.mv ? S.mv(t) : 0) * dt); } return m; }
// deco helpers
const spikes = (n, R, w, cA, cB) => Array.from({ length: n }, (_, i) => `<path transform="rotate(${i * 360 / n})" d="M0 0 L${-w} ${-R * .22} L0 ${-R} Z" fill="${cA}"/><path transform="rotate(${i * 360 / n})" d="M0 0 L${w} ${-R * .22} L0 ${-R} Z" fill="${cB}"/>`).join('');
const petals = (n, R, w, c) => Array.from({ length: n }, (_, i) => `<path transform="rotate(${i * 360 / n})" d="M0 0 C ${-w * .3} ${-R * .35}, ${-w} ${-R * .95}, 0 ${-R} C ${w} ${-R * .95}, ${w * .3} ${-R * .35}, 0 0Z" fill="${c}"/>`).join('');
const poly = (n, R, st) => `<polygon points="${Array.from({ length: n }, (_, i) => [R * Math.sin(i * 2 * Math.PI / n), -R * Math.cos(i * 2 * Math.PI / n)].map(v => v.toFixed(1)).join()).join(' ')}" ${st}/>`;
const arrows = c => [0, 34, 68].map(x => `<path d="M${x} -14 L${x + 26} 0 L${x} 14Z" fill="${c}"/>`).join('');
const zig = (n, c) => `<path d="M0 0 ${Array.from({ length: n }, (_, i) => `l22 ${i % 2 ? 34 : -34}`).join(' ')}" fill="none" stroke="${c}" stroke-width="7" stroke-linejoin="miter"/>`;
const stripes = (r, c) => `<clipPath id="sc${r}"><circle r="${r}"/></clipPath><g clip-path="url(#sc${r})">${Array.from({ length: Math.ceil(r / 7) }, (_, i) => `<rect x="${-r + i * 14}" y="${-r}" width="5" height="${2 * r}" fill="${c}"/>`).join('')}</g>`;
// shrink any word wider than its safe width (call once fonts are ready)
function fitWords() { document.querySelectorAll('.w[data-fit]').forEach(d => { const w = d.offsetWidth; if (w > +d.dataset.fit) d.style.fontSize = parseFloat(d.style.fontSize) * d.dataset.fit / w + 'px'; }); }
