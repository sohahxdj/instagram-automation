// قالب «سينمائي»: مشاهد درامية كاملة الشاشة + نص متراكم في المنتصف + سكتة وانطفاء كاميرا بعد أول جملة
const CC = { spark1: '#8A4DFF', spark2: '#3D6BFF', skin: '#C9876A', skinD: '#A86A52', red: '#E3263A', gold: '#F2A93B', cream: '#F4E6C8' };
const frand = (n) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

// ---------- silhouettes ----------
function sil(o) {
  const s = o.s || 1, f = o.flip ? -1 : 1, c = o.c || CC.spark1, st = o.style || 'spark';
  const walking = o.walk != null, ph = o.walk || 0, lg = walking ? Math.sin(ph) * 22 : 0, bob = walking ? -Math.abs(Math.sin(ph)) * 8 : 0;
  const sh = o.type === 'w' ? [58, -300] : [64, -312];
  const P = {
    down: [[sh[0] + 12, -240, sh[0] + 16, -165], [-sh[0] - 12, -240, -sh[0] - 16, -165]],
    cross: [[sh[0] + 6, -250, -26, -258], [-sh[0] - 6, -250, 26, -248]],
    reach: [[sh[0] + 50, -300, sh[0] + 115, -300], [-sh[0] - 12, -240, -sh[0] - 16, -165]],
    hips: [[sh[0] + 40, -245, sh[0] + 4, -195], [-sh[0] - 40, -245, -sh[0] - 4, -195]],
    head: [[sh[0] + 42, -330, 30, -395], [-sh[0] - 42, -330, -30, -395]],
    phone: [[sh[0] + 20, -235, 22, -300], [-sh[0] - 12, -240, -sh[0] - 16, -165]],
    heart: [[sh[0] + 14, -245, 10, -262], [-sh[0] - 14, -245, -10, -262]],
    open: [[sh[0] + 50, -270, sh[0] + 95, -330], [-sh[0] - 50, -270, -sh[0] - 95, -330]],
  };
  let arms = (P[o.pose] || P.down);
  if (walking && (!o.pose || o.pose === 'down')) { const w = Math.sin(ph) * 30; arms = [[sh[0] + 12 + w * .3, -240, sh[0] + 16 + w, -170], [-sh[0] - 12 - w * .3, -240, -sh[0] - 16 - w, -170]]; }
  const armD = arms.map(a => `M${sh[0] * Math.sign(a[0] || 1)} ${sh[1] + 8} L${a[0]} ${a[1]} L${a[2]} ${a[3]}`).join(' ');
  let body;
  if (o.type === 'w') {
    const sw = walking ? Math.sin(ph) * 12 : Math.sin((o.t || 0) * 1.5) * 4;
    body = o.sit
      ? `<path d="M-62 -300 C-70 -230 -74 -190 -70 -140 L60 -140 L150 -130 L150 0 L100 0 L96 -80 L-80 -80 C-84 -150 -72 -230 -62 -300Z"/>`
      : `<path d="M-64 -300 C-72 -200 -88 -90 ${-100 + sw} 0 L${100 + sw} 0 C88 -90 72 -200 64 -300 C30 -290 -30 -290 -64 -300Z"/>`;
    body += `<path d="M-44 -378 C-48 -430 48 -430 44 -378 C48 -350 58 -325 66 -300 C30 -288 -30 -288 -66 -300 C-58 -325 -48 -350 -44 -378Z"/><circle cx="0" cy="-372" r="36"/>`;
  } else {
    const legs = o.sit ? `<path d="M-58 -175 L100 -170 L104 0 L70 0 L66 -130 L-60 -135Z"/>`
      : `<path d="M-56 -168 L${-48 + lg} 0 L${-16 + lg} 0 L-4 -168Z"/><path d="M56 -168 L${48 - lg} 0 L${16 - lg} 0 L4 -168Z"/>`;
    body = legs + `<path d="M-72 -322 C-82 -260 -70 -200 -58 -160 L58 -160 C70 -200 82 -260 72 -322 C40 -336 -40 -336 -72 -322Z"/><rect x="-15" y="-350" width="30" height="30"/><circle cx="0" cy="-378" r="40"/>`;
  }
  let fill, extra = '';
  if (st === 'spark') fill = `fill="${c}" fill-opacity=".62" filter="url(#spark)"`;
  else if (st === 'shadow') { fill = `fill="#070509" stroke="${c}" stroke-width="3" filter="url(#rim)"`; extra = `<g fill="${c}" fill-opacity=".13">${body}</g>`; }
  else fill = `fill="${c}"`;
  const armSt = st === 'spark' ? `stroke="${c}" stroke-opacity=".62" filter="url(#spark)"` : st === 'shadow' ? `stroke="#060408"` : `stroke="${c}"`;
  return `<g transform="translate(${o.x} ${o.y + bob}) scale(${s * f} ${s})" opacity="${o.alpha == null ? 1 : o.alpha}">` +
    (st === 'shadow' ? `<path d="${armD}" stroke="${c}" stroke-width="31" fill="none" stroke-linecap="round" stroke-linejoin="round" filter="url(#rim)"/>` : '') +
    `<path d="${armD}" ${armSt} stroke-width="26" fill="none" stroke-linecap="round" stroke-linejoin="round"/><g ${fill}>${body}</g>${extra}${o.extra || ''}</g>`;
}
const sparkC = t => (Math.floor(t / .16) % 2 ? CC.spark1 : CC.spark2);

// ---------- backgrounds ----------
const wash = (c1, c2, cx = 50, cy = 45) => `<defs><radialGradient id="wg" cx="${cx}%" cy="${cy}%" r="75%"><stop offset="0" stop-color="${c1}"/><stop offset="1" stop-color="${c2}"/></radialGradient></defs><rect width="540" height="960" fill="url(#wg)"/>`;
const dust = (t, n = 26, c = '#fff', o = .35) => [...Array(n)].map((_, i) => { const x = frand(i) * 540, y = (frand(i + 50) * 960 - t * (10 + frand(i + 9) * 20)) % 960; return `<circle cx="${x}" cy="${y < 0 ? y + 960 : y}" r="${.8 + frand(i + 3) * 1.8}" fill="${c}" opacity="${o * (.4 + .6 * Math.abs(Math.sin(t * 2 + i)))}"/>`; }).join('');
const bricks = () => { let s = ''; for (let r = 0; r < 25; r++) { const y = r * 40; s += `<path d="M0 ${y} H540" stroke="#000" stroke-opacity=".35" stroke-width="3"/>`; for (let k = 0; k < 6; k++) { const x = k * 100 + (r % 2) * 50; s += `<path d="M${x} ${y} V${y + 40}" stroke="#000" stroke-opacity=".3" stroke-width="3"/>`; } } return s; };

function faceClose(c) {
  // لقطة قريبة لوجه زوجة بحجاب: ترمش، وفي السكتة تغمض ببطء
  let b = 0; const bl = (at, d = .16) => { const k = (c.lt - at) / d; return k > 0 && k < 2 ? 1 - Math.abs(1 - k) : 0; };
  b = Math.max(bl(1.3), bl(3.1));
  if (c.ps != null) { const k = c.lt - c.ps; if (k > .15) b = Math.max(b, k < .45 ? ease((k - .15) / .3) : k < .75 ? 1 : 1 - ease((k - .75) / .2)); }
  const eye = (x, id) => { const ey = 488, w = 54, h = 23;
    return `<clipPath id="${id}"><path d="M${x - w} ${ey} Q${x} ${ey - h * 2} ${x + w} ${ey} Q${x} ${ey + h * 1.6} ${x - w} ${ey}Z"/></clipPath>` +
      `<path d="M${x - w} ${ey} Q${x} ${ey - h * 2} ${x + w} ${ey} Q${x} ${ey + h * 1.6} ${x - w} ${ey}Z" fill="#F1E3DA"/>` +
      `<g clip-path="url(#${id})"><circle cx="${x + 3}" cy="${ey + 1}" r="21" fill="#5A231B"/><circle cx="${x + 3}" cy="${ey + 1}" r="10" fill="#140605"/><circle cx="${x + 10}" cy="${ey - 7}" r="5" fill="#fff" opacity=".85"/>` +
      `<rect x="${x - w}" y="${ey - h * 2}" width="${w * 2}" height="${(h * 3.6) * b}" fill="${CC.skin}"/></g>` +
      `<path d="M${x - w} ${ey + (b > .9 ? 4 : 0)} Q${x} ${ey - h * 2 + h * 3.4 * b} ${x + w} ${ey + (b > .9 ? 4 : 0)}" stroke="#1d0c0a" stroke-width="5" fill="none" stroke-linecap="round"/>`; };
  const z = 1 + .04 * c.lt / c.dur;
  return wash('#6a1e1e', '#140505', 50, 40) + `<g transform="translate(270 520) scale(${z}) translate(-270 -520)">` +
    `<path d="M270 150 C110 150 70 300 80 470 C85 600 40 760 -20 960 L560 960 C500 760 455 600 460 470 C470 300 430 150 270 150Z" fill="#150A0D"/>` +
    `<ellipse cx="270" cy="505" rx="132" ry="168" fill="${CC.skin}"/>` +
    `<path d="M138 470 C140 330 200 290 270 290 C340 290 400 330 402 470 C410 380 380 262 270 258 C160 262 130 380 138 470Z" fill="#150A0D"/>` +
    `<path d="M165 440 Q215 420 252 438 M288 438 Q325 420 375 440" stroke="#1d0c0a" stroke-width="9" fill="none" stroke-linecap="round"/>` +
    eye(212, 'eL') + eye(328, 'eR') +
    `<path d="M270 500 Q262 545 252 556 Q270 566 288 556" stroke="${CC.skinD}" stroke-width="5" fill="none" stroke-linecap="round"/>` +
    `<ellipse cx="200" cy="560" rx="26" ry="14" fill="#E0727A" opacity=".25"/><ellipse cx="340" cy="560" rx="26" ry="14" fill="#E0727A" opacity=".25"/>` +
    `<path d="M236 606 Q270 592 304 606 Q270 628 236 606Z" fill="#8E2A33"/><path d="M236 606 Q270 612 304 606" stroke="#5c1820" stroke-width="3" fill="none"/>` +
    `<path d="M150 690 C200 760 340 760 390 690 L560 960 L-20 960Z" fill="#1F0E12"/></g>`;
}

function bigEye(c) {
  const o = c.lt < .5 ? ease(c.lt / .5) : 1 - .85 * Math.max(0, 1 - Math.abs((c.lt - c.dur + .45) / .18));
  const ey = 470, top = ey - 190, h = 190 * 2;
  return wash('#4a1818', '#170606', 50, 50) +
    `<clipPath id="eyeC"><path d="M20 ${ey} Q270 ${ey - 260} 520 ${ey} Q270 ${ey + 220} 20 ${ey}Z"/></clipPath>` +
    `<path d="M20 ${ey} Q270 ${ey - 260} 520 ${ey} Q270 ${ey + 220} 20 ${ey}Z" fill="#E8D6D0"/>` +
    `<g clip-path="url(#eyeC)"><circle cx="${270 + Math.sin(c.t * .7) * 10}" cy="${ey + 10}" r="118" fill="#7A1F22"/><circle cx="${270 + Math.sin(c.t * .7) * 10}" cy="${ey + 10}" r="118" fill="none" stroke="#3a0b0d" stroke-width="10"/>` +
    `<circle cx="${270 + Math.sin(c.t * .7) * 10}" cy="${ey + 10}" r="${52 + 4 * Math.sin(c.t * 3)}" fill="#0d0303"/><circle cx="${300 + Math.sin(c.t * .7) * 10}" cy="${ey - 25}" r="16" fill="#fff" opacity=".8"/>` +
    `<rect x="0" y="${top - 60}" width="540" height="${(h + 60) * (1 - o) + 0}" fill="#5a1d1d"/><path d="M0 ${top - 60 + (h + 60) * (1 - o)} H540" stroke="#1b0606" stroke-width="10"/></g>` +
    `<path d="M20 ${ey} Q270 ${ey - 260} 520 ${ey}" stroke="#1b0606" stroke-width="12" fill="none"/><path d="M20 ${ey} Q270 ${ey + 220} 520 ${ey}" stroke="#2a0a0a" stroke-width="7" fill="none"/>` +
    `<path d="M60 ${ey - 150} Q270 ${ey - 330} 480 ${ey - 150}" stroke="#2a0a0a" stroke-width="8" fill="none" opacity=".7"/>` +
    [...Array(9)].map((_, i) => { const x = 70 + i * 50; return `<path d="M${x} ${ey - 120 + Math.abs(i - 4) * 18} l${(i - 4) * 4} -26" stroke="#1b0606" stroke-width="6" stroke-linecap="round"/>`; }).join('');
}

function maskFace(c) {
  const z = 1 + .05 * c.lt / c.dur;
  return wash('#3a0d12', '#0b0204') + `<g transform="translate(270 500) scale(${z}) translate(-270 -500)">` +
    `<clipPath id="mL"><rect x="0" y="0" width="270" height="960"/></clipPath><clipPath id="mR"><rect x="270" y="0" width="270" height="960"/></clipPath>` +
    `<path d="M120 380 C120 220 420 220 420 380 L420 300 C430 160 110 160 120 300Z" fill="#120708"/>` +
    `<g clip-path="url(#mL)"><ellipse cx="270" cy="500" rx="150" ry="200" fill="#7c4436"/><path d="M175 470 Q205 452 238 468" stroke="#1a0b08" stroke-width="7" fill="none"/>` +
    `<ellipse cx="208" cy="495" rx="26" ry="13" fill="#eee2da"/><circle cx="212" cy="495" r="10" fill="#1a0b08"/><path d="M230 600 Q255 612 270 608" stroke="#3a1712" stroke-width="7" fill="none"/></g>` +
    `<g clip-path="url(#mR)"><ellipse cx="270" cy="500" rx="150" ry="200" fill="#E9E4DE"/><path d="M290 470 Q330 440 372 470 Q330 500 290 470Z" fill="#6a4bd8" opacity=".55"/>` +
    `<ellipse cx="332" cy="485" rx="24" ry="11" fill="#0c0606"/><path d="M270 608 Q290 620 318 600" stroke="#b03040" stroke-width="7" fill="none"/></g>` +
    `<path d="M270 300 V700" stroke="#0b0204" stroke-width="3"/>` +
    `<path d="M120 960 C140 800 200 720 270 720 C340 720 400 800 420 960Z" fill="#7a0f18"/></g>`;
}

function hand(c) {
  const hb = 1 + .06 * Math.sin(c.t * 5);
  return wash('#141018', '#030204') + dust(c.t, 18, '#ff8a9a', .25) +
    `<g transform="translate(0 ${20 - 20 * ease(c.lt / .8)})"><g fill="#5f7d96" stroke="#1d2a36" stroke-width="5" stroke-linejoin="round">` +
    `<path d="M175 960 L190 700 C190 660 350 660 350 700 L365 960Z"/>` +
    `<rect x="186" y="520" width="38" height="200" rx="19"/><rect x="228" y="490" width="40" height="230" rx="20"/><rect x="272" y="500" width="40" height="220" rx="20"/><rect x="314" y="540" width="36" height="180" rx="18"/>` +
    `<path d="M190 720 C150 690 120 640 118 600 C116 580 140 575 150 595 C165 625 185 650 205 665Z"/></g></g>` +
    `<g transform="translate(268 420) scale(${hb})" filter="url(#glow)"><path d="M0 40 C-90 -20 -70 -110 0 -70 C70 -110 90 -20 0 40Z" fill="#E3263A"/></g>`;
}

function bigClock(c) {
  const a = c.t * 260, b = c.t * 22;
  return wash('#3a0606', '#0c0101', 50, 35) + `<g transform="translate(270 360)"><circle r="175" fill="#9E1119"/><circle r="175" fill="none" stroke="#3a0406" stroke-width="10"/>` +
    [...Array(12)].map((_, i) => `<path d="M0 -150 V-130" stroke="#2a0204" stroke-width="7" transform="rotate(${i * 30})"/>`).join('') +
    `<path d="M0 0 V-120" stroke="#120101" stroke-width="9" stroke-linecap="round" transform="rotate(${a})"/><path d="M0 0 V-80" stroke="#120101" stroke-width="12" stroke-linecap="round" transform="rotate(${b})"/><circle r="12" fill="#120101"/></g>` +
    sil({ type: 'w', x: 250, y: 930, s: 1.05, sit: true, style: 'shadow', c: '#ff5a5a', t: c.t, pose: 'heart' }) + dust(c.t, 14, '#ff6060', .3);
}

function sea(c) {
  return `<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1a1f"/><stop offset=".62" stop-color="#1f2a2a"/><stop offset=".66" stop-color="#d27a3c" stop-opacity=".5"/><stop offset=".7" stop-color="#0e1517"/><stop offset="1" stop-color="#050708"/></linearGradient></defs><rect width="540" height="960" fill="url(#sk)"/>` +
    [...Array(10)].map((_, i) => `<path d="M${-40 + ((c.t * 18 + i * 70) % 160)} ${680 + i * 26} q60 -8 120 0 t120 0 t120 0 t120 0 t120 0" stroke="#7fa3a8" stroke-opacity="${.18 - i * .012}" stroke-width="2" fill="none"/>`).join('') +
    sil({ type: 'w', x: 270, y: 930, s: 1.15, style: 'shadow', c: '#f0a060', t: c.t * 3, flip: true });
}

function phoneBig(c) {
  const p = ease(c.lt / .5);
  return wash('#2a0f4a', '#06020d', 50, 60) + `<g transform="translate(270 ${560 - 20 * p}) rotate(-6)"><rect x="-150" y="-280" width="300" height="560" rx="40" fill="#0d0814" stroke="#2c2340" stroke-width="10"/>` +
    `<rect x="-132" y="-258" width="264" height="516" rx="28" fill="#1c0f33"/>` +
    `<rect x="-110" y="-150" width="190" height="56" rx="20" fill="#3a1f5c"/><rect x="-60" y="-70" width="170" height="56" rx="20" fill="#ff6fa5" opacity="${p}"/>` +
    `<circle cx="0" cy="130" r="54" fill="none" stroke="#b98cff" stroke-width="9" filter="url(#glow)"/><path d="M-24 130 l16 18 l32 -36" stroke="#b98cff" stroke-width="9" fill="none" stroke-linecap="round" filter="url(#glow)"/></g>` +
    `<path d="M120 960 C150 840 220 790 300 800 C360 810 420 860 450 960Z" fill="#c25b8a" opacity=".35"/>`;
}

function crackFloor(c) {
  const k = ease(c.lt / 1.4);
  let g = ''; for (let i = -8; i <= 8; i++) g += `<path d="M270 330 L${270 + i * 90} 960" stroke="#fff" stroke-opacity=".22" stroke-width="2"/>`;
  for (let j = 0; j < 9; j++) { const y = 360 + Math.pow(j / 8, 1.8) * 600; g += `<path d="M0 ${y} H540" stroke="#fff" stroke-opacity=".2" stroke-width="2"/>`; }
  return wash('#3a3a3e', '#070708', 50, 30) + g +
    `<g stroke="#E3263A" stroke-width="4" fill="none" filter="url(#glow)" opacity="${k}">` + [[-200, 300], [180, 260], [-60, 380], [120, 420], [-240, 120], [230, 90]].map(([dx, dy], i) => `<path d="M270 640 L${270 + dx * .35 * k} ${640 + dy * .3 * k} L${270 + dx * .7 * k} ${640 + dy * .6 * k + (i % 2 ? 20 : -15)} L${270 + dx * k} ${640 + dy * k}"/>`).join('') + `</g>` +
    sil({ type: 'w', x: 270, y: 640 + 30 * k, s: .7, style: 'shadow', c: '#ff6070', t: c.t, pose: 'head' }) + dust(c.t, 20, '#ccc', .25);
}

function couchScene(c) {
  return wash('#4a2a12', '#0b0603', 55, 45) + `<rect x="0" y="0" width="540" height="960" fill="#000" opacity=".2"/>` +
    `<g fill="#120a06" stroke="#f0a060" stroke-width="2" filter="url(#rim)"><path d="M40 960 V700 C40 670 70 660 90 660 H450 C470 660 500 670 500 700 V960Z"/><rect x="20" y="760" width="70" height="200" rx="25"/><rect x="450" y="760" width="70" height="200" rx="25"/></g>` +
    sil({ type: 'm', x: 230, y: 940, s: 1.05, sit: true, style: 'shadow', c: '#ffb070', pose: 'head', t: c.t }) +
    `<circle cx="380" cy="300" r="70" fill="#ffb070" opacity=".08"/>`;
}

const SCENES = {
  face: faceClose,
  walkaway: c => wash('#121826', '#020204', 50, 20) + `<rect x="0" y="0" width="540" height="200" fill="#9aa8c8" opacity=".05"/>` +
    sil({ type: 'm', x: 330 + 110 * c.lt / c.dur, y: 900, s: .85, walk: c.t * 7, style: 'spark', c: sparkC(c.t + .08), flip: true }) +
    sil({ type: 'w', x: 175, y: 935, s: 1.08, pose: 'cross', style: 'spark', c: sparkC(c.t), t: c.t, flip: true }),
  eye: bigEye,
  spot: c => wash('#1e1e22', '#030303', 50, 30) + `<path d="M230 0 H310 L460 960 H80Z" fill="${CC.cream}" opacity=".1"/>` + dust(c.t, 30, CC.cream, .4) +
    sil({ type: 'w', x: 270, y: 920, s: 1.1, style: 'shadow', c: CC.cream, t: c.t, pose: 'down' }),
  mask: maskFace,
  crack: crackFloor,
  couch: couchScene,
  clock: bigClock,
  sea,
  hand,
  phone: phoneBig,
  swirl: c => wash('#250b3c', '#040108', 50, 50) +
    sil({ type: 'm', x: 270, y: 930, s: 1.1, pose: 'head', style: 'spark', c: sparkC(c.t), t: c.t }) +
    [...Array(7)].map((_, i) => { const a = c.t * 1.2 + i * .9, x = 270 + Math.cos(a) * 210, y = 380 + Math.sin(a) * 120; return i % 2 ? `<text x="${x}" y="${y}" font-size="54" font-weight="900" fill="#b98cff" opacity=".7" filter="url(#glow)" text-anchor="middle">?</text>` : `<g transform="translate(${x} ${y})" filter="url(#glow)"><path d="M0 14 C-30 -6 -24 -36 0 -22 C24 -36 30 -6 0 14Z" fill="#ff6fa5" opacity=".7"/></g>`; }).join(''),
  reach: c => wash('#0b1530', '#010206', 30, 50) + dust(c.t, 20, '#9ab', .25) +
    sil({ type: 'm', x: 380, y: 920, s: 1.1, pose: 'reach', style: 'shadow', c: '#6fb6ff', flip: true, t: c.t }) +
    sil({ type: 'w', x: 150 - 40 * c.lt / c.dur, y: 900, s: .9, walk: c.t * 6, style: 'spark', c: '#ff6fa5', flip: true }),
  cold: c => wash('#16324a', '#02060a', 50, 30) +
    sil({ type: 'm', x: 270, y: 940, s: 1.15, pose: 'cross', style: 'shadow', c: '#9fe6ff', t: c.t }) +
    [...Array(40)].map((_, i) => { const x = (frand(i) * 540 + Math.sin(c.t + i) * 15), y = (frand(i + 7) * 960 + c.t * (40 + frand(i) * 40)) % 960; return `<circle cx="${x}" cy="${y}" r="${1.5 + frand(i + 2) * 2.5}" fill="#dff6ff" opacity=".7"/>`; }).join(''),
  redroom: c => wash('#5c0f16', '#120203', 50, 40) + bricks(),
  product: c => wash('#5c0f16', '#120203', 50, 50) + bricks() + `<g transform="translate(0 ${Math.sin(c.t * 2) * 6})"><ellipse cx="270" cy="520" rx="170" ry="220" fill="#ff8a40" opacity=".12" filter="url(#glow)"/><image href="product.png" x="${270 - 115}" y="${520 - 150}" width="230" height="300" preserveAspectRatio="xMidYMid slice" style="filter:drop-shadow(0 18px 30px rgba(0,0,0,.7))"/></g>`,
  cta: c => wash('#5c0f16', '#120203', 50, 40) + bricks() + `<g transform="translate(0 ${Math.sin(c.t * 2) * 5})"><image href="product.png" x="${270 - 105}" y="${400 - 137}" width="210" height="274" preserveAspectRatio="xMidYMid slice" style="filter:drop-shadow(0 18px 30px rgba(0,0,0,.7))"/></g>`,
  interro: c => wash('#1a1a1a', '#020202', 50, 30) + `<path d="M270 0 V150" stroke="#555" stroke-width="4"/><path d="M200 220 L235 150 H305 L340 220Z" fill="#222" stroke="${CC.cream}" stroke-width="3"/>` +
    `<path d="M200 220 L40 960 H500 L340 220Z" fill="${CC.cream}" opacity="${.13 + .05 * Math.abs(Math.sin(c.t * 9))}"/>` + dust(c.t, 24, CC.cream, .4) +
    `<g fill="#0a0a0a" stroke="#666" stroke-width="3"><rect x="170" y="700" width="200" height="20"/><path d="M190 720 V940 M350 720 V940"/></g>` +
    sil({ type: 'm', x: 270, y: 930, s: 1.05, sit: true, pose: 'head', style: 'shadow', c: CC.cream, t: c.t }),
  hero: c => wash('#4a3208', '#070401', 50, 40) + `<path d="M270 0 L60 960 H480Z" fill="#ffd27a" opacity=".1"/>` + dust(c.t, 30, '#ffd27a', .5) +
    sil({ type: 'm', x: 270, y: 930, s: 1.15, pose: 'hips', style: 'shadow', c: '#ffcf6a', t: c.t,
      extra: `<path transform="translate(0 -440) scale(1.6)" d="M-24 10 L-28 -18 L-12 -4 L0 -24 L12 -4 L28 -18 L24 10Z" fill="#F2A93B" filter="url(#glow)"/>` }),
  couple: c => wash('#3e1f12', '#070302', 50, 50) + `<circle cx="270" cy="300" r="140" fill="#ffb070" opacity=".07"/>` +
    sil({ type: 'w', x: 150, y: 930, s: 1, sit: true, style: 'shadow', c: '#ff9fb8', t: c.t, flip: true, pose: 'heart' }) +
    sil({ type: 'm', x: 390, y: 930, s: 1.05, sit: true, style: 'shadow', c: '#ffcf6a', t: c.t, pose: 'open' }) +
    [...Array(4)].map((_, i) => { const p = ((c.t * .4 + i / 4) % 1); return `<g transform="translate(${270 + Math.sin(p * 7 + i) * 30} ${560 - p * 260}) scale(${.8 + p})" opacity="${1 - p}" filter="url(#glow)"><path d="M0 12 C-26 -6 -20 -30 0 -18 C20 -30 26 -6 0 12Z" fill="#ff6fa5"/></g>`; }).join(''),
  apart: c => wash('#0f2235', '#010306', 50, 40) +
    `<g fill="#05080c" stroke="#6fb6ff" stroke-width="2" filter="url(#rim)"><path d="M30 960 V720 C30 700 50 690 70 690 H470 C490 690 510 700 510 720 V960Z"/></g>` +
    sil({ type: 'w', x: 130, y: 940, s: .95, sit: true, style: 'shadow', c: '#9fd0ff', t: c.t, pose: 'phone' }) +
    sil({ type: 'm', x: 410, y: 940, s: 1, sit: true, style: 'shadow', c: '#9fd0ff', t: c.t, pose: 'phone', flip: true }) +
    [...Array(30)].map((_, i) => { const x = frand(i) * 540, y = (frand(i + 7) * 960 + c.t * (30 + frand(i) * 30)) % 960; return `<circle cx="${x}" cy="${y}" r="${1.2 + frand(i + 2) * 2}" fill="#dff6ff" opacity=".55"/>`; }).join(''),
  gift: c => wash('#3a2408', '#060301', 50, 45) + dust(c.t, 22, '#ffd27a', .4) +
    sil({ type: 'w', x: 420, y: 930, s: 1, style: 'shadow', c: '#ff9fb8', t: c.t, pose: 'heart', flip: true }) +
    sil({ type: 'm', x: 120 + 130 * ease(c.lt / Math.max(1.5, c.dur * .7)), y: 930, s: 1.05, walk: c.lt < c.dur * .7 ? c.t * 7 : null, style: 'shadow', c: '#ffcf6a', t: c.t, pose: 'heart',
      extra: `<g transform="translate(0 -250)" filter="url(#glow)"><rect x="-42" y="-34" width="84" height="64" rx="6" fill="#7a1f22" stroke="#F2A93B" stroke-width="5"/><path d="M0 -34 V30 M-42 -6 H42" stroke="#F2A93B" stroke-width="6"/><path d="M0 -34 q-24 -30 -34 -8 q12 10 34 8 q24 -30 34 -8 q-12 10 -34 8" stroke="#F2A93B" stroke-width="5" fill="none"/></g>` }),

  phoneman: c => wash('#0c1d2a', '#010305', 60, 45) +
    `<g fill="#05080c" stroke="#5ce1e6" stroke-width="2" filter="url(#rim)"><path d="M180 960 V730 C180 710 200 700 220 700 H520 V960Z"/></g>` +
    sil({ type: 'm', x: 360, y: 940, s: 1.05, sit: true, style: 'shadow', c: '#5ce1e6', t: c.t, pose: 'phone', flip: true,
      extra: `<rect x="-36" y="-330" width="34" height="56" rx="6" fill="#bff6ff" filter="url(#glow)"/>` }) +
    `<path d="M330 600 L180 380 L120 420Z" fill="#5ce1e6" opacity=".07"/>` +
    sil({ type: 'w', x: 120, y: 920, s: 1, pose: 'hips', style: 'spark', c: Math.floor(c.t / .16) % 2 ? '#ff4d6d' : '#ff6fa5', t: c.t }),
};

// ---------- engine ----------
function setupCine(cfg) {
  const W = TIMING.words, segs = cfg.segments, bg = document.getElementById('bg'), txt = document.getElementById('txt'), dim = document.getElementById('dim'), fx = document.getElementById('fx'), wm = document.getElementById('wm');
  let wi = 0;
  segs.forEach((s, si) => {
    s.lines = s.lines.map(spec => { const m = /^([gbs]*)(\d+)$/.exec(spec); const n = +m[2]; const L = { flags: m[1], words: W.slice(wi, wi + n), w0: wi }; wi += n; return L; });
    s.first = s.lines[0].w0; const last = s.lines[s.lines.length - 1].words; s.lastEnd = last[last.length - 1].t + last[last.length - 1].d;
    s.t0 = si === 0 ? 0 : W[s.first].t - .12;
  });
  if (wi !== W.length) console.error('word count mismatch', wi, W.length);
  const lastW = W[W.length - 1];
  window.TOTAL = lastW.t + lastW.d + (cfg.tail || 1.8);
  segs.forEach((s, si) => { s.t1 = si < segs.length - 1 ? segs[si + 1].t0 : TOTAL; });
  const hook = segs[0]; hook.ps = hook.lastEnd + .05; // بداية السكتة
  window.EVENTS = { flash: hook.t1 - .14, cuts: segs.slice(1).map(s => s.t0), pause: [hook.ps, hook.t1], total: TOTAL };
  const defs = seed => `<defs><filter id="spark" x="-30%" y="-30%" width="160%" height="160%"><feTurbulence type="fractalNoise" baseFrequency="1.3" numOctaves="1" seed="${seed}" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 11 -6.2" result="d"/><feComposite in="d" in2="SourceGraphic" operator="in" result="d2"/><feGaussianBlur in="SourceGraphic" stdDeviation="7" result="g"/><feMerge><feMergeNode in="g"/><feMergeNode in="SourceGraphic"/><feMergeNode in="d2"/></feMerge></filter>` +
    `<filter id="rim" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur in="SourceGraphic" stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>` +
    `<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>` +
    `<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="${seed}"/><feColorMatrix type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .09 0"/></filter>` +
    `<radialGradient id="vig" cx="50%" cy="48%" r="70%"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".85"/></radialGradient></defs>`;

  window.render = function (t) {
    const si = Math.max(0, segs.findIndex((s, i) => t >= s.t0 && t < s.t1)) ; const s = segs[si < 0 ? segs.length - 1 : si];
    const lt = t - s.t0, dur = s.t1 - s.t0, frame = Math.round(t * 30);
    const c = { t, lt, dur, ps: s === hook ? hook.ps - s.t0 : null };
    const kb = 1 + .05 * clamp(lt / Math.max(dur, 1));
    bg.innerHTML = defs(frame % 97) + `<g transform="translate(270 480) scale(${kb}) translate(-270 -480)">${SCENES[s.bg](c)}</g>`;
    // glitch عند القطع
    const g = si > 0 && lt < .1 ? 1 : 0;
    bg.style.filter = g ? 'drop-shadow(6px 0 0 rgba(255,0,60,.6)) drop-shadow(-6px 0 0 rgba(0,220,255,.6))' : '';
    bg.style.transform = g ? `translate(${(frand(frame) - .5) * 14}px,0)` : '';
    // النص
    let alpha = 1, dimv = 0;
    if (s === hook) { if (t > hook.ps) alpha = 1 - ease((t - hook.ps) / .22); }
    else if (t > s.t1 - .22 && si < segs.length - 1) { const k = ease((t - (s.t1 - .22)) / .22); alpha = 1 - k; dimv = .5 * k; }
    if (si === 0 && t < .12) dimv = 1 - t / .12;
    dim.style.opacity = dimv;
    let html = '';
    for (const L of s.lines) {
      const ls = L.words[0].t - .04; if (t < ls) break;
      const a = .35 + .65 * ease((t - ls) / .18), dy = (1 - ease((t - ls) / .18)) * 6;
      const text = L.words.map(w => esc(w.w)).join(' ');
      let inner = text;
      if (L.flags.includes('s')) { const le = L.words[L.words.length - 1]; const p = ease((t - (le.t + le.d + .2)) / .3); inner = `<span class="s">${text}<i style="width:${p * 104}%"></i></span>`; }
      if (L.flags.includes('b')) inner = `<span class="b">${inner}</span>`;
      html += `<span class="l${L.flags.includes('g') ? ' g' : ''}" style="opacity:${a};top:${dy}px">${inner}</span>`;
    }
    txt.innerHTML = html; txt.style.opacity = alpha;
    const cy = s.ty || 442; txt.style.top = (cy - txt.offsetHeight / 2) + 'px';
    wm.style.opacity = s.wm === false ? 0 : 1;
    // المؤثرات: حبيبات + تظليل أطراف + وميض الفيلم (انطفاء الكاميرا)
    let f = `${defs(frame % 89)}<rect width="540" height="960" fill="url(#vig)"/><rect width="540" height="960" filter="url(#grain)"/>`;
    const fl = t - EVENTS.flash;
    if (fl >= 0 && fl < .12) f += `<rect width="540" height="960" fill="#2a1a10"/><ellipse cx="270" cy="470" rx="250" ry="430" fill="${CC.cream}" filter="url(#glow)"/><ellipse cx="${110 + fl * 300}" cy="${700 - fl * 200}" rx="70" ry="45" fill="#3a2414" opacity=".85"/><rect x="${300 - fl * 800}" y="0" width="60" height="960" fill="#5a2a18" opacity=".5"/>`;
    else if (fl >= .12 && fl < .17) f += `<rect width="540" height="960" fill="#000" opacity=".85"/>`;
    fx.innerHTML = f;
  };
  render(0);
}
