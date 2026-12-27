// فيديو 2: لا تلاحقينه
const ground = `<path d="M10 430 H510" stroke="#2a2230" stroke-width="2"/>`;
const floatHearts = (t, x, y, n = 3, c = COL.pink) => [...Array(n)].map((_, i) => { const p = ((t * .6 + i / n) % 1); return heart(x + Math.sin(p * 6 + i) * 18 + (i - 1) * 26, y - p * 120, .8 + p * .5, c, .3 * (1 - p)); }).join('');
const sparkle = (t, x, y, r = 90, n = 5, c = COL.gold) => [...Array(n)].map((_, i) => star(x + Math.cos(i * 1.26 + t) * r, y + Math.sin(i * 1.26 + t) * r * .8, .6 + .3 * Math.sin(t * 5 + i), c, .8)).join('');
const mirror = (x) => `<g stroke="${COL.cyan}" stroke-width="5" fill="#000"><ellipse cx="${x}" cy="230" rx="62" ry="95"/><path d="M${x} 325 V430 M${x - 40} 430 H${x + 40}"/><path d="M${x - 25} 180 l20 -20 M${x - 30} 210 l35 -35" stroke-width="3" opacity=".6"/></g>`;

setupVideo({
  title: `كل ما لاحقتيه زوجك<br><span class="p">بعد عنك أكثر؟ 💔</span><br><span class="bar" style="font-size:33px">والسبب ما أحد قاله لك 😱</span>`,
  highlight: ['بعد', 'الغلط', 'مضمونة', 'العكس', 'بنفسك', 'عالم', 'عناد', 'والتوقيت', 'الكلمة', 'صندوق', 'الشوق', '100', 'تركضين', 'الليلة', 'ثلاث'],
  scenes: [
    { at: 'كل ما لاحقتيه', color: COL.red, draw: c => ground +
        person({ type: 'm', x: 300 + c.lt * 70, face: 'bored', flip: true, walk: c.t * 9, t: c.t }) +
        person({ type: 'w', x: 90 + c.lt * 45, face: 'sad', arms: 'open', walk: c.t * 11, t: c.t }) +
        `<path d="M${170 + c.lt * 45} 330 H${250 + c.lt * 70}" stroke="${COL.red}" stroke-width="4" stroke-dasharray="10 10"/>` + bubble(120 + c.lt * 45, 120, 'استنى!', { c: COL.pink, fs: 24, pop: c.lt / .3 }) },
    { at: 'مو لأنه', color: COL.pink, draw: c => ground +
        person({ type: 'm', x: 320, face: 'neutral', arms: 'heart', t: c.t, extra: heart(0, -130, 1.3 + .1 * Math.sin(c.t * 8), COL.red, .5) }) +
        person({ type: 'w', x: 150, face: 'think', arms: 'chin', t: c.t }) + mark(160, 140, '?', 1.4, COL.pink) },
    { at: 'لأنك تسوين', color: COL.red, flash: COL.red, draw: c => ground + bigWord('الغلط', COL.red, c.lt / .5, 160) +
        person({ type: 'w', x: 190, face: 'shock', arms: 'open', t: c.t }) + bigX(360, 230, 75, (c.lt - .4) / .5) },
    { at: 'تتصلين', color: COL.red, draw: c => ground +
        person({ type: 'w', x: 140, face: 'stress', arms: 'phone', t: c.t, extra: phone(18, -170, .7, COL.red, c.t) }) +
        [0, 1, 2].map(i => bubble(380, 90 + i * 95, `📞 ${['١', '٢', '٣'][i]}`, { c: COL.red, fs: 28, w: 120, pop: (c.lt - i * .35) / .25 })).join('') },
    { at: 'ترسلين', color: COL.red, draw: c => ground +
        `<rect x="250" y="70" width="190" height="340" rx="28" stroke="${COL.white}" stroke-width="5" fill="#000"/>` +
        [0, 1, 2].map(i => bubble(345, 140 + i * 80, 'رد علي!!', { c: COL.red, fs: 24, w: 150, tail: 'right', pop: (c.lt - i * .25) / .2 })).join('') +
        person({ type: 'w', x: 120, face: 'angry', arms: 'type', t: c.t, extra: phone(28, -140, .8, COL.red) }) },
    { at: 'تسألينه', color: COL.pink, draw: c => ground +
        person({ type: 'w', x: 170, face: 'sad', arms: 'open', t: c.t }) + person({ type: 'm', x: 360, face: 'tired', arms: 'cross', flip: true, t: c.t }) +
        [0, 1, 2].map(i => bubble(120 + i * 60, 70 + i * 55, 'تحبني؟', { c: COL.pink, fs: 22 - i * 2, pop: (c.lt - i * .4) / .25 })).join('') +
        calendar(440, 90, .8, '7', COL.grey) },
    { at: 'عقل الرجل', color: COL.purple, flash: COL.purple, draw: c =>
        `<circle cx="260" cy="240" r="150" stroke="${COL.man}" stroke-width="6" fill="#000"/>` + brain(260, 235, 1.25 + .05 * Math.sin(c.t * 6), COL.purple, ease(c.lt / .5)) +
        `<g opacity="${clamp((c.lt - .8) / .4)}"><path d="M120 90 L60 40 M400 90 L460 40" stroke="${COL.purple}" stroke-width="4"/></g>` },
    { at: 'هي مضمونة', color: COL.grey, draw: c => couch(300, 280) + bigWord('مضمونة', COL.grey, c.lt / .5, 150) +
        person({ type: 'm', x: 300, y: 400, face: 'bored', arms: 'sitDown', sit: true, t: c.t, extra: phone(30, -140, .7, COL.cyan) }) +
        thought(130, 110, 170, 120, `<g transform="translate(-10 70) scale(.38)">${person({ type: 'w', x: 0, y: 0, face: 'sad', t: c.t })}</g>` + lockI(50, 10, .8, COL.grey), COL.grey, 240, 230) },
    { at: 'سوّي العكس', color: COL.gold, flash: COL.gold, draw: c => ground + bigWord('العكس', COL.gold, c.lt / .5, 150) +
        person({ type: 'w', x: 220, face: 'smirk', arms: 'pointUp', t: c.t }) + sparkle(c.t, 230, 200, 140) +
        `<g transform="rotate(${ease(c.lt / .6) * 180} 400 260)"><path d="M370 240 a32 32 0 1 1 0 40" stroke="${COL.gold}" stroke-width="6" fill="none"/><path d="M362 286 l10 -8 l-12 -8" stroke="${COL.gold}" stroke-width="6" fill="none"/></g>` },
    { at: 'اهتمي بنفسك', color: COL.cyan, draw: c => ground + mirror(380) +
        `<g opacity=".7" transform="translate(380 258) scale(.45)">${person({ type: 'w', x: 0, y: 0, face: 'happy', flip: true, t: c.t, c: COL.cyan })}</g>` +
        person({ type: 'w', x: 200, face: 'happy', arms: 'head', t: c.t }) + sparkle(c.t, 260, 170, 120, 5, COL.cyan) +
        `<g opacity="${clamp((c.lt - .6) / .4)}">${person({ type: 'm', x: 60, s: .7, face: 'shock', t: c.t })}${mark(60, 210, '!', 1, COL.man)}</g>` },
    { at: 'لا تشرحين', color: COL.red, draw: c => ground +
        person({ type: 'w', x: 150, face: 'smirk', arms: 'shh', t: c.t }) +
        bubble(360, 110, 'لأني.. بس.. 😟', { c: COL.grey, fs: 22, pop: c.lt / .25 }) + bubble(360, 220, 'والله كنت..', { c: COL.grey, fs: 22, pop: (c.lt - .3) / .25 }) +
        bigX(360, 165, 95, (c.lt - .6) / .4) },
    { at: 'تزيني لنفسك', color: COL.gold, draw: c => ground +
        person({ type: 'w', x: 260, face: 'love', arms: 'hips', t: c.t, extra: crown(0, -262, 1.2) }) + sparkle(c.t * 1.4, 260, 220, 160, 7) },
    { at: 'اضحكي مع', color: COL.pink, draw: c => couch(220, 300) +
        person({ type: 'w', x: 140, y: 400, face: 'laugh', arms: 'open', sit: true, t: c.t }) +
        person({ type: 'w', x: 300, y: 400, s: .85, face: 'laugh', sit: true, flip: true, t: c.t, c: COL.purple }) +
        bubble(220, 110, 'هههههه 😂', { c: COL.pink, fs: 26, tail: 'none', pop: c.lt / .3 }) +
        `<g opacity="${clamp((c.lt - .5) / .4)}">${person({ type: 'm', x: 460, s: .75, face: 'think', arms: 'chin', flip: true, t: c.t })}</g>` },
    { at: 'وإذا سألك', color: COL.gold, draw: c => ground +
        person({ type: 'm', x: 360, face: 'think', arms: 'hips', flip: true, t: c.t }) + person({ type: 'w', x: 150, face: 'happy', t: c.t }) +
        bubble(360, 100, 'وين كنتي؟', { c: COL.man, fs: 28, tail: 'right', pop: (c.lt - c.w(2)) / .3 }) },
    { at: 'قولي بابتسامة', color: COL.pink, draw: c => ground +
        person({ type: 'm', x: 360, face: c.lt > c.w(3) ? 'love' : 'smirk', flip: true, t: c.t }) + person({ type: 'w', x: 150, face: 'happy', arms: 'wave', t: c.t }) +
        bubble(170, 70, 'كنت مستانسة..', { c: COL.pink, fs: 26, tail: 'left', pop: (c.lt - c.w(2)) / .3 }) +
        bubble(190, 140, 'وفكرت فيك 🤍', { c: COL.pink, fs: 26, tail: 'left', pop: (c.lt - c.w(3)) / .3 }) +
        (c.lt > c.w(3) ? floatHearts(c.t, 380, 160) : '') },
    { at: 'هنا يحس', color: COL.gold, flash: COL.gold, draw: c => bigWord('عالم', COL.gold, c.lt / .5, 120) +
        `<circle cx="260" cy="250" r="${150 + 4 * Math.sin(c.t * 3)}" stroke="${COL.gold}" stroke-width="3" fill="${COL.gold}" fill-opacity=".06"/>` +
        `<ellipse cx="260" cy="250" rx="200" ry="50" stroke="${COL.purple}" stroke-width="3" fill="none" transform="rotate(-15 260 250)"/>` +
        sparkle(c.t, 260, 250, 210, 8) + `<g transform="translate(0 -40)">${person({ type: 'w', x: 260, face: 'love', arms: 'open', t: c.t })}</g>` +
        `<g opacity="${clamp((c.lt - 1) / .4)}">${person({ type: 'm', x: 470, s: .6, face: 'love', flip: true, t: c.t })}</g>` },
    { at: 'بس اسمعيني', color: COL.red, flash: COL.red, draw: c => ground +
        person({ type: 'w', x: 170, face: 'shock', arms: 'head', t: c.t }) + mark(360, 300, '!', 3.4 * easeBack(c.lt / .3), COL.red) },
    { at: 'لو سويتيها', color: COL.cyan, draw: c => ground + (c.lt > c.w(3) ? bigWord('عناد', COL.red, (c.lt - c.w(3)) / .5, 150) : '') +
        person({ type: 'w', x: 150, face: 'bored', arms: 'cross', t: c.t }) + [...Array(8)].map((_, i) => snow(60 + i * 30, ((c.t * 40 + i * 47) % 260) + 60, .7)).join('') +
        person({ type: 'm', x: c.lt > c.w(5) ? 360 + ease((c.lt - c.w(5)) / 1) * 120 : 360, face: 'angry', flip: true, walk: c.lt > c.w(5) ? c.t * 9 : null, t: c.t }) },
    { at: 'الفرق كله', color: COL.gold, draw: c =>
        `<path d="M260 120 V420 M180 430 H340 M100 160 H420" stroke="${COL.gold}" stroke-width="5"/><circle cx="260" cy="115" r="10" fill="${COL.gold}"/>` +
        `<path d="M100 160 L60 260 H140 Z M420 160 L380 260 H460 Z" stroke="${COL.gold}" stroke-width="4" fill="none"/>` +
        `<g opacity="${clamp((c.lt - c.w(3)) / .3)}">${bubble(100, 220, '💬', { c: COL.pink, fs: 30, w: 70, tail: 'none' })}</g>` +
        `<g opacity="${clamp((c.lt - c.w(4)) / .3)}">${clock(420, 220, 32, 11, 0, COL.cyan)}</g>` },
    { at: 'أنا شرحتها', color: COL.gold, flash: COL.gold, draw: c => {
        const pr = clamp((c.lt - c.w(7)) / .45);
        return (pr < 1 ? `<g opacity="${1 - pr}">${calendar(260, 220, 1.6 * easeBack(c.lt / .35))}${person({ type: 'w', x: 80, s: .8, face: 'happy', arms: 'point', t: c.t })}</g>` : '') +
          (pr > 0 ? `<g transform="translate(260 235) scale(${.7 + .3 * easeBack(pr)}) translate(-260 -235)">${product(260, 235, 400, pr)}</g>` : '') +
          [...Array(8)].map((_, i) => star(260 + Math.cos(i * .8 + c.t) * 230, 235 + Math.sin(i * .8 + c.t) * 200, .8, COL.gold, pr * .8)).join(''); } },
    { at: 'مع 100', color: COL.gold, draw: c => [...Array(12)].map((_, i) => bubble(90 + (i % 4) * 115, 60 + Math.floor(i / 4) * 70, '💌', { fs: 20, c: i % 3 ? COL.pink : COL.gold, tail: 'none', w: 80, pop: (c.lt - i * .06) / .25 })).join('') +
        `<text x="260" y="420" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="${120 * easeBack(clamp(c.lt / .35))}" fill="${COL.gold}">100</text>` },
    { at: 'لا تتعبين', color: COL.red, draw: c => ground +
        person({ type: 'w', x: 120 + Math.sin(c.t * 2) * 10, face: 'tired', arms: 'open', walk: c.t * 12, t: c.t }) + `<path d="M${165} 200 q6 12 0 18 q-6 -6 0 -18" fill="${COL.cyan}"/>` +
        person({ type: 'm', x: 430, s: .7, face: 'bored', flip: true, walk: c.t * 8, t: c.t, alpha: .7 }) + broken(270, 150, 1.4, COL.red, 4 + Math.sin(c.t * 3) * 3) },
    { at: 'روحي الحين', color: COL.pink, cta: true, draw: c => ground +
        person({ type: 'w', x: 140, face: 'happy', arms: 'pointUp', t: c.t }) + `<g transform="translate(0 ${Math.sin(c.t * 5) * 5})">${bio(350, 150)}</g>` +
        `<path d="M350 ${270 + Math.sin(c.t * 6) * 8} v-40 m-16 16 l16 -16 l16 16" stroke="${COL.gold}" stroke-width="6" fill="none"/>` },
    { at: 'وابدئي الليلة', color: COL.gold, draw: c => ground + moon(410, 80, 40) + star(120, 60, .9) + star(200, 30, .6) + star(320, 50, .7) +
        person({ type: 'w', x: 220, face: 'love', arms: 'hug', t: c.t }) + person({ type: 'm', x: 300, face: 'love', arms: 'hug', flip: true, t: c.t }) + floatHearts(c.t, 260, 150, 4) },
  ],
});
