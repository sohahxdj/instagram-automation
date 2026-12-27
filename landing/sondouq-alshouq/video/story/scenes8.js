// فيديو 8: زوجك يقارنك كل يوم
const ground = `<path d="M10 430 H510" stroke="#2a2230" stroke-width="2"/>`;
const floatHearts = (t, x, y, n = 3, c = COL.pink) => [...Array(n)].map((_, i) => { const p = ((t * .6 + i / n) % 1); return heart(x + Math.sin(p * 6 + i) * 18 + (i - 1) * 26, y - p * 120, .8 + p * .5, c, .3 * (1 - p)); }).join('');
const sparkle = (t, x, y, r = 90, n = 5, c = COL.gold) => [...Array(n)].map((_, i) => star(x + Math.cos(i * 1.26 + t) * r, y + Math.sin(i * 1.26 + t) * r * .8, .6 + .3 * Math.sin(t * 5 + i), c, .8)).join('');
const shake = (lt, dur = .45, amp = 14) => { const k = 1 - clamp(lt / dur); return `translate(${Math.sin(lt * 90) * amp * k} ${Math.cos(lt * 70) * amp * k})`; };
// إطار صورة فيه نسخة من الزوجة
const frame = (x, y, w, h, c, inner, p = 1) => `<g transform="translate(${x} ${y}) scale(${p})"><rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="10" stroke="${c}" stroke-width="5" fill="#000"/><g transform="translate(0 ${h / 2 - 8}) scale(${h / 300})">${inner}</g></g>`;
const oldMe = t => person({ type: 'w', x: 0, y: 0, face: 'laugh', arms: 'open', t });
const nowMe = t => person({ type: 'w', x: 0, y: 0, face: 'tired', arms: 'down', t, c: COL.grey });
const mirror = (x, c = COL.cyan, crack = 0) => `<g stroke="${c}" stroke-width="5" fill="#000"><ellipse cx="${x}" cy="225" rx="72" ry="110"/><path d="M${x} 335 V430 M${x - 40} 430 H${x + 40}"/></g>` +
  (crack ? `<g stroke="${COL.red}" stroke-width="3" fill="none" opacity="${crack}"><path d="M${x - 10} 140 L${x + 8} 200 L${x - 15} 240 L${x + 12} 300 M${x + 8} 200 L${x + 50} 215 M${x - 15} 240 L${x - 55} 255"/></g>` : '');

setupVideo({
  title: `زوجك يقارنك<br><span class="p">كل يوم..</span><br><span class="bar">وانتي ما تدرين 😱💔</span>`,
  highlight: ['وقفي', 'يقارنك', 'بنسختك', 'القديمة', 'وحشتني', 'تعبانة', 'الإحساس', 'اشتقت', 'باب', 'تقفل', '100', 'و60', 'صندوق', 'الشوق', 'تغلبك', 'الليلة'],
  scenes: [
    { at: 'وقفي', color: COL.red, flash: COL.red, draw: c => `<g transform="${shake(c.lt)}">` + ground + bigWord('وقفي', COL.red, c.lt / .3, 190) +
        `<g transform="translate(260 230) scale(${easeBack(clamp(c.lt / .3)) * 1.4})"><path d="M-60 -60 L-20 -84 L20 -84 L60 -60 L84 -20 L84 20 L60 60 L20 84 L-20 84 L-60 60 L-84 20 L-84 -20Z" stroke="${COL.red}" stroke-width="7" fill="#000"/>` +
        `<text y="30" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="78" fill="#fff">قفي</text></g></g>` },
    { at: 'زوجك يقارنك', color: COL.pink, draw: c => ground +
        person({ type: 'm', x: 260, face: 'think', arms: 'chin', t: c.t }) +
        frame(110, 140, 120, 170, COL.pink, oldMe(c.t), easeBack(clamp((c.lt - .2) / .35))) +
        frame(410, 140, 120, 170, COL.grey, nowMe(c.t), easeBack(clamp((c.lt - c.w(1)) / .35))) +
        `<path d="M260 40 V80 M190 80 H330" stroke="${COL.gold}" stroke-width="5" opacity="${clamp((c.lt - c.w(1)) / .3)}" transform="rotate(${Math.sin(c.t * 3) * 8} 260 80)"/>` },
    { at: 'مو بوحدة', color: COL.purple, draw: c => ground +
        person({ type: 'w', x: 260, face: 'smirk', arms: 'hips', t: c.t, c: COL.purple, alpha: .7 }) + bigX(260, 280, 130, (c.lt - .2) / .4) +
        mark(420, 150, '?', 1.6, COL.pink) },
    { at: 'يقارنك بنسختك', color: COL.cyan, flash: COL.cyan, draw: c => ground + mirror(380) +
        `<g transform="translate(380 315) scale(.48)">${person({ type: 'w', x: 0, y: 0, face: 'laugh', arms: 'open', t: c.t, flip: true })}</g>` + sparkle(c.t, 380, 220, 90, 4, COL.pink) +
        person({ type: 'w', x: 160, face: 'sad', arms: 'down', t: c.t, c: COL.grey }) },
    { at: 'البنت اللي', color: COL.pink, draw: c => ground +
        person({ type: 'w', x: 220, face: 'laugh', arms: 'open', t: c.t, y: 430 - Math.abs(Math.sin(c.t * 6)) * 12 }) +
        bubble(380, 120, 'هههههه 😂', { c: COL.pink, fs: 26, tail: 'left', pop: c.lt / .3 }) + sparkle(c.t * 1.4, 230, 220, 150, 6, COL.pink) },
    { at: 'وترسل له', color: COL.pink, draw: c => ground +
        person({ type: 'w', x: 150, face: 'love', arms: 'type', t: c.t, extra: phone(28, -140, .8, COL.pink) }) +
        `<rect x="290" y="60" width="170" height="300" rx="26" stroke="${COL.white}" stroke-width="5" fill="#000"/>` +
        bubble(375, 170, 'وحشتني 🤍', { c: COL.pink, fs: 26, w: 140, tail: 'right', pop: (c.lt - c.w(2)) / .3 }) + floatHearts(c.t, 375, 300) },
    { at: 'وانتي الحين', color: COL.grey, draw: c => ground +
        person({ type: 'w', x: 220, face: 'tired', arms: 'head', t: c.t, c: COL.grey }) + clock(420, 110, 50, (c.lt * 5) % 12, (c.lt * 300) % 60, COL.grey) +
        `<path d="M180 190 q6 12 0 18 q-6 -6 0 -18" fill="${COL.cyan}"/>` +
        bubble(110, 90, '😮‍💨', { c: COL.grey, fs: 30, w: 70, tail: 'none', pop: (c.lt - c.w(2)) / .3 }) },
    { at: 'وكل كلامكم', color: COL.grey, draw: c => ground +
        person({ type: 'w', x: 140, face: 'bored', arms: 'down', t: c.t, c: COL.grey }) + person({ type: 'm', x: 380, face: 'bored', arms: 'phone', flip: true, t: c.t, extra: phone(18, -170, .7, COL.cyan) }) +
        bubble(170, 90, 'جبت الأغراض؟', { c: COL.grey, fs: 26, tail: 'left', pop: (c.lt - c.w(2)) / .3 }) +
        bubble(370, 170, 'إيه', { c: COL.grey, fs: 26, tail: 'right', pop: (c.lt - c.w(3) - .3) / .3 }) + snow(260, 60, 1) + snow(300, 120, .8) },
    { at: 'الحل مو', color: COL.red, draw: c => ground +
        `<g transform="translate(260 215) scale(.9)">${frame(0, 0, 140, 200, COL.pink, oldMe(c.t))}</g>` + bigX(260, 215, 110, (c.lt - c.w(4)) / .4) +
        person({ type: 'w', x: 90, face: 'smirk', arms: 'point', t: c.t, s: .8 }) },
    { at: 'الحل إنك', color: COL.gold, flash: COL.gold, draw: c => ground +
        person({ type: 'w', x: 120, face: 'love', arms: 'heart', t: c.t }) + person({ type: 'm', x: 400, face: c.lt > c.w(4) ? 'love' : 'neutral', flip: true, t: c.t }) +
        heart(lerp(150, 380, ease((c.lt - c.w(2)) / 1.2)), 190 - Math.sin(clamp((c.lt - c.w(2)) / 1.2) * Math.PI) * 80, 1.6, COL.gold, .5) +
        (c.lt > c.w(4) ? floatHearts(c.t, 400, 150) : '') },
    { at: 'الليلة لما', color: COL.gold, draw: c => ground + house(420, 430, .9, COL.white, 1) + moon(110, 80, 34) +
        person({ type: 'm', x: lerp(60, 300, ease(c.lt / 1.1)), face: 'tired', walk: c.lt < 1.1 ? c.t * 9 : null, t: c.t }) },
    { at: 'لا تسألينه', color: COL.red, draw: c => ground +
        person({ type: 'w', x: 150, face: 'smirk', arms: 'shh', t: c.t }) + person({ type: 'm', x: 390, face: 'tired', flip: true, t: c.t }) +
        bubble(260, 110, '؟ ؟ ؟', { c: COL.grey, fs: 28, tail: 'none', pop: c.lt / .2 }) + bigX(260, 110, 60, (c.lt - .3) / .3) },
    { at: 'قومي له', color: COL.pink, draw: c => ground +
        person({ type: 'w', x: lerp(110, 200, ease(c.lt / .8)), face: 'laugh', arms: 'open', walk: c.lt < .8 ? c.t * 9 : null, t: c.t }) + person({ type: 'm', x: 400, face: c.lt > c.w(3) ? 'smirk' : 'tired', flip: true, t: c.t }) +
        bubble(220, 70, 'اشتقت أضحك معك', { c: COL.pink, fs: 25, tail: 'left', pop: (c.lt - c.w(3)) / .3 }) +
        bubble(250, 140, 'مثل أول 😄', { c: COL.pink, fs: 25, tail: 'left', pop: (c.lt - c.w(6)) / .3 }) },
    { at: 'وشوفي وجهه', color: COL.gold, flash: COL.gold, draw: c => `<g transform="translate(260 300) scale(${1.6 + .2 * ease(c.lt / 1)}) translate(-260 -300)">` +
        person({ type: 'm', x: 260, y: 470, face: 'love', arms: 'down', t: c.t }) + `</g>` + floatHearts(c.t, 260, 160, 4) + sparkle(c.t, 260, 160, 170, 6) },
    { at: 'هذي جملة', color: COL.gold, draw: c => ground + `<g transform="translate(260 430) scale(1.4) translate(-260 -430)">${house(260, 430, 1, COL.gold, ease((c.lt - c.w(4)) / .6))}</g>` +
        `<path d="M260 ${380} L170 430 H350Z" fill="${COL.gold}" opacity="${.15 * ease((c.lt - c.w(4)) / .6)}"/>` + sparkle(c.t, 260, 220, 160, 5) },
    { at: 'وإذا ما', color: COL.red, flash: COL.red, draw: c => ground + `<g transform="translate(260 430) scale(1.4) translate(-260 -430)">${house(260, 430, 1, COL.red, 1 - ease((c.lt - c.w(6)) / .4))}</g>` +
        (c.lt > c.w(6) ? lockI(260, 140, 1.4 * easeBack(clamp((c.lt - c.w(6)) / .3)), COL.red) : '') +
        person({ type: 'w', x: 80, s: .8, face: c.lt > c.w(6) ? 'cry' : 'think', arms: 'chin', t: c.t }) },
    { at: 'عشان كذا', color: COL.gold, draw: c => [['100', 'رسالة', '💌', COL.pink, 4], ['60', 'سؤال', '❓', COL.purple, 6]].map(([n, l, e, col, k], i) => {
        const p = easeBack(clamp((c.lt - c.w(k)) / .35));
        return `<g transform="translate(260 ${140 + i * 150}) scale(${p})"><rect x="-200" y="-56" width="400" height="112" rx="22" stroke="${col}" stroke-width="5" fill="#000"/>` +
          `<text x="110" y="24" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="68" fill="${col}">${n}</text><text x="-50" y="16" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="42" fill="#fff">${l} ${e}</text></g>`; }).join('') +
        `<path d="M60 430 H${60 + 400 * ease((c.lt - c.w(9)) / 1)}" stroke="${COL.green}" stroke-width="8" stroke-linecap="round"/>` },
    { at: 'مع خطة', color: COL.gold, flash: COL.gold, draw: c => {
        const pr = clamp((c.lt - c.w(5)) / .45);
        return (pr < 1 ? `<g opacity="${1 - pr}">${calendar(260, 220, 1.6 * easeBack(c.lt / .35))}</g>` : '') +
          (pr > 0 ? `<g transform="translate(260 235) scale(${.7 + .3 * easeBack(pr)}) translate(-260 -235)">${product(260, 235, 400, pr)}</g>` : '') +
          [...Array(8)].map((_, i) => star(260 + Math.cos(i * .8 + c.t) * 230, 235 + Math.sin(i * .8 + c.t) * 200, .8, COL.gold, pr * .8)).join(''); } },
    { at: 'لا تخلين', color: COL.red, draw: c => ground + mirror(380, COL.pink, ease((c.lt - c.w(4)) / .3)) +
        `<g transform="translate(380 315) scale(.48)">${person({ type: 'w', x: 0, y: 0, face: 'smirk', arms: 'hips', t: c.t, flip: true })}</g>` +
        person({ type: 'w', x: 160, face: c.lt > c.w(4) ? 'angry' : 'tired', arms: c.lt > c.w(4) ? 'hips' : 'down', t: c.t }) },
    { at: 'روحي الحين', color: COL.pink, cta: true, draw: c => ground +
        person({ type: 'w', x: 140, face: 'happy', arms: 'pointUp', t: c.t }) + `<g transform="translate(0 ${Math.sin(c.t * 5) * 5})">${bio(350, 150)}</g>` +
        `<path d="M350 ${270 + Math.sin(c.t * 6) * 8} v-40 m-16 16 l16 -16 l16 16" stroke="${COL.gold}" stroke-width="6" fill="none"/>` },
    { at: 'وابدئي الليلة', color: COL.gold, draw: c => ground + moon(410, 80, 40) + star(120, 60, .9) + star(200, 30, .6) + star(320, 50, .7) +
        person({ type: 'w', x: 220, face: 'laugh', arms: 'hug', t: c.t }) + person({ type: 'm', x: 300, face: 'love', arms: 'hug', flip: true, t: c.t }) + floatHearts(c.t, 260, 150, 4) },
  ],
});
