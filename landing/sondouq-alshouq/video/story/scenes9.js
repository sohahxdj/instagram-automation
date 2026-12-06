// فيديو 9: أخطر كلمة "عادي"
const ground = `<path d="M10 430 H510" stroke="#2a2230" stroke-width="2"/>`;
const floatHearts = (t, x, y, n = 3, c = COL.pink) => [...Array(n)].map((_, i) => { const p = ((t * .6 + i / n) % 1); return heart(x + Math.sin(p * 6 + i) * 18 + (i - 1) * 26, y - p * 120, .8 + p * .5, c, .3 * (1 - p)); }).join('');
const sparkle = (t, x, y, r = 90, n = 5, c = COL.gold) => [...Array(n)].map((_, i) => star(x + Math.cos(i * 1.26 + t) * r, y + Math.sin(i * 1.26 + t) * r * .8, .6 + .3 * Math.sin(t * 5 + i), c, .8)).join('');
const shake = (lt, dur = .45, amp = 14) => { const k = 1 - clamp(lt / dur); return `translate(${Math.sin(lt * 90) * amp * k} ${Math.cos(lt * 70) * amp * k})`; };
const snowfall = (t, n = 10) => [...Array(n)].map((_, i) => snow(40 + i * 48, ((t * 40 + i * 57) % 300) + 10, .8)).join('');
const adi = (x, y, p, fs = 30) => bubble(x, y, 'عادي', { c: COL.grey, fs, tail: 'left', pop: p });

setupVideo({
  title: `أخطر كلمة<br><span class="p">تقولينها لزوجك</span><br><span class="bar">وتقولينها كل يوم! 😱</span>`,
  highlight: ['كلمة', 'تبعده', '"عادي".', '"عادي"', 'أفرق', 'يفرق،', 'يفرق.', 'إحساس.', 'ويصد.', 'والتوقيت', 'صندوق', 'الشوق:', '100', 'علاقتكم.', 'الليلة.'],
  scenes: [
    { at: 'فيه كلمة', color: COL.red, flash: COL.red, draw: c => {
        const fly = ease((c.lt - c.w(7)) / .7), hit = c.lt > c.w(9);
        return `<g transform="${hit ? shake(c.lt - c.w(9)) : ''}">` + ground +
          person({ type: 'w', x: 110, face: 'neutral', arms: 'open', t: c.t }) +
          person({ type: 'm', x: hit ? 400 + ease((c.lt - c.w(9)) / .8) * 80 : 400, face: hit ? 'sad' : 'neutral', flip: true, walk: hit ? c.t * 9 : null, t: c.t }) +
          `<g transform="translate(${lerp(150, 380, fly)} ${lerp(170, 250, fly) - Math.sin(fly * Math.PI) * 60}) scale(${easeBack(clamp(c.lt / .3)) * (1 + .1 * Math.sin(c.t * 12))})"><circle r="34" stroke="${COL.red}" stroke-width="6" fill="#000"/><text y="14" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="40" fill="${COL.red}">؟</text><path d="M20 -26 q14 -20 30 -14" stroke="${COL.orange}" stroke-width="4" fill="none"/></g>` +
          (hit ? broken(380, 160, 1.5, COL.red, 8) : '') + `</g>`; } },
    { at: 'مو "طلقني"', color: COL.red, draw: c => ground + person({ type: 'w', x: 260, face: 'shock', arms: 'head', t: c.t }) +
        bubble(110, 120, 'طلقني', { c: COL.red, fs: 30, tail: 'none', pop: (c.lt - c.w(1)) / .25 }) + bigX(110, 120, 55, (c.lt - c.w(1) - .25) / .3) +
        bubble(410, 120, 'أكرهك', { c: COL.red, fs: 30, tail: 'none', pop: (c.lt - c.w(3)) / .25 }) + bigX(410, 120, 55, (c.lt - c.w(3) - .25) / .3) },
    { at: 'الكلمة هي', color: COL.cyan, flash: COL.cyan, draw: c => {
        const p = clamp((c.lt - c.w(2)) / .25), s = p < 1 ? 3 - 2 * p : 1;
        return `<g transform="${c.lt > c.w(2) ? shake(c.lt - c.w(2)) : ''}">` + snowfall(c.t, 12) +
          `<g opacity="${p}" transform="translate(260 240) rotate(-8) scale(${s})"><rect x="-170" y="-80" width="340" height="160" rx="20" stroke="${COL.cyan}" stroke-width="9" fill="#000"/><text y="42" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="120" fill="${COL.cyan}">عادي</text></g>` +
          mark(260, 120, '?', 1.4 * (1 - p), COL.gold) + `</g>`; } },
    { at: 'يتأخر', color: COL.grey, draw: c => ground + clock(420, 90, 50, 11, 45, COL.red) + moon(110, 70, 30) +
        person({ type: 'w', x: 140, face: 'bored', arms: 'cross', t: c.t }) + person({ type: 'm', x: lerp(520, 360, ease(c.lt / .8)), face: 'neutral', flip: true, walk: c.lt < .8 ? c.t * 9 : null, t: c.t }) +
        adi(200, 150, (c.lt - c.w(1)) / .3) },
    { at: 'ينسى مناسبتكم', color: COL.grey, draw: c => ground + calendar(380, 200, 1.4, '14', COL.pink) + heart(380, 140, 1, COL.pink, .2) +
        bigX(380, 210, 80, (c.lt - .4) / .4) + person({ type: 'w', x: 130, face: 'bored', arms: 'cross', t: c.t }) + adi(190, 110, (c.lt - c.w(2)) / .3) },
    { at: 'ما يسأل', color: COL.grey, draw: c => ground + `<rect x="300" y="60" width="170" height="300" rx="26" stroke="${COL.grey}" stroke-width="5" fill="#000"/>` +
        `<text x="385" y="210" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="80" fill="${COL.grey}">0</text><text x="385" y="250" text-anchor="middle" font-family="Tajawal" font-weight="800" font-size="20" fill="${COL.grey}">رسائل</text>` +
        clock(120, 90, 36, (c.lt * 6) % 12, (c.lt * 360) % 60, COL.grey) + person({ type: 'w', x: 150, face: 'bored', arms: 'cross', t: c.t }) + adi(200, 170, (c.lt - c.w(5)) / .3) },
    { at: 'انتي تظنين', color: COL.gold, draw: c => ground + person({ type: 'w', x: 260, face: 'smirk', arms: 'cross', t: c.t }) +
        `<ellipse cx="260" cy="${180 + Math.sin(c.t * 3) * 4}" rx="44" ry="12" stroke="${COL.gold}" stroke-width="5" fill="none"/>` + sparkle(c.t, 260, 250, 150, 6) },
    { at: 'وهو يفهم', color: COL.red, draw: c => ground + person({ type: 'm', x: 150, face: 'sad', arms: 'chin', t: c.t }) +
        thought(340, 140, 260, 150, `<text x="0" y="12" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="34" fill="${COL.red}">ما أفرق معها 💔</text>`, COL.red, 210, 240) },
    { at: 'الرجل يحتاج', color: COL.gold, flash: COL.gold, draw: c => {
        const on = ease((c.lt - c.w(4)) / .4), off = c.lt > c.w(5);
        return ground + `<g transform="translate(260 430) scale(1.3) translate(-260 -430)">${house(260, 430, 1, off ? COL.grey : COL.gold, 1)}</g>` +
          `<path d="M260 210 L150 430 H370Z" fill="${COL.gold}" opacity="${off ? .03 : .16 * on}"/>` +
          (off ? person({ type: 'w', x: 260, face: 'sad', t: c.t, s: .8 }) + mark(330, 250, '?', .9, COL.grey) : person({ type: 'm', x: 260, face: 'happy', arms: 'open', t: c.t, s: .8 }) + sparkle(c.t, 260, 260, 120, 5)); } },
    { at: 'بدل "عادي"', color: COL.pink, draw: c => ground +
        person({ type: 'w', x: 130, face: 'love', arms: 'open', t: c.t }) + person({ type: 'm', x: 400, face: c.lt > c.w(5) ? 'love' : 'neutral', flip: true, t: c.t }) +
        `<g opacity="${1 - clamp((c.lt - c.w(2)) / .3)}">${adi(150, 100, 1)}${bigX(150, 100, 50, (c.lt - c.w(1)) / .3)}</g>` +
        bubble(200, 80, 'تأخرت..', { c: COL.pink, fs: 26, tail: 'left', pop: (c.lt - c.w(3)) / .3 }) +
        bubble(230, 150, 'والبيت كان ناقصه شي 🤍', { c: COL.pink, fs: 22, tail: 'left', pop: (c.lt - c.w(4)) / .3 }) + (c.lt > c.w(6) ? floatHearts(c.t, 400, 160) : '') },
    { at: 'لا عتاب', color: COL.pink, draw: c => ground +
        bubble(140, 110, '😤', { c: COL.red, fs: 40, w: 90, tail: 'none', pop: c.lt / .2 }) + bigX(140, 110, 50, (c.lt - .2) / .3) +
        bubble(380, 110, '📢', { c: COL.red, fs: 40, w: 90, tail: 'none', pop: (c.lt - c.w(2)) / .2 }) + bigX(380, 110, 50, (c.lt - c.w(2) - .2) / .3) +
        `<g transform="translate(260 300) scale(${easeBack(clamp((c.lt - c.w(5)) / .35)) * (1.8 + .1 * Math.sin(c.t * 8))})">${heart(0, 0, 1, COL.pink, .5)}</g>` },
    { at: 'بس انتبهي', color: COL.red, flash: COL.red, draw: c => ground +
        person({ type: 'w', x: 170, face: 'shock', arms: 'head', t: c.t }) + mark(360, 300, '!', 3.4 * easeBack(c.lt / .3), COL.red) },
    { at: 'لو قلتيها', color: COL.red, draw: c => ground +
        person({ type: 'w', x: 140, face: 'angry', arms: 'hips', t: c.t }) +
        person({ type: 'm', x: 380 + (c.lt > c.w(7) ? ease((c.lt - c.w(7)) / .8) * 80 : 0), face: 'angry', arms: c.lt > c.w(7) ? 'down' : 'stop', flip: c.lt <= c.w(7), walk: c.lt > c.w(7) ? c.t * 9 : null, t: c.t }) +
        bubble(170, 90, 'تأخرت!! 😠', { c: COL.red, fs: 26, tail: 'left', pop: c.lt / .3 }) },
    { at: 'النبرة والتوقيت', color: COL.gold, draw: c => [...Array(14)].map((_, i) => { const h = 20 + Math.abs(Math.sin(c.t * 6 + i * .7)) * 90; return `<rect x="${60 + i * 16}" y="${200 - h / 2}" width="9" height="${h}" rx="4" fill="${COL.pink}" opacity=".85"/>`; }).join('') +
        `<text x="160" y="320" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="30" fill="${COL.pink}">النبرة</text>` +
        `<g opacity="${clamp((c.lt - c.w(1)) / .3)}">${clock(390, 200, 75, 9, (c.lt * 200) % 60, COL.gold)}<text x="390" y="320" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="30" fill="${COL.gold}">التوقيت</text></g>` },
    { at: 'وهذا اللي', color: COL.gold, flash: COL.gold, draw: c => {
        const pr = clamp((c.lt - c.w(4)) / .45);
        return `<g transform="translate(260 235) scale(${.7 + .3 * easeBack(pr)}) translate(-260 -235)">${product(260, 235, 400, Math.max(.15, pr))}</g>` +
          (c.lt > c.w(6) ? bubble(430, 380, '100 💌', { c: COL.pink, fs: 30, tail: 'none', pop: (c.lt - c.w(6)) / .3 }) : '') +
          [...Array(8)].map((_, i) => star(260 + Math.cos(i * .8 + c.t) * 230, 235 + Math.sin(i * .8 + c.t) * 200, .8, COL.gold, pr * .8)).join(''); } },
    { at: 'مع خطة', color: COL.gold, draw: c => calendar(260, 220, 1.7 * easeBack(c.lt / .35)) + sparkle(c.t, 260, 220, 170, 6) },
    { at: 'لا تخلين', color: COL.cyan, draw: c => couch(260, 330) + bigWord('عادي', COL.cyan, (c.lt - c.w(2)) / .5, 140) +
        person({ type: 'w', x: 140, y: 400, face: 'bored', arms: 'type', sit: true, t: c.t, extra: phone(28, -140, .8, COL.cyan) }) +
        person({ type: 'm', x: 390, y: 400, face: 'bored', arms: 'type', sit: true, flip: true, t: c.t, extra: phone(28, -140, .8, COL.cyan) }) + snowfall(c.t) },
    { at: 'روحي الحين', color: COL.pink, cta: true, draw: c => ground +
        person({ type: 'w', x: 140, face: 'happy', arms: 'pointUp', t: c.t }) + `<g transform="translate(0 ${Math.sin(c.t * 5) * 5})">${bio(350, 150)}</g>` +
        `<path d="M350 ${270 + Math.sin(c.t * 6) * 8} v-40 m-16 16 l16 -16 l16 16" stroke="${COL.gold}" stroke-width="6" fill="none"/>` },
    { at: 'وابدئي الليلة', color: COL.gold, draw: c => ground + moon(410, 80, 40) + star(120, 60, .9) + star(200, 30, .6) + star(320, 50, .7) +
        person({ type: 'w', x: 220, face: 'love', arms: 'hug', t: c.t }) + person({ type: 'm', x: 300, face: 'love', arms: 'hug', flip: true, t: c.t }) + floatHearts(c.t, 260, 150, 4) },
  ],
});
