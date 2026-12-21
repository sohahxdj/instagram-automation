const TOTAL = 45.6, K = '#19191c', D = '#8f0716', W = i => WT[i] - .05;
const peak = 'polygon(4% 62%,8% 40%,20% 22%,33% 14%,48% 2%,60% 6%,72% 9%,84% 24%,96% 34%,100% 58%,86% 66%,74% 60%,62% 70%,48% 64%,36% 72%,22% 63%,12% 70%)';
// 1 HOOK: she carries a mountain on her head, face cracking
scene({ a: 0, b: 5.92, bg: 'red', pulseIn: 0, cam: t => { const p = eio((t - .05) / 1.15), A = t > W(3) ? settle(t - W(3), 6) : 0, k = t > W(10) ? settle(t - W(10), 4) : 0, z = eio((t - W(7) + .1) / .5); return { s: 2.3 - 1.3 * p + .12 * A + .55 * z + .25 * k + .012 * t, y: 330 * (1 - p) + 210 * z, r: -6 * (1 - p) + 2.2 * (A + k) * Math.sin(t * 62), x: 0 }; }, build(S) {
  const a = S.layer(.55), L = S.layer(1), f = S.layer(0); S.svg(a, 0, 100, 10, 10, spikes(10, 1150, 52, '#ff2a38', '#3a0005'), t => ({ r: 10 * t }));
  const sh = t => ({ x: 3 * Math.sin(t * 47), r: .5 * Math.sin(t * 2) }); S.img(L, 'head', 0, 660, 900, sh, [50, 60, .75]); const m = S.img(L, 'mountain', 0, -85, 1160, t => ({ y: -70 * settle(t, 5) + 26 * eo((t - W(10)) / .15) + 4 * Math.sin(t * 41), r: swing(t, 1.1, 1.9) }), 0); m.style.clipPath = peak;
  const c1 = S.svg(L, -190, 400, 10, 10, cracks(170, '#0a0a0c').replace(/<path d="M-40[^>]*>/, ''), t => ({ o: t > W(10) ? .9 : 0, s: .3 + .35 * eo((t - W(10)) / .15), x: 3 * Math.sin(t * 47) }));
  S.svg(L, 122, 275, 10, 10, `<path class="ds" d="M0 0 C6 60 -10 120 6 190 C14 250 -4 300 8 360" fill="none" stroke="#e0182a" stroke-width="13" stroke-linecap="round" pathLength="1" stroke-dasharray="1"/>`, t => ({ o: t > W(7) ? 1 : 0, x: 3 * Math.sin(t * 47) })); S.hooks.push(t => S.el.querySelectorAll('.ds')[0].style.strokeDashoffset = 1 - eo((t - W(7)) / 1.2)); shardsBurst(S, L, 60, 450, W(10), 14);
  tagBox(S, f, 'الكــل يقول عنك', 0, -740, 130, -1, D, '#fff', -2, W(4) - .1); S.word(f, 'قـــــوية', 0, 620, 300, W(3), 'l', { s0: 1.6, dy: 0, fn: until(W(3), W(4) - .1) }); tagBox(S, f, 'ومــا أحــد ســأل', 0, -740, 135, W(4), '#fff', D, 2, W(7) - .05); tagBox(S, f, 'مــن متى وانتي', 0, -740, 140, W(7), D); tagBox(S, f, 'تعبــانة؟', 0, 600, 240, W(10), '#fff', D, -4); } });
// 2 everyone's problems pile on her
scene({ a: 5.92, b: 8.1, bg: 'cream', cam: t => { const u = t - 5.92, q = settle(u, 4.5); return { s: 1 + .4 * q + .04 * u, r: 6 * q - 1.5 * u }; }, build(S) {
  const a = S.layer(.7), L = S.layer(1), f = S.layer(0); S.svg(a, 0, 120, 10, 10, petals(11, 720, 95, D), t => ({ r: 20 * t, s: back((t - 5.95) / .5) })); S.img(L, 'head', 0, 470, 700, t => ({ y: 60 * cl((t - 6.3) / 1.5), r: swing(t, 1.4, 6) }), [44, 50, .5]);
  [['ساعديني', -270, -260, 72, -8, 1], ['وش أسوي؟', 290, -200, 70, 7, 0], ['محتاجتك ضروري', -210, 20, 62, 5, 0], ['لحّقي علي', 300, 70, 70, -6, 1], ['أبي رأيك', -300, 300, 72, -5, 1], ['تكفين تعالي', 270, 350, 66, 6, 0], ['وينك؟', -20, 560, 92, -3, 1], ['بس دقيقة', 20, -110, 66, 3, 0]].forEach((b, i) => bub(S, L, b[0], b[1], b[2], b[3], 6.1 + i * .19, { red: b[5], r: b[4], left: i % 2 }));
  S.word(f, 'لأنك تحلّيــن', 0, -790, 130, W(11), '', {}); S.word(f, 'مشــاكل الكــل', 0, -615, 200, W(13), 'r', { s0: 1.35, dy: 0 }); } });
// 3 painted smile "I'm fine"
scene({ a: 8.1, b: 11.35, bg: 'black', cam: t => { const u = t - 8.1, q = settle(u, 4), p = eio((t - W(16) + .1) / .5); return { s: 1.55 + .4 * q - .4 * p + .02 * u, y: 40 * (1 - p), r: -5 * q + 3 * p }; }, build(S) {
  const g = S.layer(.5), L = S.layer(1), f = S.layer(0); smoke(S, g); S.svg(g, 0, 60, 10, 10, `<circle r="460" fill="#a10a1a"/>`, t => ({ s: back((t - 8.12) / .5) })); S.img(L, 'head', 0, 400, 860, t => ({ r: swing(t, .8, 1.8) }), [44, 50, .6]);
  const e = S.svg(L, 5, 235, 10, 10, `<path class="sm" d="M-150 -50 C-90 85 95 85 155 -58" fill="none" stroke="#ff1f33" stroke-width="24" stroke-linecap="round" pathLength="1" stroke-dasharray="1"/>`, t => ({ o: t > W(15) ? 1 : 0, r: swing(t, .8, 1.8) })); S.hooks.push(t => e.querySelector('.sm').style.strokeDashoffset = 1 - eio((t - W(15)) / .5));
  S.word(f, 'وتضحكيــن', 0, -700, 200, W(15), 'l', { fn: until(W(15), W(16) - .1) }); S.word(f, 'وتقوليــن:', 0, -750, 150, W(16), 'l', {}); bub(S, f, 'أنــا بخيــر', 0, -545, 150, W(17), { r: -3 }); } });
// 4 they believed; tiredness invisible
scene({ a: 11.35, b: 15.25, bg: 'black', cam: t => { const u = t - 11.35, q = settle(u, 4); return { s: 1 + .4 * q + .03 * u, r: 4 * q }; }, build(S) {
  const g = S.layer(.5), L = S.layer(1), f = S.layer(0); smoke(S, g); S.img(L, 'shush', 0, 260, 960, t => ({ o: 1 - .93 * cl((t - W(21)) / 1.5), b: 26 * cl((t - W(21) - .3) / 1.4) }), 0);
  S.word(f, 'ليــن', 0, -780, 130, W(19), 'l', { fn: until(W(19), W(21) - .1) }); S.word(f, 'صدّقــــوك', 0, -590, 240, W(20), 'l', { s0: 1.4, dy: 0, fn: until(W(20), W(21) - .1) }); S.word(f, 'وصــار تعبــك', 0, -120, 190, W(21), 'l', {}); S.word(f, 'مــا ينشــاف', 0, 110, 250, W(23), 'n', { fn: t => ({ o: cl((t - W(23)) / .1) * (1 - .8 * cl((t - 14.6) / .6)), b: 10 * cl((t - 14.6) / .6) }) }); } });
// 5 strong and need a hug
scene({ a: 15.25, b: 18.65, bg: 'grey', cam: t => { const u = t - 15.25, q = settle(u, 3.6), k = eio((t - W(28)) / .7); return { s: 1 + .35 * q + .12 * k + .01 * u, r: 5 * q, x: 60 * k }; }, build(S) {
  const a = S.layer(.7), L = S.layer(1), f = S.layer(0); S.svg(a, 60, 80, 10, 10, `<g transform="scale(1.9)">${heart(D)}</g>`, t => ({ s: (.3 + .7 * back((t - W(28)) / .5)) * (1 + .03 * Math.sin(t * 7)), o: cl((t - W(28)) / .1) }));
  S.img(L, 'hug', 30, 530, 1280, t => ({ y: 420 * settle(t - 15.25, 5), r: swing(t, .7, 1.7) }), [40, 50, .5]); S.word(f, 'ممكــن تكونيــن قــوية', 0, -780, 115, W(25), '', {}); S.word(f, 'وتحتــاجين حضــن', 0, -600, 200, W(28), 'r', { s0: 1.3, dy: 0 }); } });
// 6 the queen bows
scene({ a: 18.65, b: 22.55, bg: 'cream', cam: t => { const u = t - 18.65, q = settle(u, 4); return { s: 1 + .4 * q + .02 * u, r: -8 * q }; }, build(S) {
  const a = S.layer(.7), L = S.layer(1), f = S.layer(0); S.svg(a, 0, 180, 10, 10, spikes(8, 1000, 56, K, '#38383c') + `<circle r="360" fill="${D}"/>`, t => ({ r: 14 * t, s: back((t - 18.7) / .5) })); S.img(L, 'queen', 0, 400, 520, t => ({ r: 17 * eio((t - W(34)) / .8) + swing(t, 1, 2), y: 40 * eio((t - W(34)) / .8) }), [44, 50, .55]);
  S.word(f, 'ممكــن تكونيــن قــوية', 0, -790, 110, W(30), '', {}); S.word(f, 'وتقوليــن:', 0, -640, 130, W(33), 'r', {}); bub(S, f, 'مــا أقــدر اليــوم', 0, -430, 120, W(34), { red: 1, r: -3 }); } });
// 7a strength isn't never falling
scene({ a: 22.55, b: 25.45, bg: 'dark', cam: t => { const u = t - 22.55, q = settle(u, 4), k = t > 24.75 ? settle(t - 24.75, 6) : 0; return { s: 1 + .3 * q + .15 * k + .02 * u, r: 2 * k * Math.sin(t * 65) }; }, build(S) {
  const g = S.layer(.5), L = S.layer(1), f = S.layer(0); smoke(S, g); S.img(L, 'queen', -40, 330, 520, t => { const p = ei((t - W(40)) / .55); return { r: 88 * p, x: 80 * p, y: 330 * p }; }, 0); shardsBurst(S, L, 0, 780, 24.72, 16);
  S.word(f, 'القــــوة', 0, -720, 230, W(37), 'l', { s0: 1.3, dy: 0 }); S.word(f, 'مو إنك مــا تطيحيــن', 0, -510, 135, W(38), 'l', {}); strike(S, f, 0, -500, 860, 24.75, '#ff2433'); } });
// 7b saying "I'm tired"
scene({ a: 25.45, b: 29.75, bg: 'red', cam: t => { const u = t - 25.45, q = settle(u, 4), k = t > W(45) ? settle(t - W(45), 4) : 0; return { s: 1 + .35 * q + .25 * k + .012 * u, r: 5 * q - 4 * k }; }, build(S) {
  const a = S.layer(.65), L = S.layer(1), f = S.layer(0); S.svg(a, 0, 260, 10, 10, petals(12, 900, 105, '#ff2a38') + '<circle r="380" fill="#5e000c"/>', t => ({ r: 14 * t, s: .5 + .5 * back((t - 25.5) / .6) })); S.img(L, 'head', 0, 600, 800, t => ({ r: swing(t, 1.2, 1.7), y: 200 * settle(t - 25.45, 5) }), [44, 50, .65]);
  S.word(f, 'القــوة إنك تقوليــن', 0, -790, 120, W(42), 'l', {}); S.word(f, 'تعبــــت', 0, -560, 330, W(45), 'ice', { s0: 1.7, dy: 0 }); tagBox(S, f, 'ومــا تستحيــن', 0, 640, 135, W(46), '#fff', D, -3); } });
// 8 a rose for you
scene({ a: 29.75, b: 31.72, bg: 'grey2', cam: t => { const u = t - 29.75, q = settle(u, 4.5); return { s: 1 + .4 * q + .03 * u, r: -6 * q }; }, build(S) {
  const a = S.layer(.7), L = S.layer(1), f = S.layer(0); S.svg(a, 0, 160, 10, 10, `<circle r="420" fill="${D}"/><circle r="470" fill="none" stroke="${K}" stroke-width="4"/>`, t => ({ s: back((t - 29.8) / .5) })); S.img(L, 'rose', 0, 270, 860, t => ({ y: -700 * settle(t - 29.85, 6) + swing(t, 8, 2), r: swing(t, 2, 2) }), [40, 60, .5]);
  S.word(f, 'خــذي شــي', 0, -770, 160, W(48), '', {}); S.word(f, 'لــك هالمــرة', 0, -580, 220, W(50), 'r', { s0: 1.35, dy: 0 }); } });
bundle(31.72, 40.25, { book: W(55), app: W(58), all: W(61), name: W(52), name2: W(53), link: W(61) });
// 9 even the mountain
scene({ a: 40.25, b: 45.7, bg: 'grey', pulseOut: 0, cam: t => { const u = t - 40.25, q = settle(u, 2.4), p = eio((t - W(65) + .1) / 1.1); return { s: 1.3 + .3 * q - .3 * p + .012 * u, y: -130 * (1 - p), r: 6 * q }; }, build(S) {
  const a = S.layer(.7), L = S.layer(1), f = S.layer(0); S.svg(a, 0, 0, 10, 10, `<circle r="470" fill="${D}"/><circle r="520" fill="none" stroke="${K}" stroke-width="3" stroke-dasharray="4 18"/>`, t => ({ s: .6 + .4 * back((t - 40.3) / .7), r: 7 * t }));
  S.img(L, 'handL', -150, 640, 1200, t => ({ y: 900 * (1 - eo((t - W(65)) / .9)) + swing(t, 5, 1.8) }), [40, 60, .5]); const m = S.img(L, 'mountain', 40, 200, 1080, t => ({ y: swing(t, 5, 1.8), r: 5 * (1 - eio((t - W(65)) / .9)) }), 0); m.style.clipPath = peak;
  S.word(f, 'حتــى الجبــل', 0, -760, 190, W(63), '', { d: .5 }); hilite(S, f, 0, -555, 940, 150, W(67)); S.word(f, 'يحتــاج أحــد يسنــد عليــه', 0, -565, 130, W(65), '', { d: .6, dy: 20 }); } });
start();
