const TOTAL = 48, K = '#19191c', D = '#8f0716', W = i => WT[i] - .05;
const crumb = (S, L, i, x, y, w, fn) => S.img(L, 'crumb' + (i % 6), x, y, w, fn, [10, 14, .5]);
// 1 HOOK: a message served on an empty plate
scene({ a: 0, b: 3.66, bg: 'red', pulseIn: 0, pulseOut: 0, mv: t => t > 3.4 ? 4000 : 0, cam: t => { const p = eo(t / 1.1), k = t > W(2) ? settle(t - W(2), 6) : 0, z = ei((t - 3.36) / .3); return { s: 1.62 - .62 * p + .035 * t + .16 * k + 2.6 * z, r: 5 * (1 - p) - 1 + 2 * k * Math.sin(t * 60), y: -30 * (1 - p) + 130 * z }; }, build(S) {
  const a = S.layer(.55), L = S.layer(1), f = S.layer(0); S.svg(a, 0, 180, 10, 10, spikes(9, 1100, 52, '#ff2a38', '#3a0005'), t => ({ r: 14 * t }));
  S.img(L, 'plate', 0, 260, 1330, t => ({ y: 6 * Math.sin(t * 2.6) }), [40, 60, .75]); bub(S, L, 'صباح الخير', 5, 190, 78, -1, { r: -4, fn: t => ({ s: 1 + .03 * Math.sin(t * 9), o: 1 }) });
  [[-120, 330], [70, 350], [140, 60], [-150, 70], [10, 385]].forEach((p, i) => crumb(S, L, i, p[0], p[1], 84 + i * 6, t => ({ r: i * 60 })));
  S.word(f, 'أصعــب جــوع', 0, -700, 200, -1, 'l', { fit: 940 }); tagBox(S, f, 'مو جــوع الأكــل', 0, 690, 130, W(2), '#fff', D, -4); } });
// 2 two-word message -> lives on it a week
scene({ a: 3.66, b: 8.85, bg: 'cream', cam: t => { const u = t - 3.66, q = settle(u, 4), p = eio((t - W(10) + .15) / .5), k = eio((t - W(9) + .1) / .35); return { x: 1400 * p, y: 0, s: 1 + .5 * q + .16 * k * (1 - p) - .16 * Math.sin(Math.PI * p) + .012 * u, r: -7 * q + 3 * Math.sin(Math.PI * p) }; }, build(S) {
  const a = S.layer(.7), L = S.layer(1), f = S.layer(1.06), X = 1400; S.svg(a, 0, 90, 10, 10, petals(11, 540, 80, D) + '<circle r="380" fill="#f6f1e2"/>', t => ({ r: 16 * t, s: back((t - 3.7) / .55) }));
  const P = t => ({ r: swing(t, 1.4, 2.3) }); S.img(L, 'phone_off', 50, 330, 1130, P, [50, 60, .6]); bub(S, L, 'صباح الخير', -30, 60, 92, W(7), { red: 1, r: -9 }); S.svg(L, 220, -110, 10, 10, `<circle r="62" fill="#e0182a"/><text y="26" text-anchor="middle" font-family="M" font-weight="700" font-size="78" fill="#fff">1</text>`, t => ({ s: back((t - W(7) - .15) / .3), o: t > W(7) + .15 ? 1 : 0 }));
  const f0 = S.layer(0); S.word(f0, 'إنك تفرحيــن', 0, -790, 130, W(5), '', { fn: until(W(5), W(10) - .1) }); S.word(f0, 'برســالة', 0, -625, 200, W(7), 'r', { fn: until(W(7), W(9) - .05) }); S.word(f0, 'مــن كلمتيــن', 0, -625, 190, W(9), 'r', { s0: 1.4, dy: 0, fn: until(W(9), W(10) - .1) });
  const x = X * 1.06; S.word(f, 'وتعيشيــن عليها', x, -760, 140, W(10), '', {}); S.word(f, 'أسبــــوع', x, -570, 240, W(12), 'r', { s0: 1.4, dy: 0 });
  ['سبت', 'أحد', 'اثنين', 'ثلاثاء', 'أربعاء', 'خميس', 'جمعة'].forEach((d, i) => { const c = i < 4 ? i : i - 4, px = X + (i < 4 ? 345 - c * 230 : 230 - c * 230), py = i < 4 ? -130 : 330, t0 = W(10) + .25 + i * .15; const b = $('div'); b.innerHTML = `<div style="width:205px;height:330px;background:#fff;box-shadow:12px 18px 26px rgba(0,0,0,.35)"><div style="background:${D};color:#fff;font:700 46px/80px M;text-align:center;height:80px">${d}</div></div>`; S.add(L, b, { x: px, y: py }, t => ({ s: back((t - t0) / .3), o: cl((t - t0) / .05), r: (i % 2 ? 2 : -2) + swing(t, .8, 2, i) })); crumb(S, L, i, px, py + 45, 150 - i * 15, t => ({ o: t > t0 + .08 ? 1 : 0, s: back((t - t0 - .08) / .3), r: i * 47 })); }); } });
// 3 "good morning" as a trophy on a column
scene({ a: 8.85, b: 12.42, bg: 'red', cam: t => { const u = t - 8.85, q = settle(u, 4), p = eio((t - W(15)) / .7); return { s: 1.12 + .25 * q - .12 * p + .012 * u, y: -60 * (1 - p), r: 5 * q }; }, build(S) {
  const a = S.layer(.65), L = S.layer(1), f = S.layer(0); S.svg(a, 0, -30, 10, 10, spikes(12, 1000, 40, '#ffd9d6', '#ff2a38'), t => ({ r: 20 * t, s: .4 + .6 * back((t - W(15)) / .6), o: cl((t - W(15)) / .15) }));
  S.img(L, 'column', 0, 800, 560, t => ({ y: 900 * (1 - eo((t - W(15) + .1) / .6)) }), [44, 50, .6]); bub(S, L, 'صبــاح الخيــر', 0, -10, 128, 8.9, { r: -3, fn: t => ({ r: swing(t, 2, 2.4) }) });
  S.word(f, 'صــارت عندك', 0, -760, 140, W(15), 'l', {}); S.word(f, 'إنجــــاز', 0, -560, 260, W(17), 'l', { s0: 1.5, dy: 0 }); } });
// 4 "how are you" became love
scene({ a: 12.42, b: 15.62, bg: 'black', cam: t => { const u = t - 12.42, q = settle(u, 5), k = t > W(21) ? settle(t - W(21), 5) : 0; return { s: 1.05 + .5 * q + .18 * k + .015 * u, r: -5 * q }; }, build(S) {
  const g = S.layer(.5), L = S.layer(1), f = S.layer(0); smoke(S, g); const beat = t => 1 + .06 * Math.pow(Math.max(0, Math.sin(t * 7)), 6); for (const k of [2, 1]) S.svg(L, 0, 120, 10, 10, heart('none').replace('fill="none"', `fill="none" stroke="#ff2433" stroke-width="5" opacity="${.5 / k}"`), t => ({ s: (1.35 + k * .22) * beat(t - .08 * k) * eo((t - W(19)) / .4), o: t > W(19) ? 1 : 0 }));
  S.svg(L, 0, 120, 10, 10, heart('#a90a1c'), t => ({ s: 1.35 * beat(t) * back((t - W(19)) / .45), o: t > W(19) ? 1 : 0 })); bub(S, L, 'كيفــك؟', 0, 130, 150, W(18), { r: 3 });
  S.word(f, 'صــارت عندك', 0, -770, 140, W(19), 'l', {}); S.word(f, 'حُــــــب', 0, -560, 290, W(21), 'n', { s0: 1.5, dy: 0 }); } });
// 5 not exaggerating -> never been full
scene({ a: 15.62, b: 20.3, bg: 'grey', cam: t => { const u = t - 15.62, q = settle(u, 4), p = eio((t - W(25) + .15) / .5), k = t > W(29) ? settle(t - W(29), 5) : 0; return { x: -1500 * p, s: 1 + .4 * q + .015 * u + .22 * k - .12 * Math.sin(Math.PI * p), r: 7 * q - 4 * Math.sin(Math.PI * p) }; }, build(S) {
  const a = S.layer(.7), L = S.layer(1), f = S.layer(1), X = -1500; S.svg(a, 0, 110, 10, 10, `<circle r="430" fill="${D}"/><circle r="480" fill="none" stroke="${K}" stroke-width="4"/>`, t => ({ s: back((t - 15.7) / .5) })); S.img(L, 'head', 0, 430, 780, t => ({ r: swing(t, 1, 2) }), [44, 50, .5]);
  S.word(f, 'مو لأنــك تبالغيــن', 0, -640, 165, W(22), '', {}); strike(S, f, 0, -630, 860, W(24) + .45);
  S.svg(a, X * .7, 90, 10, 10, spikes(7, 1000, 56, K, '#38383c'), t => ({ r: -12 * t })); S.img(L, 'plate', X, 260, 1330, null, [40, 60, .65]); for (let i = 0; i < 4; i++) crumb(S, L, i, X - 60 + i * 45, 170 + (i % 2) * 40, 60, t => { const u = t - W(29) - i * .06; return { o: u > .3 ? 0 : 1, s: 1 - cl(u / .3), r: i * 70 }; });
  S.word(f, 'لأنك مــن زمــان', X, -780, 140, W(25), '', {}); S.word(f, 'مــا شبعتــي', X, -580, 240, W(28), 'r', { s0: 1.5, dy: 0 }); } });
// 6 convincing yourself
scene({ a: 20.3, b: 27.2, bg: 'cream', cam: t => { const u = t - 20.3, q = settle(u, 3.6), p = eio((t - W(36) + .15) / .55), k = eio((t - W(38) + .1) / .5); return { y: 2400 * p, s: 1 + .35 * q + .01 * u + .14 * k - .12 * Math.sin(Math.PI * p), r: -8 * q + 4 * Math.sin(Math.PI * p) }; }, build(S) {
  const a = S.layer(.7), L = S.layer(1), f = S.layer(1), Y = 2400; S.svg(a, 20, -60, 10, 10, `<circle r="430" fill="${D}"/><circle r="480" fill="none" stroke="${K}" stroke-width="3" stroke-dasharray="4 18"/>`, t => ({ s: back((t - 20.35) / .55), r: 8 * t })); S.img(L, 'mirror', -170, 400, 900, t => ({ r: swing(t, 1, 1.6) }), [56, 60, .5]);
  const f0 = S.layer(0); S.word(f, 'ممكــن تقنعيــن نفســك', 0, -780, 110, W(30), '', {}); hilite(S, f, 0, -590, 760, 170, W(35)); S.word(f, 'هــذا يكفــي', 0, -605, 210, W(33), '', { fit: 860 });
  S.svg(a, 0, Y * .7 + 80, 10, 10, petals(10, 540, 84, D), t => ({ r: 14 * t })); S.img(L, 'head', 0, Y + 420, 820, t => ({ r: swing(t, 1.2, 1.9) }), [44, 50, .5]); S.svg(L, 0, Y + 105, 10, 10, `<g transform="rotate(-4)"><rect x="-330" y="-62" width="660" height="124" fill="#19191c"/></g>`, t => ({ sx: eo((t - W(38) + .1) / .25), o: t > W(38) - .1 ? 1 : 0 })); tagBox(S, L, 'غيــري مــا عندها', 0, Y + 105, 72, W(38) + .1, K, '#fff', -4);
  S.word(f0, 'ممكــن تقوليــن:', 0, -780, 130, W(36), '', {}); S.word(f0, 'حتــى هــذا', 0, -600, 220, W(41), 'r', { s0: 1.35, dy: 0 }); } });
// 7 crumbs trail -> forget the table
scene({ a: 27.2, b: 31.78, bg: 'black', cam: t => { const u = t - 27.2, q = settle(u, 4), p = eio((t - W(48) + .1) / .8); return { s: 1.35 + .4 * q - .35 * p + .01 * u, y: 200 * (1 - p), r: 6 * q - 3 * p }; }, build(S) {
  const g = S.layer(.5), L = S.layer(1), f = S.layer(0); smoke(S, g); S.img(L, 'feast', 0, 200, 980, t => { const p = cl((t - W(48)) / .5), q = cl((t - W(50)) / .9); return { o: p * (1 - .75 * q), b: 6 + 34 * q, s: 1 - .06 * q, r: 5 * u0(t) }; }, 0);
  for (let i = 0; i < 46; i++) { const t0 = 27.25 + i * .028, x = 420 * Math.sin(i * .62), y = 800 - i * 28; crumb(S, L, i, x, y, 170 - i * 2, t => ({ o: t > t0 ? 1 - .8 * cl((t - W(48)) / .4) : 0, s: back((t - t0) / .25), r: i * 71 })); }
  S.word(f, 'اللي تعــوّدت على', 0, -770, 130, W(44), 'l', { fn: until(W(44), W(48) - .1) }); S.word(f, 'الفتــــات', 0, -580, 250, W(47), 'n', { s0: 1.5, dy: 0, fn: until(W(47), W(48) - .1) }); S.word(f, 'تنســى شكــل', 0, -770, 150, W(48), 'l', {}); S.word(f, 'المــائدة', 0, -580, 260, W(50), 'l', { s0: 1.4, dy: 0 }); } });
function u0(t) { return t - 29.5; }
// 8 you deserve the table: feast becomes her halo
scene({ a: 31.4, b: 36.12, bg: 'red', pulseIn: 0, iris: .38, fx: t => iris(t, 31.4, .38), cam: t => { const u = t - 31.4, q = settle(u, 3), k = t > W(52) ? settle(t - W(52), 4) : 0; return { s: 1 + .4 * q + .12 * k + .018 * u, r: 10 * q }; }, build(S) {
  const a = S.layer(.7), L = S.layer(1), f = S.layer(0); S.svg(a, 0, 40, 10, 10, spikes(14, 1150, 40, '#ff2a38', '#5a0008'), t => ({ r: 12 * t })); S.img(L, 'feast', 0, 130, 1030, t => ({ r: 9 * (t - 31.4), s: .5 + .5 * back((t - 31.55) / .7) }), [30, 50, .7]);
  S.img(L, 'head', 0, 560, 760, t => { const p = eo((t - W(53) + .15) / .6); return { y: 1100 * (1 - p), r: swing(t, 1, 1.8) }; }, [40, 50, .7]);
  S.word(f, 'وانتي تستــاهلين', 0, -770, 150, W(51), 'l', {}); S.word(f, 'تجلسيــن عليهــا', 0, -590, 210, W(53), 'l', { s0: 1.35, dy: 0 }); } });
bundle(36.12, 43.15, { book: W(60), book2: W(61), name: W(57), name2: W(58), link: W(62) });
// 10 half attention = half a slice
scene({ a: 43.15, b: 48.1, bg: 'cream', pulseOut: 0, cam: t => { const u = t - 43.15, q = settle(u, 2.4); return { s: 1.04 + .35 * q + .02 * u, r: 9 * q - .4 * u }; }, build(S) {
  const a = S.layer(.65), L = S.layer(1), f = S.layer(1.04); S.svg(a, 0, 150, 10, 10, `<circle r="500" fill="${D}"/><circle r="550" fill="none" stroke="${K}" stroke-width="3" stroke-dasharray="4 18"/>`, t => ({ s: .6 + .4 * back((t - 43.2) / .7), r: 8 * t }));
  const jag = 'polygon(0 0,46% 0,53% 12%,45% 24%,55% 38%,46% 50%,54% 63%,45% 76%,52% 88%,47% 100%,0 100%)', jag2 = 'polygon(100% 0,46% 0,53% 12%,45% 24%,55% 38%,46% 50%,54% 63%,45% 76%,52% 88%,47% 100%,100% 100%)', sp = t => eio((t - W(68) + .05) / .4);
  const A = S.img(L, 'bread', 0, 170, 800, t => ({ x: -70 * sp(t), r: 24 - 6 * sp(t) }), 0), B = S.img(L, 'bread', 0, 170, 800, t => ({ x: 90 * sp(t) + 300 * ei((t - W(68) - .3) / 1.4), y: 1500 * ei((t - W(68) - .3) / 1.4), r: 24 + 8 * sp(t) + 40 * ei((t - W(68) - .3) / 1.4) }), 0); A.style.clipPath = jag; B.style.clipPath = jag2;
  for (let i = 0; i < 12; i++) crumb(S, L, i, (i * 37) % 120 - 60, i * 50 - 130, 40 + (i % 3) * 14, t => { const u = t - W(68); return { o: u > 0 ? 1 : 0, y: 1300 * u * u, x: ((i % 5) - 2) * 120 * u, r: 300 * u }; });
  S.word(f, 'لا تشكريــن أحــد', 0, -740, 150, W(64), '', { d: .5 }); hilite(S, f, 0, -550, 560, 170, W(68)); S.word(f, 'على نــــص', 0, -565, 220, W(67), '', { d: .4, dy: 20 }); tagBox(S, f, 'اهتمــام', 0, 640, 150, W(69)); } });
start();
