// فيديو 10: اختبار 3 ثواني
const ground = `<path d="M10 430 H510" stroke="#2a2230" stroke-width="2"/>`;
const floatHearts = (t, x, y, n = 3, c = COL.pink) => [...Array(n)].map((_, i) => { const p = ((t * .6 + i / n) % 1); return heart(x + Math.sin(p * 6 + i) * 18 + (i - 1) * 26, y - p * 120, .8 + p * .5, c, .3 * (1 - p)); }).join('');
const sparkle = (t, x, y, r = 90, n = 5, c = COL.gold) => [...Array(n)].map((_, i) => star(x + Math.cos(i * 1.26 + t) * r, y + Math.sin(i * 1.26 + t) * r * .8, .6 + .3 * Math.sin(t * 5 + i), c, .8)).join('');
const shake = (lt, dur = .45, amp = 14) => { const k = 1 - clamp(lt / dur); return `translate(${Math.sin(lt * 90) * amp * k} ${Math.cos(lt * 70) * amp * k})`; };
const T = (x, y, s, c, fs = 30) => `<text x="${x}" y="${y}" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="${fs}" fill="${c}">${s}</text>`;
const confetti = (t, n = 18) => [...Array(n)].map((_, i) => { const y = ((t * 120 + i * 37) % 420); const c = [COL.pink, COL.gold, COL.cyan, COL.purple][i % 4]; return `<rect x="${20 + i * 27}" y="${y}" width="9" height="14" rx="2" fill="${c}" transform="rotate(${t * 200 + i * 40} ${24 + i * 27} ${y + 7})"/>`; }).join('');
const zz = (t, x, y) => [0, 1, 2].map(i => { const p = (t * .5 + i / 3) % 1; return T(x + p * 40, y - p * 70, 'Z', COL.cyan, 20 + p * 18).replace('<text', `<text opacity="${1 - p}"`); }).join('');
const gift = (x, y, s, c = COL.gold) => `<g transform="translate(${x} ${y}) scale(${s})"><rect x="-40" y="-30" width="80" height="60" rx="6" stroke="${c}" stroke-width="5" fill="none"/><rect x="-46" y="-46" width="92" height="18" rx="4" stroke="${c}" stroke-width="5" fill="none"/><path d="M0 -46 V30 M0 -46 q-26 -30 -30 -6 q4 6 30 6 q26 0 30 -6 q-4 -24 -30 6" stroke="${COL.pink}" stroke-width="5" fill="none"/></g>`;

setupVideo({
  title: `اختبار 3 ثواني<br><span class="p">يكشف إذا زوجك</span><br><span class="bar">لسا يشتاق لك 😱❤️</span>`,
  highlight: ['3', 'ثواني', 'يشتاق', 'يفشلون', 'واحد،', 'اثنين،', 'ثلاثة.', 'مبروك،', 'نايم،', 'بالمفاجأة', 'ترتيب.', '30', '100', 'و60', 'صندوق', 'الشوق.', 'التعليقات.'],
  scenes: [
    { at: 'اختبار 3', color: COL.red, flash: COL.red, draw: c => {
        const p = easeBack(clamp(c.lt / .35)), ang = -90 + ((c.lt * 120) % 360);
        return `<g transform="${shake(c.lt)}">` +
          `<g transform="translate(260 230) scale(${p})"><circle r="150" stroke="${COL.red}" stroke-width="10" fill="#000"/><rect x="-22" y="-188" width="44" height="26" rx="6" fill="${COL.red}"/>` +
          `<path d="M0 0 L${Math.cos(ang * Math.PI / 180) * 120} ${Math.sin(ang * Math.PI / 180) * 120}" stroke="${COL.gold}" stroke-width="8" stroke-linecap="round"/>` +
          T(0, 60, '3', COL.white, 170) + `</g>` +
          (c.lt > c.w(8) ? `<g transform="translate(260 230)">${heart(0, -40, 1.3 + .15 * Math.sin(c.t * 10), COL.pink, .6)}</g>` : '') + `</g>`; } },
    { at: 'والأغلب يفشلون', color: COL.red, draw: c => ground + bigX(260, 220, 120, (c.lt - c.w(1)) / .35) +
        [0, 1, 2].map(i => person({ type: 'w', x: 120 + i * 140, face: 'sad', s: .8, t: c.t })).join('') },
    { at: 'الليلة وهو', color: COL.purple, draw: c => ground + moon(440, 70, 34) + couch(380, 200) +
        person({ type: 'm', x: 380, y: 400, face: 'neutral', arms: 'phone', sit: true, flip: true, t: c.t }) +
        person({ type: 'w', x: lerp(-40, 110, ease(c.lt / 1)), face: 'think', arms: c.lt > c.w(3) ? 'chin' : 'down', walk: c.lt < 1 ? c.t * 9 : null, t: c.t }) +
        (c.lt > c.w(3) ? `<path d="M140 260 Q260 230 350 280" stroke="${COL.pink}" stroke-width="3" stroke-dasharray="8 8" stroke-dashoffset="${-c.t * 40}" fill="none"/>` : '') +
        (c.lt > c.w(7) ? `<g transform="translate(110 170)">${bubble(0, 0, '🤐', { c: COL.grey, fs: 30, w: 70, tail: 'none', pop: (c.lt - c.w(7)) / .3 })}</g>` : '') },
    { at: 'عدي واحد', color: COL.gold, draw: c => {
        const ks = [c.w(1), c.w(2), c.w(3)], i = ks.filter(k => c.lt >= k).length - 1;
        if (i < 0) return T(260, 260, 'عدّي..', COL.gold, 70);
        const p = clamp((c.lt - ks[i]) / .3);
        return `<g transform="${shake(c.lt - ks[i], .3, 8)}">` + `<circle cx="260" cy="230" r="${150}" stroke="${COL.gold}" stroke-width="6" fill="none" opacity=".4"/>` +
          `<circle cx="260" cy="230" r="150" stroke="${COL.gold}" stroke-width="10" fill="none" stroke-dasharray="${942 * (i + 1) / 3} 942" transform="rotate(-90 260 230)"/>` +
          `<g transform="translate(260 230) scale(${2 - easeBack(p)})" opacity="${p}">${T(0, 60, String(i + 1), COL.white, 180)}</g></g>`; } },
    { at: 'إذا رفع', color: COL.pink, draw: c => ground + couch(360, 200) +
        person({ type: 'w', x: 110, face: 'think', arms: 'chin', t: c.t }) +
        person({ type: 'm', x: 360, y: 400, face: c.lt > c.w(3) ? 'happy' : 'neutral', arms: 'down', sit: true, flip: true, t: c.t }) +
        (c.lt > c.w(2) ? `<path d="M330 250 Q240 220 140 260" stroke="${COL.gold}" stroke-width="3" stroke-dasharray="8 8" stroke-dashoffset="${c.t * 40}" fill="none"/>` : '') +
        bubble(380, 130, 'وش فيك؟ 😊', { c: COL.man, fs: 26, tail: 'right', pop: (c.lt - c.w(6)) / .3 }) },
    { at: 'مبروك قلبه', color: COL.gold, flash: COL.gold, draw: c => confetti(c.t) +
        `<g transform="translate(260 250) scale(${easeBack(clamp(c.lt / .4)) * (2.2 + .15 * Math.sin(c.t * 8))})">${heart(0, 0, 1, COL.pink, .6)}</g>` + sparkle(c.t, 260, 250, 160, 7) +
        T(260, 120, 'مبروك 🎉', COL.gold, 54 * easeBack(clamp(c.lt / .4))) },
    { at: 'وإذا ما', color: COL.grey, draw: c => ground + couch(360, 200) +
        person({ type: 'w', x: 110, face: c.lt > c.w(3) ? 'sad' : 'think', arms: 'chin', t: c.t }) +
        person({ type: 'm', x: 360, y: 400, face: 'bored', arms: 'type', sit: true, flip: true, t: c.t, extra: phone(28, -140, .8, COL.cyan) }) +
        mark(110, 140, '?', 1.2 * easeBack(clamp((c.lt - c.w(3)) / .3)), COL.grey) +
        (c.lt > c.w(4) ? `<g transform="translate(110 140)">${bubble(0, 0, 'لا تزعلين 🤍', { c: COL.pink, fs: 24, tail: 'none', pop: (c.lt - c.w(4)) / .3 })}</g>` : '') },
    { at: 'هذا مو', color: COL.cyan, draw: c => {
        const sleepK = c.w(9);
        return ground + `<g transform="translate(260 260) scale(${2 + .06 * Math.sin(c.t * 2)})">${heart(0, 0, 1, c.lt > sleepK ? COL.cyan : COL.pink, .25)}</g>` +
          (c.lt > sleepK ? `<path d="M225 255 q12 10 24 0 M271 255 q12 10 24 0" stroke="${COL.cyan}" stroke-width="5" fill="none"/>` + zz(c.t, 330, 200) : '') +
          (c.lt > c.w(11) ? person({ type: 'w', x: lerp(-40, 110, ease((c.lt - c.w(11)) / .8)), face: 'happy', arms: 'point', walk: c.lt - c.w(11) < .8 ? c.t * 9 : null, t: c.t }) : '') +
          (c.lt < sleepK ? bigX(260, 260, 0, 0) + T(260, 130, 'ما يحبك؟', COL.grey, 34) + bigX(260, 120, 90, (c.lt - c.w(4)) / .3) : ''); } },
    { at: 'والصحوة ما', color: COL.gold, draw: c => ground +
        `<g opacity="${clamp(1 - (c.lt - c.w(4)) / .4)}">${bubble(150, 120, 'عتاب 😤', { c: COL.red, fs: 28, tail: 'none', pop: c.lt / .3 })}${bigX(150, 120, 60, (c.lt - c.w(2)) / .3)}</g>` +
        gift(300, 280, easeBack(clamp((c.lt - c.w(4)) / .4)) * (1.6 + .05 * Math.sin(c.t * 8))) + (c.lt > c.w(5) ? sparkle(c.t, 300, 270, 130, 6) : '') },
    { at: 'رسالة ما', color: COL.pink, draw: c => {
        const it = [['💌', 'رسالة', COL.pink, 0], ['❓', 'سؤال', COL.cyan, 3], ['🎯', 'تحدي', COL.gold, 6]];
        return ground + it.map(([e, s, col, k], i) => { const p = easeBack(clamp((c.lt - c.w(k)) / .35)); const x = 100 + i * 160, y = 220 + Math.sin(c.t * 3 + i) * 6;
          return `<g transform="translate(${x} ${y}) scale(${p})"><circle r="64" stroke="${col}" stroke-width="6" fill="#000"/>${T(0, 16, e, col, 52)}${T(0, 112, s, col, 30)}</g>`; }).join(''); } },
    { at: 'بس لا تسوين', color: COL.red, flash: COL.red, draw: c => ground +
        person({ type: 'm', x: 380, face: c.lt > c.w(7) ? 'smirk' : 'shock', arms: c.lt > c.w(7) ? 'cross' : 'down', flip: true, t: c.t }) +
        person({ type: 'w', x: 150, face: 'happy', arms: 'open', t: c.t }) +
        ['💌', '🎁', '❓', '🎯', '💐'].map((e, i) => { const p = clamp((c.lt - .1 * i) / .4); return T(150 + Math.cos(i * 1.2) * 90 * p, 190 - Math.sin(i * 1.1) * 60 * p, e, '#fff', 34); }).join('') +
        (c.lt > c.w(7) ? thought(380, 120, 210, 100, T(0, 10, 'تخطط لشي؟ 🤨', COL.man, 24), COL.man, 380, 250) : '') },
    { at: 'لازم يكون', color: COL.gold, draw: c => ground + [0, 1, 2, 3, 4].map(i => { const p = easeBack(clamp((c.lt - .15 * i) / .35)); const h = 50 + i * 50;
        return `<rect x="${70 + i * 82}" y="${420 - h * p}" width="62" height="${h * p}" rx="8" stroke="${COL.gold}" stroke-width="5" fill="#000"/>`; }).join('') +
        person({ type: 'w', x: 100 + 4 * 82 * clamp((c.lt - .8) / 1.2), y: 420 - (50 + 4 * 50 * clamp((c.lt - .8) / 1.2)), s: .45, face: 'happy', t: c.t }) },
    { at: 'عشان كذا', color: COL.gold, flash: COL.gold, draw: c => calendar(260, 220, 1.7 * easeBack(clamp((c.lt - c.w(4)) / .35))) + sparkle(c.t, 260, 220, 170, 6) +
        (c.lt > c.w(7) ? T(260, 420, 'كل يوم حركة صغيرة ✨', COL.gold, 30) : '') },
    { at: 'مع 100', color: COL.pink, draw: c => {
        const it = [['100', 'رسالة', COL.pink, 1], ['60', 'تحدي', COL.gold, 3], ['60', 'سؤال', COL.cyan, 5]];
        const pr = clamp((c.lt - c.w(8)) / .45);
        return `<g opacity="${1 - pr}">` + it.map(([n, s, col, k], i) => { const p = easeBack(clamp((c.lt - c.w(k)) / .35));
          return `<g transform="translate(${100 + i * 160} 230) scale(${p})"><rect x="-70" y="-80" width="140" height="160" rx="18" stroke="${col}" stroke-width="6" fill="#000"/>${T(0, 10, n, col, 64)}${T(0, 55, s, col, 28)}</g>`; }).join('') + `</g>` +
          (pr > 0 ? `<g transform="translate(260 235) scale(${.7 + .3 * easeBack(pr)}) translate(-260 -235)">${product(260, 235, 400, pr)}</g>` : ''); } },
    { at: 'سوي الاختبار', color: COL.cyan, draw: c => ground +
        person({ type: 'w', x: 130, face: 'happy', arms: 'phone', t: c.t }) +
        `<g transform="translate(360 190) scale(${easeBack(clamp((c.lt - c.w(3)) / .4))})"><rect x="-130" y="-70" width="260" height="140" rx="22" stroke="${COL.cyan}" stroke-width="6" fill="#000"/><path d="M-40 70 l-20 34 l50 -34" stroke="${COL.cyan}" stroke-width="6" fill="#000"/>${T(0, -14, 'نجح ❤️', COL.pink, 32)}${T(0, 34, 'ولا فشل 💔؟', COL.grey, 30)}</g>` },
    { at: 'وروحي الحين', color: COL.pink, cta: true, draw: c => ground +
        person({ type: 'w', x: 140, face: 'happy', arms: 'pointUp', t: c.t }) + `<g transform="translate(0 ${Math.sin(c.t * 5) * 5})">${bio(350, 150)}</g>` +
        `<path d="M350 ${270 + Math.sin(c.t * 6) * 8} v-40 m-16 16 l16 -16 l16 16" stroke="${COL.gold}" stroke-width="6" fill="none"/>` },
    { at: 'وابدئي', color: COL.gold, draw: c => ground + moon(410, 80, 40) + star(120, 60, .9) + star(200, 30, .6) + star(320, 50, .7) +
        person({ type: 'w', x: 220, face: 'love', arms: 'hug', t: c.t }) + person({ type: 'm', x: 300, face: 'love', arms: 'hug', flip: true, t: c.t }) + floatHearts(c.t, 260, 150, 4) },
  ],
});
