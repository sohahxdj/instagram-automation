// فيديو 13: خليه يغار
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

const bigPhone2 = (x, y, c) => `<g transform="translate(${x} ${y}) scale(1.1)"><rect x="-70" y="-120" width="140" height="240" rx="22" stroke="${c}" stroke-width="5" fill="#000"/><path d="M-20 105 h40" stroke="${c}" stroke-width="4"/></g>`;
const ring = (t, x, y, r, c, o = .9) => `<circle cx="${x}" cy="${y}" r="${r + 4 * Math.sin(t * 3)}" stroke="${c}" stroke-width="5" fill="${c}" fill-opacity=".06" opacity="${o}" stroke-dasharray="14 10" stroke-dashoffset="${-t * 30}"/>`;
const flame = (x, y, s, c, t) => `<g transform="translate(${x} ${y}) scale(${s * (1 + .06 * Math.sin(t * 14))} ${s * (1 + .1 * Math.sin(t * 11))})"><path d="M0 -90 C30 -50 60 -20 50 20 C42 60 -42 60 -50 20 C-56 -10 -30 -30 -20 -60 C-10 -30 0 -40 0 -90Z" stroke="${c}" stroke-width="5" fill="${c}" fill-opacity=".3"/><path d="M0 -20 C14 0 22 20 14 36 C6 50 -14 48 -18 34 C-22 18 -8 6 0 -20Z" fill="${COL.gold}" opacity=".8"/></g>`;
const gauge = (x, y, p, t) => `<g transform="translate(${x} ${y})"><path d="M-150 0 A150 150 0 0 1 -50 -141" stroke="${COL.green}" stroke-width="18" fill="none"/><path d="M-50 -141 A150 150 0 0 1 50 -141" stroke="${COL.gold}" stroke-width="18" fill="none"/><path d="M50 -141 A150 150 0 0 1 150 0" stroke="${COL.red}" stroke-width="18" fill="none"/><g transform="rotate(${-90 + p * 170 + Math.sin(t * 30) * 2 * p})"><path d="M0 0 V-125" stroke="#fff" stroke-width="7" stroke-linecap="round"/></g><circle r="14" fill="#fff"/></g>`;
setupVideo({
  pro: true,
  title: `خليه يغار عليك<br><span class="p">بدون ما تسوين</span><br><span class="bar">أي شي غلط! 😱🔥</span>`,
  highlight: ['يغار', 'غلط.', 'يشك', 'عالم', 'حلو،', 'مفرحك؟".', 'الحين".', 'الفضول', 'يشعل', 'تبالغين،', 'فيك".', 'الشوق،', '30', '100', 'و60', 'يركض', 'الليلة.'],
  scenes: [
    { at: 'خليه يغار', color: COL.red, flash: COL.red, draw: c => (TT = c.t, '') + `<g transform="${shake(c.lt)}">` +
        `<g transform="translate(260 0) scale(${1 + .15 * ease(c.lt / 2)}) translate(-260 0)">${man({ x: 260, y: 1150, h: 1150, body: 'standing/ShirtColorPants', face: 'Suspicious' })}</g>` +
        flame(420, 300, .9 * easeBack(clamp((c.lt - c.w(1)) / .35)), COL.red, c.t) + `</g>` },
    { at: 'بدون ما', color: COL.red, draw: c => (TT = c.t, '') + bigPhone2(260, 210, COL.grey) + bigX(260, 210, 110, (c.lt - c.w(2)) / .3) + T(260, 400, 'ما تكلمين أحد', COL.white, 34, clamp(c.lt / .3)) },
    { at: 'ولا تسوين', color: COL.red, draw: c => (TT = c.t, '') + `<g transform="translate(260 220) scale(${easeBack(clamp(c.lt / .35))})"><circle r="120" stroke="${COL.red}" stroke-width="16" fill="none"/><path d="M-85 85 L85 -85" stroke="${COL.red}" stroke-width="16"/></g>` + T(260, 420, 'ولا شي غلط', COL.white, 34, clamp((c.lt - .3) / .3)) },
    { at: 'الغيرة الحلوة', color: COL.purple, draw: c => (TT = c.t, '') + floor('#B98CFF') + man({ x: 150, body: 'standing/CrossArmColorPants', face: 'think' }) +
        `<g transform="translate(370 200) rotate(-20)"><circle r="60" stroke="${COL.purple}" stroke-width="8" fill="#000"/><path d="M42 42 L100 100" stroke="${COL.purple}" stroke-width="14" stroke-linecap="round"/>${T(0, 12, 'شك', COL.purple, 34)}</g>` + bigX(370, 200, 90, (c.lt - c.w(4)) / .3) },
    { at: 'الغيرة الحلوة', color: COL.pink, flash: COL.pink, draw: c => (TT = c.t, '') + floor() + ring(c.t, 260, 280, 170 * easeBack(clamp((c.lt - c.w(6)) / .5)), COL.pink) + wife({ x: 260, body: 'standing/ShirtColorPants', face: 'happy', h: 300 }) +
        (ON(c, 6) ? sparkle(c.t, 260, 280, 160, 7, COL.pink) + floatHearts(c.t, 260, 160, 3) : '') },
    { at: 'وهو يبي', color: COL.pink, draw: c => (TT = c.t, '') + floor() + ring(c.t, 340, 290, 150, COL.pink) + wife({ x: 340, body: 'standing/ShirtColorPants', face: 'happy', h: 290 }) + man({ x: 90, body: 'standing/RestingColorPants', face: 'worried', h: 320 }) + mark(140, 90, '?', .9, COL.gold) },
    { at: 'لما يرجع', color: COL.pink, draw: c => { TT = c.t; const k = ON(c, 6) ? 2 : ON(c, 4) ? 1 : ON(c, 3) ? 0 : -1;
        if (k < 0) return floor() + house(260, 430, 1.2, COL.gold, clamp(c.lt / .6)) + man({ x: 260, body: 'standing/WalkingColorPants', walk: true, face: 'neutral', h: 230 });
        const L = [['laugh', 'تضحك 😂'], ['shock', 'متحمسة ✨'], ['love', 'مهتمة بنفسها 💅']][k];
        return floor() + `<g transform="translate(260 430) scale(${1.08 - .08 * ease((c.lt - c.w([3, 4, 6][k])) / .3)}) translate(-260 -430)">${wife({ x: 260, body: ['standing/PointingFingerColorPants', 'standing/ShirtColorPants', 'standing/BlazerColorPants'][k], face: L[0], h: 340 })}</g>` + T(260, 70, L[1], COL.pink, 36) + sparkle(c.t, 260, 260, 170, 5, COL.pink); } },
    { at: 'بيسأل', color: COL.gold, draw: c => (TT = c.t, '') + floor('#F3C969') + man({ x: 170, body: 'standing/PointingFingerColorPants', face: 'think' }) + wife({ x: 420, body: 'standing/ShirtColorPants', face: 'happy', h: 300 }) +
        bubble(250, 90, 'وش اللي مفرحك؟ 🤨', { c: COL.man, fs: 26, tail: 'left', pop: (c.lt - c.w(1)) / .25 }) },
    { at: 'هنا قولي', color: COL.pink, draw: c => (TT = c.t, '') + floor() + wife({ x: 330, body: 'standing/CrossArmColorPants', face: 'smirk' }) + man({ x: 110, body: 'standing/ShirtColorPants', face: 'shock', h: 320 }) +
        bubble(300, 80, 'بقولك.. بس مو الحين 😉', { c: COL.pink, fs: 24, tail: 'right', pop: (c.lt - c.w(2)) / .25 }) + lockI(200, 170, .9 * easeBack(clamp((c.lt - c.w(4)) / .3)), COL.gold) },
    { at: 'الفضول يشعل', color: COL.pink, flash: COL.pink, draw: c => (TT = c.t, '') + floor() + man({ x: 140, body: 'standing/RestingColorPants', face: 'think' }) + flame(370, 280, .6 + 1 * ease(c.lt / 2), COL.pink, c.t) + bigX(370, 120, 40, (c.lt - c.w(6)) / .3) + T(370, 70, 'عتاب', COL.grey, 22, clamp((c.lt - c.w(6)) / .3)) },
    { at: 'بس لا', color: COL.red, draw: c => (TT = c.t, '') + gauge(260, 330, ease(clamp(c.lt / 2.2)), c.t) + T(260, 420, ON(c, 3) ? 'الغموض الزايد يتعبه' : 'لا تبالغين', COL.red, 30) + (ON(c, 5) ? man({ x: 450, body: 'standing/RestingColorPants', face: 'tired', h: 200 }) : '') },
    { at: 'شوي غموض', color: COL.pink, draw: c => (TT = c.t, '') + floor() + man({ x: 380, body: 'standing/ShirtColorPants', face: 'neutral', flip: true }) + wife({ x: lerp(80, 240, ease((c.lt - c.w(3)) / 1.2)), body: 'standing/WalkingColorPants', walk: ON(c, 3) && c.lt - c.w(3) < 1.2, face: 'smirk' }) },
    { at: 'كنت أفكر', color: COL.pink, flash: COL.pink, draw: c => (TT = c.t, '') + floor() + wife({ x: 200, body: 'standing/ShirtColorPants', face: 'love' }) + man({ x: 330, body: 'standing/ShirtColorPants', face: 'love', flip: true }) +
        bubble(250, 70, 'كنت أفكر فيك 🤍', { c: COL.pink, fs: 30, tail: 'left', pop: c.lt / .25 }) + `<g transform="translate(265 190) scale(${easeBack(clamp((c.lt - c.w(2)) / .35)) * (1.6 + .1 * Math.sin(c.t * 8))})">${heart(0, 0, 1, COL.pink, .6)}</g>` + floatHearts(c.t, 265, 260, 4) },
    { at: 'وعشان كل', color: COL.gold, draw: c => (TT = c.t, '') + [0, 1, 2, 3, 4].map(i => { const p = easeBack(clamp((c.lt - i * .25) / .35));
        return `<g transform="translate(${70 + i * 95} ${200 + (i % 2) * 40}) scale(${p})"><rect x="-38" y="-46" width="76" height="92" rx="12" stroke="${COL.gold}" stroke-width="4" fill="#000"/>${T(0, -8, 'يوم', COL.gold, 18)}${T(0, 30, String(i + 1), COL.gold, 34)}</g>`; }).join('') + T(260, 400, 'كل يوم شي جديد ✨', COL.gold, 32, clamp((c.lt - c.w(5)) / .3)) },
    { at: 'رتبت لك', color: COL.gold, draw: c => (TT = c.t, '') + calendar(260, 220, 1.8 * easeBack(clamp((c.lt - c.w(2)) / .35))) + sparkle(c.t, 260, 220, 170, 6) },
    { at: 'في صندوق', color: COL.gold, flash: COL.gold, draw: c => { const pr = clamp((c.lt - .1) / .45); return (TT = c.t, '') + `<g transform="translate(260 235) scale(${.7 + .3 * easeBack(pr)}) translate(-260 -235)">${product(260, 235, 400, Math.max(.15, pr))}</g>` + sparkle(c.t, 260, 235, 210, 8); } },
    { at: 'مع 100', color: COL.pink, draw: c => (TT = c.t, '') + card(150, 220, '100', 'رسالة', COL.pink, (c.lt - c.w(1)) / .35) + card(370, 220, '60', 'تحدي', COL.gold, (c.lt - c.w(3)) / .35) },
    { at: 'خليه هو', color: COL.pink, draw: c => (TT = c.t, '') + floor() + wife({ x: 420, body: 'standing/CrossArmColorPants', face: 'smirk', h: 310 }) + man({ x: lerp(-40, 280, ease((c.lt - c.w(3)) / 1)), body: 'standing/WalkingColorPants', walk: true, face: 'love' }) +
        [0, 1, 2].map(i => `<path d="M${lerp(-40, 280, ease((c.lt - c.w(3)) / 1)) - 90 - i * 22} ${250 + i * 30} h-40" stroke="${COL.man}" stroke-width="4" opacity="${.6 - i * .15}"/>`).join('') },
    { at: 'روحي الحين', color: COL.pink, cta: true, draw: c => (TT = c.t, '') + floor() + wife({ x: 140, body: 'standing/PointingFingerColorPants', face: 'happy' }) + `<g transform="translate(0 ${Math.sin(c.t * 5) * 5})">${bio(360, 150)}</g>` +
        `<path d="M360 ${270 + Math.sin(c.t * 6) * 8} v-40 m-16 16 l16 -16 l16 16" stroke="${COL.gold}" stroke-width="6" fill="none"/>` },
    { at: 'وابدئي الليلة', color: COL.gold, draw: c => (TT = c.t, '') + moon(420, 70, 40) + star(120, 60, .9) + star(200, 30, .6) + floor() +
        wife({ x: 215, body: 'standing/ShirtColorPants', face: 'love' }) + man({ x: 315, body: 'standing/ShirtColorPants', face: 'love', flip: true }) + floatHearts(c.t, 265, 120, 4) },
  ],
});
