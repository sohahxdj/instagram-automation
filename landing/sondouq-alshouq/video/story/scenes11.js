// فيديو 11: ينام وظهره لك (شخصيات بالغين + مونتاج احترافي، مشهد لكل جملة)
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

setupVideo({
  pro: true,
  title: `زوجك ينام<br><span class="p">وظهره لك؟</span><br><span class="bar">هذا مو تعب.. 😱</span>`,
  highlight: ['وظهره', 'صدفة.', 'تعب.', 'ظهره', 'عتاب.', 'هالكلام.', 'الليلة:', 'شفتك".', 'وسكتي.', 'يلتفت', 'جديد.', 'الشوق', '100', 'و60', '30', 'تشوفينه.', 'الليلة.'],
  scenes: [
    { at: 'إذا زوجك', color: COL.red, flash: COL.red, draw: c => (TT = c.t, '') + `<g transform="${shake(c.lt)}">` + moon(440, 70, 30) + bed() + sleeper('m', { flip: true, face: 'tired' }) +
        wife({ x: 120, y: 430, h: 300, body: 'sitting/ClosedLegsColorPants', face: 'worried' }) + (ON(c, 4) ? T(330, 200, 'ظهره لك 💔', COL.red, 34, clamp((c.lt - c.w(4)) / .2)) : '') + `</g>` },
    { at: 'فهذي مو', color: COL.red, draw: c => (TT = c.t, '') + `<g transform="translate(260 220) rotate(${(1 - clamp(c.lt / .4)) * 180}) scale(${easeBack(clamp(c.lt / .4))})"><rect x="-70" y="-70" width="140" height="140" rx="24" stroke="${COL.gold}" stroke-width="7" fill="#000"/>${[[-35, -35], [35, 35], [0, 0], [35, -35], [-35, 35]].map(([a, b]) => `<circle cx="${a}" cy="${b}" r="11" fill="${COL.gold}"/>`).join('')}</g>` +
        bigX(260, 220, 110, (c.lt - c.w(2)) / .3) + T(260, 390, 'صدفة؟', COL.white, 46) },
    { at: 'ولا هو', color: COL.red, draw: c => (TT = c.t, '') + floor('#F3C969') + man({ x: 260, body: 'standing/RestingColorPants', face: 'tired' }) + zz(c.t, 320, 120, COL.grey) + bigX(260, 250, 140, (c.lt - c.w(2)) / .3) },
    { at: 'الرجل يدير', color: COL.gold, draw: c => (TT = c.t, '') + floor() + wife({ x: 130, body: 'standing/CrossArmColorPants', face: 'worried' }) +
        man({ x: 360 + ease((c.lt - c.w(1)) / 1.4) * 60, body: 'standing/WalkingColorPants', walk: ON(c, 1), face: 'sad' }) +
        `<path d="M300 110 a50 50 0 1 1 80 0" stroke="${COL.gold}" stroke-width="5" fill="none" stroke-dasharray="${clamp((c.lt - c.w(1)) / .6) * 200} 200"/><path d="M380 110 l-4 -18 l-14 12" stroke="${COL.gold}" stroke-width="5" fill="none" opacity="${clamp((c.lt - c.w(1) - .6) / .2)}"/>` },
    { at: 'إن آخر', color: COL.red, draw: c => (TT = c.t, '') + floor() + wife({ x: 140, body: 'standing/PointingFingerColorPants', face: 'angry' }) + man({ x: 390, body: 'standing/ShirtColorPants', face: 'worried', flip: true }) +
        `<g opacity="${clamp(c.lt / .3)}">${[0, 1, 2].map(i => `<path d="M${210 + i * 34} ${170 - i * 14} q14 -14 0 -28" stroke="${COL.red}" stroke-width="5" fill="none" opacity="${.4 + .6 * Math.abs(Math.sin(c.t * 6 - i))}"/>`).join('')}</g>` + T(270, 90, 'آخر شي سمعه؟', COL.red, 30, clamp((c.lt - c.w(1)) / .3)) },
    { at: 'كان طلب', color: COL.red, draw: c => (TT = c.t, '') + floor() + man({ x: 260, body: 'standing/ShirtColorPants', face: 'stress' }) +
        bubble(120, 120, 'طلب 📝', { c: COL.orange, fs: 30, tail: 'none', pop: (c.lt - c.w(1)) / .25 }) + bubble(400, 120, 'عتاب 😤', { c: COL.red, fs: 30, tail: 'none', pop: (c.lt - c.w(3)) / .25 }) },
    { at: 'فكري', color: COL.purple, flash: COL.purple, draw: c => (TT = c.t, '') + floor('#B98CFF') + wife({ x: 170, body: 'standing/ShirtColorPants', face: 'think' }) +
        thought(370, 140, 200, 140, T(0, 30, '؟', COL.purple, 90), COL.purple, 240, 170) },
    { at: 'جملة قبل', color: COL.purple, draw: c => (TT = c.t, '') + moon(430, 70, 30) + clock(100, 80, 40, 11, 50, COL.purple) + bed() + sleeper('m', { flip: true, face: 'neutral' }) +
        bubble(270, 200, '...؟', { c: COL.purple, fs: 34, w: 120, tail: 'none', pop: c.lt / .3 }) },
    { at: 'سكّر النور', color: COL.grey, draw: c => { TT = c.t; const off = ON(c, 1); return nlamp(430, !off) + floor('#9A93A6') + wife({ x: 180, body: 'standing/PointingFingerColorPants', face: 'bored', alpha: off ? .55 : 1 }) +
        bubble(250, 90, 'سكّر النور', { c: COL.grey, fs: 30, tail: 'left', pop: c.lt / .25 }) + (off ? `<rect x="0" y="0" width="520" height="470" fill="#000" opacity=".35"/>` : ''); } },
    { at: 'بكرة لا', color: COL.grey, draw: c => (TT = c.t, '') + floor('#9A93A6') + man({ x: 330, body: 'standing/RestingColorPants', face: 'tired' }) +
        `<g transform="translate(${130 + Math.sin(c.t * 3) * 10} ${150 + Math.sin(c.t * 2) * 8}) rotate(${Math.sin(c.t * 2) * 10}) scale(${easeBack(clamp((c.lt - c.w(3)) / .35))})"><rect x="-45" y="-60" width="90" height="120" rx="6" stroke="${COL.grey}" stroke-width="4" fill="#000"/>${[0, 1, 2, 3].map(i => `<path d="M-28 ${-35 + i * 20} H${i === 3 ? 0 : 28}" stroke="${COL.grey}" stroke-width="4"/>`).join('')}${T(0, 52, '$', COL.red, 26)}</g>` +
        bubble(300, 70, 'لا تنسى الفاتورة', { c: COL.grey, fs: 24, tail: 'left', pop: c.lt / .25 }) },
    { at: 'عقله ينام', color: COL.grey, draw: c => (TT = c.t, '') + bed('#9A93A6') + sleeper('m', { flip: true, face: 'tired', bc: COL.grey }) + brain(260, 130, 1.1, COL.grey, 0) +
        T(200, 140, 'فاتورة', COL.grey, 18, .7) + T(310, 120, 'النور', COL.grey, 18, .7) + zz(c.t, 340, 110, COL.grey) },
    { at: 'جربي الليلة', color: COL.gold, flash: COL.gold, draw: c => (TT = c.t, '') + moon(260, 120, 60) + sparkle(c.t, 260, 140, 170, 8) + floor('#F3C969') + wife({ x: 260, body: 'standing/ShirtColorPants', face: 'happy', h: 260 }) },
    { at: 'قبل ما', color: COL.gold, draw: c => (TT = c.t, '') + nlamp(440, true) + bed('#B98CFF') + sleeper('m', { flip: true, face: 'neutral', x: 400 }) + wife({ x: 100, body: 'standing/ShirtColorPants', face: 'calm', h: 300 }) +
        `<circle cx="440" cy="290" r="${40 + 6 * Math.sin(c.t * 5)}" fill="${COL.gold}" opacity=".12"/>` },
    { at: 'قولي له', color: COL.pink, draw: c => (TT = c.t, '') + floor() + wife({ x: 170, body: 'standing/PointingFingerColorPants', face: 'happy' }) +
        `<g transform="translate(390 220) scale(${easeBack(clamp((c.lt - c.w(2)) / .35))})"><circle r="85" stroke="${COL.pink}" stroke-width="7" fill="#000"/>${T(0, 40, '1', COL.pink, 120)}</g>` + T(390, 360, 'جملة وحدة', COL.white, 30, clamp((c.lt - c.w(2)) / .3)) },
    { at: 'يومي صار', color: COL.pink, flash: COL.pink, draw: c => { TT = c.t; const msg = 'يومي صار أحلى لما شفتك 🤍', p = (c.lt - .1) / (c.w(4) + .4);
        return floor() + wife({ x: 130, body: 'standing/ShirtColorPants', face: 'love' }) + man({ x: 390, body: 'standing/ShirtColorPants', face: ON(c, 4) ? 'love' : 'neutral', flip: true }) +
          `<g transform="translate(260 80)"><rect x="-200" y="-34" width="400" height="68" rx="34" fill="#000" stroke="${COL.pink}" stroke-width="4"/>${T(0, 10, type(msg, p), COL.pink, 26)}</g>` + (ON(c, 4) ? floatHearts(c.t, 390, 150, 4) : ''); } },
    { at: 'وسكتي', color: COL.pink, draw: c => (TT = c.t, '') + floor() + wife({ x: 170, body: 'standing/ShirtColorPants', face: 'calm' }) + `<g transform="translate(370 210) scale(${easeBack(clamp(c.lt / .35))})">${T(0, 40, '🤫', '#fff', 120)}</g>` },
    { at: 'لا تنتظرين', color: COL.purple, draw: c => (TT = c.t, '') + floor('#B98CFF') + wife({ x: 140, body: 'sitting/CrossedLegs', face: 'calm', h: 280 }) +
        `<g transform="translate(380 200)">${phone(0, 0, 2.6, COL.purple)}${bigX(0, 0, 70, (c.lt - c.w(2)) / .3)}</g>` + T(380, 330, 'لا تنتظرين رد', COL.purple, 26, clamp((c.lt - c.w(1)) / .3)) },
    { at: 'يمكن تتفاجئين', color: COL.pink, flash: COL.pink, draw: c => { TT = c.t; const turn = ON(c, 3);
        return moon(440, 70, 30) + bed('#FF6FA5') + sleeper('m', { flip: !turn, face: turn ? 'love' : 'neutral', bc: COL.pink }) + wife({ x: 110, y: 430, h: 300, body: 'sitting/ClosedLegsColorPants', face: turn ? 'love' : 'calm' }) +
          (turn ? floatHearts(c.t, 260, 230, 4) + sparkle(c.t, 260, 260, 150, 6, COL.pink) : mark(330, 200, '?', 1, COL.gold)); } },
    { at: 'بس جملة', color: COL.red, draw: c => (TT = c.t, '') + `<g transform="translate(260 220)"><g transform="translate(${-ease((c.lt - c.w(4)) / .4) * 30} 0) rotate(${-ease((c.lt - c.w(4)) / .4) * 12})"><circle r="95" stroke="${COL.pink}" stroke-width="7" fill="#000"/>${T(0, 44, '1', COL.pink, 130)}</g></g>` +
        bigX(260, 220, 130, (c.lt - c.w(4)) / .3) + T(260, 400, 'ما تكفي', COL.red, 40, clamp((c.lt - c.w(4)) / .3)) },
    { at: 'تحتاجين كل', color: COL.gold, draw: c => (TT = c.t, '') + [0, 1, 2, 3, 4].map(i => { const p = easeBack(clamp((c.lt - i * .25) / .35));
        return `<g transform="translate(${70 + i * 95} ${200 + (i % 2) * 40}) scale(${p})"><rect x="-38" y="-46" width="76" height="92" rx="12" stroke="${COL.gold}" stroke-width="4" fill="#000"/>${moon(0, -10, 14)}${T(0, 34, ['💌', '❓', '🎯', '💐', '🤍'][i], '#fff', 22)}</g>`; }).join('') + T(260, 400, 'كل ليلة شي جديد ✨', COL.gold, 32, clamp((c.lt - c.w(3)) / .3)) },
    { at: 'عشان كذا', color: COL.gold, flash: COL.gold, draw: c => { const pr = clamp((c.lt - c.w(3)) / .45); return (TT = c.t, '') + `<g transform="translate(260 235) scale(${.7 + .3 * easeBack(pr)}) translate(-260 -235)">${product(260, 235, 400, Math.max(.15, pr))}</g>` + sparkle(c.t, 260, 235, 210, 8); } },
    { at: '100 رسالة', color: COL.pink, draw: c => (TT = c.t, '') + card(150, 220, '100', 'رسالة', COL.pink, c.lt / .35) + card(370, 220, '60', 'سؤال', COL.cyan, (c.lt - c.w(3)) / .35) },
    { at: 'وخطة 30', color: COL.gold, draw: c => (TT = c.t, '') + calendar(260, 220, 1.8 * easeBack(clamp(c.lt / .35))) + sparkle(c.t, 260, 220, 170, 6) },
    { at: 'لا تخلين', color: COL.red, draw: c => (TT = c.t, '') + moon(440, 70, 30) + bed('#9A93A6') + `<g opacity="${1 - .7 * clamp((c.lt - c.w(3)) / 1)}">${sleeper('m', { flip: true, face: 'neutral', bc: COL.grey })}</g>` +
        wife({ x: 110, y: 430, h: 300, body: 'sitting/ClosedLegsColorPants', face: 'sad' }) + bigX(330, 280, 90, (c.lt - c.w(4)) / .35) },
    { at: 'روحي الحين', color: COL.pink, cta: true, draw: c => (TT = c.t, '') + floor() + wife({ x: 140, body: 'standing/PointingFingerColorPants', face: 'happy' }) + `<g transform="translate(0 ${Math.sin(c.t * 5) * 5})">${bio(360, 150)}</g>` +
        `<path d="M360 ${270 + Math.sin(c.t * 6) * 8} v-40 m-16 16 l16 -16 l16 16" stroke="${COL.gold}" stroke-width="6" fill="none"/>` },
    { at: 'وابدئي الليلة', color: COL.gold, draw: c => (TT = c.t, '') + moon(420, 70, 40) + star(120, 60, .9) + star(200, 30, .6) + floor() +
        wife({ x: 215, body: 'standing/ShirtColorPants', face: 'love' }) + man({ x: 315, body: 'standing/ShirtColorPants', face: 'love', flip: true }) + floatHearts(c.t, 265, 120, 4) },
  ],
});
