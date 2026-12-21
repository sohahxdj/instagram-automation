// Cinematic collage engine: pure function of time. Units: 1080x1920 px, origin = stage centre, y down.
const $ = (t, c, p) => { const e = document.createElement(t); if (c) e.className = c; if (p) p.appendChild(e); return e; };
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, k) => a + (b - a) * k;
const eo = x => 1 - Math.pow(1 - cl(x), 4), ei = x => Math.pow(cl(x), 3), eio = x => { x = cl(x); return x < .5 ? 8 * x ** 4 : 1 - Math.pow(-2 * x + 2, 4) / 2; };
const back = x => { x = cl(x); const c = 1.9; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2; };
const settle = (t, k = 4.2) => Math.exp(-k * Math.max(0, t)); // 1 -> 0, long exponential ease-out
const stage = document.getElementById('stage'), scenes = [];
// scene: {a,b,bg,cam(t)->{x,y,s,r},build(S)}
function scene(o) {
  const el = $('div', 'scene', stage); const S = { ...o, el, layers: [], items: [], hooks: [] };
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
  S.update && S.update(t); S.hooks.forEach(h => h(t));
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
const shardsBurst = (S, L, x, y, t0, n = 14, col = i => i % 4 ? ['#e9e9ea', '#9a9a9d', '#55555a'][i % 3] : '#a10a1a') => { for (let i = 0; i < n; i++) { const a = i / n * 6.283 + .3 * (i % 3), v = 700 + (i * 137) % 700, z = 40 + (i * 53) % 90; S.svg(L, x, y, 10, 10, `<path d="M0 ${-z} L${z * .5} ${z * .3} L${-z * .35} ${z * .6}Z" fill="${col(i)}"/>`, t => { const u = t - t0; return { o: u > 0 && u < 1.6 ? 1 : 0, x: Math.cos(a) * v * eo(u / 1.1) * .9, y: Math.sin(a) * v * eo(u / 1.1) * .9 + 500 * u * u, r: 260 * u * (i % 2 ? 1 : -1), s: 1.1 }; }); } };
const cracks = (R, c = '#111') => Array.from({ length: 11 }, (_, i) => { const a = i * .571 + (i % 2) * .16; let x = 0, y = 0, d = 'M0 0'; for (let k = 1; k <= 4; k++) { const q = a + (k % 2 ? .16 : -.13) * ((i % 3) - 1 || 1); x = Math.cos(q) * R * k / 4; y = Math.sin(q) * R * 1.5 * k / 4; d += `L${x.toFixed(0)} ${y.toFixed(0)}`; } return `<path d="${d}" stroke="${c}" stroke-width="${5 - (i % 3)}" fill="none"/>`; }).join('') + `<path d="M-40 -60 L30 -80 L70 -10 L40 60 L-50 50Z" fill="none" stroke="${c}" stroke-width="3"/>`;
const scribble = (w, h, c, sw = 10) => `<path class="ds" pathLength="1" d="M${w * .52} ${-h * .1} C${w * .55} ${-h * .62} ${-w * .5} ${-h * .66} ${-w * .53} 0 C${-w * .55} ${h * .6} ${w * .5} ${h * .62} ${w * .54} ${-h * .04} C${w * .5} ${-h * .5} ${-w * .2} ${-h * .58} ${-w * .46} ${-h * .3}" fill="none" stroke="${c}" stroke-width="${sw}" stroke-linecap="round" stroke-dasharray="1"/>`;
// hand-drawn circle that draws itself at t0
const circ = (S, L, x, y, w, h, t0, c = '#ff2433', t1 = 1e9, sw = 11) => { const e = S.svg(L, x, y, 10, 10, scribble(w, h, c, sw), t => ({ o: t > t0 && t < t1 ? 1 : 0, r: 1.5 * Math.sin(t * 5) })); const p = e.querySelector('.ds'); S.hooks.push(t => p.style.strokeDashoffset = 1 - eio((t - t0) / .42)); return e; };
const product = (S, L, x, y, w, t0) => { const sh = $('div'); sh.style.cssText = `width:${w * .88}px;height:${w * .14}px;border-radius:50%;background:rgba(0,0,0,.5);filter:blur(34px)`; S.add(L, sh, { x: x + 10, y: y + w * .41 }, t => ({ o: cl((t - t0) / .3) })); const p = $('img'); p.src = 'img/product.png'; p.style.width = w + 'px'; return S.add(L, p, { x, y }, t => ({ s: .7 + .3 * back((t - t0) / .55), o: cl((t - t0) / .12), r: 1.3 * Math.sin(t * 1.8), y: 9 * Math.sin(t * 1.9) })); };
const tagBox = (S, L, tx, x, y, size, t0, bg = '#8f0716', fg = '#fff', r = -2, t1 = 1e9) => { const d = $('div', 'w'); d.innerHTML = tx; d.style.cssText = `font-size:${size}px;background:${bg};color:${fg};padding:4px ${size * .5}px ${size * .16}px`; return S.add(L, d, { x, y, r }, t => ({ s: back((t - t0) / .3), o: cl((t - t0) / .06) * (1 - cl((t - t1) / .1)) })); };
const smoke = (S, L, w = 1800) => { const s = $('img'); s.src = 'img/smoke.png'; s.style.width = w + 'px'; S.add(L, s, { x: 0, y: 0 }, t => ({ r: 4 * t, x: 40 * Math.sin(t) })); };
const swing = (t, a, f, p = 0) => a * Math.sin(t * f + p);
const start = () => document.fonts.load('700 100px M', 'سيكولوجية').then(() => { fitWords(); render(0); });
// chat bubble cut-out; fn overrides transform
const bub = (S, L, tx, x, y, size, t0, o = {}) => { const d = $('div'); const red = o.red; d.innerHTML = `<div style="position:relative;font-family:M;font-weight:700;direction:rtl;white-space:nowrap;font-size:${size}px;line-height:1.25;padding:${size * .28}px ${size * .55}px ${size * .4}px;border-radius:${size * .5}px;border-bottom-${o.left ? 'left' : 'right'}-radius:${size * .08}px;background:${red ? '#b30b1d' : '#fff'};color:${red ? '#fff' : '#19191c'};box-shadow:14px 22px 34px rgba(0,0,0,.42)">${tx}</div>`; return S.add(L, d, { x, y, r: o.r || 0 }, t => ({ s: back((t - t0) / .32), o: cl((t - t0) / .06), ...(o.fn ? o.fn(t) : {}) })); };
const strike = (S, L, x, y, w, t0, c = '#e0182a', sw = 18) => { const e = S.svg(L, x, y, 10, 10, `<path class="ds" d="M${w / 2} -8 C${w * .17} 26 ${-w * .17} -30 ${-w / 2} 14" fill="none" stroke="${c}" stroke-width="${sw}" stroke-linecap="round" pathLength="1" stroke-dasharray="1"/>`, t => ({ o: t > t0 ? 1 : 0 })); S.hooks.push(t => e.querySelector('.ds').style.strokeDashoffset = 1 - eo((t - t0) / .25)); return e; };
const hilite = (S, L, x, y, w, h, t0, c = '#ffe23d') => { const d = $('div'); d.style.cssText = `width:${w}px;height:${h}px;background:${c};border-radius:14px 30px 10px 26px`; return S.add(L, d, { x, y }, t => { const p = eio((t - t0) / .45); return { sx: p, x: w / 2 * (1 - p), r: -2, o: p > 0 ? 1 : 0 }; }); };
const until = (t0, t1) => t => ({ o: cl((t - t0) / .1) * (1 - cl((t - t1) / .1)) });
const heart = c => `<path d="M0 -60 C-60 -190 -300 -170 -290 20 C-280 170 -90 250 0 350 C90 250 280 170 290 20 C300 -170 60 -190 0 -60Z" fill="${c}"/>`;
const flash = (S, L, times, c = '#fff', p = .8) => { const d = $('div'); d.style.cssText = `width:3400px;height:4400px;background:${c}`; S.add(L, d, { x: 0, y: 0 }, t => { let o = 0; for (const k of times) { const u = t - k; if (u > 0) o = Math.max(o, p * (1 - cl(u / .15))); } return { o }; }); };
// standard product scene; T = {book, app, all, name, link} times
const bundle = (a, b, T, o = {}) => scene({ a, b, bg: 'grey', ...(o.s || {}), cam: t => { const u = t - a, q = settle(u, 3), one = T.app == null, A = one ? 0 : eio((t - T.app + .1) / .55), B = one ? 1 : eio((t - T.all + .1) / .6), Z = o.zoomBook ? eio((t - T.book + .1) / .5) * (1 - eio((t - T.link + .15) / .5)) : 0; return { s: 1.42 + .35 * q - .42 * B + .012 * u + .1 * Z, x: (-170 * (1 - A) + 250 * A) * (1 - B), y: 90 * (1 - B), r: 8 * q + (1 - B) * (-3 + 7 * A) }; }, build(S) {
  const g = S.layer(.7), L = S.layer(1), f = S.layer(1); S.svg(g, 0, 130, 10, 10, petals(12, 720, 92, '#8f0716') + '<circle r="350" fill="#e9e9e9"/><circle r="392" fill="none" stroke="#8f0716" stroke-width="6"/>', t => ({ r: 9 * t, s: (.5 + .5 * back((t - a) / .6)) * (T.app == null ? .9 : .62 + .33 * eio((t - T.all + .1) / .6)) }));
  product(S, L, 0, 130, 880, a + .05); if (T.app != null) { tagBox(S, f, 'كتــاب سيكولوجيــة السيطــرة', -165, -330, 50, T.book, '#fff', '#8f0716', -3, T.app - .1); tagBox(S, f, 'وتطبيــق طوارئ العلاقــة', 250, -330, 54, T.app, '#fff', '#8f0716', 3, T.all - .1); } else if (T.book != null) { tagBox(S, f, 'كتــاب', -240, -385, 90, T.book, '#fff', '#8f0716', -5); tagBox(S, f, 'وتطبيــق', 255, -385, 90, T.book2, '#fff', '#8f0716', 4); }
  const n = S.layer(0), vis = t0 => T.app == null ? {} : { fn: t => ({ o: cl((t - t0) / .1) * (1 - cl((t - T.book + .15) / .12) + cl((t - T.all) / .2)) }) }; S.word(n, 'باقــــة', 0, -790, 140, T.name, '', vis(T.name)); S.word(n, 'الهــالة المسيطــرة', 0, -615, 190, T.name2 || T.name + .3, 'r', { s0: 1.3, dy: 0, ...vis(T.name2 || T.name + .3) }); tagBox(S, f, 'الرابط بالبايــو', 0, 610, 115, T.link); } });
// door with a 3D-swinging leaf, red light and optional man silhouette. open(t) 0..1, man(t) -> {x,s,o} or null
const door = (S, L, x, y, h, open, man, fn) => { const k = h / 1500, d = $('div'); d.style.cssText = `position:relative;width:${657 * k}px;height:${1620 * k}px`; const lx = 113 * k, ly = 117 * k, lw = 426 * k, lh = 1383 * k;
  d.innerHTML = `<div style="position:absolute;left:${lx}px;top:${ly}px;width:${lw}px;height:${lh}px;overflow:hidden;background:radial-gradient(ellipse at 50% 60%,#ff8a70,#e01226 45%,#5e000c)"><img class="mn" src="img/walker.png" style="position:absolute;left:50%;bottom:-2%;height:82%;transform-origin:50% 100%;filter:brightness(0)"></div><img src="img/doorframe.png" style="position:absolute;left:0;top:0;width:100%"><div style="position:absolute;left:${lx}px;top:${ly}px;width:${lw}px;height:${lh}px;perspective:${1700 * k}px"><img class="lf" src="img/doorleaf.png" style="width:100%;height:100%;transform-origin:100% 50%;box-shadow:0 0 30px rgba(0,0,0,.5)"></div>`;
  const mn = d.querySelector('.mn'), lf = d.querySelector('.lf'); S.hooks.push(t => { const o = open(t); lf.style.transform = `rotateY(${(o * 78).toFixed(2)}deg)`; lf.style.filter = `brightness(${(1 - .45 * o).toFixed(3)})`; const m = man && man(t); mn.style.opacity = m ? (m.o ?? 1) : 0; if (m) mn.style.transform = `translateX(-50%) translateX(${(m.x || 0) * k}px) scale(${m.s || 1})`; }); return S.add(L, d, { x, y }, fn || null); };
const calendar = (S, L, tx, x, y, w, fn, bg = '#8f0716') => { const d = $('div'); d.innerHTML = `<div style="width:${w}px;height:${w * 1.15}px;background:#fff;box-shadow:16px 24px 36px rgba(0,0,0,.4);text-align:center"><div style="background:${bg};height:${w * .24}px;display:flex;justify-content:space-around;align-items:center">${'<i style="width:9%;height:0;padding-bottom:9%;border-radius:50%;background:#fff"></i>'.repeat(4)}</div><div style="font:700 ${w * .2}px/${w * .86}px M;color:#19191c;direction:rtl;white-space:nowrap">${tx}</div></div>`; return S.add(L, d, { x, y }, fn); };
const rain = (S, L, n = 70, c = 'rgba(255,255,255,.5)') => { for (let i = 0; i < n; i++) { const x = (i * 197) % 1300 - 650, sp = 1900 + (i * 83) % 900, z = 60 + (i * 31) % 90, o = (i * 517) % 2300; S.svg(L, x, 0, 10, 10, `<path d="M0 0 L-6 ${z}" stroke="${c}" stroke-width="${2 + i % 3}"/>`, t => ({ y: ((t * sp + o) % 2300) - 1150, o: .25 + (i % 5) * .14 })); } };
