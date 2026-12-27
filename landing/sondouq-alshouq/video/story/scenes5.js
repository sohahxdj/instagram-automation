// فيديو 5: تجاهليه يرجع؟ (سكربت الفيديو الرابح الثاني)
const ground = `<path d="M10 430 H510" stroke="#2a2230" stroke-width="2"/>`;
const floatHearts = (t, x, y, n = 3, c = COL.pink) => [...Array(n)].map((_, i) => { const p = ((t * .6 + i / n) % 1); return heart(x + Math.sin(p * 6 + i) * 18 + (i - 1) * 26, y - p * 120, .8 + p * .5, c, .3 * (1 - p)); }).join('');
const sparkle = (t, x, y, r = 90, n = 5, c = COL.gold) => [...Array(n)].map((_, i) => star(x + Math.cos(i * 1.26 + t) * r, y + Math.sin(i * 1.26 + t) * r * .8, .6 + .3 * Math.sin(t * 5 + i), c, .8)).join('');
const shake = (lt, dur = .45, amp = 14) => { const k = 1 - clamp(lt / dur); return `translate(${Math.sin(lt * 90) * amp * k} ${Math.cos(lt * 70) * amp * k})`; };
const cracks = (x, y, p, c = COL.red) => `<g stroke="${c}" stroke-width="3" fill="none" opacity="${p}">` +
  [[-160, -120], [170, -140], [-190, 60], [200, 90], [-40, 190], [60, -190]].map(([dx, dy], i) => `<path d="M${x} ${y} L${x + dx * .45 * p} ${y + dy * .3 * p} L${x + dx * p * .7} ${y + dy * .75 * p} L${x + dx * p} ${y + dy * p}"/>`).join('') + `</g>`;
const tag = (x, y, txt, c = COL.red, s = 1) => `<g transform="translate(${x} ${y}) scale(${s}) rotate(-12)"><path d="M-70 -30 H50 L80 0 L50 30 H-70 Z" stroke="${c}" stroke-width="5" fill="#000"/><circle cx="52" cy="0" r="6" stroke="${c}" stroke-width="4" fill="none"/><text x="-12" y="11" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="32" fill="${c}">${txt}</text></g>`;

setupVideo({
  title: `<span style="font-size:58px">تجاهليه <span class="p">يرجع؟</span></span><br><span class="bar">أكبر كذبة سمعتيها 😱💔</span>`,
  highlight: ['كذبة', 'سطحية', 'ثقيلة', 'الرخيص', 'غبي', 'يريحه', 'يبعده', 'الساعات', 'أثر', 'تعلق', 'فضوله', 'يخسرك', 'البارد', 'صندوق', 'الشوق', '100', 'و60', 'الليلة'],
  scenes: [
    { at: 'تجاهليه يرجع', color: COL.red, flash: COL.red, draw: c => {
        const z = 1.25 - .25 * ease(c.lt / .6);
        return `<g transform="translate(260 260) scale(${z}) translate(-260 -260)">` + ground +
          person({ type: 'w', x: 150, face: 'smirk', arms: 'cross', flip: true, t: c.t }) +
          person({ type: 'm', x: 390 + ease((c.lt - .3) / 1.2) * 90, face: 'bored', flip: true, walk: c.lt > .3 ? c.t * 9 : null, t: c.t }) +
          phone(150, 120, 1.1, COL.red) + `<path d="M120 90 L180 150" stroke="${COL.red}" stroke-width="6"/>` +
          `<text x="300" y="${210}" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="${170 * easeBack(clamp((c.lt - c.w(1)) / .35))}" fill="${COL.gold}" opacity=".9">؟</text></g>`; } },
    { at: 'هذي أكبر', color: COL.red, flash: COL.red, draw: c => {
        const p = clamp((c.lt - c.w(2)) / .25), s = p < 1 ? 3 - 2 * p : 1;
        return `<g transform="${shake(c.lt - c.w(2))}">` + ground +
          person({ type: 'w', x: 110, face: 'shock', arms: 'head', t: c.t }) + person({ type: 'm', x: 420, face: 'laugh', arms: 'hips', flip: true, t: c.t }) +
          cracks(260, 230, ease((c.lt - c.w(2)) / .4)) +
          `<g opacity="${p}" transform="translate(260 230) rotate(-10) scale(${s})"><rect x="-150" y="-62" width="300" height="124" rx="16" stroke="${COL.red}" stroke-width="9" fill="#000" fill-opacity=".7"/>` +
          `<text y="36" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="100" fill="${COL.red}">كذبة</text></g></g>`; } },
    { at: 'إذا تظنين', color: COL.cyan, draw: c => ground +
        person({ type: 'w', x: 200, face: 'smirk', arms: 'cross', t: c.t }) + [...Array(8)].map((_, i) => snow(60 + i * 55, ((c.t * 40 + i * 47) % 300) + 40, .8)).join('') +
        `<g opacity="${clamp((c.lt - c.w(5)) / .3)}">${phone(380, 280, 1.2, COL.grey)}<path d="M340 220 L420 340" stroke="${COL.red}" stroke-width="6"/></g>` +
        bubble(380, 120, '...', { c: COL.grey, fs: 30, w: 100, tail: 'none', pop: (c.lt - c.w(7)) / .3 }) },
    { at: 'فجأة يصحى', color: COL.pink, draw: c => ground +
        person({ type: 'w', x: 110, face: 'love', arms: 'chin', t: c.t }) +
        thought(330, 170, 300, 230, `<g transform="translate(${-40 + Math.sin(c.t * 10) * 4} 95) scale(.5)">${person({ type: 'm', x: 0, y: 0, face: 'cry', arms: 'open', walk: c.t * 14, t: c.t })}</g>` +
          heart(60, -30, 1.4, COL.red) + `<text x="70" y="70" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="26" fill="${COL.pink}">آسف!</text>`, COL.pink, 170, 230) },
    { at: 'أقول لك', color: COL.gold, flash: COL.gold, draw: c => ground + bigWord('الحقيقة', COL.gold, (c.lt - c.w(2)) / .5, 150) +
        person({ type: 'w', x: 260, face: 'neutral', arms: 'pointUp', t: c.t }) + `<path d="M260 230 L170 430 H350 Z" fill="${COL.gold}" fill-opacity=".1"/>` },
    { at: 'التجاهل الرخيص', color: COL.red, draw: c => ground +
        person({ type: 'w', x: 160, face: c.lt > c.w(2) ? 'shock' : 'smirk', arms: 'cross', t: c.t }) +
        tag(370, 200, 'رخيص', COL.red, easeBack(clamp((c.lt - c.w(1)) / .35))) +
        (c.lt > c.w(2) ? `<g transform="translate(${180 + Math.sin(c.t * 4) * 20} 180)"><circle r="45" stroke="${COL.gold}" stroke-width="6" fill="${COL.gold}" fill-opacity=".08"/><path d="M32 32 L75 75" stroke="${COL.gold}" stroke-width="10"/></g>` : '') },
    { at: 'الرجل مو', color: COL.gold, draw: c => ground +
        person({ type: 'm', x: 300, face: 'smirk', arms: 'chin', t: c.t }) +
        bubble(340, 90, 'فاهمك 😏', { c: COL.gold, fs: 28, tail: 'right', pop: (c.lt - c.w(3)) / .3 }) +
        person({ type: 'w', x: 110, s: .9, face: 'shock', arms: 'cross', t: c.t }) +
        `<g opacity="${clamp((c.lt - c.w(5)) / .3)}">${clock(440, 230, 34, 12, (c.lt * 400) % 60, COL.cyan)}<text x="440" y="300" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="24" fill="${COL.cyan}">ثانية!</text></g>` },
    { at: 'وإذا ما كان', color: COL.red, draw: c => {
        const k = ease((c.lt - 1.2) / 1);
        return ground + [...Array(4)].map((_, i) => `<rect x="${130 + i * 66}" y="${380 + (i % 2 ? k * 40 : k * 20)}" width="60" height="44" rx="4" stroke="${COL.grey}" stroke-width="4" fill="#000" transform="rotate(${(i - 1.5) * 12 * k} ${160 + i * 66} 400)"/>`).join('') +
          house(260, 375 + k * 30, .8, COL.white, 0).replace('<g', `<g transform="rotate(${k * 10} 260 360)"`) +
          bubble(400, 90, 'قيمة؟', { c: COL.red, fs: 26, tail: 'none', pop: (c.lt - c.w(7)) / .3 }) + mark(110, 110, '?', 1.4, COL.red); } },
    { at: 'تجاهلك ما', color: COL.gold, draw: c => couch(260, 300) +
        person({ type: 'm', x: 260, y: 400, face: 'laugh', arms: 'head', sit: true, t: c.t, extra: '' }) +
        bubble(260, 120, 'أخيراً هدوء 😌', { c: COL.gold, fs: 26, tail: 'none', pop: (c.lt - c.w(4)) / .3 }) +
        `<g opacity="${clamp(c.lt / .3)}">${bigX(430, 200, 45, (c.lt - c.w(2)) / .4)}${heart(430, 200, 1.2, COL.pink, .2)}</g>` },
    { at: 'أو يبعده', color: COL.red, flash: COL.red, draw: c => ground + bigWord('يبعد', COL.red, c.lt / .5, 160) +
        person({ type: 'w', x: 110, face: 'sad', arms: 'open', t: c.t }) +
        person({ type: 'm', x: 250 + ease(c.lt / 1.2) * 190, face: 'bored', flip: true, walk: c.t * 9, t: c.t }) + broken(230, 130, 1.5, COL.red, ease(c.lt / .8) * 8) },
    { at: 'وانتي قاعدة', color: COL.cyan, draw: c => couch(220, 260) + clock(420, 140, 70, (c.lt * 6) % 12, (c.lt * 360) % 60, COL.cyan) +
        person({ type: 'w', x: 220, y: 400, face: 'cry', arms: 'sitDown', sit: true, t: c.t, extra: phone(30, -140, .7, COL.grey) }) +
        `<text x="420" y="260" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="28" fill="${COL.cyan}">${Math.floor(1 + c.lt * 3)} ساعات..</text>` },
    { at: 'اللعبة مو', color: COL.red, draw: c => ground +
        person({ type: 'w', x: 260, face: 'bored', arms: 'cross', t: c.t, alpha: .6 }) + bigX(260, 280, 130, (c.lt - c.w(3)) / .4) +
        `<text x="260" y="100" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="56" fill="${COL.grey}">التجاهل</text>` },
    { at: 'اللعبة في', color: COL.gold, flash: COL.gold, draw: c => {
        const g = ease((c.lt - c.w(3)) / 1);
        return ground + person({ type: 'w', x: 130, face: 'smirk', arms: 'point', t: c.t }) +
          `<circle cx="360" cy="260" r="110" stroke="${COL.man}" stroke-width="5" fill="#000"/>` + heart(360, 250, 2.4, COL.red, .15) +
          `<path d="M360 330 V${330 - 100 * g}" stroke="${COL.green}" stroke-width="6"/><path d="M360 ${330 - 70 * g} q-40 -10 -50 -40 q40 0 50 40 M360 ${330 - 90 * g} q40 -10 50 -40 q-40 0 -50 40" stroke="${COL.green}" stroke-width="5" fill="${COL.green}" fill-opacity=".25" opacity="${g}"/>` +
          sparkle(c.t, 360, 250, 140, 5); } },
    { at: 'رسالة تعلق', color: COL.pink, draw: c => ground +
        `<rect x="60" y="70" width="170" height="300" rx="26" stroke="${COL.white}" stroke-width="5" fill="#000"/>` + bubble(145, 180, '💌 رسالة', { c: COL.pink, fs: 22, w: 130, tail: 'left', pop: c.lt / .3 }) +
        `<path d="M230 180 C300 180 300 ${120 + Math.sin(c.t * 4) * 10} 340 ${150 + Math.sin(c.t * 4) * 10}" stroke="${COL.pink}" stroke-width="4" stroke-dasharray="10 8" fill="none"/>` +
        `<path d="M350 ${140 + Math.sin(c.t * 4) * 10} v26 a14 14 0 0 1 -28 0" stroke="${COL.gold}" stroke-width="6" fill="none"/>` +
        person({ type: 'm', x: 400, face: 'love', arms: 'chin', flip: true, t: c.t }) },
    { at: 'تحرك فضوله', color: COL.purple, draw: c => ground +
        person({ type: 'm', x: 260, face: 'think', arms: 'chin', t: c.t }) +
        [...Array(6)].map((_, i) => { const a = c.t * 1.5 + i * 1.05; return i % 2 ? mark(260 + Math.cos(a) * 160, 190 + Math.sin(a) * 110, '?', .8, COL.purple) : heart(260 + Math.cos(a) * 160, 190 + Math.sin(a) * 110, 1, COL.pink, .3); }).join('') },
    { at: 'وتلمس قلبه', color: COL.pink, draw: c => ground +
        person({ type: 'm', x: 340, face: c.lt > c.w(3) ? 'shock' : 'love', arms: c.lt > c.w(3) ? 'open' : 'heart', flip: true, t: c.t, extra: c.lt < c.w(3) ? heart(0, -130, 1.3 + .15 * Math.sin(c.t * 8), COL.red, .6) : '' }) +
        person({ type: 'w', x: 140 - (c.lt > c.w(3) ? ease((c.lt - c.w(3)) / 1) * 60 : 0), face: 'smirk', walk: c.lt > c.w(3) ? c.t * 8 : null, flip: c.lt > c.w(3), t: c.t }) +
        (c.lt > c.w(3) ? bubble(360, 100, 'لا تروحين! 😟', { c: COL.man, fs: 24, tail: 'right', pop: (c.lt - c.w(3)) / .3 }) : '') },
    { at: 'تبين تتحركين', color: COL.cyan, draw: c => ground +
        person({ type: 'w', x: 130, face: 'think', arms: 'chin', t: c.t }) + `<g opacity="${clamp((c.lt - .3) / .3)}"><circle cx="130" cy="110" r="26" stroke="${COL.gold}" stroke-width="5" fill="${COL.gold}" fill-opacity=".2"/><path d="M120 140 h20 M122 150 h16" stroke="${COL.gold}" stroke-width="4"/></g>` +
        `<g opacity="${clamp((c.lt - c.w(7)) / .3)}">${person({ type: 'm', x: 380, face: 'bored', arms: 'cross', flip: true, t: c.t, c: COL.cyan })}${[...Array(6)].map((_, i) => snow(320 + (i % 3) * 55, ((c.t * 40 + i * 57) % 220) + 60, .8)).join('')}</g>` +
        [0, 1, 2].map(i => `<path d="M${190 + i * 40} ${420 - i * 30} h36 v-30" stroke="${COL.gold}" stroke-width="5" fill="none" opacity="${clamp((c.lt - c.w(10)) / .3 - i * .5)}"/>`).join('') },
    { at: 'كل الأساليب', color: COL.gold, flash: COL.gold, draw: c => `<g transform="translate(260 235) scale(${.7 + .3 * easeBack(clamp(c.lt / .45))}) translate(-260 -235)">${product(260, 235, 400, clamp(c.lt / .45))}</g>` +
        [...Array(8)].map((_, i) => star(260 + Math.cos(i * .8 + c.t) * 230, 235 + Math.sin(i * .8 + c.t) * 200, .8, COL.gold, .8)).join('') },
    { at: 'مع 100', color: COL.gold, draw: c => [['100', 'رسالة', '💌', COL.pink, 0], ['60', 'تحدي', '🔥', COL.orange, 3], ['60', 'سؤال', '❓', COL.purple, 5]].map(([n, l, e, col, k], i) => {
        const p = easeBack(clamp((c.lt - c.w(k)) / .35));
        return `<g transform="translate(260 ${80 + i * 130}) scale(${p})"><rect x="-200" y="-52" width="400" height="104" rx="22" stroke="${col}" stroke-width="5" fill="#000"/>` +
          `<text x="120" y="22" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="64" fill="${col}">${n}</text><text x="-40" y="16" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="40" fill="#fff">${l} ${e}</text></g>`; }).join('') },
    { at: 'روحي الحين', color: COL.pink, cta: true, draw: c => ground +
        person({ type: 'w', x: 140, face: 'happy', arms: 'pointUp', t: c.t }) + `<g transform="translate(0 ${Math.sin(c.t * 5) * 5})">${bio(350, 150)}</g>` +
        `<path d="M350 ${270 + Math.sin(c.t * 6) * 8} v-40 m-16 16 l16 -16 l16 16" stroke="${COL.gold}" stroke-width="6" fill="none"/>` },
    { at: 'وخذي الصندوق', color: COL.gold, draw: c => `<g transform="translate(260 235) scale(${.8 + .2 * easeBack(clamp(c.lt / .4))}) translate(-260 -235)">${product(260, 235, 380, 1)}</g>` + sparkle(c.t, 260, 235, 220, 7) },
    { at: 'وابدئي الليلة', color: COL.gold, draw: c => ground + moon(410, 80, 40) + star(120, 60, .9) + star(200, 30, .6) + star(320, 50, .7) +
        person({ type: 'w', x: 220, face: 'love', arms: 'hug', t: c.t }) + person({ type: 'm', x: 300, face: 'love', arms: 'hug', flip: true, t: c.t }) + floatHearts(c.t, 260, 150, 4) },
  ],
});
