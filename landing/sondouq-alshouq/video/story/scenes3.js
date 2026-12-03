// فيديو 3: السؤال اللي يفتح قلبه
const ground = `<path d="M10 430 H510" stroke="#2a2230" stroke-width="2"/>`;
const floatHearts = (t, x, y, n = 3, c = COL.pink) => [...Array(n)].map((_, i) => { const p = ((t * .6 + i / n) % 1); return heart(x + Math.sin(p * 6 + i) * 18 + (i - 1) * 26, y - p * 120, .8 + p * .5, c, .3 * (1 - p)); }).join('');
const sparkle = (t, x, y, r = 90, n = 5, c = COL.gold) => [...Array(n)].map((_, i) => star(x + Math.cos(i * 1.26 + t) * r, y + Math.sin(i * 1.26 + t) * r * .8, .6 + .3 * Math.sin(t * 5 + i), c, .8)).join('');
const sofa = (c, wf, mf, extraW = '', extraM = '') => couch(260, 330) +
  person({ type: 'w', x: 140, y: 400, face: wf, arms: 'sitDown', sit: true, t: c.t, extra: extraW }) +
  person({ type: 'm', x: 380, y: 400, face: mf, arms: 'sitDown', sit: true, flip: true, t: c.t, extra: extraM });

setupVideo({
  title: `سؤال واحد يخلي زوجك<br><span class="p">الساكت.. يتكلم</span><br><span class="bar">ساعة كاملة 😱❤️</span>`,
  highlight: ['ساكت', 'تحقيق', 'يقفل', 'فخور', 'بطل', 'الوحيدة', 'تعلق', 'يصدك', '60', 'صندوق', 'الشوق', '100', 'الصمت', 'الليلة'],
  scenes: [
    { at: 'زوجك ساكت', color: COL.grey, draw: c => sofa(c, 'think', 'bored') +
        bubble(380, 140, '      ', { c: COL.grey, w: 110, tail: 'right', pop: c.lt / .3 }) + dots(380, 140, c.t, COL.grey, .9) + mark(150, 140, '?', 1.3, COL.pink) },
    { at: 'يرجع البيت', color: COL.gold, draw: c => ground + house(420, 430, .9, COL.white, 1) +
        person({ type: 'm', x: lerp(80, 330, ease(c.lt / 1)), face: 'tired', walk: c.lt < 1 ? c.t * 9 : null, t: c.t }) },
    { at: 'وكل جوابه', color: COL.grey, draw: c => sofa(c, 'sad', 'bored', '', phone(30, -140, .7, COL.cyan)) +
        bubble(380, 110, 'عادي', { c: COL.grey, fs: 30, tail: 'right', pop: (c.lt - c.w(2)) / .3 }) +
        bubble(330, 200, 'تمام', { c: COL.grey, fs: 30, tail: 'right', pop: (c.lt - c.w(3)) / .3 }) },
    { at: 'لا تسألينه', color: COL.red, draw: c => ground +
        person({ type: 'w', x: 150, face: 'angry', arms: 'hips', t: c.t }) + person({ type: 'm', x: 390, face: 'bored', arms: 'cross', flip: true, t: c.t }) +
        bubble(170, 70, 'وش فيك؟', { c: COL.red, fs: 28, tail: 'left', pop: (c.lt - c.w(2)) / .3 }) +
        bubble(210, 150, 'ليش ساكت؟', { c: COL.red, fs: 28, tail: 'left', pop: (c.lt - c.w(4)) / .3 }) },
    { at: 'هذي أسئلة', color: COL.red, flash: COL.red, draw: c => lamp(300, 150, .6 + .4 * Math.abs(Math.sin(c.t * 9))) + bigWord('تحقيق', COL.red, c.lt / .5, 120) +
        chair(300) + person({ type: 'm', x: 300, face: 'stress', arms: 'sitDown', sit: true, t: c.t }) +
        person({ type: 'w', x: 100, face: 'angry', arms: 'point', t: c.t }) },
    { at: 'تخليه يقفل', color: COL.red, draw: c => ground +
        person({ type: 'm', x: 260, face: 'angry', arms: 'cross', t: c.t }) +
        `<g transform="translate(260 150) scale(${1 + .15 * easeBack(c.lt / .4)})">${lockI(0, 0, 1.8, COL.red)}</g>` +
        `<circle cx="260" cy="300" r="${130 - ease(c.lt / 1) * 30}" stroke="${COL.red}" stroke-width="4" stroke-dasharray="14 10" fill="none"/>` },
    { at: 'اسأليه بدالها', color: COL.gold, flash: COL.gold, draw: c => ground +
        person({ type: 'w', x: 220, face: 'smirk', arms: 'pointUp', t: c.t }) + star(260, 60, 1.6 + .2 * Math.sin(c.t * 8), COL.gold) + sparkle(c.t, 230, 220, 150) },
    { at: 'وش أكثر', color: COL.pink, draw: c => sofa(c, 'happy', c.lt > 1.6 ? 'smirk' : 'bored') +
        bubble(200, 80, 'وش أكثر شي فخور فيه', { c: COL.pink, fs: 24, tail: 'left', pop: c.lt / .3 }) +
        bubble(230, 150, 'سويته هالسنة؟ 🤍', { c: COL.pink, fs: 24, tail: 'left', pop: (c.lt - c.w(4)) / .3 }) },
    { at: 'هذا السؤال', color: COL.gold, draw: c => ground +
        person({ type: 'm', x: 260, face: 'love', arms: 'heart', t: c.t, extra: heart(0, -130, 1.3 + .15 * Math.sin(c.t * 8), COL.red, .6) }) +
        `<circle cx="260" cy="300" r="${60 + 40 * ((c.t * .8) % 1)}" stroke="${COL.gold}" stroke-width="3" fill="none" opacity="${1 - ((c.t * .8) % 1)}"/>` +
        `<path d="M110 120 L230 280" stroke="${COL.pink}" stroke-width="4" stroke-dasharray="8 8"/>` + bubble(110, 100, '؟', { c: COL.pink, fs: 30, w: 60, tail: 'none' }) },
    { at: 'إنه يحس', color: COL.gold, flash: COL.gold, draw: c => ground + bigWord('بطل', COL.gold, (c.lt - c.w(3)) / .5, 130) +
        person({ type: 'm', x: 260, face: 'laugh', arms: 'hips', t: c.t, extra: crown(0, -262, 1.3 * easeBack(clamp((c.lt - c.w(3)) / .35))) }) +
        `<path d="M260 240 L130 430 H390 Z" fill="${COL.gold}" fill-opacity=".08"/>` + sparkle(c.t * 1.3, 260, 230, 170, 7) },
    { at: 'راح يتكلم', color: COL.gold, draw: c => sofa(c, 'love', 'laugh') +
        [0, 1, 2].map(i => { const p = ((c.t * .5 + i / 3) % 1); return bubble(390 - p * 60, 250 - p * 190, ['😄', '💬', '❤️'][i], { c: COL.man, fs: 24, w: 70, tail: 'none' }).replace('<g', `<g opacity="${1 - p}"`); }).join('') },
    { at: 'ويحس إنك', color: COL.pink, draw: c => ground + bigWord('الوحيدة', COL.pink, (c.lt - c.w(3)) / .5, 120) +
        `<path d="M150 0 L70 430 H230 Z" fill="${COL.pink}" fill-opacity="${.12 * ease(c.lt / .5)}"/>` +
        person({ type: 'w', x: 150, face: 'love', arms: 'heart', t: c.t }) +
        person({ type: 'm', x: 360, face: 'love', flip: true, t: c.t }) + [...Array(4)].map((_, i) => person({ type: 'w', x: 290 + i * 60 - 30, y: 300, s: .35, c: COL.grey, t: c.t, alpha: .35 })).join('').slice(0, 0) + floatHearts(c.t, 360, 170) },
    { at: 'وكل ما', color: COL.pink, draw: c => ground + bigWord('تعلق', COL.pink, (c.lt - c.w(3)) / .5, 130) +
        person({ type: 'w', x: 170, face: 'love', arms: 'hug', t: c.t }) + person({ type: 'm', x: 350, face: 'laugh', arms: 'open', flip: true, t: c.t }) +
        heart(260, 150, 1.2 + ease(c.lt / c.dur) * 1.6, COL.red, .5) },
    { at: 'بس انتبهي', color: COL.red, flash: COL.red, draw: c => ground +
        person({ type: 'w', x: 170, face: 'shock', arms: 'head', t: c.t }) + mark(360, 300, '!', 3.4 * easeBack(c.lt / .3), COL.red) },
    { at: 'لو سألتيه', color: COL.orange, draw: c => ground +
        person({ type: 'm', x: 330, face: 'tired', arms: 'head', t: c.t }) +
        `<g opacity="${clamp((c.lt - c.w(2)) / .3)}"><rect x="420" y="110" width="60" height="30" rx="5" stroke="${COL.red}" stroke-width="4" fill="none"/><rect x="424" y="114" width="${12 - 6 * Math.abs(Math.sin(c.t * 4))}" height="22" fill="${COL.red}"/><path d="M480 118 v14" stroke="${COL.red}" stroke-width="5"/></g>` +
        `<g opacity="${clamp((c.lt - c.w(4)) / .3)}"><ellipse cx="450" cy="200" rx="40" ry="12" stroke="${COL.orange}" stroke-width="4" fill="none"/><path d="M405 175 v40 M495 175 v40" stroke="${COL.orange}" stroke-width="4"/>${mark(450, 165, '?', .6, COL.orange)}</g>` +
        person({ type: 'w', x: 130, face: 'happy', arms: 'wave', t: c.t }) + bubble(150, 90, 'وش أكثر شي..', { c: COL.pink, fs: 22, tail: 'left', pop: c.lt / .3 }) },
    { at: 'راح يصدك', color: COL.red, flash: COL.red, draw: c => ground +
        person({ type: 'm', x: 340, face: 'angry', arms: 'stop', flip: true, t: c.t }) + person({ type: 'w', x: 140, face: 'cry', t: c.t }) +
        bubble(350, 100, 'مو الحين!', { c: COL.red, fs: 28, tail: 'right', pop: c.lt / .3 }) + broken(240, 200, 1.2, COL.red, 6) },
    { at: 'هذا سؤال', color: COL.gold, draw: c => [...Array(12)].map((_, i) => bubble(90 + (i % 4) * 115, 60 + Math.floor(i / 4) * 70, '؟', { fs: 24, c: i % 3 ? COL.pink : COL.purple, tail: 'none', w: 70, pop: (c.lt - i * .06) / .25 })).join('') +
        `<text x="260" y="420" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="${120 * easeBack(clamp((c.lt - c.w(3)) / .35))}" fill="${COL.gold}">60</text>` },
    { at: 'مرتبة حسب', color: COL.cyan, draw: c => clock(150, 170, 80, (c.lt * 4) % 12, (c.lt * 240) % 60, COL.cyan) +
        `<g opacity="${clamp((c.lt - c.w(3)) / .3)}">` + sun(390, 110, 30, COL.gold, c.t) + moon(470, 110, 26) +
        [['happy', COL.gold], ['tired', COL.grey], ['love', COL.pink]].map(([f, col], i) => `<g transform="translate(${330 + i * 75} 260)"><circle r="30" stroke="${col}" stroke-width="5" fill="#000"/>${face(f, col, c.t)}</g>`).join('') + `</g>` +
        `<path d="M40 430 H480" stroke="#2a2230" stroke-width="2"/>` },
    { at: 'في صندوق', color: COL.gold, flash: COL.gold, draw: c => `<g transform="translate(260 235) scale(${.7 + .3 * easeBack(clamp(c.lt / .45))}) translate(-260 -235)">${product(260, 235, 400, clamp(c.lt / .45))}</g>` +
        [...Array(8)].map((_, i) => star(260 + Math.cos(i * .8 + c.t) * 230, 235 + Math.sin(i * .8 + c.t) * 200, .8, COL.gold, .8)).join('') },
    { at: 'مع خطة', color: COL.gold, draw: c => calendar(150, 220, 1.4 * easeBack(c.lt / .35)) +
        `<g opacity="${clamp((c.lt - c.w(4)) / .3)}">${bubble(380, 170, '💌', { c: COL.pink, fs: 40, w: 120, tail: 'none' })}<text x="380" y="320" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="80" fill="${COL.gold}">100</text></g>` },
    { at: 'لا تخلين', color: COL.cyan, draw: c => bigWord('الصمت', COL.cyan, (c.lt - c.w(2)) / .5, 130) + sofa(c, 'sad', 'bored', phone(28, -140, .7, COL.cyan), phone(30, -140, .7, COL.cyan)) +
        [...Array(10)].map((_, i) => snow(40 + i * 48, ((c.t * 40 + i * 57) % 300) + 10, .8)).join('') },
    { at: 'روحي الحين', color: COL.pink, cta: true, draw: c => ground +
        person({ type: 'w', x: 140, face: 'happy', arms: 'pointUp', t: c.t }) + `<g transform="translate(0 ${Math.sin(c.t * 5) * 5})">${bio(350, 150)}</g>` +
        `<path d="M350 ${270 + Math.sin(c.t * 6) * 8} v-40 m-16 16 l16 -16 l16 16" stroke="${COL.gold}" stroke-width="6" fill="none"/>` },
    { at: 'وابدئي الليلة', color: COL.gold, draw: c => ground + moon(410, 80, 40) + star(120, 60, .9) + star(200, 30, .6) + star(320, 50, .7) +
        person({ type: 'w', x: 220, face: 'love', arms: 'hug', t: c.t }) + person({ type: 'm', x: 300, face: 'love', arms: 'hug', flip: true, t: c.t }) + floatHearts(c.t, 260, 150, 4) },
  ],
});
