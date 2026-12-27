// فيديو 14: الخيانة تبدأ قبل اللمس بأسابيع (سلسلة الهوكات الصادمة)
const ground = `<path d="M10 430 H510" stroke="#2a2230" stroke-width="2"/>`;
const floatHearts = (t, x, y, n = 3, c = COL.pink) => [...Array(n)].map((_, i) => { const p = ((t * .6 + i / n) % 1); return heart(x + Math.sin(p * 6 + i) * 18 + (i - 1) * 26, y - p * 120, .8 + p * .5, c, .3 * (1 - p)); }).join('');
const sparkle = (t, x, y, r = 90, n = 5, c = COL.gold) => [...Array(n)].map((_, i) => star(x + Math.cos(i * 1.26 + t) * r, y + Math.sin(i * 1.26 + t) * r * .8, .6 + .3 * Math.sin(t * 5 + i), c, .8)).join('');
const film = (x, y, s, c) => `<g transform="translate(${x} ${y}) scale(${s})" stroke="${c}" stroke-width="${4 / s}" fill="#000"><rect x="-120" y="-80" width="240" height="160" rx="10"/>${[...Array(6)].map((_, i) => `<rect x="${-105 + i * 40}" y="-72" width="14" height="10" rx="2"/><rect x="${-105 + i * 40}" y="62" width="14" height="10" rx="2"/>`).join('')}<path d="M-20 -25 L25 0 L-20 25Z" fill="${c}" fill-opacity=".25"/></g>`;
const SFX = [];
setupVideo({
  title: `الخيانة تبدأ قبل اللمس<br><span class="p">بأسابيع..</span><br><span class="bar">والدليل في دماغه 😱🔥</span>`,
  highlight: ['الخيانة', 'بأسابيع', 'دماغه', 'فيلم', 'جديد', 'برا', 'الدوبامين', 'الجدة', 'روتين', 'شرارة', 'يحبك', 'السبب', 'الاشتياق', 'تلاحقينه', 'صندوق', 'الشوق', 'الشغف', 'يشتاق', 'بالبايو'],
  scenes: [
    { at: 'الخيانة تبدأ قبل', color: COL.red, flash: COL.red, draw: c => ground +
        person({ type: 'w', x: 130, face: c.lt > c.w(4) ? 'shock' : 'neutral', t: c.t }) +
        person({ type: 'm', x: 390, face: 'smirk', arms: 'phone', flip: true, t: c.t, extra: phone(18, -172, .75, COL.pink, 0, `<path transform="translate(0 -2) scale(.5)" d="M0 14 C-26 -2 -14 -22 0 -8 C14 -22 26 -2 0 14Z" fill="${COL.pink}" stroke="none"/>`) }) +
        (c.lt > c.w(4) ? broken(260, 200, 1.6, COL.red, 3 + 5 * ease((c.lt - c.w(4)) / .5)) : heart(260, 200, 1.6, COL.pink)) +
        calendar(260, 70, .55 * easeBack(clamp((c.lt - c.w(4)) / .3)), '٣', COL.red) },
    { at: 'والدليل في', color: COL.purple, flash: COL.purple, draw: c =>
        `<circle cx="260" cy="240" r="150" stroke="${COL.man}" stroke-width="6" fill="#000"/>` + brain(260, 235, 1.25 + .05 * Math.sin(c.t * 6), COL.purple, ease(c.lt / .5)) +
        mark(420, 120, '؟', 1.2 * easeBack(clamp((c.lt - .3) / .3)), COL.red) },
    { at: 'الخيانة مو', color: COL.red, draw: c => film(260, 220, 1.3, COL.white) + bigX(260, 220, 110, (c.lt - c.w(5)) / .4) +
        mark(140, 110, '⚡', .8, COL.gold) },
    { at: 'الخيانة تبدأ من', color: COL.grey, draw: c => ground + couch(260, 320) +
        person({ type: 'w', x: 170, face: 'happy', sit: true, t: c.t, y: 430 }) +
        person({ type: 'm', x: 350, face: 'bored', sit: true, flip: true, t: c.t, y: 430 }) +
        clock(260, 90, 48, 9, (c.t * 120) % 60, COL.grey) },
    { at: 'يحس إن', color: COL.cyan, draw: c => ground +
        person({ type: 'm', x: 160, face: 'bored', arms: 'cross', t: c.t }) +
        bubble(350, 110, 'نفس الشي كل يوم 😐', { c: COL.cyan, fs: 24, tail: 'left', pop: c.lt / .3 }) +
        person({ type: 'w', x: 400, s: .8, face: 'neutral', flip: true, t: c.t, c: COL.grey, alpha: .5 }) },
    { at: 'وتبدأ المطاردة', color: COL.red, flash: COL.red, draw: c => ground + (c.lt > c.w(3) ? bigWord('برا', COL.red, (c.lt - c.w(3)) / .5, 150) : '') +
        house(110, 430, .9, COL.grey) +
        person({ type: 'm', x: lerp(200, 420, ease(c.lt / 1.6)), face: 'smirk', arms: 'phone', walk: c.lt < 1.6 ? c.t * 9 : null, t: c.t, extra: phone(18, -172, .75, COL.red, c.t) }) },
    { at: 'أبحاث علم', color: COL.purple, flash: COL.purple, draw: c =>
        `<circle cx="260" cy="230" r="140" stroke="${COL.man}" stroke-width="6" fill="#000"/>` + brain(260, 225, 1.15, COL.purple, .4 + .6 * clamp((c.lt - c.w(7)) / .4)) +
        bubble(260, 420, 'دوبامين ⚡', { c: COL.gold, fs: 28, tail: 'none', pop: (c.lt - c.w(7)) / .3 }) },
    { at: 'مع الجدة', color: COL.gold, draw: c => {
        const g = ease(c.lt / 1.2);
        return ground + `<rect x="110" y="${430 - 300 * g}" width="110" height="${300 * g}" rx="10" stroke="${COL.gold}" stroke-width="5" fill="${COL.gold}" fill-opacity=".15"/>` + sparkle(c.t, 165, 430 - 300 * g - 30, 50, 4) +
          `<text x="165" y="460" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="28" fill="${COL.gold}">جديد ✨</text>` +
          `<g opacity="${clamp((c.lt - c.w(3)) / .3)}"><rect x="300" y="${430 - 90 * g}" width="110" height="${90 * g}" rx="10" stroke="${COL.grey}" stroke-width="5" fill="#000"/><text x="355" y="460" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="28" fill="${COL.grey}">متوقع</text></g>`; } },
    { at: 'فإذا صارت', color: COL.cyan, draw: c => ground + (c.lt > c.w(3) ? bigWord('روتين', COL.cyan, (c.lt - c.w(3)) / .5, 140) : '') +
        [0, 1, 2].map(i => calendar(130 + i * 130, 300, .75, ['١', '٢', '٣'][i], COL.grey)).join('') +
        `<text x="260" y="420" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="34" fill="${COL.cyan}" opacity="${clamp((c.lt - c.w(6)) / .3)}">١٠٠٪ مضمون 😴</text>` },
    { at: 'يبدأ يدور', color: COL.red, flash: COL.red, draw: c => ground +
        person({ type: 'w', x: 110, s: .85, face: 'sad', t: c.t, c: COL.grey, alpha: .55 }) +
        person({ type: 'm', x: 330, face: 'smirk', arms: 'phone', flip: true, t: c.t, extra: phone(18, -172, .75, COL.red, c.t) }) +
        [...Array(6)].map((_, i) => { const a = i * 1.05 + c.t * 2, r = 50 + 20 * Math.sin(c.t * 6 + i); return star(330 + 0 + Math.cos(a) * r, 120 + Math.sin(a) * r * .7, .6, COL.gold, .9); }).join('') },
    { at: 'حتى لو', color: COL.pink, draw: c => ground +
        person({ type: 'm', x: 260, face: 'think', arms: 'chin', t: c.t }) +
        heart(260, 110, 1.4 * (0.6 + 0.4 * Math.abs(Math.sin(c.t * 3))), COL.pink, .2 + .2 * Math.abs(Math.sin(c.t * 9))) +
        bubble(400, 210, 'أحبها.. بس 💭', { c: COL.pink, fs: 22, tail: 'left', pop: (c.lt - c.w(3)) / .3 }) },
    { at: 'الغلطة إننا', color: COL.red, flash: COL.red, draw: c => ground +
        person({ type: 'w', x: 140, face: 'angry', arms: 'point', t: c.t }) + person({ type: 'm', x: 400, face: 'stress', arms: 'head', flip: true, t: c.t }) +
        bubble(190, 90, 'ليش تغيّرت؟!', { c: COL.red, fs: 26, tail: 'left', pop: (c.lt - c.w(2)) / .25 }) +
        mark(400, 110, '؟', 1.4 * easeBack(clamp((c.lt - c.w(5)) / .3)), COL.gold) },
    { at: 'كيف تخلينه', color: COL.gold, draw: c => ground + house(260, 430, 1.25, COL.gold, ease((c.lt - .2) / .8)) +
        `<g opacity="${clamp((c.lt - c.w(3)) / .4)}">${floatHearts(c.t, 260, 170, 4)}</g>` + sparkle(c.t, 260, 200, 170, 6) },
    { at: 'بدون ما', color: COL.red, draw: c => ground +
        person({ type: 'w', x: lerp(80, 170, ease(c.lt / 1.2)), face: 'sad', arms: 'stop', walk: c.lt < 1.2 ? c.t * 9 : null, t: c.t }) +
        person({ type: 'm', x: lerp(330, 430, ease(c.lt / 1.2)), face: 'bored', walk: c.lt < 1.2 ? c.t * 9 : null, t: c.t }) +
        bigX(250, 230, 90, (c.lt - c.w(2)) / .4) +
        bubble(170, 70, 'تحبني؟ 🥺', { c: COL.grey, fs: 24, tail: 'left', pop: (c.lt - c.w(4)) / .3 }) + bigX(170, 70, 34, (c.lt - c.w(5)) / .4) },
    { at: 'هنا يجي', color: COL.gold, flash: COL.gold, draw: c => `<g transform="translate(260 235) scale(${.7 + .3 * easeBack(clamp(c.lt / .45))}) translate(-260 -235)">${product(260, 235, 400, clamp(c.lt / .45))}</g>` +
        [...Array(8)].map((_, i) => star(260 + Math.cos(i * .8 + c.t) * 230, 235 + Math.sin(i * .8 + c.t) * 200, .8, COL.gold, .8)).join('') },
    { at: 'مية رسالة', color: COL.gold, draw: c => `<rect x="70" y="30" width="380" height="410" rx="18" stroke="${COL.gold}" stroke-width="5" fill="#000"/>` +
        ['١٠٠ رسالة جاهزة 💌', '٦٠ تحدّي 🎯', '٦٠ سؤال ❓', 'خطة ٣٠ يوم 📅'].map((s, i) => `<g opacity="${clamp((c.lt - c.w([0, 6, 8, 10][i])) / .3)}" transform="translate(0 ${(1 - ease((c.lt - c.w([0, 6, 8, 10][i])) / .3)) * 20})"><path d="M95 ${102 + i * 95} l14 14 l26 -30" stroke="${COL.green}" stroke-width="6" fill="none"/><text x="425" y="${115 + i * 95}" text-anchor="start" direction="rtl" font-family="Tajawal" font-weight="900" font-size="32" fill="#fff">${s}</text></g>`).join('') },
    { at: 'ترجع له', color: COL.pink, draw: c => ground + moon(410, 80, 40) + star(120, 60, .9) + star(200, 30, .6) +
        person({ type: 'w', x: 220, face: 'love', arms: 'hug', t: c.t }) + person({ type: 'm', x: 300, face: 'love', arms: 'hug', flip: true, t: c.t }) + floatHearts(c.t, 260, 150, 4) },
    { at: 'الرابط بالبايو', color: COL.pink, cta: true, draw: c => ground +
        person({ type: 'w', x: 140, face: 'happy', arms: 'pointUp', t: c.t }) + `<g transform="translate(0 ${Math.sin(c.t * 5) * 5})">${bio(350, 150)}</g>` +
        `<path d="M350 ${270 + Math.sin(c.t * 6) * 8} v-40 m-16 16 l16 -16 l16 16" stroke="${COL.gold}" stroke-width="6" fill="none"/>` },
  ],
});
