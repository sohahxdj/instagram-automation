// «ليش كذا؟» scene library. Every scene is a function (p, t) => SVG markup in a 1080×1300 box.
// p = progress through the current segment (0..1), t = seconds since the segment started.
(function () {
  const C = {
    skin: '#F3C9A6', skin2: '#E9B48C', cheek: '#F29A9A', eye: '#2B2B35',
    thobe: '#F6F3EC', thobeS: '#D9D2C4', shmagh: '#FFFFFF', shmaghR: '#C7423F', agal: '#1E1E26',
    rose: '#C97B84', rose2: '#B9636E', abaya: '#1F2333', abaya2: '#2C3147',
    hair: '#3B2418', wall: '#EAD7BF', wall2: '#E2C8AA', floor: '#B98A5E', floor2: '#A5774D',
    navy: '#14243C', gold: '#C9A24B', gold2: '#F6DE9C', wood: '#8A5A36', wood2: '#734628', night: '#1C2C48'
  };
  const ease = x => x < 0 ? 0 : x > 1 ? 1 : x * x * (3 - 2 * x);
  const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
  const AR = n => String(n).replace(/\d/g, d => '٠١٢٣٤٥٦٧٨٩'[d]);

  // ---------- faces ----------
  function face(cx, cy, r, o = {}) {
    const m = o.mood || 'neutral', look = o.look || 0, now = (window.LK && window.LK.now) || 0;
    const ex = r * 0.36, ey = cy - r * 0.05, lx = look * r * 0.12, ly = m === 'think' ? -r * .1 : 0;
    const blink = !(window.LK && window.LK.noBlink) && ((now + cx * .013 + cy * .007) % 3.7) < 0.13;
    let eyes;
    if (o.heartEyes || m === 'love') {
      const h = (x) => `<path transform="translate(${x} ${ey}) scale(${r / 60})" d="M0 9s-11-7-11-15a6 6 0 0 1 11-3 6 6 0 0 1 11 3c0 8-11 15-11 15z" fill="#E0465E"/>`;
      eyes = h(cx - ex + lx) + h(cx + ex + lx);
    } else if (m === 'happy' || m === 'laugh') {
      eyes = `<path d="M${cx - ex - 7 + lx} ${ey + 2} q7 -8 14 0 M${cx + ex - 7 + lx} ${ey + 2} q7 -8 14 0" stroke="${C.eye}" stroke-width="4" fill="none" stroke-linecap="round"/>`;
    } else if (m === 'closed' || blink) {
      eyes = `<path d="M${cx - ex - 7 + lx} ${ey} q7 4 14 0 M${cx + ex - 7 + lx} ${ey} q7 4 14 0" stroke="${C.eye}" stroke-width="4" fill="none" stroke-linecap="round"/>`;
    } else if (m === 'shock') {
      eyes = `<circle cx="${cx - ex + lx}" cy="${ey}" r="${r * .15}" fill="#fff" stroke="${C.eye}" stroke-width="3"/><circle cx="${cx + ex + lx}" cy="${ey}" r="${r * .15}" fill="#fff" stroke="${C.eye}" stroke-width="3"/><circle cx="${cx - ex + lx}" cy="${ey}" r="${r * .06}" fill="${C.eye}"/><circle cx="${cx + ex + lx}" cy="${ey}" r="${r * .06}" fill="${C.eye}"/>`;
    } else {
      eyes = `<ellipse cx="${cx - ex + lx}" cy="${ey + ly}" rx="${r * .07}" ry="${r * .1}" fill="${C.eye}"/><ellipse cx="${cx + ex + lx}" cy="${ey + ly}" rx="${r * .07}" ry="${r * .1}" fill="${C.eye}"/>`;
    }
    let brows = '';
    const by = ey - r * .3, bw = r * .2;
    if (m === 'shock') brows = `<path d="M${cx - ex - bw} ${by - 8} q${bw} -10 ${2 * bw} 0 M${cx + ex - bw} ${by - 8} q${bw} -10 ${2 * bw} 0" stroke="${C.eye}" stroke-width="3.5" fill="none" stroke-linecap="round"/>`;
    else if (m === 'angry') brows = `<path d="M${cx - ex - bw} ${by - 6} l${2 * bw} 8 M${cx + ex + bw} ${by - 6} l${-2 * bw} 8" stroke="${C.eye}" stroke-width="4" stroke-linecap="round"/>`;
    else if (m === 'sad' || m === 'worry') brows = `<path d="M${cx - ex - bw} ${by + 2} l${2 * bw} -8 M${cx + ex + bw} ${by + 2} l${-2 * bw} -8" stroke="${C.eye}" stroke-width="3.5" stroke-linecap="round"/>`;
    else if (m === 'think') brows = `<path d="M${cx - ex - bw} ${by} q${bw} -6 ${2 * bw} 0 M${cx + ex - bw} ${by - 8} q${bw} -8 ${2 * bw} 2" stroke="${C.eye}" stroke-width="3.5" fill="none" stroke-linecap="round"/>`;
    let mouth;
    const my = cy + r * 0.42, talking = o.talk || m === 'talk';
    if (talking) { const k = Math.abs(Math.sin(now * 13 + cx)) * .7 + Math.abs(Math.sin(now * 7.3)) * .3; mouth = `<ellipse cx="${cx}" cy="${my}" rx="${r * .11}" ry="${r * .03 + k * r * .1}" fill="#9C3A3A"/>`; }
    else if (m === 'happy' || m === 'love') mouth = `<path d="M${cx - r * .2} ${my - 4} q${r * .2} ${r * .2} ${r * .4} 0" stroke="#9C4A3E" stroke-width="4" fill="none" stroke-linecap="round"/>`;
    else if (m === 'laugh') mouth = `<path d="M${cx - r * .24} ${my - 6} q${r * .24} ${r * .34} ${r * .48} 0 z" fill="#9C3A3A"/>`;
    else if (m === 'sad' || m === 'angry') mouth = `<path d="M${cx - r * .16} ${my + 4} q${r * .16} ${-r * .14} ${r * .32} 0" stroke="#9C4A3E" stroke-width="4" fill="none" stroke-linecap="round"/>`;
    else if (m === 'shock') mouth = `<ellipse cx="${cx}" cy="${my + 2}" rx="${r * .1}" ry="${r * .14}" fill="#9C3A3A"/>`;
    else if (m === 'think' || m === 'worry') mouth = `<path d="M${cx - r * .12} ${my + 2} q${r * .12} -5 ${r * .24} -2" stroke="#9C4A3E" stroke-width="4" fill="none" stroke-linecap="round"/>`;
    else mouth = `<path d="M${cx - r * .1} ${my} h${r * .2}" stroke="#9C4A3E" stroke-width="4" stroke-linecap="round"/>`;
    const glasses = o.glasses ? `<g fill="none" stroke="#3a2a20" stroke-width="3.5"><circle cx="${cx - ex}" cy="${ey}" r="${r * .2}"/><circle cx="${cx + ex}" cy="${ey}" r="${r * .2}"/><path d="M${cx - ex + r * .2} ${ey} h${2 * ex - r * .4}"/></g>` : '';
    const blush = m === 'love' || o.blush ? .9 : .55;
    return `<circle cx="${cx}" cy="${cy}" r="${r}" fill="${C.skin}"/>
      <circle cx="${cx - r * .55}" cy="${cy + r * .22}" r="${r * .17}" fill="${C.cheek}" opacity="${blush}"/><circle cx="${cx + r * .55}" cy="${cy + r * .22}" r="${r * .17}" fill="${C.cheek}" opacity="${blush}"/>
      ${brows}${eyes}${mouth}${glasses}`;
  }

  // ---------- characters (x = centre, y = feet) — slim, tall, hand-inked ----------
  const INK = '#3A2630', IW = 3.2;
  // limb: ink outline + colour, ends in a small hand
  const limb = (d, col, w, hx, hy, skin = true) => `<path d="${d}" stroke="${INK}" stroke-width="${w + IW * 2}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="${d}" stroke="${col}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
    ${skin ? `<circle cx="${hx}" cy="${hy}" r="${w * .55}" fill="${C.skin}" stroke="${INK}" stroke-width="${IW * .8}"/>` : ''}`;
  // arm presets relative to a shoulder (sx, sy); side = -1 left / +1 right
  function arm(kind, side, sx, sy, col, t = 0, w = 15) {
    const k = side;
    let d, hx, hy;
    if (kind === 'down') { hx = sx + k * 14; hy = sy + 175; d = `M${sx} ${sy} Q${sx + k * 22} ${sy + 90} ${hx} ${hy}`; }
    else if (kind === 'wave') { hx = sx + k * 70; hy = sy - 40 - Math.sin(t * 5) * 18; d = `M${sx} ${sy} Q${sx + k * 70} ${sy + 50} ${hx} ${hy}`; }
    else if (kind === 'point') { hx = sx + k * 150; hy = sy + 10; d = `M${sx} ${sy} Q${sx + k * 70} ${sy + 30} ${hx} ${hy}`; }
    else if (kind === 'front') { hx = sx - k * 26; hy = sy + 120; d = `M${sx} ${sy} Q${sx + k * 16} ${sy + 90} ${hx} ${hy}`; }
    else if (kind === 'hip') { hx = sx + k * 10; hy = sy + 120; d = `M${sx} ${sy} Q${sx + k * 50} ${sy + 60} ${hx} ${hy}`; }
    else if (kind === 'hair') { hx = sx + k * 6; hy = sy - 70; d = `M${sx} ${sy} Q${sx + k * 60} ${sy - 10} ${hx} ${hy}`; }
    else if (kind === 'hold') { hx = sx + k * 40; hy = sy + 110; d = `M${sx} ${sy} Q${sx + k * 40} ${sy + 60} ${hx} ${hy}`; }
    else { hx = sx + k * 14; hy = sy + 175; d = `M${sx} ${sy} Q${sx + k * 22} ${sy + 90} ${hx} ${hy}`; }
    return { svg: limb(d, col, w, hx, hy), hx, hy };
  }
  const headOutline = (cx, cy, r) => `<circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="${INK}" stroke-width="${IW}"/>`;

  function man(x, y, o = {}) {
    const s = (o.s || 1) * 1.18, sit = o.sit, hy = sit ? -300 : -405, r = 33, red = o.red !== false;
    const sh = sit ? -250 : -352; // shoulder line
    let body;
    if (sit) body = `<path d="M-40 ${sh} Q0 ${sh - 14} 40 ${sh} L46 -96 L-44 -96 Z" fill="${C.thobe}" stroke="${INK}" stroke-width="${IW}" stroke-linejoin="round"/>
        <path d="M-44 -100 H74 Q92 -100 92 -82 V-60 H-46 Z" fill="${C.thobe}" stroke="${INK}" stroke-width="${IW}" stroke-linejoin="round"/>
        <path d="M78 -62 V-6" stroke="${INK}" stroke-width="${22 + IW * 2}"/><path d="M78 -62 V-6" stroke="${C.thobe}" stroke-width="22"/>
        <path d="M70 -2 h28" stroke="${INK}" stroke-width="9" stroke-linecap="round"/>`;
    else body = `<path d="M-38 ${sh} Q0 ${sh - 14} 38 ${sh} Q48 -180 52 -10 L-52 -10 Q-48 -180 -38 ${sh} Z" fill="${C.thobe}" stroke="${INK}" stroke-width="${IW}" stroke-linejoin="round"/>
        <path d="M0 ${sh + 6} V${sh + 90}" stroke="${C.thobeS}" stroke-width="2.4"/><path d="M-8 ${sh + 10} h16" stroke="${C.thobeS}" stroke-width="2"/>
        <path d="M-30 -4 h22 M8 -4 h22" stroke="${INK}" stroke-width="9" stroke-linecap="round"/>`;
    let A = '', ph = '';
    const coat = o.coat, clothes = coat || C.thobe;
    const L = (k, side) => arm(k, side, side * 36, sh + 12, clothes, (window.LK && window.LK.now) || 0);
    if (o.phone) { const a = L('front', 1), b = L('front', -1); A = b.svg + a.svg; ph = `<rect x="${(a.hx + b.hx) / 2 - 14}" y="${a.hy - 44}" width="28" height="46" rx="5" fill="#2A3550" stroke="${INK}" stroke-width="2.5"/><rect x="${(a.hx + b.hx) / 2 - 10}" y="${a.hy - 40}" width="20" height="34" rx="3" fill="#8FB3E8"/>`; }
    else if (o.gesture) A = L('down', -1).svg + L('wave', 1).svg;
    else if (o.point) A = L('down', -1).svg + L('point', 1).svg;
    else if (o.hand) A = L('down', -1).svg + L('hold', 1).svg;
    else if (o.armL || o.armR) { const l = L(o.armL || 'down', -1), rr = L(o.armR || 'down', 1); A = l.svg + rr.svg; if (o.item) ph = `<g transform="translate(${rr.hx} ${rr.hy})">${o.item}</g>`; if (o.itemL) ph += `<g transform="translate(${l.hx} ${l.hy})">${o.itemL}</g>`; }
    else A = L('down', -1).svg + L('down', 1).svg;
    // shmagh drape + face + top fold + agal
    const hd = `<path d="M${-r - 10} ${hy - 8} Q${-r - 16} ${hy + 60} ${-r - 26} ${hy + 92} L${r + 26} ${hy + 92} Q${r + 16} ${hy + 60} ${r + 10} ${hy - 8} Z" fill="${C.shmagh}" stroke="${INK}" stroke-width="${IW}" stroke-linejoin="round"/>
      ${red ? `<path d="M${-r - 10} ${hy - 8} Q${-r - 16} ${hy + 60} ${-r - 26} ${hy + 92} L${r + 26} ${hy + 92} Q${r + 16} ${hy + 60} ${r + 10} ${hy - 8} Z" fill="url(#chk)" opacity=".8"/>` : ''}
      ${face(0, hy + 6, r, o)}${headOutline(0, hy + 6, r)}${o.beard ? `<path d="M${-r + 4} ${hy + 14} Q${-r + 6} ${hy + r + 26} 0 ${hy + r + 30} Q${r - 6} ${hy + r + 26} ${r - 4} ${hy + 14} Q${r - 10} ${hy + r} 0 ${hy + r + 4} Q${-r + 10} ${hy + r} ${-r + 4} ${hy + 14}Z" fill="${o.beard}" stroke="${INK}" stroke-width="2.4"/>` : ''}
      <path d="M${-r - 8} ${hy + 2} Q0 ${hy - r - 40} ${r + 8} ${hy + 2} Q0 ${hy - 14} ${-r - 8} ${hy + 2} Z" fill="${C.shmagh}" stroke="${INK}" stroke-width="${IW}" stroke-linejoin="round"/>
      ${red ? `<path d="M${-r - 8} ${hy + 2} Q0 ${hy - r - 40} ${r + 8} ${hy + 2} Q0 ${hy - 14} ${-r - 8} ${hy + 2} Z" fill="url(#chk)" opacity=".8"/>` : ''}
      <ellipse cx="0" cy="${hy - 22}" rx="${r + 2}" ry="8" fill="none" stroke="${C.agal}" stroke-width="6.5"/>
      <ellipse cx="0" cy="${hy - 30}" rx="${r - 4}" ry="7" fill="none" stroke="${C.agal}" stroke-width="5"/>`;
    const now = (window.LK && window.LK.now) || 0, sway = sit ? 0 : Math.sin(now * 1.6 + x * .01) * 1.2, bob = o.walk ? -Math.abs(Math.sin(now * 7)) * 10 : 0;
    if (coat) { // 18th-century gentleman: long coat, cravat, grey hair with ribbon
      body = sit ? body.split(C.thobe).join(coat) : `<path d="M-38 ${sh} Q0 ${sh - 14} 38 ${sh} Q50 -200 56 -110 L-56 -110 Q-50 -200 -38 ${sh} Z" fill="${coat}" stroke="${INK}" stroke-width="${IW}" stroke-linejoin="round"/>
        <path d="M-14 ${sh + 4} L0 ${sh + 60} L14 ${sh + 4} Z" fill="#F5EFE4" stroke="${INK}" stroke-width="2.4"/><path d="M0 ${sh + 70} V-120" stroke="${INK}" stroke-width="2"/>${[0, 1, 2, 3].map(i => `<circle cx="8" cy="${sh + 90 + i * 40}" r="4" fill="#C9A24B"/>`).join('')}
        <path d="M-30 -110 V-14 M30 -110 V-14" stroke="${INK}" stroke-width="${22 + IW * 2}"/><path d="M-30 -110 V-14 M30 -110 V-14" stroke="#EDE6DA" stroke-width="22"/><path d="M-44 -6 h28 M16 -6 h28" stroke="${INK}" stroke-width="11" stroke-linecap="round"/>`;
      const hc = o.hair || '#D9D6D0';
      const hd2 = `<path d="M-6 ${hy + 20} q-26 20 -14 56" stroke="${INK}" stroke-width="16" stroke-linecap="round" fill="none"/><path d="M-6 ${hy + 20} q-26 20 -14 56" stroke="${hc}" stroke-width="10" stroke-linecap="round" fill="none"/><path d="M-14 ${hy + 40} l-16 -8 l2 18z" fill="#1E1E26"/>
        ${face(0, hy + 8, r - 2, o)}${headOutline(0, hy + 8, r - 2)}
        <path d="M${-r - 2} ${hy + 6} Q${-r} ${hy - r - 10} 0 ${hy - r - 8} Q${r} ${hy - r - 10} ${r + 2} ${hy + 6} Q${r - 6} ${hy - 16} 0 ${hy - 18} Q${-r + 6} ${hy - 16} ${-r - 2} ${hy + 6} Z" fill="${hc}" stroke="${INK}" stroke-width="${IW}"/>
        <circle cx="${-r - 2}" cy="${hy + 12}" r="11" fill="${hc}" stroke="${INK}" stroke-width="2.6"/><circle cx="${r + 2}" cy="${hy + 12}" r="11" fill="${hc}" stroke="${INK}" stroke-width="2.6"/>`;
      return `<g transform="translate(${x} ${y + bob}) scale(${(o.flip ? -1 : 1) * s} ${s}) rotate(${sway})">${body}${A}${hd2}${ph}</g>`;
    }
    return `<g transform="translate(${x} ${y + bob}) scale(${(o.flip ? -1 : 1) * s} ${s}) rotate(${sway})">${body}${o.phone ? '' : A}${hd}${o.phone ? A + ph : ph}</g>`;
  }

  function woman(x, y, o = {}) {
    const s = (o.s || 1) * 1.18, sit = o.sit, out = o.abaya, hy = sit ? -292 : -392, r = 31;
    const dress = out ? C.abaya : (o.dress || C.rose), dress2 = out ? C.abaya2 : (o.dress2 || C.rose2);
    const sh = sit ? -242 : -340;
    let body;
    if (sit) body = `<path d="M-34 ${sh} Q0 ${sh - 12} 34 ${sh} L42 -96 L-40 -96 Z" fill="${dress}" stroke="${INK}" stroke-width="${IW}" stroke-linejoin="round"/>
        <path d="M-40 -100 H70 Q88 -100 88 -82 V-58 H-42 Z" fill="${dress2}" stroke="${INK}" stroke-width="${IW}" stroke-linejoin="round"/>
        <path d="M74 -62 V-4" stroke="${INK}" stroke-width="${20 + IW * 2}"/><path d="M74 -62 V-4" stroke="${dress}" stroke-width="20"/>`;
    else body = `<path d="M-32 ${sh} Q0 ${sh - 12} 32 ${sh} Q44 -200 66 -6 Q0 4 -66 -6 Q-44 -200 -32 ${sh} Z" fill="${dress}" stroke="${INK}" stroke-width="${IW}" stroke-linejoin="round"/>
        <path d="M-10 ${sh + 40} Q-4 -160 -16 -10 M16 ${sh + 80} Q22 -140 30 -8" stroke="${dress2}" stroke-width="3" fill="none" opacity=".75"/>
        ${out ? '' : `<path d="M-14 ${sh + 8} Q0 ${sh + 22} 14 ${sh + 8}" stroke="${INK}" stroke-width="2.4" fill="none"/>`}`;
    const L = (k, side) => arm(k, side, side * 31, sh + 12, dress, (window.LK && window.LK.now) || 0, 13);
    let A = '', extra = '';
    if (o.cup) { const a = L('front', 1); A = L('down', -1).svg + a.svg; extra = `<rect x="${a.hx - 12}" y="${a.hy - 30}" width="24" height="30" rx="4" fill="#F6E1D3" stroke="${INK}" stroke-width="2.5"/><path d="M${a.hx - 6} ${a.hy - 40} q4 -8 0 -14" stroke="#fff" stroke-width="3" fill="none" opacity=".7"/>`; }
    else if (o.gesture) A = arm('wave', -1, -31, sh + 12, dress, (o.t || 0) + 1, 13).svg + L('wave', 1).svg;
    else if (o.hair2) A = L('down', -1).svg + L('hair', 1).svg;
    else if (o.armL || o.armR) { const l = L(o.armL || 'down', -1), rr = L(o.armR || 'down', 1); A = l.svg + rr.svg; if (o.item) extra = `<g transform="translate(${rr.hx} ${rr.hy})">${o.item}</g>`; if (o.itemL) extra += `<g transform="translate(${l.hx} ${l.hy})">${o.itemL}</g>`; }
    else if (o.baby) { A = L('front', -1).svg + L('front', 1).svg; extra = `<ellipse cx="0" cy="${sh + 100}" rx="40" ry="22" fill="#F4E6D6" stroke="${INK}" stroke-width="2.5"/><circle cx="-26" cy="${sh + 92}" r="16" fill="${C.skin}" stroke="${INK}" stroke-width="2.5"/>`; }
    else A = L('down', -1).svg + L('down', 1).svg;
    let hd;
    if (out) hd = `<path d="M${-r - 12} ${hy + 4} A${r + 12} ${r + 14} 0 1 1 ${r + 12} ${hy + 4} L${r + 22} ${hy + 76} Q0 ${hy + 90} ${-r - 22} ${hy + 76} Z" fill="${C.abaya}" stroke="${INK}" stroke-width="${IW}" stroke-linejoin="round"/>
        ${face(0, hy + 8, r - 3, o)}${headOutline(0, hy + 8, r - 3)}
        <path d="M${-r + 1} ${hy - 2} Q0 ${hy - r - 10} ${r - 1} ${hy - 2} Q0 ${hy - 18} ${-r + 1} ${hy - 2} Z" fill="${C.abaya}"/>`;
    else hd = `<path d="M${-r - 6} ${hy - 6} Q${-r - 14} ${hy + 90} ${-r - 6} ${hy + 125} L${r + 6} ${hy + 125} Q${r + 14} ${hy + 90} ${r + 6} ${hy - 6} Z" fill="${o.hairCol || C.hair}" stroke="${INK}" stroke-width="${IW}" stroke-linejoin="round"/>
        ${face(0, hy + 6, r, o)}${headOutline(0, hy + 6, r)}
        <path d="M${-r - 6} ${hy + 6} Q${-r + 2} ${hy - r - 18} 0 ${hy - r - 12} Q${r - 2} ${hy - r - 18} ${r + 6} ${hy + 6} Q${r - 6} ${hy - 18} 4 ${hy - 20} Q${-r + 4} ${hy - 16} ${-r - 6} ${hy + 6} Z" fill="${o.hairCol || C.hair}" stroke="${INK}" stroke-width="${IW}" stroke-linejoin="round"/>`;
    const now = (window.LK && window.LK.now) || 0, sway = sit ? 0 : Math.sin(now * 1.4 + x * .013) * 1.4, bob = o.walk ? -Math.abs(Math.sin(now * 7)) * 10 : 0;
    return `<g transform="translate(${x} ${y + bob}) scale(${(o.flip ? -1 : 1) * s} ${s}) rotate(${sway})">${out ? '' : ''}${body}${A}${extra}${hd}</g>`;
  }

  function kid(x, y, s = 1, girl = false) {
    return `<g transform="translate(${x} ${y}) scale(${s})">
      ${girl ? `<path d="M-22 -150 q-6 60 -2 90 h48 q4 -30 -2 -90 z" fill="${C.hair}" stroke="${INK}" stroke-width="2.4"/>` : ''}
      <path d="M-18 -112 q18 -8 36 0 l10 106 h-56 z" fill="${girl ? C.rose : C.thobe}" stroke="${INK}" stroke-width="2.4" stroke-linejoin="round"/>
      ${face(0, -136, 20, { mood: 'happy' })}${headOutline(0, -136, 20)}
      ${girl ? `<path d="M-22 -136 q22 -34 44 0 q-22 -12 -44 0z" fill="${C.hair}"/>` : `<path d="M-21 -142 q21 -24 42 0 q-21 -8 -42 0z" fill="#3B2418"/>`}
    </g>`;
  }

  function mouse(x, y, o = {}) {
    const col = o.col || '#A9A9B3', s = o.s || 1;
    return `<g transform="translate(${x} ${y}) scale(${(o.flip ? -1 : 1) * s} ${s})">
      <path d="M60 -6 q50 6 70 -20" stroke="#E7A9A9" stroke-width="5" fill="none"/>
      <ellipse cx="0" cy="-26" rx="64" ry="${o.lying ? 22 : 30}" fill="${col}"/>
      <ellipse cx="-58" cy="-34" rx="26" ry="22" fill="${col}"/>
      <circle cx="-62" cy="-60" r="15" fill="${col}"/><circle cx="-62" cy="-60" r="8" fill="#F2B8C0"/>
      <circle cx="-78" cy="-38" r="4" fill="#222"/><circle cx="-86" cy="-30" r="4" fill="#E58B9B"/>
      ${o.lying ? `<path d="M-74 -42 h8" stroke="#222" stroke-width="3"/>` : ''}
    </g>`;
  }

  // ---------- props ----------
  const heart = (x, y, s = 1, col = '#E0465E', op = 1) => `<path transform="translate(${x} ${y}) scale(${s})" opacity="${op}" d="M0 18s-22-14-22-30a12 12 0 0 1 22-6 12 12 0 0 1 22 6c0 16-22 30-22 30z" fill="${col}"/>`;
  const floatHearts = (cx, cy, t, n = 3, s = 1) => {
    let g = '';
    for (let i = 0; i < n; i++) {
      const ph = ((t * 0.6 + i / n) % 1);
      g += heart(cx + Math.sin(ph * 6 + i) * 30 + (i - 1) * 40, cy - ph * 160, s * (0.7 + 0.5 * ph), '#E0465E', 1 - ph);
    }
    return g;
  };
  const sparkle = (x, y, t, s = 1) => `<path transform="translate(${x} ${y}) scale(${s * (0.8 + 0.3 * Math.sin(t * 6))})" d="M0 -22 L6 -6 L22 0 L6 6 L0 22 L-6 6 L-22 0 L-6 -6Z" fill="${C.gold2}"/>`;
  const label = (x, y, txt, o = {}) => {
    const w = o.w || (txt.length * 25 + 60);
    return `<g transform="translate(${x} ${y})"><rect x="${-w / 2}" y="-34" width="${w}" height="64" rx="8" fill="#FFF8EC" stroke="#3a2a20" stroke-width="2.5"/><text x="0" y="10" font-family="Tajawal" font-weight="700" font-size="${o.fs || 32}" fill="#1B2433" text-anchor="middle">${txt}</text></g>`;
  };
  const room = (o = {}) => `<rect width="1080" height="1300" fill="${o.wall || C.wall}"/>
     <rect y="${o.floorY || 1080}" width="1080" height="${1300 - (o.floorY || 1080)}" fill="${o.floor || C.floor}"/>
     <rect y="${(o.floorY || 1080) - 14}" width="1080" height="14" fill="${C.wood2}"/>`;
  const lamp = (x, y, on = true) => `<g transform="translate(${x} ${y})">${on ? `<circle cx="0" cy="-30" r="160" fill="url(#warm)"/>` : ''}<path d="M-40 -60 h80 l-20 -50 h-40z" fill="#F6E1B6"/><path d="M0 -60 v60 M-24 0 h48" stroke="#5a3a24" stroke-width="7"/></g>`;
  const calendar = (x, y, n) => `<g transform="translate(${x} ${y})"><rect x="-70" y="-80" width="140" height="160" rx="6" fill="#FFF8EC" stroke="#3a2a20" stroke-width="3"/><rect x="-70" y="-80" width="140" height="40" rx="6" fill="#D85A6A"/><text x="0" y="50" text-anchor="middle" font-family="Tajawal" font-weight="700" font-size="74" fill="#1B2433">${AR(n)}</text></g>`;
  const desk = (x, y, w = 420) => `<g transform="translate(${x} ${y})"><rect x="${-w / 2}" y="0" width="${w}" height="26" fill="${C.wood}"/><rect x="${-w / 2 + 14}" y="26" width="${w - 28}" height="190" fill="${C.wood2}"/><path d="M${-w / 2 + 40} 70 h${w - 80}" stroke="#5e3a22" stroke-width="3"/></g>`;
  const laptop = (x, y) => `<g transform="translate(${x} ${y})"><path d="M-70 0 l14 -96 h112 l14 96z" fill="#4c5873"/><rect x="-86" y="0" width="172" height="10" rx="3" fill="#2f3850"/></g>`;
  const frame = (x, y, inner) => `<g transform="translate(${x} ${y})"><rect x="-58" y="-80" width="116" height="140" fill="#D9B07A" stroke="#7A5230" stroke-width="5"/><rect x="-46" y="-68" width="92" height="116" fill="#F7EDE0"/>${inner}</g>`;
  const windowNight = (x, y, w = 260, h = 300) => `<g transform="translate(${x} ${y})"><rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" fill="${C.night}" stroke="${C.wood2}" stroke-width="12"/><path d="M0 ${-h / 2} v${h} M${-w / 2} 0 h${w}" stroke="${C.wood2}" stroke-width="8"/><circle cx="${w / 4}" cy="${-h / 4}" r="22" fill="#F6E9C6"/></g>`;
  const sofa = (x, y) => `<g transform="translate(${x} ${y})"><rect x="-170" y="-150" width="340" height="110" rx="26" fill="#6F6AA8"/><rect x="-190" y="-60" width="380" height="70" rx="20" fill="#5E5996"/><rect x="-200" y="-110" width="50" height="120" rx="18" fill="#5E5996"/><rect x="150" y="-110" width="50" height="120" rx="18" fill="#5E5996"/></g>`;
  const mirror = (x, y, inner) => `<g transform="translate(${x} ${y})"><ellipse cx="0" cy="0" rx="120" ry="170" fill="#C9A24B"/><ellipse cx="0" cy="0" rx="104" ry="154" fill="#DCE6EE"/><clipPath id="mclip"><ellipse cx="0" cy="0" rx="104" ry="154"/></clipPath><g clip-path="url(#mclip)">${inner}</g></g>`;
  const thought = (x, y, inner, op = 1) => `<g opacity="${op}" transform="translate(${x} ${y})"><circle cx="-60" cy="96" r="10" fill="#fff"/><circle cx="-36" cy="70" r="16" fill="#fff"/><ellipse cx="0" cy="0" rx="110" ry="80" fill="#fff" stroke="#3a2a20" stroke-width="3"/>${inner}</g>`;
  const head = (x, y, o = {}) => o.girl
    ? `<g transform="translate(${x} ${y})"><path d="M-30 30 Q0 18 30 30 L40 80 H-40 Z" fill="${C.abaya}" stroke="${INK}" stroke-width="2.6"/><path d="M-36 0 A36 38 0 1 1 36 0 L42 44 Q0 52 -42 44 Z" fill="${C.abaya}" stroke="${INK}" stroke-width="2.6"/>${face(0, 2, 26, { mood: o.mood })}${headOutline(0, 2, 26)}</g>`
    : `<g transform="translate(${x} ${y})"><path d="M-30 30 Q0 18 30 30 L40 80 H-40 Z" fill="${C.thobe}" stroke="${INK}" stroke-width="2.6"/><path d="M-34 -10 Q-38 30 -46 50 H46 Q38 30 34 -10 Z" fill="#fff" stroke="${INK}" stroke-width="2.6"/><path d="M-34 -10 Q-38 30 -46 50 H46 Q38 30 34 -10 Z" fill="url(#chk)" opacity=".7"/>${face(0, 2, 26, { mood: o.mood })}${headOutline(0, 2, 26)}<path d="M-30 -4 Q0 -46 30 -4 Q0 -14 -30 -4Z" fill="#fff" stroke="${INK}" stroke-width="2.4"/><ellipse cx="0" cy="-22" rx="28" ry="6" fill="none" stroke="${C.agal}" stroke-width="5"/></g>`;
  const silhouette = (o = {}) => `<g fill="${o.col || '#6B3A26'}" opacity="${o.op ?? .55}"><circle cx="0" cy="-330" r="30"/><path d="M-18 -300 Q0 -308 18 -300 Q30 -200 ${o.hip ? 52 : 46} 0 H${o.hip ? -40 : -46} Q-30 -200 -18 -300Z"/>${o.hip ? '<path d="M18 -290 q40 40 4 80" stroke-width="14" fill="none" stroke="' + (o.col || '#6B3A26') + '"/>' : ''}<path d="M-26 -334 q26 -40 52 0 q4 70 -4 90 h-44 q-8 -20 -4 -90z"/></g>`;
  const doorLit = (x, y, op = 1) => `<g transform="translate(${x} ${y})"><path d="M-128 0 V-300 A128 128 0 0 1 128 -300 V0Z" fill="#3a2a20"/><path d="M-110 0 V-300 A110 110 0 0 1 110 -300 V0Z" fill="url(#doorGlow)"/>
     <g transform="translate(6 0) scale(1.1)">${silhouette({ op: .55 * op, hip: true })}</g><path d="M-110 0 L-220 180 H220 L110 0Z" fill="#FFE7B0" opacity=".28"/></g>`;
  const blackboard = (x, y, w = 560, h = 300) => `<g transform="translate(${x} ${y})"><rect x="${-w / 2 - 14}" y="${-h / 2 - 14}" width="${w + 28}" height="${h + 28}" fill="${C.wood}"/><rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" fill="#2F5243"/></g>`;
  const portrait = (x, y, mood = 'neutral') => `<g transform="translate(${x} ${y})"><rect x="-56" y="-70" width="112" height="140" fill="#FFF8EC" stroke="#3a2a20" stroke-width="3"/><circle cx="0" cy="-60" r="7" fill="#D85A6A"/>${head(0, 4, { girl: true, mood })}</g>`;
  const tagPill = (x, y, txt) => `<g transform="translate(${x} ${y})"><rect x="-70" y="-24" width="140" height="48" rx="8" fill="#FFF8EC" stroke="#3a2a20" stroke-width="2.5"/><text x="0" y="10" text-anchor="middle" font-family="Tajawal" font-weight="700" font-size="28" fill="#1B2433">${txt}</text></g>`;
  const counterTxt = (n) => n === 0 ? '٠ مرة' : n === 1 ? 'مرة' : n === 2 ? 'مرتين' : n <= 10 ? AR(n) + ' مرات' : AR(n) + ' مرة';
  const spotlight = (cx, top, w = 360) => `<path d="M${cx - 40} ${top} L${cx - w} 1100 L${cx + w} 1100 L${cx + 40} ${top} Z" fill="url(#spot)"/>`;

  const DEFS = `<defs>
    <pattern id="chk" width="14" height="14" patternUnits="userSpaceOnUse"><rect width="14" height="14" fill="none"/><path d="M0 0h7v7H0zM7 7h7v7H7z" fill="${C.shmaghR}" opacity=".55"/></pattern>
    <radialGradient id="warm"><stop offset="0" stop-color="#FFE3A6" stop-opacity=".7"/><stop offset="1" stop-color="#FFE3A6" stop-opacity="0"/></radialGradient>
    <linearGradient id="doorGlow" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE7B0"/><stop offset="1" stop-color="#F2B66B"/></linearGradient>
    <linearGradient id="spot" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF6DA" stop-opacity=".85"/><stop offset="1" stop-color="#FFF6DA" stop-opacity=".15"/></linearGradient>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1B2A4A"/><stop offset="1" stop-color="#3D3A63"/></linearGradient>
    <linearGradient id="sand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C9955E"/><stop offset="1" stop-color="#9B6A3E"/></linearGradient>
  </defs>`;

  // ---------- scenes ----------
  const S = {};
  // V1
  S.office = (p, t, o = {}) => `${room()}
    ${windowNight(250, 420, 300, 320)}${calendar(900, 330, o.day || 12)}
    ${man(330, 900, { sit: true, s: 1.05, mood: o.manMood || 'neutral', heartEyes: o.heartEyes, look: 1 })}
    ${lamp(150, 760)}${desk(330, 760, 460)}${laptop(250, 760)}
    ${frame(460, 700, woman(0, 46, { s: .2, mood: 'happy' }))}
    ${woman(800, 1110, { abaya: true, cup: true, glasses: true, mood: 'neutral', look: -1 })}
    ${o.hearts ? floatHearts(330, 400, t, 3, 1.4) : ''}`;
  S.officeDays = (p, t) => S.office(p, t, { day: p < .33 ? 12 : p < .66 ? 16 : 20, hearts: p > .3, heartEyes: p > .6, manMood: 'happy' });
  S.officeDays2 = (p, t) => S.office(p, t, { day: 20, hearts: true, heartEyes: true, manMood: 'happy' });
  S.mirror = (p, t) => `${room({ wall: '#EBD3C9', floor: '#B98A5E' })}
    ${mirror(260, 640, woman(10, 330, { s: .9, mood: 'happy', hair2: true }))}
    ${lamp(560, 760)}<rect x="500" y="760" width="120" height="320" fill="${C.wood2}"/>
    ${woman(420, 1110, { mood: 'happy', hair2: true, t })}
    ${sparkle(470, 640, t, 1.2)}${sparkle(330, 420, t + 1, .8)}
    ${sofa(850, 1080)}${man(850, 1040, { sit: true, s: .95, phone: true, mood: 'neutral', look: -1 })}`;
  const studentsRows = (opt = {}) => {
    let g = '';
    const rows = [{ y: 760, n: 7, s: .9 }, { y: 900, n: 6, s: 1 }, { y: 1060, n: 5, s: 1.12 }];
    rows.forEach((r, ri) => {
      const gap = 1080 / (r.n + 1);
      for (let i = 0; i < r.n; i++) {
        const girl = (i + ri) % 3 === 0;
        g += `<g transform="translate(${gap * (i + 1)} ${r.y}) scale(${r.s})">${head(0, 0, { girl, mood: opt.mood })}${opt.bubbles ? '' : ''}</g>`;
      }
      g += `<rect x="40" y="${r.y + 42 * r.s}" width="1000" height="${40 * r.s}" fill="${C.wood}"/>`;
    });
    return g;
  };
  S.lecture = (p, t) => `${room({ wall: '#E6D2B8', floorY: 1160 })}
    ${blackboard(540, 330, 600, 260)}${label(540, 540, '١٣٠ طالب وطالبة', { fs: 34 })}${studentsRows()}`;
  const fourGirls = (p, o = {}) => {
    const xs = [180, 420, 660, 900];
    let g = '';
    xs.forEach((x, i) => {
      const op = o.absent && i === 0 ? .25 : 1;
      g += `<g opacity="${op}">${woman(x, 1150, { abaya: true, s: .78, mood: 'neutral' })}</g>`;
      if (o.glow) g += `<circle cx="${x}" cy="${1150 - 300}" r="${70 + 6 * Math.sin(p * 20 + i)}" fill="none" stroke="#E53935" stroke-width="6"/>`;
      if (o.counts) {
        const target = [0, 5, 10, 15][i], n = Math.round(target * clamp(p * 1.4));
        g += tagPill(x, 610, counterTxt(n));
      }
    });
    return g;
  };
  S.lecture4 = (p, t) => `${room({ wall: '#E6D2B8', floorY: 1160 })}${blackboard(540, 330, 600, 260)}
    <rect x="0" y="760" width="1080" height="80" fill="${C.wood}"/>${fourGirls(p, { glow: true })}`;
  S.counters = (p, t) => `${room({ wall: '#E6D2B8', floorY: 1160 })}${blackboard(540, 330, 600, 260)}
    <rect x="0" y="760" width="1080" height="80" fill="${C.wood}"/>${fourGirls(p, { counts: true, absent: true })}`;
  S.board = (p, t) => {
    const xs = [240, 420, 660, 840];
    const ph = xs.map((x, i) => portrait(x, 330, i === 3 && p > .5 ? 'happy' : 'neutral') + tagPill(x, 450, counterTxt([0, 5, 10, 15][i]))).join('');
    return `${room({ wall: '#E6D2B8', floorY: 1160 })}${blackboard(540, 360, 820, 340)}${ph}
      ${p > .5 ? floatHearts(840, 250, t, 3, 1.1) : ''}
      <g transform="translate(0 120)">${studentsRows({ mood: p > .5 ? 'happy' : 'neutral' })}</g>`;
  };
  S.forgot = (p, t) => {
    const fade = 1 - clamp(p * 1.3);
    let g = `${room({ wall: '#E6D2B8', floorY: 1160 })}`;
    [[300, 900], [760, 900]].forEach(([x, y], i) => {
      g += man(x, y + 210, { s: .9, mood: 'neutral', red: i === 0 });
      g += thought(x + 40, y - 560, `<g opacity="${fade}">${head(0, 6, { girl: true })}</g><text x="${0}" y="${30}" font-family="Marhey" font-size="90" fill="#C9A24B" opacity="${1 - fade}" text-anchor="middle">؟</text>`);
    });
    return g;
  };
  // V2
  const corridor = (op = 1) => `${room({ wall: '#E3CDB4', floorY: 1120 })}${[260, 470, 680, 890].map(y => `<path d="M0 ${y} H1080" stroke="#C9B094" stroke-width="3" opacity=".7"/>`).join('')}<rect x="0" y="0" width="1080" height="1300" fill="#2b1f2e" opacity=".25"/>
    ${doorLit(820, 1120, op)}<circle cx="300" cy="380" r="200" fill="url(#warm)"/><path d="M300 200 v100" stroke="#5a3a24" stroke-width="5"/><path d="M270 300 h60 l-12 40 h-36z" fill="#F6E1B6"/>`;
  S.doorway = (p, t) => `${corridor()}${woman(260, 1150, { mood: 'sad', look: 1 })}${man(500, 1150, { mood: 'neutral', look: 1 })}
    <path d="M560 ${640} q120 -60 200 0" stroke="#E53935" stroke-width="10" fill="none" stroke-linecap="round" opacity="${ease(p * 2)}"/><path d="M748 628 l28 18 -32 10z" fill="#E53935" opacity="${ease(p * 2)}"/>`;
  S.closeup = (p, t) => `<g transform="translate(-260 -380) scale(1.5)">${corridor()}${woman(260, 1150, { mood: 'sad', look: 1 })}${man(500, 1150, { mood: 'neutral', look: 1 })}</g>`;
  const nightSky = () => `<rect width="1080" height="1300" fill="url(#sky)"/><circle cx="820" cy="250" r="60" fill="#F6E9C6"/>${[[120, 160], [300, 90], [520, 200], [960, 120], [700, 60], [200, 330]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="3" fill="#fff" opacity=".8"/>`).join('')}`;
  const mudHouse = (x, y, w, h) => `<g transform="translate(${x} ${y})"><rect x="0" y="${-h}" width="${w}" height="${h}" fill="#B98559"/><path d="M0 ${-h} h${w}" stroke="#9C6B43" stroke-width="10"/>${[0.25, 0.65].map(f => `<rect x="${w * f - 18}" y="${-h * 0.6}" width="36" height="50" rx="4" fill="#FFCF7A"/>`).join('')}<path d="M${w * .4} 0 v-80 h${w * .2} v80" fill="#6B4428"/></g>`;
  const palm = (x, y, s = 1) => `<g transform="translate(${x} ${y}) scale(${s})"><path d="M0 0 q10 -140 -6 -260" stroke="#6B4A2E" stroke-width="18" fill="none"/>${[-60, -20, 20, 60, 100, 140].map(a => `<path transform="translate(-6 -260) rotate(${a})" d="M0 0 q60 -20 110 10 q-60 0 -110 -10z" fill="#3E6B45"/>`).join('')}</g>`;
  S.oldtown = (p, t) => `${nightSky()}<rect y="1000" width="1080" height="300" fill="url(#sand)"/>
    ${mudHouse(40, 1010, 300, 280)}${mudHouse(380, 1010, 260, 220)}${mudHouse(700, 1010, 340, 300)}${palm(360, 1010, 1)}${palm(980, 1010, .8)}`;
  S.oldtown2 = (p, t) => `${S.oldtown(p, t)}${woman(450, 1180, { s: .9, mood: 'happy', abaya: true })}${man(610, 1180, { s: .9, mood: 'happy', hand: true })}${floatHearts(530, 760, t, 3, 1.2)}`;
  const tent = () => `<path d="M140 1040 L300 760 L540 700 L780 760 L940 1040 Z" fill="#2B2420"/><path d="M220 900 L860 900 M180 970 L900 970" stroke="#8C6A4A" stroke-width="8"/><path d="M470 1040 L540 860 L610 1040Z" fill="#14100E"/>`;
  const fire = (x, y, t) => `<g transform="translate(${x} ${y})"><circle r="120" fill="url(#warm)"/><path d="M-30 0 l60 0" stroke="#5a3a24" stroke-width="12"/><path d="M0 ${-60 - 8 * Math.sin(t * 9)} q30 30 18 56 h-36 q-12 -26 18 -56z" fill="#FFA63D"/><path d="M0 ${-34 - 5 * Math.sin(t * 11)} q16 16 10 32 h-20 q-6 -16 10 -32z" fill="#FFE07A"/></g>`;
  S.tent = (p, t) => `${nightSky()}<rect y="1000" width="1080" height="300" fill="url(#sand)"/>${tent()}${fire(540, 1180, t)}
    ${woman(170, 1200, { abaya: true, s: .75, mood: 'neutral' })}${woman(300, 1210, { abaya: true, s: .75, mood: 'happy' })}${woman(800, 1210, { abaya: true, s: .75, mood: 'neutral' })}
    ${man(930, 1200, { s: .82, mood: 'happy' })}`;
  S.kids = (p, t) => {
    const n = Math.round(30 * clamp(p * 1.3));
    let g = `${nightSky()}<rect y="1000" width="1080" height="300" fill="url(#sand)"/>${tent()}`;
    for (let i = 0; i < n; i++) { const r = Math.floor(i / 10), c = i % 10; g += kid(90 + c * 100, 1080 + r * 80, .62, (i % 3) === 1); }
    return g + label(540, 520, `${AR(n)} ولد`, { fs: 40, w: 230 });
  };
  S.mother = (p, t) => `${nightSky()}<rect y="1000" width="1080" height="300" fill="url(#sand)"/>${tent()}${fire(820, 1180, t)}
    ${woman(420, 1220, { abaya: true, baby: true, mood: 'happy' })}${label(540, 520, 'ولد واحد بالسنة', { fs: 36 })}`;
  S.kids2 = (p, t) => {
    const z = 1 - 0.35 * ease(p);
    let crowd = '';
    for (let i = 0; i < 60; i++) { const r = Math.floor(i / 12), c = i % 12; crowd += kid(40 + c * 92, 760 + r * 120, .7 + r * .08, (i % 2) === 0); }
    return `<rect width="1080" height="1300" fill="#E6D2B8"/><g transform="translate(${540 * (1 - z)} ${650 * (1 - z)}) scale(${z})">${crowd}</g>`;
  };
  const labRoom = () => `<rect width="1080" height="1300" fill="#2A2638"/><rect y="1040" width="1080" height="260" fill="#3A3448"/>
    ${spotlight(540, 140, 380)}<path d="M500 120 h80 l20 30 h-120z" fill="#555"/>
    <rect x="200" y="760" width="680" height="280" fill="#DCEBF2" opacity=".18" stroke="#BFD6E2" stroke-width="5"/><rect x="200" y="1030" width="680" height="16" fill="#9FB4C2"/>`;
  S.lab = (p, t) => `${labRoom()}${mouse(470, 1030, { lying: true })}${mouse(640, 1030, { col: '#F1E9EC', lying: true, flip: true })}
    <text x="430" y="${940 - 20 * Math.sin(t * 2)}" font-family="Tajawal" font-weight="700" font-size="50" fill="#fff" opacity=".7">z z</text>`;
  S.lab2 = (p, t) => {
    const k = ease(p * 2);
    return `${labRoom()}${mouse(460, 1030, { lying: p < .35 })}${mouse(760 - 60 * k, 1030 - 0, { col: '#F7C9D3', flip: true })}
      ${p > .4 ? floatHearts(560, 900, t, 3, 1) : ''}${p > .45 ? label(540, 640, 'تأثير كوليدج', { fs: 36 }) : ''}`;
  };
  S.couple = (p, t) => `${corridor(.8)}<g transform="translate(160 1150) scale(1.15)" opacity=".5">${silhouette({ col: '#2b1f2e', op: .35 })}</g><g transform="translate(700 1150) scale(1.2)">${silhouette({ col: '#2b1f2e', op: .3, hip: true })}</g>
    ${woman(330, 1150, { mood: 'happy', look: 1, armR: ease(p * 2) > .5 ? 'point' : 'down' })}${man(560, 1150, { mood: 'happy', look: -1, armL: 'point' })}`;
  const archWin = (x, y, w, h, glow, inner, op = 1) => `<g transform="translate(${x} ${y})"><path d="M${-w / 2 - 18} 0 V${-h + w / 2} A${w / 2 + 18} ${w / 2 + 18} 0 0 1 ${w / 2 + 18} ${-h + w / 2} V0Z" fill="#3a2a20"/><path d="M${-w / 2} 0 V${-h + w / 2} A${w / 2} ${w / 2} 0 0 1 ${w / 2} ${-h + w / 2} V0Z" fill="${glow}" opacity="${op}"/>${inner}<rect x="${-w / 2 - 30}" y="0" width="${w + 60}" height="22" fill="#4a3628"/></g>`;
  const facadeWall = () => `<rect width="1080" height="1300" fill="#4A3A52"/>${[200, 520, 840, 1160].map(y => `<path d="M0 ${y} H1080" stroke="#3E3046" stroke-width="4"/>`).join('')}`;
  S.couple2 = (p, t) => `${facadeWall()}<circle cx="300" cy="640" r="300" fill="#F5A3B5" opacity=".25"/><circle cx="780" cy="640" r="300" fill="url(#warm)"/>
    ${archWin(300, 900, 340, 640, '#F7B8C6', `<g transform="translate(0 0) scale(1.3)">${silhouette({ col: '#8A3A55', op: .6 })}</g>`)}${archWin(780, 900, 340, 640, 'url(#doorGlow)', `<g transform="translate(0 0) scale(1.3)">${silhouette({ op: .6, hip: true })}</g>`)}
    ${label(300, 1040, 'الحب', { fs: 36, w: 150 })}${label(780, 1040, 'الرغبة', { fs: 36, w: 170 })}`;
  S.oldCouple = (p, t) => `${facadeWall()}<circle cx="540" cy="620" r="380" fill="url(#warm)"/>${archWin(170, 800, 200, 420, '#2B2236', '')}${archWin(910, 800, 200, 420, '#F2C879', '<path d="M-100 -150 H100 M0 -420 V0" stroke="#3a2a20" stroke-width="10"/>', .9)}
    <g><rect x="300" y="300" width="480" height="560" fill="#3a2a20"/><rect x="318" y="318" width="444" height="524" fill="#F6D9B0"/><rect x="650" y="370" width="80" height="60" fill="#C9A24B" stroke="${INK}" stroke-width="3"/>
    <svg x="318" y="318" width="444" height="524" viewBox="318 318 444 524" overflow="hidden">${woman(470, 1440, { s: 1.5, mood: 'love', hairCol: '#CFCAC4', armR: 'hold', look: 1 })}${man(630, 1440, { s: 1.5, mood: 'happy', beard: '#D9D6D0', armL: 'hold', look: -1 })}</svg>
    <rect x="290" y="860" width="500" height="24" fill="#4a3628"/></g>${floatHearts(540, 380, t, 3, 1.1)}`;
  // V3
  const diningRoom = () => `${room({ wall: '#E9D3BC', floorY: 1110 })}<circle cx="300" cy="300" r="180" fill="url(#warm)"/><circle cx="780" cy="300" r="180" fill="url(#warm)"/>
    <path d="M300 150 v80 M780 150 v80" stroke="#5a3a24" stroke-width="5"/><path d="M270 230 h60 l-10 34 h-40z M750 230 h60 l-10 34 h-40z" fill="#F6E1B6"/>`;
  const table = (y = 960) => `<rect x="60" y="${y}" width="960" height="40" rx="8" fill="#F3E6DA"/><rect x="60" y="${y + 40}" width="960" height="70" fill="#EAD9C8"/><circle cx="300" cy="${y - 10}" r="40" fill="#E9A23B"/><circle cx="340" cy="${y - 16}" r="30" fill="#D9534F"/><ellipse cx="760" cy="${y}" rx="60" ry="12" fill="#fff"/>`;
  S.dinner = (p, t) => `${diningRoom()}
    ${woman(170, 1010, { sit: true, s: .85, mood: 'laugh', dress: '#7FB59A', dress2: '#6AA085' })}${woman(330, 1010, { sit: true, s: .85, mood: 'laugh', dress: '#E3B04B', dress2: '#CF9A35' })}
    ${table()}${woman(560, 1110, { mood: 'talk', gesture: true, t })}${sparkle(640, 640, t, 1.1)}${sparkle(480, 600, t + .7, .8)}
    ${man(880, 1010, { sit: true, s: .9, phone: true, mood: 'neutral', flip: true })}`;
  S.dinner2 = (p, t) => `<g transform="translate(-420 -360) scale(1.45)">${S.dinner(p, t)}</g>`;
  const crowd5 = (o = {}) => `${man(150, 1150, { s: .82, mood: 'neutral', point: o.point })}${man(330, 1150, { s: .82, mood: 'neutral', red: false, point: o.point })}${man(510, 1150, { s: .82, mood: 'neutral', point: o.point })}
    ${woman(720, 1150, { s: .85, mood: 'happy', dress: '#7FB59A', dress2: '#6AA085' })}${woman(920, 1150, { s: .85, mood: 'laugh', dress: '#E3B04B', dress2: '#CF9A35' })}`;
  S.lineup = (p, t) => `${room({ wall: '#E3CDB4', floorY: 1110 })}${label(540, 330, 'دراسة بكندا', { fs: 40, w: 300 })}${crowd5()}`;
  S.lineup2 = (p, t) => `${room({ wall: '#E3CDB4', floorY: 1110 })}${crowd5()}${label(700, 700, 'دمها خفيف', { fs: 28, w: 180 })}${label(930, 640, 'تضحك على مزحه', { fs: 28, w: 230 })}`;
  S.lineup3 = (p, t) => `${room({ wall: '#E3CDB4', floorY: 1110 })}${crowd5({ point: true })}${label(700, 700, 'دمها خفيف', { fs: 28, w: 180 })}${label(930, 640, 'تضحك على مزحه', { fs: 28, w: 230 })}
    <circle cx="920" cy="${765}" r="${80 + 5 * Math.sin(t * 6)}" fill="none" stroke="#E53935" stroke-width="7" opacity="${ease(p * 3)}"/>${p > .3 ? floatHearts(920, 600, t, 3, 1) : ''}`;
  const cafeRoom = (t) => `${room({ wall: '#E2C7A8', floorY: 1120 })}<circle cx="250" cy="300" r="170" fill="url(#warm)"/><circle cx="830" cy="300" r="170" fill="url(#warm)"/>
    <g transform="translate(540 330)"><circle r="70" fill="#FFF8EC" stroke="#3a2a20" stroke-width="5"/><path d="M0 0 L0 -50" stroke="#3a2a20" stroke-width="5" transform="rotate(${t * 30})"/><path d="M0 0 L36 0" stroke="#3a2a20" stroke-width="5" transform="rotate(${t * 3})"/></g>
    <path d="M900 1120 q-40 -200 40 -300 M960 1120 q30 -220 -20 -320" stroke="#4E8A55" stroke-width="16" fill="none"/>`;
  const cafeTable = () => `<ellipse cx="540" cy="930" rx="200" ry="34" fill="#F3E6DA"/><path d="M540 960 v150 M480 1110 h120" stroke="#3a2a20" stroke-width="14"/><circle cx="540" cy="860" r="90" fill="url(#warm)"/><rect x="528" y="860" width="24" height="60" fill="#FFF4E0"/><path d="M540 828 q12 16 0 30 q-12 -14 0 -30z" fill="#FFC970"/>`;
  S.cafe = (p, t) => `${cafeRoom(t)}${man(390, 1110, { sit: true, s: .95, mood: 'neutral', look: 1 })}${woman(700, 1110, { sit: true, s: .95, mood: 'neutral', flip: true, look: 1 })}${cafeTable()}${label(540, 520, '١٠ دقايق', { fs: 38, w: 210 })}`;
  S.cafe2 = (p, t) => `${cafeRoom(t)}${man(390, 1110, { sit: true, s: .95, mood: 'talk', gesture: true, t, look: 1 })}${woman(700, 1110, { sit: true, s: .95, mood: 'laugh', flip: true })}${cafeTable()}${floatHearts(700, 620, t, 3, 1)}`;
  S.cafe3 = (p, t) => `<g transform="translate(-300 -330) scale(1.5)">${S.cafe2(p, t)}</g>`;

  // =================== batch 2 helpers ===================
  const TXT = (x, y, t, fs = 34, col = '#1B2433', fam = 'Tajawal') => `<text x="${x}" y="${y}" font-family="${fam}" font-weight="700" font-size="${fs}" fill="${col}" text-anchor="middle" direction="rtl">${t}</text>`;
  const speech = (x, y, txt, o = {}) => { // speech bubble; tail points to (x+tx, y+ty)
    const w = o.w || txt.length * (o.fs || 34) * .55 + 70, h = o.h || 86, tx = o.tx ?? -40, ty = o.ty ?? 80, op = o.op ?? 1, sc = o.sc ?? 1;
    return `<g opacity="${op}" transform="translate(${x} ${y}) scale(${sc})"><path d="M${-w / 2 + 20} ${-h / 2} h${w - 40} q20 0 20 20 v${h - 40} q0 20 -20 20 h${-w / 2 + 40 + tx + 20} l${-10} ${ty - h / 2} l${-14} ${-(ty - h / 2)} h${-(w / 2 + tx) + 4} q-20 0 -20 -20 v${-(h - 40)} q0 -20 20 -20z" fill="#FFFDF7" stroke="${INK}" stroke-width="3.2" stroke-linejoin="round"/>${TXT(0, (o.fs || 34) * .36, txt, o.fs || 34)}</g>`;
  };
  const pop = (t, d = .35, at = 0) => { const k = clamp((t - at) / d); return k <= 0 ? 0 : 1 + Math.sin(k * Math.PI) * .25 * (1 - k) - (1 - ease(k)) * (1); };
  const popS = (t, at = 0) => { const k = clamp((t - at) / .4); return k <= 0 ? 0.001 : (k < .6 ? ease(k / .6) * 1.15 : 1.15 - .15 * ease((k - .6) / .4)); };
  const bigQ = (x, y, s = 1, col = '#E0465E') => `<g transform="translate(${x} ${y}) scale(${-s} ${s})"><text x="0" y="0" font-family="Marhey" font-weight="700" font-size="200" fill="${col}" stroke="${INK}" stroke-width="5" text-anchor="middle" paint-order="stroke">؟</text></g>`;
  const rose = (s = 1) => `<g transform="scale(${s})"><path d="M0 0 q-4 -40 4 -80" stroke="#3E7B4F" stroke-width="6" fill="none"/><path d="M2 -40 q18 -10 22 4 q-14 6 -22 -4z" fill="#4E9A5F" stroke="${INK}" stroke-width="2"/><circle cx="4" cy="-92" r="18" fill="#D8445E" stroke="${INK}" stroke-width="2.5"/><path d="M-6 -94 q10 -10 20 0 q-10 8 -20 0" stroke="#A3243C" stroke-width="2.5" fill="none"/></g>`;
  const phoneItem = (glow = 0) => `<g><rect x="-16" y="-50" width="32" height="54" rx="6" fill="#2A3550" stroke="${INK}" stroke-width="2.5"/><rect x="-12" y="-46" width="24" height="42" rx="3" fill="#8FB3E8"/>${glow ? `<circle cx="0" cy="-25" r="40" fill="#BFD8FF" opacity="${.35 * glow}"/>` : ''}</g>`;
  const gift = (x, y, s = 1, col = '#E0465E', rib = '#F6DE9C') => `<g transform="translate(${x} ${y}) scale(${s})"><rect x="-40" y="-60" width="80" height="60" rx="4" fill="${col}" stroke="${INK}" stroke-width="3"/><rect x="-46" y="-76" width="92" height="20" rx="4" fill="${col}" stroke="${INK}" stroke-width="3"/><path d="M0 -76 V0" stroke="${rib}" stroke-width="10"/><path d="M0 -76 q-26 -26 -30 -4 q4 8 30 4 q26 -26 30 -4 q-4 8 -30 4" fill="${rib}" stroke="${INK}" stroke-width="2.5"/></g>`;
  const plate = (x, y, s = 1) => `<g transform="translate(${x} ${y}) scale(${s})"><ellipse cx="0" cy="0" rx="56" ry="14" fill="#fff" stroke="${INK}" stroke-width="3"/><path d="M-36 -4 q36 -50 72 0z" fill="#E3A34B" stroke="${INK}" stroke-width="3"/><path d="M-10 -40 q-6 -14 4 -26 M10 -38 q-6 -14 4 -26" stroke="#fff" stroke-width="3" fill="none" opacity=".7"/></g>`;
  const meter = (x, y, v, lbl) => `<g transform="translate(${x} ${y})"><rect x="-130" y="-26" width="260" height="52" rx="26" fill="#FFF8EC" stroke="${INK}" stroke-width="3"/><rect x="-120" y="-16" width="${240 * clamp(v)}" height="32" rx="16" fill="${v < .35 ? '#E06A5E' : v < .7 ? '#E8B64B' : '#5FB27A'}"/>${heart(-160, -6, 1.2)}${lbl ? TXT(0, -44, lbl, 28, '#FFF8EC') : ''}</g>`;
  const pollBoard = (x, y, a, b, la, lb, title, hiB) => `<g transform="translate(${x} ${y})"><rect x="-300" y="-200" width="600" height="400" rx="16" fill="#FFF8EC" stroke="${INK}" stroke-width="4"/>${TXT(0, -140, title, 38)}
    <rect x="-200" y="${120 - 230 * a}" width="140" height="${230 * a}" fill="#D98A99" stroke="${INK}" stroke-width="3"/><rect x="60" y="${120 - 230 * b}" width="140" height="${230 * b}" fill="${hiB ? '#5E8FD1' : '#9FB6D8'}" stroke="${INK}" stroke-width="3"/>
    <path d="M-250 120 H250" stroke="${INK}" stroke-width="4"/>${TXT(-130, 170, la, 36)}${TXT(130, 170, lb, 36)}</g>`;
  const livingRoom = (t) => `${room({ wall: '#E9CFC0', floorY: 1120 })}${windowNight(800, 420, 280, 320)}${lamp(160, 1000)}${frame(420, 360, heart(0, -10, 1.4))}
    <rect x="0" y="1120" width="1080" height="16" fill="${C.wood2}"/><ellipse cx="540" cy="1215" rx="380" ry="40" fill="#C98F8F" opacity=".55"/>`;
  const studyRoom = () => `${room({ wall: '#DCD3C2', floorY: 1120 })}<rect x="0" y="1120" width="1080" height="16" fill="${C.wood2}"/>${spotlight(540, 40, 420)}`;
  const chair = (x, y, flip = false, col = '#7C5A8C') => `<g transform="translate(${x} ${y}) scale(${flip ? -1 : 1} 1)"><rect x="-60" y="-120" width="120" height="22" rx="8" fill="${col}" stroke="${INK}" stroke-width="3"/><rect x="40" y="-300" width="24" height="200" rx="8" fill="${col}" stroke="${INK}" stroke-width="3"/><path d="M-50 -98 V0 M50 -98 V0" stroke="${INK}" stroke-width="9"/></g>`;
  const candle = (x, y, t) => `<g transform="translate(${x} ${y})"><circle cx="0" cy="-90" r="120" fill="url(#warm)"/><rect x="-14" y="-70" width="28" height="70" fill="#F6EBD2" stroke="${INK}" stroke-width="3"/><path d="M0 ${-96 - 6 * Math.sin(t * 9)} q12 16 0 26 q-12 -10 0 -26z" fill="#FFC857" stroke="#E08A2E" stroke-width="2"/></g>`;
  const oldRoom = (t) => `<rect width="1080" height="1300" fill="#5A3E2E"/>${[0, 1, 2, 3, 4, 5].map(i => `<rect x="${i * 180}" y="0" width="180" height="1120" fill="${i % 2 ? '#62442F' : '#5A3E2E'}"/>`).join('')}
    <g>${[0, 1, 2].map(r => `<rect x="60" y="${180 + r * 150}" width="300" height="16" fill="#3E2A1E"/>` + [0, 1, 2, 3, 4, 5, 6].map(i => `<rect x="${70 + i * 40}" y="${100 + r * 150}" width="30" height="80" fill="${['#8C3B3B', '#3B5A8C', '#6B8C3B', '#8C7A3B'][(i + r) % 4]}" stroke="${INK}" stroke-width="2"/>`).join('')).join('')}</g>
    <rect x="0" y="1120" width="1080" height="180" fill="#3E2A1E"/><rect x="0" y="1120" width="1080" height="14" fill="#2C1E15"/>${windowNight(820, 380, 240, 300)}`;
  const oldBook = (x, y, s = 1, glow = 0, open = 0) => `<g transform="translate(${x} ${y}) scale(${s})">${glow ? `<circle r="${150}" fill="url(#warm)" opacity="${glow}"/>` : ''}
    ${open ? `<path d="M0 0 q-70 -26 -140 -10 v-90 q70 -16 140 10z" fill="#F3E6C8" stroke="${INK}" stroke-width="3"/><path d="M0 0 q70 -26 140 -10 v-90 q-70 -16 -140 10z" fill="#F3E6C8" stroke="${INK}" stroke-width="3"/><path d="M-110 -70 h80 M-110 -50 h70 M30 -70 h80 M30 -50 h70" stroke="#A89878" stroke-width="3"/>`
      : `<rect x="-80" y="-110" width="160" height="110" rx="6" fill="#7A2E2E" stroke="${INK}" stroke-width="3.5"/><rect x="-70" y="-100" width="140" height="90" rx="4" fill="none" stroke="#C9A24B" stroke-width="3"/><circle cx="0" cy="-55" r="18" fill="none" stroke="#C9A24B" stroke-width="3"/>`}</g>`;
  const brainArt = (x, y, t, s = 1) => `<g transform="translate(${x} ${y}) scale(${s * (1 + .02 * Math.sin(t * 4))})"><path d="M-150 0 q-40 -90 40 -140 q30 -70 110 -40 q80 -40 120 30 q90 20 60 110 q30 80 -50 110 q-30 60 -110 30 q-80 40 -120 -20 q-90 0 -50 -80z" fill="#F2A7B5" stroke="${INK}" stroke-width="5"/>
    <path d="M-100 -60 q40 30 0 70 M-20 -120 q-10 60 40 80 M80 -100 q-20 50 30 90 M-60 60 q50 -20 90 20 M60 40 q30 -30 70 0" stroke="#C9687D" stroke-width="5" fill="none" stroke-linecap="round"/></g>`;
  const darkStudio = () => `<rect width="1080" height="1300" fill="#2A2234"/><rect y="1100" width="1080" height="200" fill="#352B40"/>${spotlight(540, 0, 480)}`;
  const qCard = (x, y, n, s = 1, rot = 0, txt = '') => `<g transform="translate(${x} ${y}) rotate(${rot}) scale(${s})"><rect x="-90" y="-120" width="180" height="240" rx="14" fill="#FFF8EC" stroke="${INK}" stroke-width="4"/><rect x="-76" y="-106" width="152" height="212" rx="10" fill="none" stroke="#C97B84" stroke-width="3"/>${TXT(0, 30, n, 84, '#C97B84', 'Marhey')}${txt}</g>`;
  const bigPhone = (x, y, inner, s = 1) => `<g transform="translate(${x} ${y}) scale(${s})"><rect x="-190" y="-360" width="380" height="720" rx="46" fill="#1F2333" stroke="${INK}" stroke-width="5"/><rect x="-170" y="-330" width="340" height="650" rx="30" fill="#F4F1EC"/><rect x="-50" y="-348" width="100" height="14" rx="7" fill="#3A3F55"/>${inner}</g>`;
  const chatB = (x, y, txt, me, op = 1) => { const w = txt.length * 17 + 50; return `<g opacity="${op}" transform="translate(${x} ${y})"><rect x="${me ? 150 - w : -150}" y="-30" width="${w}" height="60" rx="22" fill="${me ? '#C97B84' : '#fff'}" stroke="${INK}" stroke-width="2.5"/>${TXT(me ? 150 - w / 2 : -150 + w / 2, 10, txt, 28, me ? '#fff' : '#1B2433')}</g>`; };
  const beatHeart = (x, y, t, rate, s = 1, col = '#E0465E') => { const b = 1 + .14 * Math.pow(Math.max(0, Math.sin(t * rate)), 6); return `<g transform="translate(${x} ${y}) scale(${s * b})"><path d="M0 40s-60-38-60-80a32 32 0 0 1 60-16 32 32 0 0 1 60 16c0 42-60 80-60 80z" fill="${col}" stroke="${INK}" stroke-width="4"/><path d="M-30 -40 q-10 6 -12 20" stroke="#fff" stroke-width="6" fill="none" opacity=".6" stroke-linecap="round"/></g>`; };
  const ecg = (x, y, w, t, rate, col) => { let d = `M${x} ${y}`; for (let i = 0; i <= w; i += 6) { const ph = ((i / w) * 4 + t * rate / 6) % 1; const v = ph > .45 && ph < .5 ? -60 : ph >= .5 && ph < .55 ? 40 : 0; d += ` L${x + i} ${y + v}`; } return `<path d="${d}" stroke="${col}" stroke-width="5" fill="none" stroke-linejoin="round"/>`; };
  const W2 = (x, y, o = {}) => woman(x, y, Object.assign({ abaya: false, dress: '#C97B84', dress2: '#B9636E' }, o));

  // =================== v4: who says "I love you" first ===================
  S.confess = (p, t) => `${livingRoom(t)}${W2(330, 1180, { look: 1, mood: 'think' })}${man(750, 1180, { look: -1, mood: 'neutral' })}
    <g transform="translate(540 620) scale(${popS(t, .2)})">${bigQ(0, 70, .9)}</g>${speech(330, 560, 'أحبك؟', { op: ease((t - .6) / .3), tx: -30 })}${speech(750, 520, 'أحبك؟', { op: ease((t - 1.1) / .3), tx: 10 })}`;
  S.girlPhone = (p, t) => `${livingRoom(t)}${sofa(540, 1130)}${woman(500, 1110, { sit: true, dress: '#C97B84', dress2: '#B9636E', mood: 'love', armR: 'front', armL: 'front', item: phoneItem(1) })}
    ${floatHearts(520, 640, t, 4, 1.3)}${thought(760, 420, `<g transform="scale(${popS(t, .3)})">${heart(0, 10, 2.4)}</g>`)}`;
  S.survey = (p, t) => `${studyRoom()}${pollBoard(540, 420, .8 * ease(t / 1.2), .3 * ease(t / 1.2), 'هي', 'هو', 'توقّعات الناس')}
    ${man(170, 1180, { s: .82, mood: 'happy', armR: 'point' })}${W2(340, 1180, { s: .82, mood: 'happy' })}${man(740, 1180, { s: .82, mood: 'think', flip: true })}${W2(910, 1180, { s: .82, mood: 'happy', flip: true, armR: 'point' })}
    ${speech(250, 700, 'البنت!', { op: ease((t - .8) / .3), fs: 30 })}${speech(830, 690, 'أكيد هي', { op: ease((t - 1.3) / .3), fs: 30, tx: 20 })}`;
  S.couples = (p, t) => { let g = studyRoom(); [[180, 0], [540, 1], [900, 2]].forEach(([x, i]) => { g += W2(x - 70, 1180, { s: .78, look: 1, mood: i === 1 ? 'happy' : 'neutral', dress: ['#7FB59A', '#C97B84', '#E3B04B'][i], dress2: ['#6AA085', '#B9636E', '#CF9A35'][i] }) + man(x + 70, 1180, { s: .78, look: -1, mood: 'neutral' }); });
    return g + `<g transform="translate(540 330)">${label(0, 0, 'مين قال «أحبك» أول؟', { fs: 40, w: 520 })}</g>`; };
  S.reveal = (p, t) => { let g = `${studyRoom()}${pollBoard(540, 420, .3, .3 + .5 * ease((t - .3) / 1), 'هي', 'هو', 'الواقع', true)}`;
    [[180, 0], [540, 1], [900, 2]].forEach(([x, i]) => { g += W2(x - 70, 1180, { s: .78, look: 1, mood: 'shock', dress: ['#7FB59A', '#C97B84', '#E3B04B'][i], dress2: ['#6AA085', '#B9636E', '#CF9A35'][i] }) + man(x + 70, 1180, { s: .78, mood: 'happy', armR: t > .5 + i * .2 ? 'wave' : 'down' }); });
    return g + sparkle(670, 300, t, 1.3); };
  S.fastHeart = (p, t) => `<rect width="1080" height="1300" fill="#F3DCD9"/><rect y="1120" width="1080" height="180" fill="#E2BDB8"/>
    ${man(300, 1180, { mood: 'love' })}${W2(780, 1180, { mood: 'neutral', look: -1 })}${beatHeart(300, 420, t, 14, 1.2)}${beatHeart(780, 440, t, 5, .8, '#F08EA0')}
    ${ecg(150, 620, 300, t, 14, '#E0465E')}${ecg(630, 620, 300, t, 5, '#C97B84')}${label(300, 230, 'أسرع', { fs: 34, w: 160 })}`;
  S.whyQ = (p, t) => `${livingRoom(t)}${W2(540, 1180, { mood: 'think', armR: 'hair' })}${bigQ(300, 560, .55)}${bigQ(800, 500, .7)}${bigQ(760, 760, .4, '#C97B84')}`;
  S.sureGirl = (p, t) => `${livingRoom(t)}${W2(330, 1180, { mood: 'think', look: 1, armR: 'point' })}${man(760, 1180, { mood: 'neutral', look: -1 })}
    ${thought(370, 420, `${TXT(-40, -10, 'جاد؟', 40)}<text x="40" y="0" font-size="56" fill="#5FB27A">✓</text>${TXT(0, 50, 'ثابت؟', 34)}`)}`;
  S.stepMan = (p, t) => { const k = ease(p * 1.6); return `${livingRoom(t)}${W2(820, 1180, { mood: k > .9 ? 'love' : 'neutral', look: -1, blush: true })}
    ${man(260 + 360 * k, 1180, { walk: k < .95, mood: 'happy', armR: 'hold', item: rose(1.2) })}${k > .9 ? speech(640, 560, 'أحبك', { fs: 44, tx: -20 }) + floatHearts(720, 640, t, 3, 1.2) : ''}`; };
  S.waitGirl = (p, t) => `${livingRoom(t)}${W2(760, 1180, { mood: 'happy', look: -1, armR: 'front', armL: 'front', item: phoneItem(.6) })}
    ${man(300, 1180, { mood: 'love', armR: 'hold', item: rose(1.2) })}${speech(320, 560, 'أحبك', { op: ease((t - .5) / .3), fs: 44 })}${floatHearts(540, 700, t, 4, 1.2)}`;

  // =================== v5: Ben Franklin effect ===================
  const homeRoom = (t) => `${room({ wall: '#E4D3BE', floorY: 1120 })}<rect x="0" y="1120" width="1080" height="16" fill="${C.wood2}"/>${windowNight(820, 400, 240, 280)}${lamp(1000, 1000)}`;
  S.giveAll = (p, t) => { const n = Math.min(4, Math.floor(t * 2.2)); let st = ''; for (let i = 0; i < n; i++) st += gift(560, 1120 - i * 66, .8, ['#E0465E', '#5E8FD1', '#E3B04B', '#7FB59A'][i]);
    return `${homeRoom(t)}${sofa(330, 1130)}${man(330, 1110, { sit: true, phone: true, mood: 'neutral' })}${st}${W2(760, 1180, { mood: 'happy', look: -1, armR: 'front', armL: 'front', item: plate(0, 0, .9) })}`; };
  S.giveAll2 = (p, t) => { let st = ''; for (let i = 0; i < 6; i++) st += gift(170 + (i % 3) * 90, 1110 - Math.floor(i / 3) * 70, .7, ['#E0465E', '#5E8FD1', '#E3B04B', '#7FB59A', '#C97B84', '#9F86C0'][i]);
    return `${homeRoom(t)}${sofa(540, 1130)}${man(540, 1110, { sit: true, phone: true, mood: 'neutral' })}${st}${W2(860, 1180, { mood: 'worry', look: -1 })}${meter(540, 420, .5 - .3 * ease(p * 1.5), 'تعلّقه')}`; };
  S.oldBook = (p, t) => `${oldRoom(t)}<rect x="300" y="900" width="480" height="40" fill="#6B4A32" stroke="${INK}" stroke-width="3"/><path d="M340 940 V1120 M740 940 V1120" stroke="#4A3222" stroke-width="18"/>
    ${candle(700, 900, t)}${oldBook(480, 900, 1.2, .9, 1)}<g transform="translate(540 640) scale(${popS(t, .3)})">${label(0, 0, '٣٠٠ سنة', { fs: 46, w: 280 })}</g>`;
  S.rivals = (p, t) => `${oldRoom(t)}${man(330, 1180, { coat: '#3D5A80', mood: 'neutral', look: 1 })}${man(760, 1180, { coat: '#7A3B3B', hair: '#8A8580', mood: 'angry', look: -1, flip: true })}
    <path d="M520 560 l40 -60 l-10 50 l40 -10 l-50 70 l10 -50z" fill="#F6DE9C" stroke="${INK}" stroke-width="3" opacity="${.5 + .5 * Math.abs(Math.sin(t * 8))}"/>${label(330, 330, 'فرانكلين', { fs: 32, w: 190 })}${label(760, 330, 'الخصم', { fs: 32, w: 150 })}`;
  S.borrow = (p, t) => { const k = ease((t - .4) / 1.2); return `${oldRoom(t)}${man(330, 1180, { coat: '#3D5A80', mood: 'happy', look: 1, armR: 'point' })}${man(760, 1180, { coat: '#7A3B3B', hair: '#8A8580', mood: k > .5 ? 'think' : 'angry', look: -1, flip: true, armR: 'hold' })}
    ${oldBook(720 - 240 * k, 840 - 60 * Math.sin(k * Math.PI), .7, .8)}${speech(330, 560, 'تسلّفني كتابك؟', { op: ease(t / .3), fs: 30 })}`; };
  S.friends = (p, t) => `${oldRoom(t)}${candle(940, 1120, t)}${man(420, 1180, { coat: '#3D5A80', mood: 'laugh', armR: 'hold' })}${man(660, 1180, { coat: '#7A3B3B', hair: '#8A8580', mood: 'laugh', flip: true, armR: 'hold' })}
    ${sparkle(540, 520, t, 1.3)}${sparkle(380, 600, t + .5, .9)}${sparkle(700, 580, t + .9, 1)}${label(540, 330, 'صاروا أصحاب', { fs: 38, w: 280 })}`;
  S.lab69 = (p, t) => { const k = ease((t - .5) / 1); return `${labRoom()}<rect x="200" y="960" width="680" height="30" fill="#9FB4C2" stroke="${INK}" stroke-width="3"/><path d="M240 990 V1100 M840 990 V1100" stroke="#6B7C88" stroke-width="14"/>
    ${man(330, 1180, { mood: 'talk', look: 1, glasses: true, armR: 'front' })}${W2(760, 1180, { mood: k > .7 ? 'happy' : 'neutral', look: -1, flip: true, armR: 'hold' })}
    <g transform="translate(${700 - 280 * k} 900)"><rect x="-40" y="-24" width="80" height="48" rx="4" fill="#9CCB8A" stroke="${INK}" stroke-width="3"/>${TXT(0, 12, '$', 32, '#2E5E2A')}</g>
    ${label(540, 300, '١٩٦٩', { fs: 48, w: 220 })}${k > .8 ? floatHearts(760, 640, t, 3, 1) : ''}`; };
  S.brain = (p, t) => `<rect width="1080" height="1300" fill="#2E2440"/>${spotlight(540, 0, 460)}${brainArt(540, 640, t, 1.6)}
    ${speech(540, 280, 'تعبت عشانه = يستاهل', { fs: 38, op: ease((t - .4) / .3), tx: 0, ty: 90 })}`;
  S.askHim = (p, t) => { const k = ease(p * 1.5); return `${homeRoom(t)}${sofa(760, 1130)}${W2(760, 1110, { sit: true, mood: 'happy', look: -1, flip: true })}
    ${man(380, 1180, { walk: true, mood: 'happy', look: 1, armR: 'front', armL: 'front', item: gift(0, 0, .9, '#5E8FD1') })}${meter(540, 380, .3 + .6 * k, 'تعلّقه')}${k > .7 ? floatHearts(380, 600, t, 3, 1) : ''}`; };

  // =================== v6: the 36 questions ===================
  S.q36 = (p, t) => { let g = `<rect width="1080" height="1300" fill="#2A2234"/>${spotlight(540, 0, 480)}`; for (let i = 0; i < 6; i++) g += qCard(240 + i * 120, 760 + Math.abs(i - 2.5) * 30, '؟', .8, (i - 2.5) * 9);
    return g + `<g transform="translate(540 700) scale(${popS(t, .2) * 1.4})">${qCard(0, 0, '٣٦', 1)}</g>${floatHearts(540, 420, t, 3, 1.3)}`; };
  const twoChairs = (t, o = {}) => `${darkStudio()}${chair(330, 1180, false)}${chair(750, 1180, true)}${man(330, 1170, Object.assign({ sit: true, look: 1 }, o.m || {}))}${W2(750, 1170, Object.assign({ sit: true, flip: true, look: 1 }, o.w || {}))}`;
  S.strangers = (p, t) => `${darkStudio()}${man(260, 1180, { mood: 'neutral', look: 1 })}${W2(820, 1180, { mood: 'worry', look: -1 })}${label(540, 330, 'آرثر آرون', { fs: 40, w: 260 })}
    ${speech(540, 560, '؟', { fs: 60, w: 110, h: 110, op: ease((t - .5) / .3), tx: 0 })}`;
  S.faceToFace = (p, t) => { let cards = ''; for (let i = 0; i < 4; i++) cards += qCard(450 + i * 60, 980 - i * 6, AR(i + 1), .45, (i - 1.5) * 6); return `${twoChairs(t, { m: { mood: 'neutral' }, w: { mood: 'neutral' } })}<rect x="420" y="1020" width="240" height="20" fill="#6B4A32"/><path d="M450 1040 V1180 M630 1040 V1180" stroke="#4A3222" stroke-width="12"/>${cards}`; };
  S.qEasy = (p, t) => `${twoChairs(t, { m: { mood: 'happy', talk: true }, w: { mood: 'happy' } })}${speech(540, 400, 'لو تقدر تعزم أي أحد على العشا… مين؟', { fs: 30, w: 620, h: 100, tx: -180 })}${qCard(540, 760, '١', .55)}`;
  S.qDeep = (p, t) => `${twoChairs(t, { m: { mood: 'sad' }, w: { mood: 'worry', talk: true } })}${speech(560, 400, 'وش الشي اللي ندمان إنك ما قلته لأحد؟', { fs: 30, w: 640, h: 100, tx: 180 })}${qCard(540, 760, '٣٦', .55)}`;
  S.closer = (p, t) => { const k = ease(p * 1.3); return `${darkStudio()}<circle cx="540" cy="760" r="${300 * k}" fill="url(#warm)"/>${chair(330 + 80 * k, 1180, false)}${chair(750 - 80 * k, 1180, true)}
    ${man(330 + 80 * k, 1170, { sit: true, mood: 'happy', look: 1 })}${W2(750 - 80 * k, 1170, { sit: true, flip: true, look: 1, mood: 'happy' })}${label(540, 300, `${AR(Math.round(45 * clamp(p * 1.4)))} دقيقة`, { fs: 40, w: 240 })}`; };
  S.closer2 = (p, t) => `${darkStudio()}<circle cx="540" cy="760" r="320" fill="url(#warm)"/>${chair(410, 1180, false)}${chair(670, 1180, true)}${man(410, 1170, { sit: true, mood: 'love', look: 1 })}${W2(670, 1170, { sit: true, flip: true, look: 1, mood: 'love' })}${floatHearts(540, 640, t, 4, 1.3)}`;
  S.openHeart = (p, t) => { const k = ease(p * 1.4); return `<rect width="1080" height="1300" fill="#F3DCD9"/><rect y="1120" width="1080" height="180" fill="#E2BDB8"/>${man(300, 1180, { mood: 'happy', look: 1 })}${W2(780, 1180, { mood: 'happy', look: -1 })}
    ${beatHeart(380, 520, t, 6, .9)}${beatHeart(700, 520, t, 6, .9, '#F08EA0')}<path d="M440 520 Q540 ${520 - 120 * k} 640 520" stroke="#E0465E" stroke-width="8" fill="none" stroke-dasharray="${400 * k} 400"/>${k > .9 ? sparkle(540, 400, t, 1.4) : ''}`; };
  S.smallTalk = (p, t) => `<rect width="1080" height="1300" fill="#E9DCCF"/>${bigPhone(540, 720, `${chatB(0, -220, 'شلونك؟', false, ease(t / .3))}${chatB(0, -130, 'تمام، وانت؟', true, ease((t - .5) / .3))}${chatB(0, -40, 'وش سويت اليوم؟', false, ease((t - 1) / .3))}${chatB(0, 50, 'ولا شي', true, ease((t - 1.5) / .3))}${chatB(0, 140, 'تمام 👍', false, ease((t - 2) / .3))}`, 1.05)}
    ${TXT(880, 340, 'Zz', 60, '#7a8394')}`;
  S.comment = (p, t) => `<rect width="1080" height="1300" fill="#E9DCCF"/>${bigPhone(540, 720, `${TXT(0, -260, 'التعليقات', 34)}${[0, 1, 2, 3].map(i => `<g opacity="${ease((t - .3 * i) / .3)}" transform="translate(0 ${-170 + i * 110})"><circle cx="110" cy="0" r="30" fill="${['#C97B84', '#7FB59A', '#E3B04B', '#9F86C0'][i]}" stroke="${INK}" stroke-width="2.5"/>${TXT(-10, 12, '٣٦ ❤️', 40)}</g>`).join('')}`, 1.05)}${floatHearts(860, 600, t, 4, 1.2)}`;


  // ---------- unified lecture hall (one room, camera moves inside it) ----------
  S.hall = (p, t, state = 'rows') => {
    let g = `${room({ wall: '#E6D2B8', floorY: 1180 })}${blackboard(540, 300, 600, 250)}${label(540, 500, '١٣٠ طالب وطالبة', { fs: 34 })}
      ${[150, 930].map(x => `<rect x="${x - 50}" y="180" width="100" height="250" rx="50" fill="#2B3A55"/>`).join('')}`;
    const rows = [{ y: 700, n: 7, s: .85 }, { y: 840, n: 6, s: .95 }];
    rows.forEach((r, ri) => { const gap = 1080 / (r.n + 1); for (let i = 0; i < r.n; i++) g += `<g transform="translate(${gap * (i + 1)} ${r.y}) scale(${r.s})">${head(0, 0, { girl: (i + ri) % 3 === 0 })}</g>`; g += `<rect x="40" y="${r.y + 38 * r.s}" width="1000" height="${40 * r.s}" fill="${C.wood}"/>`; });
    const fy = 1010, xs = state === 'rows' ? [180, 360, 540, 720, 900] : [180, 420, 660, 900];
    xs.forEach((x, i) => {
      const girl = state !== 'rows' || i % 2 === 0, op = state === 'counts' && i === 0 ? .2 : 1;
      g += `<g opacity="${op}" transform="translate(${x} ${fy}) scale(1.15)">${head(0, 0, { girl })}</g>`;
      if (state === 'four') g += `<circle cx="${x}" cy="${fy}" r="${62 + 5 * Math.sin(t * 6 + i)}" fill="none" stroke="#E53935" stroke-width="6" opacity="${ease(t / 0.5)}"/>`;
      if (state === 'counts') { const n = Math.round([0, 5, 10, 15][i] * clamp(p * 1.4)); g += tagPill(x, fy - 110, counterTxt(n)); }
    });
    return g + `<rect x="40" y="${fy + 44}" width="1000" height="56" fill="${C.wood}"/><rect x="60" y="${fy + 100}" width="960" height="90" fill="${C.wood2}"/>`;
  };

  // ---------- the world between rooms ----------
  const world = {
    shell: (w = 1080, h = 1300) => `<rect x="-46" y="-120" width="${w + 92}" height="${h + 166}" fill="#3A2A3E"/>
      <rect x="-70" y="-150" width="${w + 140}" height="44" fill="#2A1E2E"/>
      ${Array.from({ length: Math.floor((w + 92) / 60) }, (_, i) => `<rect x="${-46 + i * 60}" y="-106" width="56" height="20" fill="#33253A"/>`).join('')}
      <rect x="-6" y="-6" width="${w + 12}" height="${h + 12}" fill="#1A1220"/>`,
    lamp: (x, y) => `<g transform="translate(${x} ${y})"><circle cx="0" cy="-560" r="150" fill="url(#warm)" opacity=".6"/><rect x="-8" y="-540" width="16" height="540" fill="#1A1220"/><rect x="-26" y="-600" width="52" height="64" rx="8" fill="#FFE3A6"/><rect x="-34" y="-610" width="68" height="16" fill="#1A1220"/></g>`,
    ground: (x0, x1, y) => `<rect x="${x0}" y="${y}" width="${x1 - x0}" height="900" fill="#1E1626"/><rect x="${x0}" y="${y}" width="${x1 - x0}" height="16" fill="#2E2236"/>`,
    sky: (x0, x1) => `<rect x="${x0}" y="-2000" width="${x1 - x0}" height="5200" fill="#140F1C"/>`
  };
  window.LKW = world;

  window.LK = { S, DEFS, C, ease, clamp, AR, INK, man, woman, W2, label, heart, floatHearts, sparkle, thought, speech, bigQ, beatHeart, ecg, livingRoom, studyRoom, darkStudio, homeRoom, room, sofa, lamp, windowNight, frame, chair, TXT, meter, phoneItem, rose, gift, doorLit, spotlight, brainArt, bigPhone, chatB, qCard, candle, plate, pollBoard, silhouette, oldBook, archWin };
})();
