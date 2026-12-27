const K = '#19191c', D = '#8f0716', W = i => WT[i] - .05, X = i => WT[i] - .13, TOTAL = +(WT[70] + 2.1).toFixed(2);
// 1 HOOK: raven over her cake, the candle dies
scene({ a: 0, b: X(3), bg: 'black', pulseIn: 0, cam: t => { const p = eio(t / 1.2); return { s: 1.5 - .5 * p + .02 * t, r: 5 * (1 - p), y: 100 * (1 - p) }; }, build(S) { const a = S.layer(.6), L = S.layer(1), f = S.layer(0); moon(S, a, 0, 0, 500, -1); smoke(S, a); S.img(L, 'raven', -170, -90, 900, t => ({ r: swing(t, 1.5, 2.4) }), 0); S.img(L, 'cake', 0, 560, 860, t => ({ y: 8 * Math.sin(t * 2) }), 0); tagBox(S, f, 'نســى عيــد ميــلادك', 0, -760, 150, -1, '#fff', D, -2); } });
// 2 and you tested him
scene({ a: X(3), b: X(8), bg: 'black', cam: pcam(X(3), { r: -5, k: [W(4)], sh: 1 }), build(S) { full(S, 'p_mirror', low); const f = S.layer(0); ttl(S, f, 'وانتــي', -800, 170, W(3), 'l'); ttl(S, f, 'اختبرتيــه!', -580, 280, W(4), 'n', 1e9, 1); tagBox(S, f, 'بــدل مــا تذكّرينــه', 0, 760, 145, W(5), '#fff', D, -3); } });
// 3 silent all day
scene({ a: X(8), b: X(12), bg: 'black', cam: pcam(X(8), { r: 3, z: .4, g: .03 }), build(S) { full(S, 'p_blind'); const f = S.layer(0); ttl(S, f, 'سكتــي طــول اليــوم', -790, 190, W(8), 'l'); tagBox(S, f, 'تنتظريــن..', 0, 740, 170, W(11), D, '#fff', -3); } });
// 4 each time his phone rings
scene({ a: X(12), b: X(19), bg: 'red', cam: pcam(X(12), { r: 6, k: [W(14), W(18)] }), build(S) { const a = S.layer(.55), L = S.layer(1), f = S.layer(0); rays(S, a, 0, 330); S.img(L, 'dial', -105, 400, 1000, t => ({ r: ring(t, W(14)) }), [50, 60, .6]); ttl(S, f, 'وكــل مــا رن جوالــه', -800, 180, W(12), 'l'); bub(S, f, 'الحيــن بيقولهــا!', 0, -520, 180, W(17), { r: -3 }); } });
// 5 night came
scene({ a: X(19), b: X(23), bg: 'black', cam: pcam(X(19), { r: 0, z: .45, g: .03, k: [W(22)], sh: 1 }), build(S) { full(S, 'p_mistred'); const f = S.layer(0); ttl(S, f, 'وجــا الليــل..', -790, 210, W(19), 'l'); ttl(S, f, 'ومــا قالهــا', -550, 290, W(21), 'l', 1e9, 1); } });
// 6 the dream
scene({ a: X(23), b: X(34), bg: 'black', cam: pcam(X(23), { r: -5, k: [W(26), W(30)] }), build(S) { const a = S.layer(.7), L = S.layer(1), f = S.layer(0); moon(S, a, 0, 330, 500, X(23)); smoke(S, a); S.img(L, 'cake', 0, 440, 940, fly(W(25), 0, 900), [44, 54, .5]); ttl(S, f, 'تخيّلــي السنــة الجايــة', -800, 170, W(23), 'l'); tagBox(S, f, 'كيكــة', -330, -80, 120, W(26), D, '#fff', -5, W(28)); tagBox(S, f, 'وشمعــة', 330, -80, 120, W(27), K, '#fff', 4, W(28)); bub(S, f, 'هاليــوم يومــي أنــا بعــد', 0, -510, 160, W(30), { red: 1, left: 1, r: -2 }); } });
// 7 a week before
scene({ a: X(34), b: X(42), bg: 'grey', cam: pcam(X(34), { r: 5, k: [W(39)] }), build(S) { const a = S.layer(.7), L = S.layer(1), f = S.layer(0); ringBg(S, a, 0, 380, 470, X(34)); calendar(S, L, 'الخميــس', 0, 370, 640, t => ({ s: back((t - X(34)) / .45), r: -4 + swing(t, 1, 2) })); circ(S, L, 0, 460, 560, 330, W(39), '#ff2433', 1e9, 16); ttl(S, f, 'لا تختبرينــه', -800, 210, W(34), 'r'); ttl(S, f, 'قولــي لــه قبلهــا بأسبــوع', -590, 170, W(36)); tagBox(S, f, 'وانتــي تضحكيــن', 0, 830, 125, W(40), D, '#fff', -3); } });
// 8 say it
scene({ a: X(42), b: X(49), bg: 'red', cam: pcam(X(42), { r: -5, k: [W(46)] }), build(S) { const a = S.layer(.55), L = S.layer(1), f = S.layer(0); rays(S, a, 0, 300); S.img(L, 'veilst', 0, 520, 1060, t => ({ r: swing(t, 1, 1.8) }), [50, 60, .6]); bub(S, f, 'يــوم الخميــس عيــد ميــلادي', 0, -730, 140, W(42), { r: -2 }); bub(S, f, 'وأبــي نحتفــل ســوا', 0, -440, 170, W(46), { red: 1, left: 1, r: 2 }); } });
// 9 a reminder gives him a chance
scene({ a: X(49), b: X(56), bg: 'black', cam: pcam(X(49), { r: 4, z: .4, g: .02, k: [W(55)] }), build(S) { full(S, 'p_eyes'); const f = S.layer(0); ttl(S, f, 'التذكيــر', -800, 200, W(49), 'l'); ttl(S, f, 'مــا ينقّــص الحــب', -590, 200, W(50), 'l', W(53) - .1); ttl(S, f, 'يعطيــه فرصــة', -590, 240, W(54), 'n', 1e9, 1); } });
bundle(X(56), X(65), { name: W(59), name2: W(60), book: W(62), book2: W(63), link: W(64) });
// 11 don't make it an exam
scene({ a: X(65), b: TOTAL + .1, bg: 'black', pulseOut: 0, cam: pcam(X(65), { r: -4, z: .5, g: .025, k: [W(69)] }), build(S) { const a = S.layer(.6), L = S.layer(1), f = S.layer(0); moon(S, a, 0, 160, 480, X(65)); smoke(S, a); S.img(L, 'lace', 0, 440, 1080, t => ({ r: swing(t, .8, 1.4) }), 0); ttl(S, f, 'لا تخلّيــن يومــك..', -780, 200, W(65), 'l'); tagBox(S, f, 'امتحــان يرســب فيــه', 0, 760, 150, W(68), '#fff', D, -3); } });
start();
