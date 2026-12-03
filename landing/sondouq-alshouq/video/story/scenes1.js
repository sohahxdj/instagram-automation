// فيديو 1: الرسالة الناقصة
const ground = `<path d="M10 430 H510" stroke="#2a2230" stroke-width="2"/>`;
const floatHearts = (t, x, y, n = 3, c = COL.pink) => [...Array(n)].map((_, i) => { const p = ((t * .6 + i / n) % 1); return heart(x + Math.sin(p * 6 + i) * 18 + (i - 1) * 26, y - p * 120, .8 + p * .5, c, .3 * (1 - p)); }).join('');

setupVideo({
  title: `رسالة وحدة تخلي زوجك<br><span class="p">يشتاق لك..</span><br><span class="bar">وهو في الدوام 😱🔥</span>`,
  highlight: ['يشتاق', 'مراقب', 'ناقصة', '100', 'تنقلب', 'صندوق', 'الشوق', 'الباطن', 'ويبعد', 'مشتاق', 'يفكر', 'بكرا', 'الليلة'],
  scenes: [
    { at: 'رسالة وحدة', color: COL.pink, draw: c => ground +
        person({ type: 'w', x: 170, face: 'happy', arms: 'type', t: c.t, extra: phone(28, -140, .8, COL.white) }) +
        bubble(lerp(220, 400, ease(c.lt / 1.2)), lerp(250, 120, ease(c.lt / 1.2)), '💌', { fs: 34, c: COL.pink, tail: 'none', pop: c.lt / .3 }) },
    { at: 'تخلي زوجك', color: COL.gold, draw: c => ground + desk(330) + chair(250) +
        person({ type: 'm', x: 250, y: 430, face: c.lt > c.w(2) ? 'love' : 'neutral', arms: 'phone', t: c.t, sit: true, extra: phone(18, -170, .7, COL.white, c.lt < c.w(2) ? c.t : 0) }) +
        (c.lt > c.w(2) ? floatHearts(c.t, 250, 120) : '') + clock(440, 90, 38, 10, 30 + c.lt * 8) },
    { at: 'بالعقل الباطن', color: COL.purple, flash: COL.purple, draw: c =>
        `<circle cx="260" cy="250" r="150" stroke="${COL.man}" stroke-width="6" fill="#000"/>` + brain(260, 245, 1.25 + .05 * Math.sin(c.t * 6), COL.purple, ease(c.lt / .5)) +
        [...Array(6)].map((_, i) => heart(260 + Math.cos(c.t + i) * 190, 250 + Math.sin(c.t + i) * 170, .7, COL.pink, .3)).join('') },
    { at: 'لا ترسلين', color: COL.red, draw: c => ground +
        person({ type: 'w', x: 200, face: 'angry', arms: 'type', t: c.t, extra: phone(28, -140, .8, COL.white) }) + bigX(330, 200, 70, c.lt / .6) },
    { at: 'وينك', color: COL.red, draw: c => ground +
        person({ type: 'w', x: 110, face: 'angry', arms: 'type', t: c.t, extra: phone(28, -140, .8, COL.red, c.t) }) +
        bubble(340, 90, 'وينك؟', { c: COL.red, fs: 26, pop: c.after(0) * 1.2 }) +
        bubble(330, 180, 'ليش ما ترد؟', { c: COL.red, fs: 26, pop: c.after(1) * 1.2 }) +
        bubble(310, 270, 'اشتقت لك وانت ما تسأل 😒', { c: COL.red, fs: 22, pop: c.after(4) * 1.2 }) },
    { at: 'هذي الرسائل', color: COL.red, draw: c => ground + desk(330) + chair(250) +
        person({ type: 'm', x: 250, face: 'stress', arms: 'head', t: c.t, sit: true }) +
        phone(400, 300, 1, COL.red, c.t) + [...Array(4)].map((_, i) => bubble(380 + (i % 2) * 70 - 30, 70 + i * 48, '🔔', { fs: 20, c: COL.red, tail: 'none', pop: (c.lt - i * .35) / .3 })).join('') +
        (c.lt > c.w(5) ? `<g transform="translate(110 110)"><path d="M-50 0 Q0 -40 50 0 Q0 40 -50 0Z" stroke="${COL.red}" stroke-width="4" fill="#000"/><circle r="14" stroke="${COL.red}" stroke-width="4" fill="#000"/><circle r="5" fill="${COL.red}"/></g>` : '') },
    { at: 'ويبعد أكثر', color: COL.red, flash: COL.red, draw: c => ground + bigWord('يبعد', COL.red, c.lt / .6, 170) +
        person({ type: 'w', x: 110, face: 'sad', arms: 'open', t: c.t }) +
        person({ type: 'm', x: 230 + ease(c.lt / 1.2) * 190, face: 'bored', flip: true, walk: c.t * 9, t: c.t }) + broken(220, 130, 1.6, COL.red, ease(c.lt / .8) * 8) },
    { at: 'سوّي هذي', color: COL.gold, draw: c => ground +
        person({ type: 'w', x: 220, face: 'smirk', arms: 'pointUp', t: c.t }) + star(260, 60, 1.6 + .2 * Math.sin(c.t * 8), COL.gold) + star(330, 110, 1, COL.gold, .7) + star(170, 120, .8, COL.gold, .6) },
    { at: 'رسالة ناقصة', color: COL.cyan, draw: c => ground + bigWord('ناقصة', COL.cyan, c.lt / .5, 150) +
        `<rect x="250" y="120" width="170" height="300" rx="26" stroke="${COL.white}" stroke-width="5" fill="#000"/>` + bubble(335, 260, '      ', { c: COL.cyan, w: 120, tail: 'right', pop: c.lt / .3 }) + dots(335, 260, c.t, COL.cyan, .8) +
        person({ type: 'w', x: 130, face: 'smirk', arms: 'point', t: c.t }) },
    { at: 'أرسلي له', color: COL.gold, draw: c => ground + sun(110, 110, 34, COL.gold, c.t * .5) + clock(400, 130, 70, 11, 0 + c.lt * 2, COL.gold) +
        `<text x="400" y="245" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="34" fill="${COL.gold}">11:00</text>` +
        person({ type: 'w', x: 230, face: 'happy', arms: 'type', t: c.t, extra: phone(28, -140, .8, COL.white) }) },
    { at: 'صار معي', color: COL.pink, draw: c => {
        const L = ['صار معي شي اليوم', 'وذكرني فيك.. أقول لك', 'لما ترجع 🤍'];
        const tot = L.join('').length; let n = Math.floor(tot * clamp(c.lt / (c.dur * .75)));
        const lines = L.map(l => { const k = Math.min(n, l.length); n -= k; return l.slice(0, k); }).filter(l => l);
        return `<rect x="110" y="20" width="300" height="430" rx="36" stroke="${COL.white}" stroke-width="5" fill="#000"/><path d="M220 38 h80" stroke="${COL.white}" stroke-width="4"/>` +
          `<text x="260" y="78" text-anchor="middle" font-family="Tajawal" font-weight="800" font-size="20" fill="${COL.gold}">حبيبي ❤️</text>` +
          `<rect x="130" y="150" width="260" height="${30 + lines.length * 40}" rx="22" fill="#000" stroke="${COL.pink}" stroke-width="4"/>` +
          lines.map((l, i) => `<text x="375" y="${188 + i * 40}" text-anchor="start" direction="rtl" font-family="Tajawal" font-weight="800" font-size="24" fill="#fff">${esc(l.trim())}</text>`).join('') +
          `<text x="380" y="${205 + lines.length * 40}" text-anchor="end" direction="ltr" font-family="Tajawal" font-size="16" fill="${COL.grey}">11:00 ✓✓</text>`; } },
    { at: 'وبس لا', color: COL.red, draw: c => ground +
        person({ type: 'w', x: 200, face: 'smirk', arms: 'shh', t: c.t }) + lockI(350, 220, 1.6 + .1 * ease(c.lt / .3), COL.red) + phone(330, 405, .8, COL.grey) },
    { at: 'عقله الباطن', color: COL.purple, flash: COL.purple, draw: c => ground + desk(330) + chair(250) +
        person({ type: 'm', x: 250, face: 'think', arms: 'chin', t: c.t, sit: true }) +
        thought(260, 80, 230, 110, mark(-55, 30, '?', .8, COL.purple) + dots(20, 10, c.t, COL.purple, .9) + mark(85, 30, '?', .6, COL.purple), COL.purple, 235, 205) },
    { at: 'راح يفكر', color: COL.gold, draw: c => ground + desk(330) + chair(250) + clock(450, 70, 36, (10 + c.lt * 3) % 12, (c.lt * 180) % 60) +
        person({ type: 'm', x: 250, face: 'love', arms: 'chin', t: c.t, sit: true }) +
        thought(230, 80, 230, 120, `<g transform="translate(-20 75) scale(.42)">${person({ type: 'w', x: 0, y: 0, face: 'happy', arms: 'wave', t: c.t })}</g>` + heart(55, -15, 1.2) + heart(85, 20, .8), COL.pink, 235, 205) },
    { at: 'ويرجع البيت', color: COL.gold, flash: COL.gold, draw: c => ground + house(420, 430, .9, COL.white, ease((c.lt - .8) / .5)) +
        person({ type: 'w', x: 420, s: .8, face: 'happy', arms: 'wave', t: c.t, alpha: ease((c.lt - 1) / .4) }) +
        person({ type: 'm', x: lerp(70, 300, ease(c.lt / 1.6)), face: 'love', walk: c.lt < 1.6 ? c.t * 10 : null, t: c.t }) + floatHearts(c.t, 240, 160, 3) },
    { at: 'بس انتبهي', color: COL.red, flash: COL.red, draw: c => ground +
        person({ type: 'w', x: 170, face: 'shock', arms: 'head', t: c.t }) + mark(360, 300, '!', 3.4 * easeBack(c.lt / .3), COL.red) },
    { at: 'هذي رسالة', color: COL.gold, draw: c => [...Array(12)].map((_, i) => bubble(90 + (i % 4) * 115, 60 + Math.floor(i / 4) * 70, '💌', { fs: 20, c: i % 3 ? COL.pink : COL.gold, tail: 'none', w: 80, pop: (c.lt - i * .08) / .25 })).join('') +
        `<text x="260" y="420" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="${120 * easeBack(clamp((c.lt - c.w(4)) / .35))}" fill="${COL.gold}">100</text>` },
    { at: 'ولو أرسلتيها', color: COL.red, draw: c => ground + (c.lt > c.w(4) ? bigWord('تنقلب', COL.red, (c.lt - c.w(4)) / .5, 170) : '') + clock(260, 90, 50, 2, 0, COL.red) +
        person({ type: 'w', x: 130, face: c.lt > c.w(4) ? 'cry' : 'neutral', arms: 'type', t: c.t, extra: phone(28, -140, .8, COL.white) }) +
        person({ type: 'm', x: 380, face: 'angry', arms: 'stop', flip: true, t: c.t }) + (c.lt > c.w(4) ? broken(260, 220, 1.4, COL.red, 6) : ''), flash: COL.red },
    { at: 'أنا جمعت', color: COL.gold, draw: c => ground +
        `<rect x="190" y="40" width="300" height="300" rx="18" stroke="${COL.gold}" stroke-width="5" fill="#000"/>` +
        ['وش ترسلين ✉️', 'متى ترسلينه ⏰', 'وش تقولين 💬'].map((s, i) => `<g opacity="${clamp((c.lt - .3 - i * .5) / .3)}"><path d="M215 ${105 + i * 85} l14 14 l26 -30" stroke="${COL.green}" stroke-width="6" fill="none"/><text x="470" y="${118 + i * 85}" text-anchor="start" direction="rtl" font-family="Tajawal" font-weight="900" font-size="30" fill="#fff">${s}</text></g>`).join('') +
        person({ type: 'w', x: 100, face: 'happy', arms: 'point', t: c.t }) },
    { at: 'في خطة', color: COL.gold, flash: COL.gold, draw: c => {
        const pr = clamp((c.lt - c.w(3)) / .45);
        return (pr < 1 ? `<g opacity="${1 - pr}">${calendar(260, 220, 1.6 * easeBack(c.lt / .35))}</g>` : '') +
          (pr > 0 ? `<g transform="translate(260 235) scale(${.7 + .3 * easeBack(pr)}) translate(-260 -235)">${product(260, 235, 400, pr)}</g>` : '') +
          [...Array(8)].map((_, i) => star(260 + Math.cos(i * .8 + c.t) * 230, 235 + Math.sin(i * .8 + c.t) * 200, .8, COL.gold, pr * .8)).join(''); } },
    { at: 'لا تخلين', color: COL.cyan, draw: c => couch(260, 330) +
        person({ type: 'w', x: 140, y: 400, face: c.lt > c.w(5) ? 'tired' : 'bored', arms: 'type', sit: true, t: c.t, extra: phone(28, -140, .8, COL.cyan) }) +
        person({ type: 'm', x: 390, y: 400, face: 'bored', arms: 'type', sit: true, flip: true, t: c.t, extra: phone(28, -140, .8, COL.cyan) }) +
        [...Array(10)].map((_, i) => snow(40 + i * 48, ((c.t * 40 + i * 57) % 300) + 10, .8)).join('') +
        (c.lt > c.w(5) ? bubble(170, 110, 'بكرا..', { c: COL.white, fs: 26, pop: (c.lt - c.w(5)) / .3 }) : '') },
    { at: 'روحي الحين', color: COL.pink, cta: true, draw: c => ground +
        person({ type: 'w', x: 140, face: 'happy', arms: 'pointUp', t: c.t }) + `<g transform="translate(0 ${Math.sin(c.t * 5) * 5})">${bio(350, 150)}</g>` +
        `<path d="M350 ${270 + Math.sin(c.t * 6) * 8} v-40 m-16 16 l16 -16 l16 16" stroke="${COL.gold}" stroke-width="6" fill="none"/>` },
    { at: 'وابدئي الليلة', color: COL.gold, draw: c => ground + moon(410, 80, 40) + star(120, 60, .9) + star(200, 30, .6) + star(320, 50, .7) +
        person({ type: 'w', x: 220, face: 'love', arms: 'hug', t: c.t }) + person({ type: 'm', x: 300, face: 'love', arms: 'hug', flip: true, t: c.t }) + floatHearts(c.t, 260, 150, 4) },
  ],
});
