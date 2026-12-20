// فيديو 15: سلسلة الهوكات الصادمة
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
  title: `٨٠٪ من البرود الزوجي<br><span class="p">سببه جملة غلط..</span><br><span class="bar">تقال يومياً 😱🔥</span>`,
  highlight: ['ثمانين', 'بالمية', 'البرود', 'غلط', 'يومياً', 'حب', 'تقفل', 'الدفاعي', 'اتهام', 'تحقيق', 'بارد', 'شكر', 'تفتح', 'فوري', 'صندوق', 'الشوق', 'يشتاق', 'بالبايو'],
  scenes: [
    { at: 'ثمانين بالمية من', color: COL.red, flash: COL.red, draw: c => ground + bigWord('٨٠٪', COL.red, c.lt / .5, 170) +
        person({ type: 'w', x: 150, face: 'sad', arms: 'cross', t: c.t }) + person({ type: 'm', x: 370, face: 'bored', arms: 'cross', flip: true, t: c.t }) + snow(260, 300, 1.2 + .1 * Math.sin(c.t * 4)) },
    { at: 'تخيلي إن', color: COL.purple, draw: c => ground + person({ type: 'w', x: 200, face: 'think', arms: 'chin', t: c.t }) + mark(380, 180, '؟', 1.6 * easeBack(clamp(c.lt / .3)), COL.purple) },
    { at: 'مو سببه', color: COL.pink, draw: c => heart(260, 230, 6 + .4 * Math.sin(c.t * 6), COL.pink, .2) + bubble(260, 420, 'الحب موجود ❤️', { c: COL.pink, fs: 28, tail: 'none', pop: P(c, 2) }) },
    { at: 'سببه إن', color: COL.red, draw: c => ground + person({ type: 'w', x: 140, face: 'angry', arms: 'point', t: c.t }) + person({ type: 'm', x: 400, face: 'stress', arms: 'head', flip: true, t: c.t }) +
        bubble(200, 70, 'دايماً تتأخر! 😤', { c: COL.red, fs: 24, tail: 'left', pop: P(c, 5) }) + bubble(230, 150, 'ما تهتم فيني!', { c: COL.red, fs: 24, tail: 'left', pop: P(c, 8) }) },
    { at: 'تقفل قلبه', color: COL.red, flash: COL.red, draw: c => heart(260, 220, 5, COL.pink, .15) + lockI(260, 230, 1.6 * easeBack(clamp((c.lt - .2) / .35)), COL.red) },
    { at: 'علم النفس', color: COL.purple, flash: COL.purple, draw: c => brainSc(c, shield(420, 90, 1.3 * easeBack(clamp(P(c, 6))), COL.red)) },
    { at: 'لما يحس', color: COL.red, draw: c => ground + lamp(330, 140, 1) + chair(330) + person({ type: 'm', x: 330, face: 'stress', sit: true, t: c.t }) +
        person({ type: 'w', x: 120, face: 'angry', arms: 'point', t: c.t }) + bubble(150, 60, 'وين كنت؟!', { c: COL.red, fs: 26, tail: 'left', pop: P(c, 3) }) },
    { at: 'فيقفل ويصير', color: COL.cyan, draw: c => ground + (c.lt > c.w(2) ? bigWord('بارد', COL.cyan, P(c, 2) * .6, 150) : '') + person({ type: 'm', x: 260, face: 'bored', arms: 'cross', t: c.t }) +
        [...Array(6)].map((_, i) => snow(80 + i * 75, ((c.t * 60 + i * 70) % 420), .8)).join('') },
    { at: 'في المقابل', color: COL.gold, flash: COL.gold, draw: c => ground + person({ type: 'w', x: 150, face: 'love', arms: 'open', t: c.t }) + person({ type: 'm', x: 380, face: c.lt > c.w(3) ? 'happy' : 'neutral', flip: true, t: c.t }) +
        bubble(190, 90, 'شكراً يا قلبي 🤍', { c: COL.gold, fs: 26, tail: 'left', pop: P(c, 3) }) + (c.lt > c.w(3) ? sparkle(c.t, 380, 200, 70, 4) : '') },
    { at: 'أو طلب', color: COL.gold, draw: c => ground + person({ type: 'w', x: 150, face: 'happy', arms: 'heart', t: c.t }) + person({ type: 'm', x: 380, face: 'happy', arms: 'hips', flip: true, t: c.t }) +
        bubble(200, 90, 'ممكن تساعدني؟ 🙏', { c: COL.pink, fs: 24, tail: 'left', pop: P(c, 1) }) + bubble(380, 170, 'أكيد 😍', { c: COL.gold, fs: 24, tail: 'right', pop: P(c, 3) }) },
    { at: 'تفتح باب', color: COL.gold, draw: c => ground + house(260, 430, 1.25, COL.gold, ease((c.lt - .2) / .8)) + `<g opacity="${clamp((c.lt - .6) / .4)}">${floatHearts(c.t, 260, 170, 4)}</g>` + sparkle(c.t, 260, 200, 170, 6) },
    { at: 'إذا تعبتي', color: COL.grey, draw: c => ground + person({ type: 'w', x: 260, face: 'cry', arms: 'head', t: c.t }) + bubble(260, 70, 'كل يوم نفس المشكلة 😔', { c: COL.grey, fs: 22, tail: 'none', pop: P(c, 3) }) },
    { at: 'في صندوق', color: COL.gold, flash: COL.gold, draw: prodSc },
    { at: 'كلمات شكر وطلب', color: COL.gold, draw: c => ground + person({ type: 'w', x: 120, face: 'happy', arms: 'point', t: c.t }) +
        bubble(340, 110, 'كلمات شكر 💛', { c: COL.gold, fs: 28, tail: 'none', pop: P(c, 1) }) + bubble(340, 210, 'كلمات طلب 🙏', { c: COL.pink, fs: 28, tail: 'none', pop: P(c, 2) }) + bubble(340, 310, 'جاهزة لكل يوم ✅', { c: COL.green, fs: 26, tail: 'none', pop: P(c, 6) }) },
    { at: 'مع مية', color: COL.gold, draw: c => listSc(c, ['١٠٠ رسالة جاهزة 💌', '٦٠ تحدّي 🎯', '٦٠ سؤال ❓', 'خطة ٣٠ يوم 📅'], [1, 4, 6, 8]) },
    { at: 'تخليه يشتاق', color: COL.pink, draw: hugSc },
    { at: 'الرابط بالبايو', color: COL.pink, cta: true, draw: bioSc },
  ],
});
