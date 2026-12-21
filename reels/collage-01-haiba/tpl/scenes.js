const TOTAL = 33.0, K = '#19191c', D = '#8f0716';
const swing = (t, a, f, p = 0) => a * Math.sin(t * f + p);
// A 0-1.06: three small words on black, red -> white, whip out left
scene({ a: 0, b: 1.08, bg: 'dark', pulseIn: 0, pulseOut: 0, cam: t => ({ s: 1.06 - .05 * t }), mv: t => t > .9 ? 9000 : 0, build(S) {
  const f = S.layer(0), fl = $('div'); fl.style.cssText = 'width:1500px;height:2300px;background:radial-gradient(ellipse at 50% 45%,#b1000f,#3a0005 60%,#000)'; S.add(f, fl, { x: 0, y: 0 }, t => ({ o: Math.max(.95 * (1 - eo(t / .45)), 0) + .22 + .05 * Math.sin(t * 9) }));
  const L = S.layer(1), W = (tx, x, t0, sz, c) => { const e = S.word(L, tx, x, -20, sz, t0 - .06, 'l', { dx: 80, dy: 0, d: .2 }); const it = S.items.at(-1), g = it.fn; it.fn = t => { const p = cl((t - t0 - .02) / .22); e.style.color = c || `rgb(255,${lerp(20, 255, p) | 0},${lerp(30, 255, p) | 0})`; const q = ei((t - .86) / .2); const v = g(t); return { ...v, x: v.x - 1500 * q, sx: 1 + q * .8, b: v.b + 18 * q }; }; };
  W('فيه', 330, .02, 100); W('خطــأ', 40, .3, 165, '#ff2433'); W('واحد', -320, .6, 100); } });
// B: small "yikhaleeh" then the huge word with red echoes
scene({ a: 1.08, b: 3.0, bg: 'black', pulseIn: 0, pulseOut: 0, mv: t => t < 1.75 && t > 1.55 ? 2600 : t > 2.8 ? 7000 : 0, cam: t => ({ s: 1 + .05 * (t - 1.08), y: 2100 * ei((t - 2.78) / .22) }), build(S) {
  const g = S.layer(.5), L = S.layer(1); const sm = $('img'); sm.src = 'img/smoke.png'; sm.style.width = '1500px'; S.add(g, sm, { x: 0, y: 0 }, t => ({ x: swing(t, 40, 1.3), y: -40 * t, r: 4 * t, o: .8 * eo((t - 1.5) / .5) }));
  S.word(L, 'يخلّــيه', 0, 0, 120, 1.1, 'l', { dx: 60, dy: 0, fn: t => { const q = eo((t - 1.58) / .3); return { y: -330 * q, s: 1 - .2 * q }; } });
  const big = (y, o, c, b, d) => { const e = S.word(L, 'يبــــرد', 0, y, 330, 0, c, { fn: t => { const p = eo((t - 1.6 - d) / .5); return { x: 1300 * (1 - p), y: 0, o: o * cl((t - 1.6 - d) / .05), b: b + 14 * (1 - p), sx: 1 + .5 * (1 - p) }; } }); return e; };
  for (let i = 3; i > 0; i--) { big(-300 * i + 0, .42 / i, 'n', 5 * i, .05 * i); big(300 * i, .42 / i, 'n', 5 * i, .05 * i); }
  big(0, 1, 'ice', 0, 0); S.word(L, 'عليــــك', 0, 285, 150, 2.12, 'l', { dx: -90, dy: 0 }); } });
// C: grey wall + man on chair
scene({ a: 3.0, b: 4.56, bg: 'grey', pulseIn: 0, cam: t => { const u = t - 3, q = settle(u, 3.6); return { s: 1.0 + .4 * q - .02 * u, r: -7 * q + .6 * u, y: 10 + 160 * settle(u, 9) }; }, build(S) {
  const a = S.layer(.55), b = S.layer(.8), L = S.layer(1), f = S.layer(1.25);
  S.svg(a, -40, 130, 900, 900, poly(6, 400, `fill="${K}"`) + `<g transform="rotate(14)">${poly(6, 470, `fill="none" stroke="${K}" stroke-width="4"`)}</g>`, t => ({ r: 9 * (t - 3), s: back((t - 3.02) / .5) }));
  S.svg(a, 270, -130, 420, 420, `<rect x="-170" y="-170" width="340" height="340" fill="${D}"/><rect x="-140" y="-200" width="340" height="340" fill="none" stroke="${K}" stroke-width="4"/>`, t => ({ r: -8 * (t - 3) + 12, s: back((t - 3.14) / .5) }));
  S.svg(b, -400, -240, 200, 200, Array.from({ length: 16 }, (_, i) => `<circle cx="${(i % 4) * 34 - 50}" cy="${(i >> 2) * 34 - 50}" r="7" fill="${D}"/>`).join(''), t => ({ o: cl((t - 3.2) / .2), y: -10 * (t - 3) }));
  S.img(L, 'man', 10, 270, 940, t => ({ y: 60 * settle(t - 3, 6) }), [60, 50, .45]);
  S.word(f, 'وما أحــد', 190, -620, 128, 3.0, '', {}); S.word(f, 'نبّهــــك', -60, -470, 215, 3.5, 'r', {}); S.word(f, 'عليـــه', -285, -335, 110, 3.88, '', { dx: -60, dy: 0 });
  S.svg(f, 330, 640, 100, 40, arrows(K), t => ({ x: 26 * (t - 3), o: cl((t - 3.4) / .2) })); S.svg(f, -430, 560, 10, 10, zig(7, K), t => ({ o: cl((t - 3.5) / .2) })); } });
// D: red, roses multiplying
scene({ a: 4.56, b: 6.08, bg: 'red', pulseOut: 0, cam: t => { const u = t - 4.56, q = settle(u, 4); return { s: 1 + .5 * q + .05 * u, r: 6 * q - 1.2 * u }; }, build(S) {
  const a = S.layer(.5), L = S.layer(1), f = S.layer(1.2);
  S.svg(a, 0, 60, 900, 900, `<circle r="410" fill="none" stroke="#fff" stroke-width="3" opacity=".7"/><circle r="440" fill="none" stroke="#fff" stroke-width="1.5" stroke-dasharray="4 16" opacity=".8"/>`, t => ({ r: 22 * (t - 4.56), s: .6 + .4 * eo((t - 4.56) / .6) }));
  [[-370, 700, 660, -20, 5.3], [400, 700, 660, 18, 5.38], [-560, 900, 640, -34, 5.46], [600, 900, 640, 32, 5.54]].forEach(([x, y, w, r, t0]) => S.img(L, 'rose', x, y, w, t => { const p = back((t - t0) / .32); return { y: 700 * (1 - p), r: r * p, o: cl((t - t0) / .06) }; }, [26, 40, .55]));
  S.img(L, 'rose', 20, 500, 720, t => ({ y: 420 * settle(t - 4.5, 7), r: 3 + swing(t, 1.6, 2.2) }), [40, 60, .6]);
  S.word(f, 'كــل ما', 220, -760, 115, 4.6, 'l', {}); S.word(f, 'عطيتيـــه', 0, -600, 190, 4.92, 'l', {}); S.word(f, 'أكثــــر', 0, -365, 235, 5.28, 'l', { s0: 1.6, dy: 0, d: .3 }); } });
// E: iris -> bust shrinks to nothing on "aqall"
scene({ a: 5.72, b: 7.1, bg: 'grey2', pulseIn: 0, iris: .34, fx: t => iris(t, 5.72, .34), mv: t => t > 6.34 && t < 6.7 ? 900 : 0, cam: t => { const u = t - 5.72; return { s: 1.12 - .06 * u, r: -2 + 1.6 * u }; }, build(S) {
  const a = S.layer(.5), L = S.layer(1), f = S.layer(1.1); const rd = $('div'); rd.style.cssText = 'width:1700px;height:2600px;background:radial-gradient(ellipse at 50% 60%,rgba(150,0,14,.75),rgba(60,0,6,.96))'; S.add(a, rd, { x: 0, y: 0 }, t => ({ o: cl((t - 6.62) / .4) }));
  S.svg(a, 0, 260, 900, 900, [430, 330, 230, 130].map((r, i) => `<circle r="${r}" fill="none" stroke="${i % 2 ? D : K}" stroke-width="${i % 2 ? 7 : 3}"/>`).join(''), t => ({ s: 1.5 - eo((t - 6.36) / .5), o: .75, r: 30 * t }));
  S.img(L, 'bust', 0, 330, 560, t => { const p = eio((t - 6.3) / .42); return { s: lerp(1.35, .2, p) - .03 * (t - 6.7) * (t > 6.7), y: lerp(60, -70, p) }; }, [50, 50, .5]);
  S.word(f, 'شــافـك', 0, -640, 150, 5.92, '', { fn: t => ({ s: 1 }) }); const w = S.word(f, 'أقــــل', 0, -420, 300, 6.34, 'r', { s0: 1.7, dy: 0, d: .3 }); const it = S.items.at(-1), g = it.fn; it.fn = t => { const p = cl((t - 6.62) / .4); w.style.color = `rgb(${lerp(143, 255, p) | 0},${lerp(7, 255, p) | 0},${lerp(22, 255, p) | 0})`; return g(t); }; } });
// F: one big canvas, camera travels along the road from the head to the white rose
scene({ a: 7.1, b: 10.12, bg: 'grey2', cam: t => { const u = t - 7.1, q = settle(u, 4), p = eio((t - 8.38) / .52); return { x: 1500 * p + 30 * (t - 8.6) * p, y: -1500 * p, s: 1 + .4 * q + .03 * u - .12 * Math.sin(Math.PI * p), r: 5 * q - 5 * p + .8 * u }; }, build(S) {
  const a = S.layer(.7), L = S.layer(1), f = S.layer(1.12);
  S.svg(a, 0, 0, 10, 10, `<path d="M -900 1300 C -500 500, -760 -100, -250 -420 S 700 -500, 1500 -1080 S 2300 -1500, 2700 -2000" fill="none" stroke="#77777a" stroke-width="120" opacity=".55"/>`, null);
  S.svg(L, 40, 250, 10, 10, petals(7, 640, 120, D), t => ({ r: 30 * (t - 7.1), s: back((t - 7.12) / .5) }));
  S.img(L, 'head', 40, 420, 720, t => ({ y: 40 * settle(t - 7.1, 6), r: swing(t, 1.2, 2) }), [44, 50, .5]);
  S.word(f, 'ممكن تكونين', 60, -670, 112, 7.12, '', {}); S.word(f, 'جميــــــلة', 0, -500, 245, 7.86, 'r', { dx: 70, dy: 0 });
  const X = 1540, Y = -1500; S.svg(a, X * .7, Y * .7 + 190, 10, 10, [0, 1, 2].map(i => `<g transform="translate(${i * 24} ${i * 16}) rotate(${i * 4})">${poly(3, 640 + i * 26, `fill="none" stroke="${D}" stroke-width="${9 - i * 2}"`)}</g>`).join(''), t => ({ r: -14 * (t - 8.6) }));
  S.img(L, 'wrose', X + 30, Y + 380, 800, t => ({ r: -4 + swing(t, 2, 2.1) }), [50, 60, .5]);
  S.word(f, 'ممكن تكونين', X * 1.12 + 40, Y * 1.12 - 640, 100, 8.66, '', { r: -8 }); S.word(f, 'حنــــــونة', X * 1.12 + 10, Y * 1.12 - 460, 235, 9.36, 'r', { r: -8, dx: 70, dy: 0 }); } });
// G: magnifier + eye with spinning spikes
scene({ a: 10.12, b: 13.42, bg: 'grey', cam: t => { const u = t - 10.12, q = settle(u, 3.8), e = eio((t - 12.9) / .52); return { s: 1 + .55 * q + .015 * u + .5 * e, r: 2 * q - 14 * e, y: 70 * q }; }, build(S) {
  const a = S.layer(.7), L = S.layer(1), f = S.layer(1.15);
  S.svg(a, -120, -40, 10, 10, spikes(4, 980, 46, D, '#5b000b') + `<g transform="rotate(45)">${spikes(4, 640, 34, K, '#000')}</g>`, t => ({ r: 34 * (t - 10.12), s: back((t - 10.1) / .55) }));
  S.img(L, 'mag', 135, 350, 920, t => ({ x: swing(t, 16, 1.7), y: swing(t, 12, 2.3), r: swing(t, 1.5, 1.4) }), [60, 60, .5]);
  S.word(f, 'ممكن حتى تكونين', 0, -790, 100, 10.16, '', {}); S.word(f, 'أفضــل وحــدة', 0, -640, 178, 11.32, 'r', { dx: 70, dy: 0 }); S.word(f, 'مــرّت في حيــاته', 0, -480, 116, 12.06, '', {});
  S.svg(f, 390, 330, 10, 10, arrows(K), t => ({ x: 20 * (t - 10), o: cl((t - 10.5) / .2) })); S.svg(f, -460, 420, 10, 10, zig(9, K), t => ({ o: cl((t - 10.6) / .2), y: -12 * (t - 10) })); S.svg(f, -400, 700, 10, 10, stripes(70, K), t => ({ o: .8 * cl((t - 10.7) / .2), r: 20 * t }));
  S.svg(f, 380, -300, 10, 10, `<rect x="-120" y="0" width="190" height="8" fill="${K}"/><rect x="-70" y="24" width="190" height="8" fill="${K}"/>`, t => ({ x: -30 * settle(t - 10.4, 4), o: cl((t - 10.4) / .2) })); } });
// H + I: cage -> whip -> blindfolded statue (same canvas)
scene({ a: 13.42, b: 16.24, bg: 'black', cam: t => { const u = t - 13.42, q = settle(u, 3.4), p = eio((t - 14.62) / .46); return { s: 1 + .6 * q + .04 * u, r: 10 * q - 8 * Math.sin(Math.PI * p), x: -1500 * p, y: 1300 * p }; }, build(S) {
  const g = S.layer(.4), a = S.layer(.75), L = S.layer(1), f = S.layer(1.1); const sm = $('img'); sm.src = 'img/smoke.png'; sm.style.width = '1900px'; S.add(g, sm, { x: 0, y: 200 }, t => ({ r: 6 * t, y: -40 * (t - 13) }));
  const neon = (x, y, r) => S.svg(a, x, y, 10, 10, `<g fill="none"><circle r="${r}" stroke="#ff1f30" stroke-width="34" opacity=".28" style="filter:blur(16px)"/><circle r="${r}" stroke="#ff3a48" stroke-width="10"/><circle r="${r}" stroke="#ffd9d9" stroke-width="3"/></g>`, t => ({ s: .7 + .3 * back((t - 13.45) / .5), o: .82 + .18 * Math.sin(t * 23) * (t < 14) }));
  neon(0, 230, 400); S.img(L, 'cage', 10, 270, 600, t => ({ r: swing(t, 3.4, 2.6), y: 10 }), [0, 40, .8]);
  const c = S.svg(L, 10, 440, 10, 10, `<ellipse rx="120" ry="120" fill="#ff1020" opacity=".55" style="filter:blur(46px)"/>`, t => ({ o: .7 + .3 * Math.sin(t * 17) }));
  S.img(L, 'key', -350, 520, 190, t => ({ r: 24 + swing(t, 9, 2.4), y: swing(t, 16, 1.9) }), 0);
  S.word(f, 'بس طول ما أنتِ', 0, -700, 112, 13.46, 'l', {}); S.word(f, 'مضمــــونة', 0, -520, 250, 14.16, 'n', { s0: 1.4, dy: 0 });
  const X = -1500, Y = 1300; S.svg(a, X * .75, Y * .75 + 150, 10, 10, spikes(6, 860, 60, '#c40a1c', '#6d000c'), t => ({ r: 26 * t }));
  S.img(L, 'apollo', X, Y + 300, 830, t => ({ r: swing(t, 1.2, 2) }), [40, 50, .8]);
  S.svg(L, X - 118, Y - 22, 10, 10, `<path d="M-205 -34 C-90 -58 90 -58 208 -26 L212 46 C90 22 -90 20 -200 44Z" fill="#b10a1a"/><path d="M-205 -34 C-90 -58 90 -58 208 -26 L208 -6 C90 -34 -90 -34 -203 -8Z" fill="#e8323c"/><path d="M200 -20 L330 40 L300 90 L205 30Z M205 10 L300 130 L255 160 L195 42Z" fill="#7d0410"/>`, t => { const p = eo((t - 15.22) / .3); return { sx: p, o: cl((t - 15.22) / .05), r: 3 + swing(t, 1.2, 2) }; });
  S.word(f, 'عينــه', X * 1.1 + 210, Y * 1.1 - 660, 150, 15.0, 'l', { dx: 70, dy: 0 }); S.word(f, 'ما تشوفــــك', X * 1.1, Y * 1.1 - 490, 200, 15.3, 'l', { dx: 70, dy: 0 }); } });
// J: two hands + diamond
scene({ a: 16.24, b: 18.2, bg: 'red', cam: t => { const u = t - 16.24, q = settle(u, 4), j = t > 17.35 && t < 17.55 ? 1 : 0; return { s: 1 + .4 * q + .05 * u + .05 * j * Math.sin(t * 90), x: j * 14 * Math.sin(t * 120), r: -4 * q + u }; }, build(S) {
  const a = S.layer(.6), L = S.layer(1), f = S.layer(1.12); const v = $('div'); v.style.cssText = 'width:1700px;height:2500px;background:radial-gradient(ellipse 50% 40% at 50% 50%,transparent,rgba(8,0,2,.9))'; S.add(a, v, { x: 0, y: 0 });
  S.svg(a, 0, 60, 10, 10, poly(4, 470, 'fill="none" stroke="#fff" stroke-width="3" opacity=".65"') + poly(4, 520, 'fill="none" stroke="#ff5a62" stroke-width="2" opacity=".8"'), t => ({ r: 24 * (t - 16), s: back((t - 16.3) / .5) }));
  S.img(L, 'handR', 330, -110, 860, t => ({ x: 500 * settle(t - 16.24, 5), y: -200 * settle(t - 16.24, 5) + swing(t, 10, 2) }), [30, 60, .7]);
  S.img(L, 'handL', -290, 420, 880, t => ({ x: -500 * settle(t - 16.24, 5), y: 160 * settle(t - 16.24, 5) - swing(t, 10, 2) }), [30, 60, .7]);
  S.img(f, 'ring', 0, 100, 430, t => ({ r: -14 + swing(t, 7, 2.4), s: back((t - 16.5) / .45), sx: .82 + .18 * Math.cos(t * 2.6) }), [16, 40, .6]);
  S.word(f, 'الموضــوع ما له علاقــة', 0, -720, 112, 16.26, 'l', {}); S.word(f, 'بجمــــالك', 0, -555, 225, 17.36, 'l', { s0: 1.35, dy: 0 });
  S.svg(f, 0, -548, 10, 10, `<path d="M330 -14 C120 26 -120 -34 -345 22" fill="none" stroke="#ff2433" stroke-width="16" stroke-linecap="round" pathLength="1" stroke-dasharray="1" class="dash"/>`, null); S.update = t => { S.el.querySelector('.dash').style.strokeDashoffset = 1 - eo((t - 17.62) / .28); S.el.querySelector('.dash').style.opacity = t > 17.62 ? 1 : 0; }; } });
// K: cream + black cliffs + queen, then pan down to the product (L)
scene({ a: 18.2, b: 23.92, bg: 'cream', cam: t => { const u = t - 18.2, q = settle(u, 2.9), p = eio((t - 19.68) / .56), v = t - 20.1; return { s: 1 + .5 * q + .03 * u * (1 - p) + (t > 20 ? .012 * v : 0), r: 25 * q + (1 - p) * .8 * u - 3 * p + (t > 20 ? .7 * v : 0), y: 1900 * p }; }, build(S) {
  const a = S.layer(.7), L = S.layer(1), f = S.layer(1.1);
  S.svg(a, 0, 60, 10, 10, Array.from({ length: 8 }, (_, i) => `<g transform="rotate(${i * 7})">${poly(10, 640 - i * 74, `fill="${i % 2 ? '#f4efe0' : K}" opacity="${i % 2 ? 1 : .92 - i * .07}"`)}</g>`).join(''), t => ({ r: 14 * (t - 18.2), s: .8 + .2 * eo((t - 18.2) / 1) }));
  S.svg(a, 0, 60, 10, 10, `<circle r="250" fill="${D}"/>`, t => ({ s: back((t - 18.5) / .5) }));
  S.svg(L, 0, 0, 10, 10, `<defs><linearGradient id="cg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8b8b8e"/><stop offset="1" stop-color="#19191c"/></linearGradient></defs><path d="M-1100 520 L-620 560 L-420 640 L430 640 L560 760 L520 1050 L640 1240 L540 1500 L-1100 1500Z" fill="#111113"/><path d="M430 640 L560 760 L520 1050 L400 900Z" fill="url(#cg)"/><path d="M-620 560 L-420 640 L-500 900 L-700 760Z" fill="url(#cg)"/><path d="M520 1050 L640 1240 L540 1500 L430 1260Z" fill="url(#cg)"/>`, null);
  S.img(L, 'queen', 0, 255, 760, t => ({ y: -60 * settle(t - 18.2, 6) }), [40, 20, .5]);
  S.word(f, 'له علاقــة', 0, -720, 125, 18.26, '', {}); S.word(f, 'بهيبتــــــك', 0, -550, 255, 18.9, 'r', { s0: 1.5, dy: 0, d: .32 });
  const Y = 1900; S.svg(a, 0, Y * .7 + 190, 10, 10, petals(12, 700, 90, D) + `<circle r="330" fill="#f4efe0"/><circle r="372" fill="none" stroke="${D}" stroke-width="6"/>`, t => ({ r: 11 * (t - 19), s: .55 + .45 * back((t - 20.05) / .6) }));
  const pr = $('img'); pr.src = 'img/product.png'; pr.style.width = '860px'; pr.style.filter = ''; const sh = $('div'); sh.style.cssText = 'width:760px;height:120px;border-radius:50%;background:rgba(0,0,0,.5);filter:blur(34px)'; S.add(L, sh, { x: 10, y: Y + 560 });
  S.add(L, pr, { x: 0, y: Y + 210 }, t => ({ s: .7 + .3 * back((t - 20.15) / .55), r: swing(t, 1.4, 1.8), y: swing(t, 10, 1.9) }));
  const FY = Y * 1.1; S.word(f, 'وهذا اللي تتعلمينه في', 0, FY - 790, 96, 19.96, 'l', {}); S.word(f, 'باقـة', 0, FY - 668, 110, 21.26, 'l', {}); S.word(f, 'سيكولوجيــة السيطــرة', 0, FY - 530, 132, 21.6, 'n', { dx: 80, dy: 0, d: .4 });
  const tag = (tx, x, t0) => { const d = $('div', 'w l'); d.innerHTML = tx; d.style.cssText = `font-size:92px;background:${D};padding:4px 52px 14px;transform-origin:center;text-shadow:none`; S.add(f, d, { x, y: FY + 760, r: x > 0 ? 3 : -3 }, t => { const p = back((t - t0) / .3); return { s: p, o: cl((t - t0) / .06) }; }); }; tag('كتــاب', 230, 23.1); tag('تطبيــق', -230, 23.36); } });
// M: phone pendulum -> compass "looking for you"
scene({ a: 23.92, b: 27.78, bg: 'grey', cam: t => { const u = t - 23.92, q = settle(u, 3.4), p = eio((t - 25.86) / .5); return { s: 1 + .45 * q + .02 * u, r: -6 * q + 5 * p + .5 * u, x: -1500 * p }; }, build(S) {
  const a = S.layer(.7), L = S.layer(1), f = S.layer(1.1); const ringing = t => t > 25.3 && t < 25.95 ? 1 : 0;
  S.svg(a, 0, 120, 10, 10, [0, 1, 2, 3].map(i => `<circle r="${330 + i * 95}" fill="none" stroke="${D}" stroke-width="${12 - i * 2}" stroke-dasharray="${240 + i * 60} ${800 + i * 200}"/>`).join(''), t => { const p = cl((t - 25.3) / .55); return { o: t > 25.28 ? 1 - p * .6 : 0, s: .55 + .6 * eo(p), r: 60 * t }; });
  const P = $('div'); P.style.cssText = 'width:0;height:0'; P.innerHTML = `<svg width="10" height="10" style="overflow:visible;position:absolute;left:0;top:0"><path d="M0 0 C 26 300 -26 500 0 900" stroke="${K}" stroke-width="16" fill="none"/><path d="M0 0 C 26 300 -26 500 0 900" stroke="#777" stroke-width="4" fill="none" stroke-dasharray="8 12"/></svg><img src="img/phone_s.png" style="position:absolute;width:840px;left:-370px;top:850px;opacity:.5"><img src="img/phone.png" style="position:absolute;width:840px;left:-420px;top:800px">`;
  S.add(L, P, { x: 0, y: -1100 }, t => ({ r: 15 * Math.exp(-.55 * (t - 23.9)) * Math.cos((t - 23.9) * 3.1) + ringing(t) * 1.6 * Math.sin(t * 95) }));
  S.word(f, 'خلّيــه', 245, -720, 145, 23.96, '', {}); S.word(f, 'هو', -260, -720, 180, 24.26, 'r', {}); S.word(f, 'اللي', 330, 560, 130, 24.92, '', {}); S.word(f, 'يــــدقّ', -40, 730, 260, 25.32, 'r', { s0: 1.4, dy: 0, fn: t => ({ x: ringing(t) * 9 * Math.sin(t * 90) }) });
  const X = -1500; S.svg(a, X * .7, 170, 10, 10, [560, 470, 380, 290].map((r, i) => `<circle r="${r}" fill="none" stroke="${i % 2 ? D : K}" stroke-width="${i % 2 ? 14 : 5}" stroke-dasharray="${i % 2 ? r * 2.2 + ' ' + r : '3 20'}"/>`).join(''), t => ({ r: 110 * t }));
  S.svg(a, X * .7, 170, 10, 10, `<path d="M0 -640 L34 0 L0 90 L-34 0Z" fill="${D}"/><path d="M0 640 L34 0 L0 -90 L-34 0Z" fill="${K}"/>`, t => ({ r: -200 * (t - 25.9) - 60 * Math.sin((t - 26) * 5) }));
  S.img(L, 'bust', X + 10, 490, 580, t => ({ r: swing(t, 1.5, 2) }), [40, 50, .5]);
  S.word(f, 'وهو اللي', X * 1.1 + 120, -750, 125, 26.2, '', {}); S.word(f, 'يــــدوّر عليــك', X * 1.1 - 10, -575, 178, 26.76, 'r', { dx: 70, dy: 0, fit: 820 }); } });
// N: cream, red head on column, highlighter behind the huge black word, message bubbles falling
scene({ a: 27.78, b: 30.98, bg: 'cream', pulseOut: 0, cam: t => { const u = t - 27.78, q = settle(u, 3.6), e = eio((t - 29.0) / .6); return { s: 1 + .42 * q + .03 * u - .06 * e, r: 30 * q - .8 * u, y: 40 * e }; }, build(S) {
  const a = S.layer(.7), L = S.layer(1), m = S.layer(1.06), f = S.layer(1.1);
  S.svg(a, 0, 330, 10, 10, spikes(5, 900, 70, K, '#2c2c30'), t => ({ r: 14 * t, s: .5 + .5 * back((t - 27.9) / .6) }));
  S.img(L, 'column', 0, 990, 800, null, [60, 30, .5]); S.img(L, 'headred', 0, 235, 700, t => ({ y: -90 * settle(t - 27.78, 7), r: swing(t, .8, 2) }), [50, 50, .55]);
  S.svg(L, 0, 520, 10, 10, [[-150, 190], [-96, 330], [-20, 250], [70, 420], [140, 210]].map(([x, h], i) => `<path class="dr" data-h="${h}" data-i="${i}" stroke="#a20714" stroke-width="${16 - (i % 3) * 3}" stroke-linecap="round" d="M${x} 0 V${h}"/>`).join(''), null);
  S.update = t => S.el.querySelectorAll('.dr').forEach(d => { const h = +d.dataset.h, p = eo((t - 28.1 - d.dataset.i * .12) / 2.2); d.setAttribute('d', d.getAttribute('d').replace(/V.*/, 'V' + (h * p + .1))); d.style.opacity = p > .01 ? 1 : 0; });
  S.word(f, 'لأن', 330, -790, 100, 27.8, '', {});
  const hl = $('div'); hl.style.cssText = 'width:900px;height:200px;background:#ffe23d;border-radius:14px 30px 10px 26px;transform-origin:right'; S.add(f, hl, { x: 0, y: -585 }, t => { const p = eo((t - 28.02) / .34); return { sx: p, x: 450 * (1 - p), r: -2.5, o: t > 28.02 ? 1 : 0 }; });
  S.word(f, 'الصمــــــت', 0, -600, 285, 28.08, '', { s0: 1.35, dy: 0, d: .3 }); S.word(f, 'في وقتــه', -190, -400, 115, 28.5, 'r', {});
  for (let i = 0; i < 16; i++) { const x = ((i * 397) % 1100) - 550, t0 = 29.2 + (i * .071), w = 170 + (i * 53) % 130, red = i % 4 == 0; S.svg(i % 3 ? m : a, x, 0, 10, 10, `<path d="M${-w / 2} -46 h${w} a26 26 0 0 1 26 26 v40 a26 26 0 0 1 -26 26 h${-w + 40} l-34 34 v-34 h-6 a26 26 0 0 1 -26 -26 v-40 a26 26 0 0 1 26 -26Z" fill="${red ? D : '#fff'}" stroke="${K}" stroke-width="${red ? 0 : 4}"/>${[0, 1, 2].map(j => `<circle cx="${-34 + j * 34}" cy="0" r="9" fill="${red ? '#fff' : K}"/>`).join('')}`, t => { const u = t - t0; return { y: -1150 + 950 * u + 900 * u * u, r: -20 + i * 7 + 60 * u * (i % 2 ? 1 : -1), o: u > 0 ? 1 : 0 }; }); }
  const cap = $('div', 'w'); cap.innerHTML = 'أقوى من <span style="color:#fff;background:#8f0716;padding:0 22px 10px">ألــف رسالــة</span>'; cap.style.cssText = 'font-size:94px;background:#fff;padding:12px 30px 20px'; S.add(f, cap, { x: 0, y: 720, r: -2 }, t => { const p = eo((t - 29.1) / .35); return { o: cl((t - 29.1) / .1), y: 90 * (1 - p), b: 12 * (1 - p) }; }); } });
// O: end card
scene({ a: 30.62, b: 33.1, bg: 'black', pulseIn: 0, pulseOut: 0, iris: .34, fx: t => ({ ...iris(t, 30.62, .34) }), cam: t => { const u = t - 30.62, q = settle(u, 3.4); return { s: 1 + .28 * q + .02 * u, r: -7 * q }; }, build(S) {
  const g = S.layer(.4), a = S.layer(.7), L = S.layer(1), f = S.layer(1.1); const sm = $('img'); sm.src = 'img/smoke.png'; sm.style.width = '1800px'; S.add(g, sm, { x: 0, y: 0 }, t => ({ r: 5 * t }));
  S.svg(a, 0, 130, 10, 10, spikes(10, 820, 40, '#b90a1b', '#5b000b') + `<circle r="395" fill="#0a0506"/><g fill="none"><circle r="400" stroke="#ff1f30" stroke-width="34" opacity=".35" style="filter:blur(14px)"/><circle r="400" stroke="#ff4a55" stroke-width="8"/></g>`, t => ({ r: 16 * t, s: back((t - 30.75) / .55) }));
  const pr = $('img'); pr.src = 'img/product.png'; pr.style.width = '820px'; S.add(L, pr, { x: 0, y: 150 }, t => ({ s: .75 + .25 * back((t - 30.8) / .5), y: swing(t, 9, 2), r: swing(t, 1.2, 1.8) }));
  S.word(f, 'البــــاقة', 0, -700, 210, 30.84, 'l', { s0: 1.3, dy: 0 }); S.word(f, 'في البايــو', 0, -505, 150, 31.24, 'n', {});
  S.svg(f, 0, 690, 10, 10, `<path d="M0 -70 L64 0 H26 V70 H-26 V0 H-64Z" fill="#fff"/>`, t => ({ o: cl((t - 31.5) / .15), y: -26 * Math.abs(Math.sin((t - 31.5) * 5)) })); } });
document.fonts.load('700 100px M', 'سيكولوجية').then(() => { fitWords(); render(0); });
