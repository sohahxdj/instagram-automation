// فيديو 12: الرسالة اللي تقتل الشوق (وينك؟)
const W = COL.woman, M = COL.man;
const F = { neutral: 'Calm', happy: 'Smile', laugh: 'SmileLOL', sad: 'Solemn', cry: 'ConcernedFear', angry: 'Angry', love: 'LoveGrinTeeth', shock: 'Awe', smirk: 'Cheeky', bored: 'Tired', think: 'Suspicious', stress: 'Hectic', tired: 'Tired', worried: 'Concerned', calm: 'Calm', explain: 'Explaining' };
let TT = 0;
const wife = o => peep({ head: 'Hijab', c: W, h: 330, t: TT, ...o, face: F[o.face] || o.face || 'Calm' });
const man = o => peep({ head: 'ShortOne', beard: 'Full', c: M, h: 345, t: TT, ...o, face: F[o.face] || o.face || 'Calm' });
const floor = (c = '#ff6fa5') => `<defs><radialGradient id="fl"><stop offset="0" stop-color="${c}" stop-opacity=".35"/><stop offset="1" stop-color="${c}" stop-opacity="0"/></radialGradient></defs><ellipse cx="260" cy="432" rx="250" ry="14" fill="url(#fl)"/>`;
const shake = (lt, dur = .45, amp = 14) => { const k = 1 - clamp(lt / dur); return `translate(${Math.sin(lt * 90) * amp * k} ${Math.cos(lt * 70) * amp * k})`; };
const T = (x, y, s, c, fs = 30, o = 1) => `<text x="${x}" y="${y}" opacity="${o}" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="${fs}" fill="${c}">${s}</text>`;
const floatHearts = (t, x, y, n = 3, c = COL.pink) => [...Array(n)].map((_, i) => { const p = ((t * .6 + i / n) % 1); return heart(x + Math.sin(p * 6 + i) * 18 + (i - 1) * 26, y - p * 120, .8 + p * .5, c, .3 * (1 - p)); }).join('');
const sparkle = (t, x, y, r = 90, n = 5, c = COL.gold) => [...Array(n)].map((_, i) => star(x + Math.cos(i * 1.26 + t) * r, y + Math.sin(i * 1.26 + t) * r * .8, .6 + .3 * Math.sin(t * 5 + i), c, .8)).join('');
const zz = (t, x, y, c = COL.cyan) => [0, 1, 2].map(i => { const p = (t * .5 + i / 3) % 1; return T(x + p * 40, y - p * 70, 'Z', c, 18 + p * 18, 1 - p); }).join('');
// سرير بالنيون + شخص نايم (الجسم مغطى بالبطانية)
const bed = (c = COL.purple) => `<g stroke="${c}" stroke-width="4" fill="#0b0710"><rect x="70" y="330" width="380" height="60" rx="10"/><path d="M70 390 V430 M450 390 V430" fill="none"/><rect x="60" y="250" width="22" height="150" rx="8"/><rect x="92" y="300" width="80" height="32" rx="16" fill="#140c18"/></g>`;
const sleeper = (who, o = {}) => {
  const P = who === 'm' ? man : wife;
  const fig = P({ x: 0, y: 0.01, h: 300, body: 'standing/ShirtColorPants', face: o.face || 'tired', flip: o.flip, t: null });
  return `<g transform="translate(${o.x || 430} ${o.y || 322}) rotate(-90)">${fig}</g>` +
    `<path d="M${(o.x || 430) - 210} 300 Q${(o.x || 430) - 120} 280 ${(o.x || 430) + 20} 300 L${(o.x || 430) + 20} 338 L${(o.x || 430) - 215} 338Z" fill="#0d0a14" stroke="${o.bc || COL.purple}" stroke-width="4"/>`;
};
const nlamp = (x, on) => `<g transform="translate(${x} 430)"><path d="M0 0 V-120 M-20 0 H20" stroke="${COL.gold}" stroke-width="4"/><path d="M-34 -120 L-22 -160 H22 L34 -120Z" stroke="${COL.gold}" stroke-width="4" fill="${on ? COL.gold : '#000'}" fill-opacity="${on ? .5 : 1}"/>${on ? `<path d="M-34 -120 L-90 0 H90 L34 -120Z" fill="${COL.gold}" opacity=".1"/>` : ''}</g>`;
const card = (x, y, n, s, col, p) => `<g transform="translate(${x} ${y}) scale(${easeBack(clamp(p))})"><rect x="-75" y="-85" width="150" height="170" rx="18" stroke="${col}" stroke-width="6" fill="#000"/>${T(0, 12, n, col, 66)}${T(0, 58, s, col, 28)}</g>`;
const type = (txt, p) => txt.slice(0, Math.round(txt.length * clamp(p)));
const ON = (c, k) => c.lt >= c.w(k);


const bigPhone = (x, y, s, c, inner = '', ring = 0) => `<g transform="translate(${x} ${y}) scale(${s}) rotate(${ring ? Math.sin(ring * 50) * 6 : 0})"><rect x="-70" y="-120" width="140" height="240" rx="22" stroke="${c}" stroke-width="5" fill="#000"/><path d="M-20 105 h40" stroke="${c}" stroke-width="4"/>${inner}</g>`;
const msgB = (x, y, txt, c, w = 300, fs = 24, o = 1) => `<g transform="translate(${x} ${y})" opacity="${o}"><rect x="${-w / 2}" y="-26" width="${w}" height="52" rx="20" fill="#000" stroke="${c}" stroke-width="4"/>${T(0, 9, txt, c, fs)}</g>`;
setupVideo({
  pro: true,
  title: `رسالة ترسلينها<br><span class="p">كل يوم لزوجك..</span><br><span class="bar">تقتل شوقه لك! 😱</span>`,
  highlight: ['تقتل', 'شوقه', '"وينك؟".', 'تحقيق.', 'ومحاسب.', 'يرتاح', 'يحاسبه.', 'هو؟".', 'ينتظرها،', 'الصياغة.', 'الشوق', '100', '60', '30', '"وينك"', 'الليلة.'],
  scenes: [
    { at: 'فيه رسالة', color: COL.red, flash: COL.red, draw: c => (TT = c.t, '') + `<g transform="${shake(c.lt)}">` + bigPhone(260, 230, 1.3, COL.red, msgB(0, -30, '...', COL.red, 110, 30), c.lt < 1.5 ? c.t : 0) +
        [1, 2, 3].map(i => `<circle cx="260" cy="230" r="${(c.lt * 160 + i * 60) % 240}" stroke="${COL.red}" stroke-width="3" fill="none" opacity="${1 - ((c.lt * 160 + i * 60) % 240) / 240}"/>`).join('') + `</g>` },
    { at: 'وهي اللي', color: COL.red, draw: c => (TT = c.t, '') + bigPhone(260, 230, 1.3, COL.pink, ON(c, 2) ? broken(0, 0, 3, COL.red, 4 + ease((c.lt - c.w(2)) / .5) * 8) : heart(0, 0, 3, COL.pink, .5)) },
    { at: 'كلمة وحدة', color: COL.red, draw: c => { const p = clamp((c.lt - c.w(2)) / .2); return (TT = c.t, '') + `<g transform="${ON(c, 2) ? shake(c.lt - c.w(2), .5, 18) : ''}">` +
        (ON(c, 2) ? `<g transform="translate(260 230) scale(${3 - 2 * ease(p)})" opacity="${p}">${T(0, 40, 'وينك؟', COL.red, 120)}</g>` : T(260, 250, 'كلمة وحدة..', COL.white, 50)) + `</g>`; } },
    { at: 'تحسبينها اهتمام', color: COL.pink, draw: c => (TT = c.t, '') + floor() + wife({ x: 180, body: 'standing/ShirtColorPants', face: 'happy' }) + bigPhone(380, 220, .8, COL.pink, msgB(0, -40, 'وينك؟', COL.pink, 110, 22)) + floatHearts(c.t, 380, 120, 3) },
    { at: 'وهو يقراها', color: COL.red, draw: c => (TT = c.t, '') + `<path d="M260 -10 L130 430 H390Z" fill="#fff" opacity="${.08 + .03 * Math.sin(c.t * 9)}"/>` + floor('#FF4D6D') + man({ x: 260, body: 'standing/ShirtColorPants', face: 'stress' }) +
        `<g transform="translate(260 40) scale(${easeBack(clamp((c.lt - c.w(2)) / .3))})"><rect x="-90" y="-26" width="180" height="52" rx="8" fill="${COL.red}"/>${T(0, 12, 'تحقيق 🔍', '#fff', 30)}</g>` },
    { at: 'وكل ما', color: COL.red, draw: c => (TT = c.t, '') + floor() + clock(400, 110, 60, (c.t * 8) % 12, (c.t * 400) % 60, COL.red) + man({ x: lerp(60, 230, ease(c.lt / 1.2)), body: 'standing/WalkingColorPants', walk: true, face: 'worried' }) },
    { at: 'حس إنه', color: COL.red, draw: c => (TT = c.t, '') + floor() + man({ x: 150, body: 'standing/RestingColorPants', face: 'sad' }) +
        [['متأخر ⏰', 2], ['محاسب ⚖️', 3]].map(([s, k], i) => { const p = clamp((c.lt - c.w(k)) / .2); return `<g transform="translate(370 ${130 + i * 120}) rotate(-10) scale(${2 - ease(p)})" opacity="${p}"><rect x="-100" y="-34" width="200" height="68" rx="10" stroke="${COL.red}" stroke-width="6" fill="#000"/>${T(0, 12, s, COL.red, 32)}</g>`; }).join('') },
    { at: 'الرجل يشتاق', color: COL.gold, draw: c => (TT = c.t, '') + `<path d="M330 230 L200 430 H460Z" fill="${COL.gold}" opacity=".12"/>` + house(330, 430, 1.25, COL.gold, 1) + man({ x: lerp(60, 170, ease(c.lt / 1.5)), body: 'standing/WalkingColorPants', walk: c.lt < 1.5, face: 'happy', h: 300 }) + sparkle(c.t, 330, 250, 130, 5) },
    { at: 'مو اللي', color: COL.red, draw: c => (TT = c.t, '') + house(330, 430, 1.25, COL.grey, 0) + lockI(330, 340, 1.4, COL.red) + man({ x: 150, body: 'standing/WalkingColorPants', walk: c.lt > .4, face: 'sad', flip: true, h: 300 }) + bigX(330, 280, 90, (c.lt - c.w(2)) / .3) },
    { at: 'بدلها', color: COL.gold, flash: COL.gold, draw: c => (TT = c.t, '') + msgB(260, 150, 'وينك؟', COL.grey, 200, 30, 1 - .6 * clamp(c.lt / .5)) + bigX(260, 150, 60, c.lt / .3) +
        `<path d="M260 200 v60 m-18 -18 l18 18 l18 -18" stroke="${COL.gold}" stroke-width="6" fill="none" opacity="${clamp((c.lt - .3) / .3)}"/>` + msgB(260, 320, '✨ ✨ ✨', COL.gold, 220, 30, clamp((c.lt - c.w(1)) / .3)) },
    { at: 'مرّ ببالي', color: COL.pink, draw: c => { const m = 'مرّ ببالي شي يضحك..', m2 = 'أبي أقوله لك لما ترجع 😉'; return (TT = c.t, '') +
        bigPhone(260, 235, 1.6, COL.pink, msgB(0, -50, type(m, (c.lt) / (c.w(3) + .3)), COL.pink, 128, 13) + (ON(c, 4) ? msgB(0, 0, type(m2, (c.lt - c.w(4)) / (c.w(8) - c.w(4) + .3)), COL.pink, 128, 11) : '')); } },
    { at: 'هنا هو', color: COL.gold, draw: c => (TT = c.t, '') + floor('#F3C969') + man({ x: 200, body: 'standing/PointingFingerColorPants', face: ON(c, 3) ? 'happy' : 'think' }) +
        bubble(380, 120, 'وش هو؟ 😍', { c: COL.man, fs: 32, tail: 'left', pop: (c.lt - c.w(4)) / .25 }) + [0, 1, 2].map(i => mark(330 + i * 50, 250 + Math.sin(c.t * 4 + i) * 10, '?', .7, COL.gold)).join('') },
    { at: 'صرتي انتي', color: COL.pink, draw: c => (TT = c.t, '') + floor() + `<circle cx="400" cy="300" r="${110 + 6 * Math.sin(c.t * 3)}" fill="${COL.pink}" opacity=".1"/>` + wife({ x: 400, body: 'standing/ShirtColorPants', face: 'happy', h: 300 }) +
        man({ x: lerp(40, 190, ease(c.lt / 2)), body: 'standing/WalkingColorPants', walk: c.lt < 2, face: 'love', h: 320 }) + floatHearts(c.t, 260, 160, 3) },
    { at: 'والفرق كله', color: COL.gold, draw: c => (TT = c.t, '') + msgB(260, 140, 'وينك؟', COL.grey, 260, 30) + T(110, 152, '✗', COL.red, 44) + msgB(260, 290, 'مرّ ببالي شي يضحك..', COL.pink, 340, 26, clamp((c.lt - .4) / .3)) + T(70, 302, '✓', COL.green, 44, clamp((c.lt - .4) / .3)) },
    { at: 'ولو ما', color: COL.purple, draw: c => (TT = c.t, '') + floor('#B98CFF') + wife({ x: 200, body: 'sitting/CrossedLegs', face: 'think', h: 300 }) + bigPhone(400, 200, .7, COL.purple, T(0, 20, '؟', COL.purple, 70)) },
    { at: 'في صندوق', color: COL.gold, flash: COL.gold, draw: c => { const pr = clamp((c.lt - .1) / .45); return (TT = c.t, '') + `<g transform="translate(260 235) scale(${.7 + .3 * easeBack(pr)}) translate(-260 -235)">${product(260, 235, 400, Math.max(.15, pr))}</g>` + sparkle(c.t, 260, 235, 210, 8); } },
    { at: '100 رسالة', color: COL.pink, draw: c => (TT = c.t, '') + card(260, 220, '100', 'رسالة', COL.pink, c.lt / .35) + [0, 1, 2, 3].map(i => heart(140 + i * 80, 400 - ((c.t * 60 + i * 40) % 120), .8, COL.pink, .3)).join('') },
    { at: 'مع 60', color: COL.gold, draw: c => (TT = c.t, '') + card(260, 220, '60', 'تحدي', COL.gold, c.lt / .35) },
    { at: 'وخطة 30', color: COL.gold, draw: c => (TT = c.t, '') + calendar(260, 220, 1.8 * easeBack(clamp(c.lt / .35))) + sparkle(c.t, 260, 220, 170, 6) },
    { at: 'لا تخلين', color: COL.red, draw: c => { TT = c.t; const p = clamp((c.lt - c.w(2)) / 1.4); return `<g transform="translate(260 ${230 + p * p * 200}) rotate(${p * 25}) scale(${1 - p * .3})" opacity="${1 - p * .85}">${T(0, 40, 'وينك؟', COL.red, 110)}</g>` + (p > 0 ? broken(260, 120, 2.2 * p, COL.red, 10 * p) : '') + T(260, 420, 'آخر رسالة منك؟', COL.white, 28, clamp((c.lt - c.w(3)) / .3)); } },
    { at: 'روحي الحين', color: COL.pink, cta: true, draw: c => (TT = c.t, '') + floor() + wife({ x: 140, body: 'standing/PointingFingerColorPants', face: 'happy' }) + `<g transform="translate(0 ${Math.sin(c.t * 5) * 5})">${bio(360, 150)}</g>` +
        `<path d="M360 ${270 + Math.sin(c.t * 6) * 8} v-40 m-16 16 l16 -16 l16 16" stroke="${COL.gold}" stroke-width="6" fill="none"/>` },
    { at: 'وابدئي الليلة', color: COL.gold, draw: c => (TT = c.t, '') + moon(420, 70, 40) + star(120, 60, .9) + star(200, 30, .6) + floor() +
        wife({ x: 215, body: 'standing/ShirtColorPants', face: 'love' }) + man({ x: 315, body: 'standing/ShirtColorPants', face: 'love', flip: true }) + floatHearts(c.t, 265, 120, 4) },
  ],
});
