// فيديو 4: يصرف عليك غصب عنه (سكربت الفيديو الرابح الأول)
const ground = `<path d="M10 430 H510" stroke="#2a2230" stroke-width="2"/>`;
const floatHearts = (t, x, y, n = 3, c = COL.pink) => [...Array(n)].map((_, i) => { const p = ((t * .6 + i / n) % 1); return heart(x + Math.sin(p * 6 + i) * 18 + (i - 1) * 26, y - p * 120, .8 + p * .5, c, .3 * (1 - p)); }).join('');
const sparkle = (t, x, y, r = 90, n = 5, c = COL.gold) => [...Array(n)].map((_, i) => star(x + Math.cos(i * 1.26 + t) * r, y + Math.sin(i * 1.26 + t) * r * .8, .6 + .3 * Math.sin(t * 5 + i), c, .8)).join('');
const gift = (x, y, s = 1, c = COL.gold) => `<g transform="translate(${x} ${y}) scale(${s})" stroke="${c}" stroke-width="${4 / s}" fill="#000" stroke-linejoin="round"><rect x="-30" y="-26" width="60" height="46" rx="4"/><rect x="-34" y="-38" width="68" height="14" rx="3"/><path d="M0 -38 V20" stroke="${COL.pink}"/><path d="M0 -38 q-18 -22 -26 -6 q8 8 26 6 q18 -22 26 -6 q-8 8 -26 6" stroke="${COL.pink}"/></g>`;
const wallet = (x, y, s = 1, c = COL.gold) => `<g transform="translate(${x} ${y}) scale(${s})" stroke="${c}" stroke-width="${4 / s}" fill="#000"><rect x="-40" y="-26" width="80" height="52" rx="8"/><rect x="10" y="-10" width="30" height="20" rx="5"/><circle cx="22" cy="0" r="3" fill="${c}"/></g>`;

setupVideo({
  title: `زوجك راح يصرف عليك<br><span class="p">غصب عنه..</span><br><span class="bar">بالعقل الباطن 😱🔥</span>`,
  highlight: ['يصرف', 'الباطن', 'مضغوط', 'أبخل', 'مدح', 'ذوقك', 'كريم', 'أدلّع', 'فرحان', 'قرر', 'سبع', 'تنقلب', 'صندوق', 'الشوق', 'تتدلع', 'الليلة'],
  scenes: [
    { at: 'زوجك راح', color: COL.gold, flash: COL.gold, draw: c => ground + [...Array(10)].map((_, i) => { const y = ((c.t * 160 + i * 53) % 480) - 40, x = 30 + i * 50; return `<g transform="translate(${x} ${y}) rotate(${Math.sin(c.t * 3 + i) * 30})"><rect x="-20" y="-11" width="40" height="22" rx="3" stroke="${COL.green}" stroke-width="3" fill="#000"/><circle r="5" stroke="${COL.green}" stroke-width="2" fill="none"/></g>`; }).join('') +
        person({ type: 'w', x: 420, face: 'love', arms: 'heart', flip: true, t: c.t }) +
        person({ type: 'm', x: lerp(80, 290, ease(c.lt / 1.6)), face: 'happy', walk: c.lt < 1.6 ? c.t * 9 : null, t: c.t, extra: gift(40, -70, .8) }) +
        floatHearts(c.t, 420, 150) + sparkle(c.t, 330, 250, 60, 3) },
    { at: 'بالعقل الباطن', color: COL.purple, flash: COL.purple, draw: c =>
        `<circle cx="260" cy="250" r="150" stroke="${COL.man}" stroke-width="6" fill="#000"/>` + brain(260, 245, 1.25 + .05 * Math.sin(c.t * 6), COL.purple, ease(c.lt / .5)) +
        [...Array(5)].map((_, i) => gift(260 + Math.cos(c.t + i * 1.25) * 200, 250 + Math.sin(c.t + i * 1.25) * 180, .5, COL.gold)).join('') },
    { at: 'لا تقولين', color: COL.red, draw: c => ground +
        person({ type: 'w', x: 130, face: 'angry', arms: 'point', t: c.t }) + person({ type: 'm', x: 400, face: 'stress', arms: 'head', flip: true, t: c.t }) +
        bubble(170, 60, 'جب لي!', { c: COL.red, fs: 26, tail: 'left', pop: (c.lt - c.w(3)) / .25 }) +
        bubble(200, 130, 'اشتري لي!', { c: COL.red, fs: 26, tail: 'left', pop: (c.lt - c.w(5)) / .25 }) +
        bubble(260, 200, 'فلانة زوجها جاب لها 🙄', { c: COL.red, fs: 22, tail: 'left', pop: (c.lt - c.w(8)) / .25 }) },
    { at: 'كل ما طلبتي', color: COL.red, draw: c => ground +
        person({ type: 'm', x: 260, face: 'stress', arms: 'head', t: c.t, y: 430 + Math.sin(c.t * 30) * 2 }) +
        [0, 1, 2, 3].map(i => { const a = i * Math.PI / 2 + .78, r = 170 - 30 * ease((c.lt - i * .2) / .5); return `<path d="M${260 + Math.cos(a) * r} ${260 + Math.sin(a) * r} L${260 + Math.cos(a) * (r - 50)} ${260 + Math.sin(a) * (r - 50)}" stroke="${COL.red}" stroke-width="6" marker-end=""/>` + `<circle cx="${260 + Math.cos(a) * (r - 50)}" cy="${260 + Math.sin(a) * (r - 50)}" r="6" fill="${COL.red}"/>`; }).join('') +
        bubble(110, 90, 'طلب!', { c: COL.red, fs: 22, tail: 'none', pop: (c.lt - .1) / .2 }) + bubble(420, 90, 'طلب!', { c: COL.red, fs: 22, tail: 'none', pop: (c.lt - .5) / .2 }) },
    { at: 'وكل ما صار', color: COL.red, flash: COL.red, draw: c => ground + bigWord('أبخل', COL.red, (c.lt - c.w(3)) / .5, 150) +
        person({ type: 'm', x: 220, face: 'angry', arms: 'cross', t: c.t }) +
        wallet(380, 300, 1.4) + lockI(380, 230, 1.1 * easeBack(clamp((c.lt - .3) / .35)), COL.red) },
    { at: 'سوّي هذي', color: COL.gold, draw: c => ground +
        person({ type: 'w', x: 220, face: 'smirk', arms: 'pointUp', t: c.t }) + star(260, 60, 1.6 + .2 * Math.sin(c.t * 8), COL.gold) + sparkle(c.t, 230, 220, 150) },
    { at: 'مدح قبل', color: COL.gold, flash: COL.gold, draw: c => bigWord('مدح', COL.gold, c.lt / .5, 130) +
        `<g opacity="${clamp(c.lt / .3)}">${bubble(400, 270, 'مدح 😍', { c: COL.pink, fs: 34, w: 170, tail: 'none' })}<text x="400" y="350" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="30" fill="${COL.pink}">1</text></g>` +
        `<path d="M300 270 H220 m16 -16 l-16 16 l16 16" stroke="${COL.gold}" stroke-width="6" fill="none" opacity="${clamp((c.lt - c.w(1)) / .3)}"/>` +
        `<g opacity="${clamp((c.lt - c.w(2)) / .3)}">${gift(120, 280, 1.3)}<text x="120" y="350" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="30" fill="${COL.gold}">2</text></g>` },
    { at: 'قولي له', color: COL.pink, draw: c => ground +
        person({ type: 'w', x: 150, face: 'love', arms: 'open', t: c.t }) + person({ type: 'm', x: 380, face: c.lt > c.w(3) ? 'smirk' : 'neutral', arms: c.lt > c.w(3) ? 'hips' : 'down', flip: true, t: c.t }) +
        bubble(190, 90, 'انت ذوقك غير 😍', { c: COL.pink, fs: 28, tail: 'left', pop: (c.lt - c.w(2)) / .3 }) +
        (c.lt > c.w(3) ? sparkle(c.t, 380, 200, 70, 4) : '') },
    { at: 'لما تختار', color: COL.pink, draw: c => ground +
        person({ type: 'w', x: 260, face: 'happy', arms: 'hips', t: c.t, extra: crown(0, -262, 1) }) + sparkle(c.t, 260, 260, 120, 6, COL.pink) +
        person({ type: 'w', x: 90, s: .75, face: 'shock', t: c.t, c: COL.purple }) + person({ type: 'w', x: 440, s: .75, face: 'love', flip: true, t: c.t, c: COL.cyan }) +
        bubble(100, 150, 'من وين؟!', { c: COL.purple, fs: 22, pop: (c.lt - c.w(4)) / .3 }) + bubble(430, 150, 'يجنن! 😍', { c: COL.cyan, fs: 22, pop: (c.lt - c.w(5)) / .3 }) },
    { at: 'انتي هنا', color: COL.purple, flash: COL.purple, draw: c => {
        const g = ease((c.lt - .5) / 1.2);
        return `<circle cx="260" cy="230" r="160" stroke="${COL.man}" stroke-width="6" fill="#000"/>` + brain(260, 230, 1.1, COL.purple, .6) +
          `<path d="M260 330 V${330 - 90 * g}" stroke="${COL.green}" stroke-width="6"/>` +
          `<path d="M260 ${330 - 60 * g} q-40 -10 -50 -40 q40 0 50 40 M260 ${330 - 80 * g} q40 -10 50 -40 q-40 0 -50 40" stroke="${COL.green}" stroke-width="5" fill="${COL.green}" fill-opacity=".25" opacity="${g}"/>` +
          person({ type: 'w', x: 450, s: .7, face: 'smirk', arms: 'point', flip: true, t: c.t }); } },
    { at: 'أنا رجل', color: COL.gold, draw: c => ground +
        person({ type: 'm', x: 150, face: 'laugh', arms: 'hips', t: c.t, extra: crown(0, -262, 1.2 * easeBack(clamp(c.lt / .35))) }) +
        `<path d="M150 230 L60 430 H240 Z" fill="${COL.gold}" fill-opacity=".08"/>` +
        bubble(370, 90, 'أنا رجل كريم 💰', { c: COL.gold, fs: 24, tail: 'left', pop: c.lt / .3 }) +
        bubble(370, 190, 'أدلّع زوجتي 🎁', { c: COL.gold, fs: 24, tail: 'left', pop: (c.lt - c.w(3)) / .3 }) +
        bubble(370, 290, 'ذوقي أحلى 😎', { c: COL.gold, fs: 24, tail: 'left', pop: (c.lt - c.w(6)) / .3 }) },
    { at: 'عقله راح', color: COL.gold, draw: c => ground +
        person({ type: 'm', x: 160, face: 'think', arms: 'chin', t: c.t }) +
        thought(330, 120, 220, 140, gift(0, 10, 1.4 + .05 * Math.sin(c.t * 6)) + heart(70, -30, 1, COL.pink), COL.gold, 210, 200) +
        `<g transform="rotate(${c.t * 90} 80 110)"><circle cx="80" cy="110" r="22" stroke="${COL.purple}" stroke-width="6" stroke-dasharray="9 7" fill="none"/></g>` },
    { at: 'وراح يجيب', color: COL.gold, draw: c => ground +
        person({ type: 'w', x: 420, face: 'love', arms: 'open', flip: true, t: c.t }) +
        person({ type: 'm', x: lerp(70, 300, ease(c.lt / 1.3)), face: 'laugh', walk: c.lt < 1.3 ? c.t * 10 : null, t: c.t, extra: gift(40, -70, .9) }) + floatHearts(c.t, 360, 170) },
    { at: 'ويحس إنه', color: COL.gold, draw: c => ground +
        person({ type: 'm', x: 300, face: 'smirk', arms: 'hips', t: c.t, extra: crown(0, -262, 1) }) +
        bubble(330, 90, 'أنا اللي قررت 😎', { c: COL.gold, fs: 26, tail: 'right', pop: (c.lt - c.w(4)) / .3 }) +
        person({ type: 'w', x: 110, face: c.lt > c.w(5) ? 'smirk' : 'happy', arms: c.lt > c.w(5) ? 'shh' : 'down', t: c.t }) },
    { at: 'بس اسمعيني', color: COL.red, flash: COL.red, draw: c => ground +
        person({ type: 'w', x: 170, face: 'shock', arms: 'head', t: c.t }) + mark(360, 300, '!', 3.4 * easeBack(c.lt / .3), COL.red) },
    { at: 'هذي تقنية', color: COL.gold, draw: c => bigWord('7', COL.gold, (c.lt - c.w(4)) / .5, 330) +
        [...Array(7)].map((_, i) => { const x = 70 + (i % 4) * 127 + (i >= 4 ? 63 : 0), y = 120 + Math.floor(i / 4) * 150, p = easeBack(clamp((c.lt - i * .12) / .3));
          return `<g transform="translate(${x} ${y}) scale(${p})"><rect x="-48" y="-60" width="96" height="120" rx="14" stroke="${i ? COL.grey : COL.gold}" stroke-width="5" fill="#000"/>` +
            (i ? lockI(0, 0, .8, COL.grey) : `<text y="18" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="54" fill="${COL.gold}">1</text>`) + `</g>`; }).join('') },
    { at: 'إذا سويتيها', color: COL.red, flash: COL.red, draw: c => ground + (c.lt > c.w(5) ? bigWord('تنقلب', COL.red, (c.lt - c.w(5)) / .5, 170) : '') + clock(260, 90, 50, 2, 0, COL.red) +
        person({ type: 'w', x: 130, face: c.lt > c.w(5) ? 'cry' : 'happy', arms: 'open', t: c.t }) +
        person({ type: 'm', x: 380, face: 'angry', arms: 'stop', flip: true, t: c.t }) + (c.lt > c.w(5) ? broken(260, 220, 1.4, COL.red, 6) : '') },
    { at: 'أنا شرحت', color: COL.gold, draw: c => ground +
        `<rect x="190" y="30" width="310" height="330" rx="18" stroke="${COL.gold}" stroke-width="5" fill="#000"/>` +
        ['وش تقولين 💬', 'متى تقولينها ⏰', 'كيف يبادر هو 🎁'].map((s, i) => `<g opacity="${clamp((c.lt - c.w([6, 8, 10][i])) / .3)}"><path d="M212 ${95 + i * 95} l14 14 l26 -30" stroke="${COL.green}" stroke-width="6" fill="none"/><text x="480" y="${108 + i * 95}" text-anchor="start" direction="rtl" font-family="Tajawal" font-weight="900" font-size="29" fill="#fff">${s}</text></g>`).join('') +
        person({ type: 'w', x: 100, face: 'happy', arms: 'point', t: c.t }) },
    { at: 'في صندوق', color: COL.gold, flash: COL.gold, draw: c => `<g transform="translate(260 235) scale(${.7 + .3 * easeBack(clamp(c.lt / .45))}) translate(-260 -235)">${product(260, 235, 400, clamp(c.lt / .45))}</g>` +
        [...Array(8)].map((_, i) => star(260 + Math.cos(i * .8 + c.t) * 230, 235 + Math.sin(i * .8 + c.t) * 200, .8, COL.gold, .8)).join('') },
    { at: 'لا تخلين', color: COL.pink, draw: c => ground +
        person({ type: 'w', x: 110, face: 'love', arms: 'heart', t: c.t, c: COL.purple, extra: gift(0, -130, .7) }) + person({ type: 'm', x: 200, s: .9, face: 'love', t: c.t, c: COL.purple }) + floatHearts(c.t, 150, 140, 3, COL.purple) +
        `<g opacity="${clamp((c.lt - c.w(4)) / .3)}">${person({ type: 'm', x: 330, face: 'bored', arms: 'phone', t: c.t, extra: phone(18, -170, .7, COL.cyan) })}</g>` +
        person({ type: 'w', x: 440, face: c.lt > c.w(7) ? 'sad' : 'bored', arms: 'cross', flip: true, t: c.t }) +
        bubble(420, 80, 'بعدين.. يا ريت 😔', { c: COL.grey, fs: 22, tail: 'right', pop: (c.lt - c.w(8)) / .3 }) },
    { at: 'روحي الحين', color: COL.pink, cta: true, draw: c => ground +
        person({ type: 'w', x: 140, face: 'happy', arms: 'pointUp', t: c.t }) + `<g transform="translate(0 ${Math.sin(c.t * 5) * 5})">${bio(350, 150)}</g>` +
        `<path d="M350 ${270 + Math.sin(c.t * 6) * 8} v-40 m-16 16 l16 -16 l16 16" stroke="${COL.gold}" stroke-width="6" fill="none"/>` },
    { at: 'وخذي الصندوق', color: COL.gold, draw: c => `<g transform="translate(260 235) scale(${.8 + .2 * easeBack(clamp(c.lt / .4))}) translate(-260 -235)">${product(260, 235, 380, 1)}</g>` + sparkle(c.t, 260, 235, 220, 7) },
    { at: 'وابدئي الليلة', color: COL.gold, draw: c => ground + moon(410, 80, 40) + star(120, 60, .9) + star(200, 30, .6) + star(320, 50, .7) +
        person({ type: 'w', x: 220, face: 'love', arms: 'hug', t: c.t }) + person({ type: 'm', x: 300, face: 'love', arms: 'hug', flip: true, t: c.t }) + floatHearts(c.t, 260, 150, 4) },
  ],
});
