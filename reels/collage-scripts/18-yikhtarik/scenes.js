const K = '#19191c', D = '#8f0716', W = i => WT[i] - .05, X = i => WT[i] - .13, TOTAL = +(WT[70] + 2.1).toFixed(2);
// 1 HOOK: everyone's hands up, where are you?
scene({ a: 0, b: X(10), bg: 'black', pulseIn: 0, cam: t => { const p = eio(t / 1.3), k = t > W(7) ? settle(t - W(7), 5) : 0; return { s: 1.6 - .55 * p + .015 * t + .16 * k, r: -5 * (1 - p) + 1.3 * k * Math.sin(t * 50), y: 120 * (1 - p) }; }, build(S) { full(S, 'p_hands'); const f = S.layer(0), z = W(5) - .1; tagBox(S, f, 'تبيــن تكونيــن رقــم 1 عنــده؟', 0, -770, 120, -1, '#fff', D, -2); ttl(S, f, 'وقّفــي تقوليــن:', 420, 190, W(5), 'l'); bub(S, f, 'مــو مشكلــة، روح', 0, 700, 180, W(7), { red: 1, r: -3 }); } });
// 2 he went out
scene({ a: X(10), b: X(15), bg: 'red', cam: pcam(X(10), { r: 5, k: [W(14)] }), build(S) { const a = S.layer(.55), L = S.layer(1), f = S.layer(0); rays(S, a, 0, 260); S.img(L, 'tux', 60, 380, 560, t => { const u = t - X(10); return { x: 90 * u, y: 8 * Math.sin(t * 9) }; }, [50, 60, .6]); ttl(S, f, 'طلــع مــع ربعــه', -790, 210, W(10), 'l'); bub(S, f, 'روح', -280, -440, 250, W(14), { left: 1, r: -4 }); } });
// 3 postponed
scene({ a: X(15), b: X(20), bg: 'grey', cam: pcam(X(15), { r: -5, k: [W(16), W(18)] }), build(S) { const a = S.layer(.7), L = S.layer(1), f = S.layer(0); ringBg(S, a, 0, 330, 480, X(15)); calendar(S, L, 'موعدنــا', 0, 330, 660, t => ({ s: back((t - X(15)) / .45), r: 5 + swing(t, 1, 2) })); strike(S, L, 0, 420, 640, W(16) + .2, '#ff1f33', 28); ttl(S, f, 'أجّــل موعدكــم', -790, 220, W(15)); bub(S, f, 'مــو مشكلــة', 0, -470, 210, W(18), { left: 1, r: -3 }); } });
// 4 you cried when the door closed
scene({ a: X(20), b: X(25), bg: 'black', cam: pcam(X(20), { r: 3, z: .5, g: .03, k: [W(23)], sh: 1 }), build(S) { full(S, 'p_blind', low); const f = S.layer(0); ttl(S, f, 'وبكيتــي', -790, 280, W(20), 'n', 1e9, 1); tagBox(S, f, 'أول مــا تسكّــر البــاب', 0, 760, 145, W(21), '#fff', D, -3); } });
// 5 tonight is for her
scene({ a: X(25), b: X(32), bg: 'cream', cam: pcam(X(25), { r: -6, k: [W(29)] }), build(S) { const a = S.layer(.7), L = S.layer(1), f = S.layer(0); sun(S, a, 0, 420, 780, X(25)); S.img(L, 'dial', -85, 460, 960, t => ({ r: swing(t, 1.5, 2) }), [50, 60, .55]); ttl(S, f, 'تخيّلــي يعتــذر منهــم', -800, 175, W(25)); bub(S, f, 'الليلــة لأم عيالــي ❤️', 0, -490, 180, W(29), { red: 1, r: -2 }); } });
// 6 maybe he doesn't know
scene({ a: X(32), b: X(38), bg: 'black', cam: pcam(X(32), { r: 4, z: .45, g: .025, k: [W(37)] }), build(S) { full(S, 'p_eyes'); const f = S.layer(0); ttl(S, f, 'ممكــن يكــون مــا يــدري', -790, 170, W(32), 'l'); ttl(S, f, 'إنــك تنتظرينهــا', -590, 220, W(36), 'n', 1e9, 1); } });
// 7 one night a week
scene({ a: X(38), b: X(49), bg: 'red', cam: pcam(X(38), { r: -5, k: [W(40), W(46)] }), build(S) { const a = S.layer(.55), L = S.layer(1), f = S.layer(0); rays(S, a, 0, 300); S.img(L, 'veilst', 0, 580, 1000, t => ({ r: swing(t, .8, 1.5) }), [50, 60, .6]); ttl(S, f, 'قولــي لــه:', -820, 140, W(38), 'l'); bub(S, f, 'أبــي ليلــة وحــدة فــي الأسبــوع لنــا', 0, -610, 115, W(40), { r: -2 }); bub(S, f, 'اختــار انــت اليــوم', 0, -350, 170, W(46), { red: 1, left: 1, r: 2 }); } });
// 8 let him choose
scene({ a: X(49), b: X(58), bg: 'black', cam: pcam(X(49), { r: 5, k: [W(50), W(55)] }), build(S) { const a = S.layer(.6), L = S.layer(1), f = S.layer(0); moon(S, a, 0, 160, 460, X(49)); smoke(S, a); S.img(L, 'noface', 0, 430, 820, t => ({ r: swing(t, .8, 1.5) }), 0); calendar(S, L, 'لنــا', 0, 560, 380, t => ({ s: back((t - W(50)) / .4), o: t > W(50) ? 1 : 0, r: -5 })); ttl(S, f, 'خلّيــه يختــار', -790, 230, W(49), 'l', W(51)); ttl(S, f, 'اللــي يختــاره بنفســه', -800, 180, W(52), 'l'); ttl(S, f, 'أسهــل يلتــزم فيــه', -600, 200, W(55), 'n', 1e9, 1); } });
bundle(X(58), X(67), { name: W(58), name2: W(59), book: W(61), book2: W(62), link: W(65) });
// 10 book your place
scene({ a: X(67), b: TOTAL + .1, bg: 'black', pulseOut: 0, cam: pcam(X(67), { r: -4, z: .5, g: .025, k: [W(70)], sh: 1 }), build(S) { full(S, 'p_mistred'); const f = S.layer(0); ttl(S, f, 'لا تنتظريــن دورك..', -780, 200, W(67), 'l'); tagBox(S, f, 'احجزيــه!', 0, 720, 260, W(70), '#fff', D, -3); } });
start();
