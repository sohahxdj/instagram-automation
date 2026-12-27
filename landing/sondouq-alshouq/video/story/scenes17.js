// فيديو 17: سلسلة الهوكات الصادمة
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
  title: `«أنا مشغول»<br><span class="p">غالباً كذبة..</span><br><span class="bar" style="font-size:31px">والحقيقة وراها رقمين 😱🔥</span>`,
  highlight: ['مشغول', 'كذبة', 'رقمين', 'مضغوط', 'ساعات', 'الأولويات', 'الشحن', 'بمكافأة', 'حلو', 'بضغط', 'لوم', 'ملل', 'شوق', 'تلاحقينه', 'صندوق', 'الشوق', 'بالبايو'],
  scenes: [
    { at: 'أنا مشغول', color: COL.red, flash: COL.red, draw: c => ground + (c.lt > c.w(3) ? bigWord('كذبة', COL.red, P(c, 3) * .6, 130) : '') + desk(260, COL.white, 1) + chair(250) +
        person({ type: 'm', x: 250, face: 'bored', sit: true, arms: 'type', t: c.t }) + bubble(170, 60, "أنا مشغول 😤", { c: COL.white, fs: 24, tail: 'right', pop: c.lt / .3 }) },
    { at: 'والحقيقة وراها', color: COL.gold, flash: COL.gold, draw: c => [0, 1].map(i => { const p = easeBack(clamp((c.lt - i * .25) / .35)); return `<g transform="translate(${170 + i * 180} 230) scale(${p})"><rect x="-70" y="-95" width="140" height="190" rx="18" stroke="${COL.gold}" stroke-width="6" fill="#000"/><text y="30" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="100" fill="${COL.gold}">${i ? '٢' : '١'}</text></g>`; }).join('') },
    { at: 'لما يقول', color: COL.red, draw: c => ground + person({ type: 'm', x: 260, face: 'stress', arms: 'head', t: c.t }) + bubble(260, 60, 'مضغوط ومشغول! 😩', { c: COL.red, fs: 26, tail: 'none', pop: P(c, 2) }) },
    { at: 'غالباً المشكلة', color: COL.cyan, draw: c => clock(260, 220, 130, 3, (c.t * 200) % 60, COL.cyan) + bigX(260, 220, 120, (c.lt - c.w(5)) / .4) },
    { at: 'المشكلة في ترتيب', color: COL.gold, draw: c => ['١  الشغل 💼', '٢  الجوال 📱', '٣  انتي ❤️'].map((s, i) => { const p = ease((c.lt - .2 - i * .35) / .3); return `<g opacity="${p}"><rect x="90" y="${70 + i * 120}" width="${340 - i * 60}" height="90" rx="14" stroke="${i === 2 ? COL.pink : COL.grey}" stroke-width="5" fill="#000"/><text x="${410 - i * 60}" y="${128 + i * 120}" text-anchor="start" direction="rtl" font-family="Tajawal" font-weight="900" font-size="34" fill="${i === 2 ? COL.pink : '#fff'}">${s}</text></g>`; }).join('') },
    { at: 'وفي مستوى', color: COL.red, flash: COL.red, draw: c => battery(260, 220, .9 - .75 * ease(c.lt / 1.6), c.lt > 1 ? COL.red : COL.green) + heart(260, 360, 1.6, COL.pink, .2) },
    { at: 'الإنسان بطبيعته', color: COL.gold, draw: c => ground + gift(400, 360, 1.4) + sparkle(c.t, 400, 330, 70, 4) +
        person({ type: 'm', x: lerp(80, 300, ease(c.lt / 1.6)), face: 'laugh', walk: c.lt < 1.6 ? c.t * 10 : null, t: c.t }) + (c.lt > c.w(9) ? floatHearts(c.t, 400, 260) : '') },
    { at: 'ويتهرب من', color: COL.red, draw: c => ground + person({ type: 'w', x: 120, face: 'angry', arms: 'point', t: c.t }) +
        person({ type: 'm', x: lerp(300, 450, ease((c.lt - .3) / 1.4)), face: 'bored', walk: c.lt > .3 && c.lt < 1.7 ? c.t * 9 : null, t: c.t }) +
        bubble(250, 70, 'ضغط 😤', { c: COL.red, fs: 24, tail: 'none', pop: P(c, 6) }) + bubble(150, 140, 'لوم 👉', { c: COL.red, fs: 24, tail: 'none', pop: P(c, 8) }) + bubble(350, 140, 'ملل 😴', { c: COL.grey, fs: 24, tail: 'none', pop: P(c, 10) }) },
    { at: 'إذا تبين', color: COL.pink, draw: c => ground + person({ type: 'w', x: 140, face: 'smirk', arms: 'point', t: c.t }) +
        bubble(350, 150, 'مشغول 😤', { c: COL.grey, fs: 30, tail: 'none' }) + bigX(350, 150, 50, (c.lt - c.w(4)) / .4) + (c.lt > c.w(8) ? floatHearts(c.t, 350, 330, 4) : '') },
    { at: 'لازم تغيرين', color: COL.pink, draw: c => ground + person({ type: 'w', x: 220, face: 'happy', arms: 'type', t: c.t, extra: phone(14, -146, .75, COL.pink) }) + floatHearts(c.t, 260, 160, 4) + mark(400, 150, '💬', .8, COL.white) },
    { at: 'في صندوق', color: COL.gold, flash: COL.gold, draw: prodSc },
    { at: 'مية رسالة', color: COL.gold, draw: c => listSc(c, ['١٠٠ رسالة جاهزة 💌', '٦٠ تحدّي 🎯', '٦٠ سؤال ❓', 'كلمات شكر وطلب 🤍', 'خطة ٣٠ يوم 📅'], [0, 6, 8, 10, 16], 30, 80) },
    { at: 'الرابط بالبايو', color: COL.pink, cta: true, draw: bioSc },
  ],
});
