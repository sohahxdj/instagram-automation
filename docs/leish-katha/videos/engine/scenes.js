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
    const m = o.mood || 'neutral', look = o.look || 0;
    const ex = r * 0.36, ey = cy - r * 0.05, lx = look * r * 0.12;
    let eyes;
    if (o.heartEyes) {
      const h = (x) => `<path transform="translate(${x} ${ey}) scale(${r / 60})" d="M0 9s-11-7-11-15a6 6 0 0 1 11-3 6 6 0 0 1 11 3c0 8-11 15-11 15z" fill="#E0465E"/>`;
      eyes = h(cx - ex + lx) + h(cx + ex + lx);
    } else if (m === 'happy' || m === 'laugh') {
      eyes = `<path d="M${cx - ex - 7 + lx} ${ey + 2} q7 -8 14 0 M${cx + ex - 7 + lx} ${ey + 2} q7 -8 14 0" stroke="${C.eye}" stroke-width="4" fill="none" stroke-linecap="round"/>`;
    } else if (m === 'closed') {
      eyes = `<path d="M${cx - ex - 7} ${ey} h14 M${cx + ex - 7} ${ey} h14" stroke="${C.eye}" stroke-width="4" stroke-linecap="round"/>`;
    } else {
      eyes = `<ellipse cx="${cx - ex + lx}" cy="${ey}" rx="${r * .07}" ry="${r * .1}" fill="${C.eye}"/><ellipse cx="${cx + ex + lx}" cy="${ey}" rx="${r * .07}" ry="${r * .1}" fill="${C.eye}"/>`;
    }
    let mouth;
    const my = cy + r * 0.42;
    if (m === 'happy') mouth = `<path d="M${cx - r * .2} ${my - 4} q${r * .2} ${r * .2} ${r * .4} 0" stroke="#9C4A3E" stroke-width="4" fill="none" stroke-linecap="round"/>`;
    else if (m === 'laugh') mouth = `<path d="M${cx - r * .24} ${my - 6} q${r * .24} ${r * .34} ${r * .48} 0 z" fill="#9C3A3A"/>`;
    else if (m === 'sad') mouth = `<path d="M${cx - r * .16} ${my + 4} q${r * .16} ${-r * .14} ${r * .32} 0" stroke="#9C4A3E" stroke-width="4" fill="none" stroke-linecap="round"/>`;
    else if (m === 'talk') mouth = `<ellipse cx="${cx}" cy="${my}" rx="${r * .1}" ry="${r * .08 + Math.abs(Math.sin((o.t || 0) * 12)) * r * .06}" fill="#9C3A3A"/>`;
    else mouth = `<path d="M${cx - r * .1} ${my} h${r * .2}" stroke="#9C4A3E" stroke-width="4" stroke-linecap="round"/>`;
    const glasses = o.glasses ? `<g fill="none" stroke="#3a2a20" stroke-width="3.5"><circle cx="${cx - ex}" cy="${ey}" r="${r * .2}"/><circle cx="${cx + ex}" cy="${ey}" r="${r * .2}"/><path d="M${cx - ex + r * .2} ${ey} h${2 * ex - r * .4}"/></g>` : '';
    return `<circle cx="${cx}" cy="${cy}" r="${r}" fill="${C.skin}"/>
      <circle cx="${cx - r * .55}" cy="${cy + r * .22}" r="${r * .17}" fill="${C.cheek}" opacity=".55"/><circle cx="${cx + r * .55}" cy="${cy + r * .22}" r="${r * .17}" fill="${C.cheek}" opacity=".55"/>
      ${eyes}${mouth}${glasses}`;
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
    const L = (k, side) => arm(k, side, side * 36, sh + 12, C.thobe, o.t || 0);
    if (o.phone) { const a = L('front', 1), b = L('front', -1); A = b.svg + a.svg; ph = `<rect x="${(a.hx + b.hx) / 2 - 14}" y="${a.hy - 44}" width="28" height="46" rx="5" fill="#2A3550" stroke="${INK}" stroke-width="2.5"/><rect x="${(a.hx + b.hx) / 2 - 10}" y="${a.hy - 40}" width="20" height="34" rx="3" fill="#8FB3E8"/>`; }
    else if (o.gesture) A = L('down', -1).svg + L('wave', 1).svg;
    else if (o.point) A = L('down', -1).svg + L('point', 1).svg;
    else if (o.hand) A = L('down', -1).svg + L('hold', 1).svg;
    else A = L('down', -1).svg + L('down', 1).svg;
    // shmagh drape + face + top fold + agal
    const hd = `<path d="M${-r - 10} ${hy - 8} Q${-r - 16} ${hy + 60} ${-r - 26} ${hy + 92} L${r + 26} ${hy + 92} Q${r + 16} ${hy + 60} ${r + 10} ${hy - 8} Z" fill="${C.shmagh}" stroke="${INK}" stroke-width="${IW}" stroke-linejoin="round"/>
      ${red ? `<path d="M${-r - 10} ${hy - 8} Q${-r - 16} ${hy + 60} ${-r - 26} ${hy + 92} L${r + 26} ${hy + 92} Q${r + 16} ${hy + 60} ${r + 10} ${hy - 8} Z" fill="url(#chk)" opacity=".8"/>` : ''}
      ${face(0, hy + 6, r, o)}${headOutline(0, hy + 6, r)}
      <path d="M${-r - 8} ${hy + 2} Q0 ${hy - r - 40} ${r + 8} ${hy + 2} Q0 ${hy - 14} ${-r - 8} ${hy + 2} Z" fill="${C.shmagh}" stroke="${INK}" stroke-width="${IW}" stroke-linejoin="round"/>
      ${red ? `<path d="M${-r - 8} ${hy + 2} Q0 ${hy - r - 40} ${r + 8} ${hy + 2} Q0 ${hy - 14} ${-r - 8} ${hy + 2} Z" fill="url(#chk)" opacity=".8"/>` : ''}
      <ellipse cx="0" cy="${hy - 22}" rx="${r + 2}" ry="8" fill="none" stroke="${C.agal}" stroke-width="6.5"/>
      <ellipse cx="0" cy="${hy - 30}" rx="${r - 4}" ry="7" fill="none" stroke="${C.agal}" stroke-width="5"/>`;
    const sway = sit ? 0 : Math.sin((o.t || 0) * 1.6 + x * .01) * 1.2;
    return `<g transform="translate(${x} ${y}) scale(${(o.flip ? -1 : 1) * s} ${s}) rotate(${sway})">${body}${o.phone ? '' : A}${hd}${o.phone ? A + ph : ''}</g>`;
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
    const L = (k, side) => arm(k, side, side * 31, sh + 12, dress, o.t || 0, 13);
    let A = '', extra = '';
    if (o.cup) { const a = L('front', 1); A = L('down', -1).svg + a.svg; extra = `<rect x="${a.hx - 12}" y="${a.hy - 30}" width="24" height="30" rx="4" fill="#F6E1D3" stroke="${INK}" stroke-width="2.5"/><path d="M${a.hx - 6} ${a.hy - 40} q4 -8 0 -14" stroke="#fff" stroke-width="3" fill="none" opacity=".7"/>`; }
    else if (o.gesture) A = arm('wave', -1, -31, sh + 12, dress, (o.t || 0) + 1, 13).svg + L('wave', 1).svg;
    else if (o.hair2) A = L('down', -1).svg + L('hair', 1).svg;
    else if (o.baby) { A = L('front', -1).svg + L('front', 1).svg; extra = `<ellipse cx="0" cy="${sh + 100}" rx="40" ry="22" fill="#F4E6D6" stroke="${INK}" stroke-width="2.5"/><circle cx="-26" cy="${sh + 92}" r="16" fill="${C.skin}" stroke="${INK}" stroke-width="2.5"/>`; }
    else A = L('down', -1).svg + L('down', 1).svg;
    let hd;
    if (out) hd = `<path d="M${-r - 12} ${hy + 4} A${r + 12} ${r + 14} 0 1 1 ${r + 12} ${hy + 4} L${r + 22} ${hy + 76} Q0 ${hy + 90} ${-r - 22} ${hy + 76} Z" fill="${C.abaya}" stroke="${INK}" stroke-width="${IW}" stroke-linejoin="round"/>
        ${face(0, hy + 8, r - 3, o)}${headOutline(0, hy + 8, r - 3)}
        <path d="M${-r + 1} ${hy - 2} Q0 ${hy - r - 10} ${r - 1} ${hy - 2} Q0 ${hy - 18} ${-r + 1} ${hy - 2} Z" fill="${C.abaya}"/>`;
    else hd = `<path d="M${-r - 6} ${hy - 6} Q${-r - 14} ${hy + 120} ${-r - 4} ${hy + 170} L${r + 4} ${hy + 170} Q${r + 14} ${hy + 120} ${r + 6} ${hy - 6} Z" fill="${C.hair}" stroke="${INK}" stroke-width="${IW}" stroke-linejoin="round"/>
        ${face(0, hy + 6, r, o)}${headOutline(0, hy + 6, r)}
        <path d="M${-r - 6} ${hy + 6} Q${-r + 2} ${hy - r - 18} 0 ${hy - r - 12} Q${r - 2} ${hy - r - 18} ${r + 6} ${hy + 6} Q${r - 6} ${hy - 18} 4 ${hy - 20} Q${-r + 4} ${hy - 16} ${-r - 6} ${hy + 6} Z" fill="${C.hair}" stroke="${INK}" stroke-width="${IW}" stroke-linejoin="round"/>`;
    const sway = sit ? 0 : Math.sin((o.t || 0) * 1.4 + x * .013) * 1.4;
    return `<g transform="translate(${x} ${y}) scale(${(o.flip ? -1 : 1) * s} ${s}) rotate(${sway})">${out ? '' : ''}${body}${A}${extra}${hd}</g>`;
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
  const doorLit = (x, y, op = 1) => `<g transform="translate(${x} ${y})"><rect x="-120" y="-420" width="240" height="420" fill="#3a2a20"/><rect x="-104" y="-404" width="208" height="404" fill="url(#doorGlow)"/>
     <g fill="#6B3A26" opacity="${0.55 * op}"><circle cx="10" cy="-300" r="34"/><path d="M-30 -300 q40 -40 80 0 l30 300 h-140z"/></g></g>`;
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
  const corridor = (op = 1) => `${room({ wall: '#E3CDB4', floorY: 1120 })}<rect x="0" y="0" width="1080" height="1300" fill="#2b1f2e" opacity=".25"/>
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
  S.couple = (p, t) => `${corridor(.6)}${woman(380, 1150, { mood: 'happy', look: 1 })}${man(600, 1150, { mood: 'happy', look: -1, hand: true })}${floatHearts(490, 640, t, 3, 1.2)}`;
  S.couple2 = (p, t) => `${corridor(.6)}${man(540, 1180, { mood: 'neutral', s: 1.1 })}
    ${thought(300, 330, heart(0, 0, 2.2))}${thought(800, 330, `<path transform="translate(0 10) scale(1.6)" d="M0 -40 q24 26 16 46 q14 -6 14 -22 q14 24 0 44 q-14 18 -30 18 q-16 0 -30 -18 q-14 -20 0 -44 q0 16 14 22 q-8 -20 16 -46z" fill="#F07A2E"/>`)}`;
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

  window.LK = { S, DEFS, C, ease, clamp };
})();
