const TOTAL = 41.4, K = '#19191c', D = '#8f0716', W = i => WT[i] - .05;
// 1 HOOK: extreme eye on a phone screen -> pull back -> "صح؟" punch
scene({ a: 0, b: 3.4, bg: 'red', pulseIn: 0, pulseOut: 0, mv: t => t > 3.22 ? 4000 : 0, cam: t => { const p = eo(t / 1.0), k = settle(t - W(4), 7) * (t > W(4)), z = ei((t - 3.05) / .35); return { s: 2.5 - 1.5 * p + .05 * t + .2 * k + 3.2 * z, r: -9 + 8 * p + (t > W(4) ? 2 * Math.sin(t * 60) * k : 0) + 8 * z, x: -70 * (1 - p) - 90 * z, y: 330 * (1 - p) + 240 * z }; }, build(S) {
  const a = S.layer(.55), L = S.layer(1), f = S.layer(0); S.svg(a, -40, 60, 10, 10, spikes(8, 1050, 56, '#ff2a38', '#3a0005'), t => ({ r: 22 * t, s: .9 + .25 * settle(t - W(4), 5) * (t > W(4)) }));
  S.img(L, 'phone_eye', 50, 300, 1180, t => ({ r: swing(t, 1.4, 2.4), x: swing(t, 8, 1.7) }), [50, 60, .8]);
  S.word(f, 'فتحتي حسابها', 0, -740, 138, -1, 'l', {}); S.word(f, 'مــرة ثانيـــة', 0, -555, 200, W(2) - .1, 'l', { s0: 1.4, dy: 0 });
  tagBox(S, f, 'صــح؟', -200, 545, 235, W(4), '#fff', D, -7); } });
// 2 her profile: three "screenshots"
scene({ a: 3.4, b: 8.12, bg: 'red', pulseOut: 0, mv: t => 0, cam: t => { const u = t - 3.4, q = settle(u, 5), A = eio((t - W(7) + .12) / .32), B = eio((t - W(8) + .12) / .32), C = ei((t - 7.8) / .32); return { s: 1.12 + .5 * q + .4 * A - .06 * B + .015 * u, x: 0 + 20 * A - 10 * B - 2600 * C, y: -60 + 600 * A + 30 * B, r: 5 * q - 3 * A + 5 * B }; }, fx: t => ({}), build(S) {
  const a = S.layer(.5), L = S.layer(1), f = S.layer(1); S.svg(a, 0, 0, 10, 10, `<circle r="470" fill="none" stroke="#fff" stroke-width="3" opacity=".6"/><circle r="505" fill="none" stroke="#fff" stroke-width="2" stroke-dasharray="3 18" opacity=".8"/>`, t => ({ r: 14 * t }));
  S.img(L, 'her', 0, 480, 1300, t => ({ r: swing(t, .7, 1.8) }), [50, 60, .7]);
  circ(S, L, 30, -10, 720, 440, W(6) - .02, '#fff', W(7) - .1); circ(S, L, -15, 728, 330, 150, W(7) + .08, '#fff', W(8) - .1); circ(S, L, 60, 1000, 900, 420, W(8) + .08, '#fff');
  S.word(f, 'ناظــرتي', 230, -670, 130, W(5), 'l', { fn: t => ({ o: cl((t - W(5)) / .1) * (1 - cl((t - W(7) + .15) / .1)) }) }); S.word(f, 'شعـــرها', -60, -510, 230, W(6), 'l', { s0: 1.4, dy: 0, fit: 760, fn: t => ({ o: cl((t - W(6)) / .1) * (1 - cl((t - W(7) + .15) / .1)) }) });
  tagBox(S, f, 'وضحكتـــها', 0, 905, 120, W(7) + .05, D, '#fff', -3, W(8) - .1); tagBox(S, f, 'ولبســـها', 0, 1010, 150, W(8) + .05, D, '#fff', 3);
  const fl = $('div'); fl.style.cssText = 'width:3000px;height:4000px;background:#fff'; S.add(f, fl, { x: 0, y: 0 }, t => { let o = 0; for (const k of [6, 7, 8]) { const u = t - W(k) - .02; if (u > 0) o = Math.max(o, .85 * (1 - cl(u / .16))); } return { o }; }); } });
// 3 mirror -> crack
scene({ a: 8.12, b: 11.8, bg: 'grey', cam: t => { const u = t - 8.12, q = settle(u, 4), k = t > W(12) ? settle(t - W(12), 5) : 0, z = eio((t - 9.0) / 1.6); return { s: 1 + .45 * q + .1 * z + .22 * k + .02 * u, r: 6 * q - 1.5 * z + 2.5 * k * Math.sin(t * 70), x: 700 * settle(u, 9) + 14 * k * Math.sin(t * 95) }; }, build(S) {
  const a = S.layer(.6), L = S.layer(1), f = S.layer(1.1);
  S.svg(a, 20, -120, 10, 10, `<circle r="390" fill="${D}"/>` + `<circle r="470" fill="none" stroke="${K}" stroke-width="4"/>`, t => ({ s: back((t - 8.2) / .5) })); S.svg(a, -380, -330, 10, 10, stripes(80, K), t => ({ r: 20 * t }));
  const M = t => ({ r: swing(t, 1, 1.9) }); S.img(L, 'mirror', -170, 280, 920, M, [56, 60, .5]);
  S.svg(L, 24, -168, 10, 10, `<clipPath id="ov"><ellipse rx="172" ry="322"/></clipPath><g clip-path="url(#ov)">${cracks(330)}<path d="M0 0 L120 -330 L190 -120Z M0 0 L-170 90 L-120 260Z" fill="#fff" opacity=".35"/></g>`, t => ({ o: t > W(12) + .04 ? 1 : 0, ...M(t) })); shardsBurst(S, f, 24, -160, W(12) + .04, 16);
  const rd = $('div'); rd.style.cssText = 'width:3000px;height:4000px;background:rgba(110,0,10,1);mix-blend-mode:multiply'; S.add(f, rd, { x: 0, y: 0 }, t => ({ o: .75 * cl((t - W(12) - .02) / .15) }));
  S.word(f, 'وبعدين ناظــرتي', -20, -700, 105, W(9), '', { fn: t => ({ o: cl((t - W(9)) / .1) * (1 - cl((t - W(12) + .02) / .06)) }) }); S.word(f, 'نفســــك', 0, -565, 180, W(11), 'r', { fn: t => ({ o: cl((t - W(11)) / .12) * (1 - cl((t - W(12) + .02) / .06)) }) });
  S.word(f, 'وخســــرتي', 0, 540, 250, W(12), 'l', { s0: 1.6, dy: 0 }); } });
// 4 unfair scale: her best photo vs your worst day
scene({ a: 11.8, b: 16.92, bg: 'cream', cam: t => { const u = t - 11.8, q = settle(u, 3.6), A = eio((t - W(16) + .15) / .5), B = eio((t - W(19) + .15) / .5), C = eio((t - 15.95) / .55); return { s: 1 + .4 * q + .3 * A - .3 * C + .015 * u, r: 18 * q - 3 * A + 6 * B - 3 * C, x: -250 * A + 500 * B - 250 * C, y: 60 * A + 70 * B - 130 * C }; }, build(S) {
  const a = S.layer(.7), L = S.layer(1), f = S.layer(1.08); const tilt = t => 11 * eio((t - W(19)) / .5) + swing(t, 1.3, 2.2) - 5 * eo((t - W(16)) / .5) * (1 - eio((t - W(19)) / .5));
  S.svg(a, 0, 120, 10, 10, spikes(6, 980, 60, K, '#38383c'), t => ({ r: 12 * t, s: back((t - 11.9) / .6) })); S.svg(a, 0, 120, 10, 10, `<circle r="330" fill="${D}"/>`, t => ({ s: back((t - 12) / .5) }));
  S.img(L, 'scale', 0, 420, 1010, t => ({ r: tilt(t) * .45 }), [40, 50, .45]);
  const pol = (n, x, y, w, ix, iy, bg, t0, dir, dark) => { const d = $('div'); d.style.cssText = `width:${w}px;height:${w * 1.2}px;background:#fff;padding:22px;box-shadow:24px 34px 50px rgba(0,0,0,.45)`; d.innerHTML = `<div style="width:100%;height:84%;overflow:hidden;position:relative;background:${bg}"><img src="img/${n}.png" style="position:absolute;width:${w * .92}px;left:${ix}px;top:${iy}px;${dark ? 'filter:brightness(.45) contrast(1.1)' : ''}">${dark ? '<svg style="position:absolute;inset:0;width:100%;height:100%" viewBox="0 0 400 420"><path d="M20 60 L380 120 L30 170 L370 230 L40 290 L360 350 L30 390" fill="none" stroke="#b10a1a" stroke-width="9" opacity=".85"/></svg>' : ''}</div>`; S.add(L, d, { x, y }, t => ({ y: -900 * settle(t - t0, 9) * (t > t0 ? 1 : 0) + dir * tilt(t) * 9, r: dir * -5 + swing(t, 1.4, 2 + dir), o: cl((t - t0) / .05) })); };
  pol('her', -250, 40, 400, -8, 26, 'radial-gradient(#ff4450,#7a0010)', W(16), -1, 0); pol('head', 270, 40, 400, -4, 24, '#3a3a3e', W(19), 1, 1);
  S.word(f, 'بس انتي قــارنتي', 0, -800, 125, W(13), '', { fn: t => ({ o: cl((t - W(13)) / .12) * (1 - cl((t - 15.9) / .1)) }) }); S.word(f, 'أحلــى صــورة عنــدها', -280, -430, 112, W(16), 'r', { fit: 640, fn: t => ({ o: cl((t - W(16)) / .12) * (1 - cl((t - W(19) + .2) / .12)) }) }); S.word(f, 'بأتعــب يــوم عنــدك', 285, -430, 112, W(19), '', { fit: 640, fn: t => ({ o: cl((t - W(19)) / .12) * (1 - cl((t - 15.9) / .12)) }) }); } });
// 5 "this isn't comparison, it's injustice"
scene({ a: 16.92, b: 20.0, bg: 'black', pulseOut: 0, mv: t => t > 19.75 ? 6000 : 0, cam: t => { const u = t - 16.92, q = settle(u, 4), k = t > W(26) ? settle(t - W(26), 5) : 0; return { s: 1 + .3 * q + .3 * k + .02 * u, r: -4 * q + 2 * k * Math.sin(t * 65), y: -2100 * ei((t - 19.74) / .26) }; }, build(S) {
  const g = S.layer(.5), L = S.layer(1), f = S.layer(1.05); smoke(S, g); S.img(g, 'scale', 0, 260, 1500, t => ({ r: 9 + 40 * ei((t - W(26)) / 1.6), y: 1500 * ei((t - W(26) - .1) / 1.4), o: .55 }), 0); shardsBurst(S, L, 0, 80, W(26), 20);
  S.word(L, 'هذي مو مقــارنة', 0, -480, 165, W(22), 'l', {}); const st = S.svg(f, 0, -470, 10, 10, `<path class="ds" d="M70 -10 C-60 26 -250 -30 -430 16" fill="none" stroke="#ff2433" stroke-width="18" stroke-linecap="round" pathLength="1" stroke-dasharray="1"/>`, t => ({ o: t > 17.95 ? 1 : 0 })); S.hooks.push(t => st.querySelector('.ds').style.strokeDashoffset = 1 - eo((t - 17.95) / .25));
  S.word(L, 'هــذا', 0, -190, 150, W(25), 'l', {}); for (let i = 2; i > 0; i--) for (const s of [1, -1]) S.word(L, 'ظلــــــم', 0, 110 + s * i * 260, 370, W(26) + .06 * i, 'n', { s0: 1.5, dy: 0, fn: t => ({ o: cl((t - W(26) - .06 * i) / .1) * .4 / i, b: 6 * i }) });
  S.word(L, 'ظلــــــم', 0, 110, 370, W(26), 'ice', { s0: 1.9, dy: 0, d: .3 }); } });
// 6 empty hand
scene({ a: 20.0, b: 22.0, bg: 'grey2', cam: t => { const u = t - 20, q = settle(u, 4.5); return { s: 1 + .4 * q + .03 * u, r: 6 * q - u, y: 500 * settle(u, 10) }; }, build(S) {
  const a = S.layer(.6), L = S.layer(1), f = S.layer(1.1); S.svg(a, 60, 90, 10, 10, [430, 340, 250].map((r, i) => `<circle r="${r}" fill="none" stroke="${i % 2 ? D : K}" stroke-width="${i % 2 ? 9 : 4}" stroke-dasharray="${i % 2 ? '' : '4 18'}"/>`).join(''), t => ({ r: 30 * t, s: back((t - 20.05) / .5) }));
  S.img(L, 'handL', -80, 420, 1150, t => ({ x: -500 * settle(t - 20, 6), y: swing(t, 10, 2) }), [40, 60, .55]);
  S.word(f, 'هي ما أخــذت', 60, -760, 150, W(27), '', {}); S.word(f, 'منــك', 300, -580, 180, W(30), 'r', {}); S.word(f, 'شـــي', -230, -570, 230, W(31), 'r', { s0: 1.4, dy: 0 }); } });
// 7 you give her your confidence: petals stream from the head to the phone (one canvas)
scene({ a: 22.0, b: 25.96, bg: 'grey', pulseOut: 0, cam: t => { const u = t - 22, q = settle(u, 4), p = eio((t - 23.35) / .55); return { x: -1400 * p, y: -900 * p, s: 1 + .4 * q + .02 * u - .15 * Math.sin(Math.PI * p), r: 5 * q + 5 * p }; }, build(S) {
  const a = S.layer(.7), L = S.layer(1), f = S.layer(1.1), X = -1400, Y = -900; S.svg(a, 0, 0, 10, 10, `<path d="M700 1500 C 600 600 100 700 -200 250 S -700 -300 -980 -560 S -1500 -900 -2100 -900" fill="none" stroke="${K}" stroke-width="90" opacity=".16"/>`, null);
  S.svg(L, 0, 230, 10, 10, petals(9, 600, 100, D), t => ({ r: 26 * t, s: back((t - 22.05) / .5) * (1 - .75 * cl((t - 22.4) / 1.3)) })); S.img(L, 'head', 0, 400, 740, t => ({ o: 1 - .6 * cl((t - 22.5) / 1.1), r: swing(t, 1, 2) }), [44, 50, .5]);
  S.img(L, 'phone_her', X + 50, Y + 330, 1130, t => ({ r: swing(t, 1.4, 2.2), s: 1 + .05 * Math.sin(t * 16) * (t > 24.4) }), [50, 60, .6]);
  for (let i = 0; i < 46; i++) { const t0 = 22.35 + i * .062, c = i % 3 ? D : '#d3172a'; S.svg(i % 4 ? L : f, 0, 0, 10, 10, `<path d="M0 -26 C20 -14 18 16 0 28 C-18 16 -20 -14 0 -26Z" fill="${c}"/>`, t => { const u = cl((t - t0) / 1.35), e = u * u * (3 - 2 * u), j = Math.sin(i * 7.3) * 170 * Math.sin(Math.PI * u); return { x: lerp((i * 71) % 420 - 210, X - 20, e) + j, y: lerp(((i * 113) % 500), Y + 200, e) - j * .8, r: 400 * u + i * 40, s: (1.4 - .8 * u) * (.8 + (i % 5) * .16), o: u > 0 && u < 1 ? 1 : 0 }; }); }
  S.word(f, 'بس كــل مــرة', 60, -790, 125, W(32), '', {}); S.word(f, 'تفتحيــن حســابها', 0, -625, 165, W(35), 'r', { dx: 70, dy: 0 });
  S.word(f, 'انتي تعطينــها', X * 1.1, Y * 1.1 - 780, 135, W(37), '', { r: -5 }); S.word(f, 'مــن ثقتــــك', X * 1.1, Y * 1.1 - 610, 210, W(39), 'r', { r: -5, s0: 1.4, dy: 0 }); } });
// 8 close the page
scene({ a: 25.96, b: 27.72, bg: 'black', pulseIn: 0, pulseOut: 0, mv: t => t > 26.95 && t < 27.4 ? 1500 : 0, cam: t => { const u = t - 25.96; return { s: 1.12 + .25 * settle(u, 6) - .04 * u, r: 2 * u }; }, build(S) {
  const g = S.layer(.5), L = S.layer(1), f = S.layer(1.08); smoke(S, g); const fall = t => { const p = ei((t - 26.95) / .6); return { y: 2300 * p, r: swing(t, 1.4, 2.2) + 50 * p }; };
  S.img(L, 'phone_her', 50, 330, 1130, t => ({ ...fall(t), o: t < W(42) + .08 ? 1 : 0 }), 0); S.img(L, 'phone_off', 50, 330, 1130, t => ({ ...fall(t), o: t >= W(42) + .08 ? 1 : 0 }), 0);
  const fl = $('div'); fl.style.cssText = 'width:3000px;height:4000px;background:#fff'; S.add(f, fl, { x: 0, y: 0 }, t => { const u = t - W(42) - .08; return { o: u > 0 ? .8 * (1 - cl(u / .14)) : 0 }; });
  S.word(f, 'سكّــري', 0, -690, 170, W(41), 'l', {}); S.word(f, 'الصفحــــة', 0, -480, 230, W(42), 'l', { s0: 1.4, dy: 0 }); } });
// 9 open your own page
scene({ a: 27.4, b: 29.36, bg: 'cream', pulseIn: 0, iris: .36, fx: t => iris(t, 27.4, .36), cam: t => { const u = t - 27.4, q = settle(u, 3.4); return { s: 1 + .35 * q + .03 * u, r: -12 * q + u }; }, build(S) {
  const a = S.layer(.65), L = S.layer(1), f = S.layer(1.1); S.svg(a, 0, 120, 10, 10, petals(14, 640, 84, D) + '<circle r="330" fill="#f6f1e2"/>', t => ({ r: 14 * t, s: .4 + .6 * back((t - 27.6) / .7) }));
  S.img(L, 'head', 0, 170, 640, t => { const p = eo((t - 27.62) / .7); return { y: 520 * (1 - p), s: .6 + .4 * p, r: swing(t, 1, 2) }; }, [40, 44, .45]); S.img(L, 'book', 30, 620, 1080, t => ({ r: -4 + swing(t, 1, 1.6), y: 200 * settle(t - 27.4, 7) }), [30, 50, .5]);
  S.word(f, 'وافتحي', 0, -800, 130, W(43), '', {}); S.word(f, 'صفحتــك انتي', 0, -635, 205, W(44), 'r', { s0: 1.35, dy: 0 }); } });
// 10 bundle
scene({ a: 29.36, b: 36.86, bg: 'grey', cam: t => { const u = t - 29.36, q = settle(u, 3), A = eio((t - W(49) + .1) / .55), B = eio((t - W(52) + .1) / .6); return { s: 1.42 + .35 * q - .42 * B + .012 * u, x: -170 * (1 - A) * (1 - 0) + 250 * A - 250 * B, y: 90 * (1 - B), r: 8 * q - 3 * (1 - A) + 4 * A - 4 * B }; }, build(S) {
  const a = S.layer(.7), L = S.layer(1), f = S.layer(1); S.svg(a, 0, 130, 10, 10, petals(12, 720, 92, D) + `<circle r="350" fill="#e9e9e9"/><circle r="392" fill="none" stroke="${D}" stroke-width="6"/>`, t => ({ r: 9 * t, s: .5 + .5 * back((t - 29.4) / .6) }));
  product(S, L, 0, 130, 880, 29.4); const vis = (t0, t1) => t => ({ o: cl((t - t0) / .12) * (1 - cl((t - t1) / .12)) });
  tagBox(S, f, 'كتــاب سيكولوجيــة السيطــرة', -165, -330, 50, W(46), '#fff', D, -3, W(49) - .1); tagBox(S, f, 'وتطبيــق طوارئ العلاقــة', 250, -330, 54, W(49), '#fff', D, 3, W(52) - .1);
  S.word(f, 'باقــــة', 0, -790, 150, W(52), '', {}); S.word(f, 'الهــالة المسيطــرة', 0, -615, 190, W(54), 'r', { s0: 1.3, dy: 0 }); tagBox(S, f, 'الرابط بالبايــو', 0, 610, 115, W(56)); } });
// 11 last line: slow, quiet
scene({ a: 36.86, b: 41.5, bg: 'cream', pulseOut: 0, cam: t => { const u = t - 36.86, q = settle(u, 2.2); return { s: 1.02 + .3 * q + .025 * u, r: -10 * q + .5 * u }; }, build(S) {
  const a = S.layer(.65), L = S.layer(1), f = S.layer(1.08); S.svg(a, 20, -60, 10, 10, `<circle r="480" fill="${D}"/>` + `<circle r="530" fill="none" stroke="${K}" stroke-width="3" stroke-dasharray="4 18"/>`, t => ({ s: .6 + .4 * back((t - 36.95) / .7), r: 8 * t }));
  S.img(L, 'mirror', -170, 400, 900, t => ({ r: swing(t, 1, 1.4), y: 200 * settle(t - 36.86, 4) }), [56, 60, .5]);
  S.word(f, 'ما راح تلقيــن', 0, -720, 125, W(58), '', { d: .5 }); const hl = $('div'); hl.style.cssText = 'width:680px;height:180px;background:#ffe23d;border-radius:14px 30px 10px 26px'; S.add(f, hl, { x: 0, y: -545 }, t => { const p = eio((t - W(61) + .05) / .5); return { sx: p, x: 340 * (1 - p), r: -2, o: p > 0 ? 1 : 0 }; }); S.word(f, 'نفســــك', 0, -560, 230, W(61), '', { d: .4, dy: 20 });
  tagBox(S, f, 'في حســاب غيــرك', 0, 590, 102, W(62)); } });
start();
