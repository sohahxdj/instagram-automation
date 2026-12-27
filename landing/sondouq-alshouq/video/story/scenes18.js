// فيديو 18: سلسلة الهوكات الصادمة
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
  title: `٣٠ يوماً كافية<br><span class="p">لقلب ميزان الاشتياق</span><br><span class="bar">في العلاقة 😱🔥</span>`,
  highlight: ['ثلاثين', 'يوماً', 'كافية', 'ميزان', 'الاشتياق', 'سنوات', 'معجزات', 'العادات', 'المنتظم', 'برمجة', 'الدماغ', 'التكرار', 'عملية', 'يشتاق', 'صندوق', 'الشوق', 'بالبايو'],
  scenes: [
    { at: 'ثلاثين يوماً كافية', color: COL.gold, flash: COL.gold, draw: c => calendar(260, 110, 1.1 * easeBack(clamp(c.lt / .35)), '٣٠', COL.gold) + scaleB(260, 280, lerp(14, -14, ease((c.lt - c.w(3)) / 1))) },
    { at: 'كثير يظنون', color: COL.grey, draw: c => ground + person({ type: 'w', x: 150, face: 'sad', arms: 'cross', t: c.t }) + bubble(350, 110, 'يحتاج سنين 😔', { c: COL.grey, fs: 26, tail: 'none', pop: P(c, 6) }) + bubble(350, 220, 'معجزة ✨', { c: COL.grey, fs: 26, tail: 'none', pop: P(c, 9) }) },
    { at: 'لكن في علم', color: COL.purple, flash: COL.purple, draw: c => brainSc(c) },
    { at: 'ثلاثين يوماً من', color: COL.gold, draw: c => [...Array(30)].map((_, i) => { const x = 95 + (i % 6) * 66, y = 50 + Math.floor(i / 6) * 76, on = c.lt > i * .11; return `<rect x="${x - 26}" y="${y - 26}" width="52" height="52" rx="8" stroke="${on ? COL.gold : COL.grey}" stroke-width="4" fill="#000"/>` + (on ? `<path d="M${x - 12} ${y} l8 9 l16 -18" stroke="${COL.green}" stroke-width="5" fill="none"/>` : ''); }).join('') },
    { at: 'الرسائل الأسئلة', color: COL.pink, draw: c => bubble(150, 150, 'رسالة 💌', { c: COL.pink, fs: 28, tail: 'none', pop: c.lt / .3 }) + bubble(370, 150, 'سؤال ❓', { c: COL.cyan, fs: 28, tail: 'none', pop: P(c, 1) }) + bubble(260, 290, 'تحدّي 🎯', { c: COL.gold, fs: 28, tail: 'none', pop: P(c, 2) }) },
    { at: 'كافية لإعادة', color: COL.purple, draw: c => brainSc(c, `<g transform="rotate(${c.t * 90} 260 235)"><circle cx="260" cy="235" r="185" stroke="${COL.green}" stroke-width="5" stroke-dasharray="20 14" fill="none"/></g>`) },
    { at: 'لأن الدماغ', color: COL.purple, draw: c => brainSc(c, [0, 1, 2].map(i => `<g transform="rotate(${c.t * 120 + i * 120} 260 235)"><path d="M260 65 a170 170 0 0 1 120 50" stroke="${COL.gold}" stroke-width="6" fill="none"/><path d="M380 115 l-4 -22 M380 115 l-22 4" stroke="${COL.gold}" stroke-width="6"/></g>`).join('')) },
    { at: 'مو من نصيحة', color: COL.red, draw: c => `<rect x="160" y="80" width="200" height="260" rx="12" stroke="${COL.white}" stroke-width="5" fill="#000"/>` + [0, 1, 2, 3, 4].map(i => `<path d="M190 ${130 + i * 40} H330" stroke="${COL.grey}" stroke-width="5"/>`).join('') + bigX(260, 210, 110, (c.lt - c.w(4)) / .4) },
    { at: 'لو حابة', color: COL.pink, draw: c => ground + [0, 1, 2, 3].map(i => `<path d="M${120 + i * 80} ${430 - i * 40} h80 v-40" stroke="${COL.gold}" stroke-width="5" fill="none"/>`).join('') +
        person({ type: 'w', x: lerp(120, 300, ease(c.lt / 2)), y: 430 - 120 * ease(c.lt / 2), s: .8, face: 'happy', walk: c.lt < 2 ? c.t * 9 : null, t: c.t }) + heart(440, 200, 1.4, COL.pink) },
    { at: 'ومعك كلمات', color: COL.gold, draw: c => ground + person({ type: 'w', x: 120, face: 'happy', arms: 'point', t: c.t }) +
        bubble(340, 120, 'شكراً يا قلبي 🤍', { c: COL.gold, fs: 26, tail: 'none', pop: P(c, 2) }) + bubble(340, 230, 'ممكن تساعدني؟ 🙏', { c: COL.pink, fs: 26, tail: 'none', pop: P(c, 3) }) },
    { at: 'خذي صندوق', color: COL.gold, flash: COL.gold, draw: prodSc },
    { at: 'اللي يجمع', color: COL.gold, draw: c => listSc(c, ['١٠٠ رسالة جاهزة 💌', '٦٠ تحدّي 🎯', '٦٠ سؤال ❓', 'خطة ٣٠ يوم 📅'], [2, 5, 7, 9]) },
    { at: 'الرابط بالبايو', color: COL.pink, cta: true, draw: bioSc },
  ],
});
