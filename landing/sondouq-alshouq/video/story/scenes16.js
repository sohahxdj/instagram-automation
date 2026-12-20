// فيديو 16: سلسلة الهوكات الصادمة
const ground = `<path d="M10 430 H510" stroke="#2a2230" stroke-width="2"/>`;
const floatHearts = (t, x, y, n = 3, c = COL.pink) => [...Array(n)].map((_, i) => { const p = ((t * .6 + i / n) % 1); return heart(x + Math.sin(p * 6 + i) * 18 + (i - 1) * 26, y - p * 120, .8 + p * .5, c, .3 * (1 - p)); }).join('');
const sparkle = (t, x, y, r = 90, n = 5, c = COL.gold) => [...Array(n)].map((_, i) => star(x + Math.cos(i * 1.26 + t) * r, y + Math.sin(i * 1.26 + t) * r * .8, .6 + .3 * Math.sin(t * 5 + i), c, .8)).join('');
const shield = (x, y, s = 1, c = COL.red) => `<path transform="translate(${x} ${y}) scale(${s})" d="M0 -40 L34 -28 V0 Q34 28 0 44 Q-34 28 -34 0 V-28 Z" stroke="${c}" stroke-width="${5 / s}" fill="${c}" fill-opacity=".15"/>`;
const battery = (x, y, lvl, c) => `<g stroke="${c}" stroke-width="5" fill="none"><rect x="${x - 70}" y="${y - 35}" width="140" height="70" rx="10"/><rect x="${x + 70}" y="${y - 14}" width="12" height="28" rx="3" fill="${c}"/><rect x="${x - 60}" y="${y - 25}" width="${120 * lvl}" height="50" rx="5" fill="${c}" fill-opacity=".6" stroke="none"/></g>`;
const scaleB = (x, y, tilt, c = COL.gold) => `<g stroke="${c}" stroke-width="5" fill="none"><path d="M${x} ${y + 120} V${y} M${x - 50} ${y + 120} H${x + 50}"/><g transform="rotate(${tilt} ${x} ${y})"><path d="M${x - 130} ${y} H${x + 130}"/><path d="M${x - 130} ${y} l-30 60 h60z M${x + 130} ${y} l-30 60 h60z" fill="#000"/>${heart(x - 130, y + 50, 1, COL.pink)}${heart(x + 130, y + 50, .6, COL.grey)}</g></g>`;
const flash = c => c;
const listSc = (c, items, idx, fs = 32, gap = 95) => `<rect x="60" y="20" width="400" height="${Math.max(410, 60 + items.length * gap)}" rx="18" stroke="${COL.gold}" stroke-width="5" fill="#000"/>` +
  items.map((s, i) => { const p = ease((c.lt - c.w(idx[i])) / .3); return `<g opacity="${p}" transform="translate(0 ${(1 - p) * 20})"><path d="M85 ${82 + i * gap} l14 14 l26 -30" stroke="${COL.green}" stroke-width="6" fill="none"/><text x="435" y="${95 + i * gap}" text-anchor="start" direction="rtl" font-family="Tajawal" font-weight="900" font-size="${fs}" fill="#fff">${s}</text></g>`; }).join('');
const prodSc = c => `<g transform="translate(260 235) scale(${.7 + .3 * easeBack(clamp(c.lt / .45))}) translate(-260 -235)">${product(260, 235, 400, clamp(c.lt / .45))}</g>` + [...Array(8)].map((_, i) => star(260 + Math.cos(i * .8 + c.t) * 230, 235 + Math.sin(i * .8 + c.t) * 200, .8, COL.gold, .8)).join('');
const bioSc = c => ground + person({ type: 'w', x: 140, face: 'happy', arms: 'pointUp', t: c.t }) + `<g transform="translate(0 ${Math.sin(c.t * 5) * 5})">${bio(350, 150)}</g>` + `<path d="M350 ${270 + Math.sin(c.t * 6) * 8} v-40 m-16 16 l16 -16 l16 16" stroke="${COL.gold}" stroke-width="6" fill="none"/>`;
const hugSc = c => ground + moon(410, 80, 40) + star(120, 60, .9) + star(200, 30, .6) + person({ type: 'w', x: 220, face: 'love', arms: 'hug', t: c.t }) + person({ type: 'm', x: 300, face: 'love', arms: 'hug', flip: true, t: c.t }) + floatHearts(c.t, 260, 150, 4);
const brainSc = (c, extra = '') => `<circle cx="260" cy="235" r="150" stroke="${COL.man}" stroke-width="6" fill="#000"/>` + brain(260, 230, 1.2 + .05 * Math.sin(c.t * 6), COL.purple, ease(c.lt / .5)) + extra;
const P = (c, k) => (c.lt - c.w(k)) / .3;
const gift = (x, y, s = 1, c = COL.gold) => `<g transform="translate(${x} ${y}) scale(${s})" stroke="${c}" stroke-width="${4 / s}" fill="#000" stroke-linejoin="round"><rect x="-30" y="-26" width="60" height="46" rx="4"/><rect x="-34" y="-38" width="68" height="14" rx="3"/><path d="M0 -38 V20" stroke="${COL.pink}"/><path d="M0 -38 q-18 -22 -26 -6 q8 8 26 6 q18 -22 26 -6 q-8 8 -26 6" stroke="${COL.pink}"/></g>`;
setupVideo({
  title: `أكثر امرأة مهددة<br><span class="p">بالخيانة..</span><br><span class="bar" style="font-size:31px">اللي تلاحق وتبرر أكثر 😱🔥</span>`,
  highlight: ['مهددة', 'بالخيانة', 'تلاحق', 'وتبرر', 'صادم', 'مطاردتك', 'هيبتك', 'لاوعيه', 'حاصل', 'يهرب', 'الهادئ', 'جذباً', 'السر', 'تسكتين', 'يشتاق', 'صندوق', 'الشوق', 'بالبايو'],
  scenes: [
    { at: 'أكثر امرأة', color: COL.red, flash: COL.red, draw: c => ground +
        person({ type: 'w', x: lerp(60, 200, ease(c.lt / 2)), face: 'sad', arms: 'stop', walk: c.lt < 2 ? c.t * 9 : null, t: c.t }) +
        person({ type: 'm', x: lerp(300, 450, ease(c.lt / 2)), face: 'bored', walk: c.lt < 2 ? c.t * 9 : null, t: c.t }) + broken(330, 120, 1.4, COL.red, 2 + 5 * ease((c.lt - c.w(6)) / .5)) },
    { at: 'قد يبدو', color: COL.red, draw: c => ground + person({ type: 'w', x: 170, face: 'shock', arms: 'head', t: c.t }) + mark(360, 300, '!', 3.4 * easeBack(c.lt / .3), COL.red) },
    { at: 'بس الواقع', color: COL.purple, draw: c => brainSc(c) },
    { at: 'كل ما زادت', color: COL.red, draw: c => ground +
        person({ type: 'w', x: lerp(80, 180, ease(c.lt / 2.5)), face: 'cry', arms: 'stop', walk: c.lt < 2.5 ? c.t * 10 : null, t: c.t }) +
        person({ type: 'm', x: lerp(320, 430, ease(c.lt / 2.5)), face: 'stress', walk: c.lt < 2.5 ? c.t * 10 : null, t: c.t }) +
        bubble(170, 60, 'رد علي! 📱', { c: COL.red, fs: 22, tail: 'left', pop: P(c, 3) }) + bubble(200, 130, 'آسفة.. والله ما قصدت', { c: COL.red, fs: 20, tail: 'left', pop: P(c, 5) }) },
    { at: 'كل ما قلّت', color: COL.red, flash: COL.red, draw: c => ground + bigWord('هيبتك', COL.red, P(c, 3) * .6, 130) +
        person({ type: 'w', x: 260, face: 'sad', t: c.t }) + `<g opacity="${1 - ease((c.lt - c.w(3)) / 1)}">${crown(260, -40 + 260 + 160 * ease((c.lt - c.w(3)) / 1), 1.3)}</g>` },
    { at: 'الدراسات في', color: COL.purple, flash: COL.purple, draw: c => brainSc(c) },
    { at: 'المطاردة العاطفية', color: COL.red, draw: c => ground +
        person({ type: 'm', x: c.lt > c.w(7) ? lerp(260, 460, ease((c.lt - c.w(7)) / 1.2)) : 260, face: 'stress', arms: c.lt > c.w(7) ? 'down' : 'head', walk: c.lt > c.w(7) ? c.t * 10 : null, t: c.t }) +
        [0, 1, 2, 3].map(i => { const a = i * Math.PI / 2 + .78, r = 170 - 30 * ease((c.lt - i * .2) / .5); return `<circle cx="${260 + Math.cos(a) * (r - 50)}" cy="${260 + Math.sin(a) * (r - 50)}" r="7" fill="${COL.red}"/><path d="M${260 + Math.cos(a) * r} ${260 + Math.sin(a) * r} L${260 + Math.cos(a) * (r - 50)} ${260 + Math.sin(a) * (r - 50)}" stroke="${COL.red}" stroke-width="6"/>`; }).join('') },
    { at: 'بينما الحضور', color: COL.gold, flash: COL.gold, draw: c => ground +
        person({ type: 'w', x: 140, face: 'smirk', arms: 'hips', t: c.t, extra: crown(0, -262, 1) }) + sparkle(c.t, 140, 220, 100, 5) +
        person({ type: 'm', x: c.lt > c.w(7) ? lerp(460, 330, ease((c.lt - c.w(7)) / 1.3)) : 460, face: 'love', walk: c.lt > c.w(7) && c.lt < c.w(7) + 1.3 ? c.t * 9 : null, flip: true, t: c.t }) },
    { at: 'السر مو', color: COL.grey, draw: c => ground + person({ type: 'w', x: 150, face: 'neutral', t: c.t }) +
        bubble(340, 110, 'تقاطعينه؟ ✋', { c: COL.grey, fs: 24, tail: 'none', pop: P(c, 3) }) + bigX(340, 110, 30, (c.lt - c.w(3) - .3) / .4) +
        bubble(340, 220, 'تمثلين؟ 🎭', { c: COL.grey, fs: 24, tail: 'none', pop: P(c, 5) }) + bigX(340, 220, 30, (c.lt - c.w(5) - .3) / .4) },
    { at: 'السر إنك', color: COL.gold, draw: c => ground + person({ type: 'w', x: 140, face: 'smirk', arms: c.lt > c.w(6) ? 'shh' : 'pointUp', t: c.t }) +
        bubble(350, 110, 'وش تقولين 💬', { c: COL.gold, fs: 28, tail: 'none', pop: P(c, 3) }) + bubble(350, 220, 'ومتى تسكتين 🤫', { c: COL.pink, fs: 28, tail: 'none', pop: P(c, 5) }) },
    { at: 'وتخلينه يشتاق', color: COL.pink, draw: c => ground + person({ type: 'm', x: 160, face: 'think', arms: 'chin', t: c.t }) +
        thought(340, 120, 200, 130, heart(0, 5, 2 + .2 * Math.sin(c.t * 6), COL.pink) , COL.pink, 210, 200) },
    { at: 'وهذا بالضبط', color: COL.gold, flash: COL.gold, draw: prodSc },
    { at: 'عبر خطة', color: COL.gold, draw: c => listSc(c, ['خطة ٣٠ يوم 📅', '١٠٠ رسالة جاهزة 💌', '٦٠ تحدّي 🎯', '٦٠ سؤال ❓'], [1, 4, 7, 9]) },
    { at: 'الرابط بالبايو', color: COL.pink, cta: true, draw: bioSc },
  ],
});
