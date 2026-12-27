// ============================================================
// محرك فيديوهات القصة: شخصيات برأس دائري + مشاهد متحركة نيون
// المشهد: viewBox 0 0 520 470 ، الأرض y=430
// ============================================================
const COL = { man: '#F3C969', woman: '#FF8FB8', white: '#FFFFFF', red: '#FF4D6D', pink: '#FF6FA5', gold: '#F3C969', purple: '#B98CFF', cyan: '#5CE1E6', orange: '#FF9F43', green: '#5BE38B', grey: '#9A93A6' };
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ease = x => 1 - Math.pow(1 - clamp(x), 3);
const easeBack = x => { x = clamp(x); const c = 1.7; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const lerp = (a, b, t) => a + (b - a) * t;
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');

// ---------- الوجه ----------
function face(kind, c, t = 0) {
  const blink = (Math.floor(t * 10) % 37 === 0);
  const dot = (x) => blink ? `<path d="M${x - 5} -6 h10" stroke="${c}" stroke-width="3.5"/>` : `<circle cx="${x}" cy="-6" r="4" fill="${c}" stroke="none"/>`;
  const eyes = dot(-13) + dot(13);
  const F = {
    neutral: eyes + `<path d="M-10 16 h20"/>`,
    happy: `<path d="M-19 -4 q6 -8 12 0 M7 -4 q6 -8 12 0"/><path d="M-13 11 q13 14 26 0"/>`,
    laugh: `<path d="M-19 -4 q6 -8 12 0 M7 -4 q6 -8 12 0"/><path d="M-14 9 h28 q-2 16 -14 16 q-12 0 -14 -16z" fill="${c}" fill-opacity=".35"/>`,
    sad: eyes + `<path d="M-20 -17 l10 -4 M20 -17 l-10 -4"/><path d="M-11 21 q11 -10 22 0"/>` + `<path d="M-15 4 q-3 8 0 11 q3 -3 0 -11" fill="${COL.cyan}" stroke="${COL.cyan}" stroke-width="1.5"/>`,
    cry: `<path d="M-19 -6 q6 5 12 0 M7 -6 q6 5 12 0"/><path d="M-12 22 q12 -12 24 0"/><path d="M-14 0 v14 M14 0 v14" stroke="${COL.cyan}" stroke-width="3"/>`,
    angry: eyes + `<path d="M-21 -20 l13 6 M21 -20 l-13 6" stroke-width="4"/><path d="M-11 19 q11 -7 22 0"/>`,
    love: `<path d="M-13 0 c-9 -7 -6 -14 0 -9 c6 -5 9 2 0 9z M13 0 c-9 -7 -6 -14 0 -9 c6 -5 9 2 0 9z" fill="${COL.pink}" stroke="${COL.pink}" stroke-width="2"/><path d="M-12 11 q12 13 24 0"/><ellipse cx="-24" cy="8" rx="6" ry="3" fill="${COL.pink}" fill-opacity=".5" stroke="none"/><ellipse cx="24" cy="8" rx="6" ry="3" fill="${COL.pink}" fill-opacity=".5" stroke="none"/>`,
    shock: `<circle cx="-13" cy="-6" r="6"/><circle cx="13" cy="-6" r="6"/><ellipse cx="0" cy="17" rx="7" ry="9"/>`,
    smirk: eyes + `<path d="M-20 -19 l11 -3 M9 -21 l11 2"/><path d="M-10 14 q14 6 20 -5"/>`,
    bored: `<path d="M-19 -5 h12 M7 -5 h12"/><path d="M-19 -9 h12 M7 -9 h12" stroke-opacity=".4"/><path d="M-9 17 h18"/>`,
    think: eyes + `<path d="M-20 -18 l11 -2 M9 -22 l11 4"/><path d="M-8 17 q8 -4 16 0"/>`,
    stress: `<path d="M-19 -10 l12 8 M-19 -2 l12 -8 M7 -10 l12 8 M7 -2 l12 -8"/><path d="M-12 19 q4 -5 8 0 q4 5 8 0 q4 -5 8 0"/>` + `<path d="M30 -24 q-4 9 0 12 q4 -3 0 -12" fill="${COL.cyan}" stroke="${COL.cyan}" stroke-width="1.5"/>`,
    tired: `<path d="M-19 -4 h12 M7 -4 h12"/><path d="M-19 0 q6 4 12 0 M7 0 q6 4 12 0" stroke-opacity=".5"/><ellipse cx="0" cy="18" rx="6" ry="4"/>`,
  };
  return `<g fill="none" stroke="${c}" stroke-width="3.5" stroke-linecap="round">${F[kind] || F.neutral}</g>`;
}

// ---------- وضعيات الذراعين: [كوع, يد] لليمين واليسار (الكتف 0,-150) ----------
const ARMS = {
  down: [[22, -112, 26, -78], [-22, -112, -26, -78]],
  phone: [[26, -122, 18, -168], [-22, -112, -26, -78]],
  type: [[28, -122, 26, -140], [-20, -120, 2, -140]],
  wave: [[38, -175, 48, -212], [-22, -112, -26, -78]],
  point: [[42, -152, 82, -160], [-22, -112, -26, -78]],
  pointUp: [[30, -188, 36, -232], [-22, -112, -26, -78]],
  hips: [[36, -124, 14, -102], [-36, -124, -14, -102]],
  head: [[44, -196, 24, -226], [-44, -196, -24, -226]],
  cross: [[28, -128, -18, -132], [-28, -128, 18, -128]],
  open: [[42, -162, 78, -186], [-42, -162, -78, -186]],
  hug: [[36, -146, 64, -138], [20, -140, 56, -130]],
  shh: [[26, -150, 6, -196], [-22, -112, -26, -78]],
  heart: [[34, -200, 0, -238], [-34, -200, 0, -238]],
  stop: [[40, -160, 70, -170], [-22, -112, -26, -78]],
  chin: [[28, -140, 8, -178], [-26, -126, 4, -132]],
  sitDown: [[22, -116, 34, -98], [-22, -116, -34, -98]],
};

// ---------- الشخصية ----------
// o: {type:'m'|'w', x, y, s, c, face, arms, flip, walk(phase|null), sit, t, alpha, extra}
function person(o) {
  const c = o.c || (o.type === 'w' ? COL.woman : COL.man);
  const s = o.s || 1, y = o.y == null ? 430 : o.y, t = o.t || 0;
  const walking = o.walk != null;
  const ph = walking ? o.walk : 0;
  const bob = walking ? Math.abs(Math.sin(ph)) * -6 : Math.sin(t * 2.2) * 1.5;
  let arms = (ARMS[o.arms] || ARMS.down).map(a => a.slice());
  if (walking && (!o.arms || o.arms === 'down')) {
    const sw = Math.sin(ph) * 22;
    arms = [[22 + sw * .3, -114, 26 + sw, -80], [-22 - sw * .3, -114, -26 - sw, -80]];
  }
  const armP = a => `M0 -150 L${a[0]} ${a[1]} L${a[2]} ${a[3]}`;
  let legs;
  if (o.sit) legs = `M0 -95 L34 -95 L34 -40 M0 -95 L28 -92 L28 -40`;
  else if (walking) { const lg = Math.sin(ph) * 20; legs = `M0 -95 L${lg} 0 M0 -95 L${-lg} 0`; }
  else legs = `M0 -95 L-16 0 M0 -95 L16 0`;
  let body, head;
  if (o.type === 'w') {
    const lg = walking ? Math.sin(ph) * 16 : 0;
    body = o.sit ? `<path d="M0 -158 L-36 -90 L40 -90 Z"/><path d="M-4 -92 L36 -92 L36 -40 M10 -92 L30 -92"/>`
                 : `<path d="M0 -160 L-44 -58 L44 -58 Z"/><path d="M-12 -58 L${-12 + lg} 0 M12 -58 L${12 - lg} 0"/>`;
    head = `<path d="M-40 -196 Q-44 -250 0 -252 Q44 -250 40 -196 L46 -158 Q0 -150 -46 -158 Z" fill="#000"/><circle cx="0" cy="-200" r="29" fill="#000"/>`;
  } else {
    body = `<path d="M0 -168 V-95"/><path d="${legs}"/>`;
    head = `<circle cx="0" cy="-202" r="33" fill="#000"/>`;
  }
  const faceG = `<g transform="translate(0 ${o.type === 'w' ? -198 : -200})">${face(o.face || 'neutral', c, t)}</g>`;
  const extra = o.extra || '';
  return `<g transform="translate(${o.x} ${y + bob}) scale(${(o.flip ? -1 : 1) * s} ${s})" opacity="${o.alpha == null ? 1 : o.alpha}" fill="none" stroke="${c}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">
    ${o.type === 'w' && !o.sit ? '' : ''}${body}<path d="${armP(arms[0])}"/><path d="${armP(arms[1])}"/>${head}<g transform="scale(${o.flip ? -1 : 1} 1)">${faceG}</g>${extra}</g>`;
}

// ---------- أدوات ----------
const heart = (x, y, s = 1, c = COL.pink, fill = .25) => `<path transform="translate(${x} ${y}) scale(${s})" d="M0 14 C-26 -2 -14 -22 0 -8 C14 -22 26 -2 0 14Z" fill="${c}" fill-opacity="${fill}" stroke="${c}" stroke-width="${3 / s}"/>`;
const broken = (x, y, s = 1, c = COL.red, gap = 0) => `<g transform="translate(${x} ${y}) scale(${s})" stroke="${c}" stroke-width="${3 / s}" fill="${c}" fill-opacity=".2"><path transform="translate(${-gap} 0) rotate(${-gap})" d="M0 14 C-26 -2 -14 -22 0 -8 L-5 0 L4 5 L0 14Z"/><path transform="translate(${gap} 0) rotate(${gap})" d="M0 14 C26 -2 14 -22 0 -8 L-5 0 L4 5 L0 14Z"/></g>`;
const phone = (x, y, s = 1, c = COL.white, ring = 0, screen = '') => `<g transform="translate(${x} ${y}) scale(${s}) rotate(${ring ? Math.sin(ring * 60) * 8 : 0})" stroke="${c}" stroke-width="${3.5 / s}" fill="#000"><rect x="-13" y="-24" width="26" height="48" rx="6"/>${screen}<path d="M-4 18 h8"/>${ring ? `<path d="M-22 -14 q-6 10 0 20 M22 -14 q6 10 0 20 M-30 -20 q-9 16 0 32 M30 -20 q9 16 0 32" fill="none" stroke="${COL.red}"/>` : ''}</g>`;
function bubble(x, y, text, o = {}) {
  const fs = o.fs || 22, c = o.c || COL.white, w = o.w || Math.max(60, [...text].length * fs * .52 + 34), h = fs + 26;
  const tail = o.tail === 'right' ? `M${w / 2 - 30} ${h / 2} l18 16 l-2 -16` : o.tail === 'none' ? '' : `M${-w / 2 + 30} ${h / 2} l-18 16 l2 -16`;
  const sc = o.pop == null ? 1 : easeBack(o.pop);
  return `<g transform="translate(${x} ${y}) scale(${sc})" opacity="${o.pop == null ? 1 : clamp(o.pop * 3)}"><rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="${h / 2}" fill="${o.fill || '#000'}" stroke="${c}" stroke-width="3.5"/><path d="${tail}" fill="#000" stroke="${c}" stroke-width="3.5" stroke-linejoin="round"/><text x="0" y="${fs * .36}" text-anchor="middle" direction="rtl" font-family="Tajawal" font-weight="800" font-size="${fs}" fill="${o.tc || c}" stroke="none">${esc(text)}</text></g>`;
}
const thought = (x, y, w, h, inner, c = COL.white, sx = 0, sy = 0) => `<g stroke="${c}" stroke-width="3.5" fill="#000"><circle cx="${sx}" cy="${sy}" r="5"/><circle cx="${lerp(sx, x, .4)}" cy="${lerp(sy, y + h / 2, .4)}" r="8"/><path d="M${x - w / 2 + 20} ${y + h / 2} q-30 -6 -24 -${h / 2} q-16 -${h / 2} 18 -${h / 2 + 4} q20 -${h / 3} 50 -6 q30 -16 ${w - 90} 4 q34 2 30 ${h / 2} q14 ${h / 2} -20 ${h / 2 + 6} q-30 14 -${w - 100} 0 z" fill="#000"/></g><g transform="translate(${x} ${y})">${inner}</g>`;
const desk = (x, c = COL.white, glow = 0) => `<g stroke="${c}" stroke-width="4" fill="none"><path d="M${x - 70} 330 H${x + 90} M${x - 55} 330 V430 M${x + 75} 330 V430"/><path d="M${x - 10} 330 l10 -55 h70 l-8 55z" fill="#000"/><path d="M${x + 5} 315 l5 -30 h48" stroke-opacity="${.4 + glow * .6}" stroke="${COL.cyan}"/></g>`;
const chair = (x) => `<path d="M${x - 30} 340 V430 M${x - 30} 340 H${x + 20} V430 M${x - 30} 340 V270" stroke="${COL.grey}" stroke-width="4" fill="none"/>`;
const couch = (x, w = 300, c = COL.grey) => `<g stroke="${c}" stroke-width="4" fill="none"><path d="M${x - w / 2} 430 V360 H${x + w / 2} V430 M${x - w / 2 - 20} 430 V330 q10 -10 20 0 V360 M${x + w / 2 + 20} 430 V330 q-10 -10 -20 0 V360 M${x - w / 2} 330 V290 H${x + w / 2} V330"/></g>`;
const house = (x, y = 430, s = 1, c = COL.white, open = 0) => `<g transform="translate(${x} ${y}) scale(${s})" stroke="${c}" stroke-width="${4 / s}" fill="none"><path d="M-90 -170 L0 -250 L90 -170 M-75 -183 V0 H75 V-183"/><rect x="-28" y="-110" width="56" height="110" fill="#000"/><path d="M-28 -110 L${-28 + 56 * (1 - open)} ${-110 + 10 * open} V${-10 * open} L-28 0" fill="#000"/><circle cx="${18 - 40 * open}" cy="-55" r="4" fill="${c}"/></g>`;
const clock = (x, y, r, h, m, c = COL.white) => { const ah = (h % 12 + m / 60) / 12 * Math.PI * 2 - Math.PI / 2, am = m / 60 * Math.PI * 2 - Math.PI / 2; return `<g stroke="${c}" stroke-width="4" fill="#000"><circle cx="${x}" cy="${y}" r="${r}"/>${[...Array(12)].map((_, i) => { const a = i / 12 * Math.PI * 2; return `<path d="M${x + Math.cos(a) * r * .82} ${y + Math.sin(a) * r * .82} L${x + Math.cos(a) * r * .92} ${y + Math.sin(a) * r * .92}" stroke-width="2.5"/>`; }).join('')}<path d="M${x} ${y} L${x + Math.cos(ah) * r * .5} ${y + Math.sin(ah) * r * .5}" stroke-width="5"/><path d="M${x} ${y} L${x + Math.cos(am) * r * .75} ${y + Math.sin(am) * r * .75}"/></g>`; };
const sun = (x, y, r, c = COL.gold, rot = 0) => `<g stroke="${c}" stroke-width="4" fill="none"><circle cx="${x}" cy="${y}" r="${r}"/>${[...Array(12)].map((_, i) => { const a = i / 12 * Math.PI * 2 + rot; return `<path d="M${x + Math.cos(a) * r * 1.35} ${y + Math.sin(a) * r * 1.35} L${x + Math.cos(a) * r * 1.75} ${y + Math.sin(a) * r * 1.75}"/>`; }).join('')}</g>`;
const moon = (x, y, r, c = COL.gold) => `<path d="M${x + r * .3} ${y - r} A${r} ${r} 0 1 0 ${x + r} ${y + r * .55} A${r * .8} ${r * .8} 0 1 1 ${x + r * .3} ${y - r}Z" stroke="${c}" stroke-width="4" fill="${c}" fill-opacity=".12"/>`;
const star = (x, y, s = 1, c = COL.gold, o = 1) => `<path opacity="${o}" transform="translate(${x} ${y}) scale(${s})" d="M0 -14 L4 -4 L14 0 L4 4 L0 14 L-4 4 L-14 0 L-4 -4Z" stroke="${c}" stroke-width="${2.5 / s}" fill="${c}" fill-opacity=".3"/>`;
const snow = (x, y, s = 1, c = COL.cyan) => `<g transform="translate(${x} ${y}) scale(${s})" stroke="${c}" stroke-width="${3 / s}">${[0, 60, 120].map(a => `<path transform="rotate(${a})" d="M0 -14 V14 M-5 -10 L0 -6 L5 -10 M-5 10 L0 6 L5 10"/>`).join('')}</g>`;
const mark = (x, y, ch, s = 1, c = COL.red) => `<text x="${x}" y="${y}" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="${70 * s}" fill="${c}" stroke="none">${ch}</text>`;
const bigX = (x, y, r, p = 1, c = COL.red) => `<g stroke="${c}" stroke-width="9" stroke-linecap="round" fill="none" opacity="${clamp(p * 3)}"><path d="M${x - r} ${y - r} L${x - r + 2 * r * ease(p * 2)} ${y - r + 2 * r * ease(p * 2)}"/><path d="M${x + r} ${y - r} L${x + r - 2 * r * ease(p * 2 - 1)} ${y - r + 2 * r * ease(p * 2 - 1)}"/></g>`;
const brain = (x, y, s = 1, c = COL.purple, glow = 0) => `<g transform="translate(${x} ${y}) scale(${s})" stroke="${c}" stroke-width="${3.5 / s}" fill="${c}" fill-opacity="${.1 + glow * .2}"><path d="M0 -40 C-18 -56 -50 -48 -48 -22 C-70 -16 -70 16 -50 24 C-60 44 -38 64 -18 54 C-10 70 0 66 0 56 Z M0 -40 C18 -56 50 -48 48 -22 C70 -16 70 16 50 24 C60 44 38 64 18 54 C10 70 0 66 0 56"/><path d="M-26 -14 q12 10 0 22 M26 -14 q-12 10 0 22" fill="none"/>${[...Array(8)].map((_, i) => { const a = i / 8 * Math.PI * 2 + .3; return `<path d="M${Math.cos(a) * 80} ${Math.sin(a) * 72} l${Math.cos(a) * 14 * glow} ${Math.sin(a) * 14 * glow}" fill="none"/>`; }).join('')}</g>`;
const lockI = (x, y, s = 1, c = COL.red) => `<g transform="translate(${x} ${y}) scale(${s})" stroke="${c}" stroke-width="${4 / s}" fill="#000"><rect x="-26" y="-6" width="52" height="44" rx="8"/><path d="M-16 -6 V-20 a16 16 0 0 1 32 0 V-6" fill="none"/><circle cx="0" cy="14" r="5"/></g>`;
const calendar = (x, y, s = 1, n = '30', c = COL.gold) => `<g transform="translate(${x} ${y}) scale(${s})" stroke="${c}" stroke-width="${4 / s}" fill="#000"><rect x="-60" y="-50" width="120" height="110" rx="12"/><path d="M-60 -20 H60 M-30 -64 V-38 M30 -64 V-38"/><text x="0" y="45" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="54" fill="${c}" stroke="none">${n}</text></g>`;
const product = (x, y, h, glow = 1) => { const w = h * .764; return `<g opacity="${glow}"><rect x="${x - w / 2 - 10}" y="${y - h / 2 - 10}" width="${w + 20}" height="${h + 20}" rx="18" fill="#141016" stroke="${COL.gold}" stroke-width="4"/><image href="product.png" x="${x - w / 2}" y="${y - h / 2}" width="${w}" height="${h}" preserveAspectRatio="xMidYMid slice"/></g>`; };
const bio = (x, y, c = COL.pink) => `<g stroke="${c}" stroke-width="4" fill="#000"><rect x="${x - 85}" y="${y - 55}" width="170" height="110" rx="12"/><circle cx="${x - 40}" cy="${y - 10}" r="18" stroke="${COL.white}"/><path d="M${x - 62} ${y + 30} q22 -24 44 0" stroke="${COL.white}" fill="none"/><text x="${x + 35}" y="${y}" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="30" fill="${COL.white}" stroke="none">Bio</text><path d="M${x + 35} ${y + 40} V${y + 14} m-10 10 l10 -10 l10 10" stroke="${COL.white}" fill="none"/></g>`;
const lamp = (x, y, on = 1) => `<g><path d="M${x} 0 V${y - 40}" stroke="${COL.grey}" stroke-width="3"/><path d="M${x - 40} ${y} L${x - 20} ${y - 40} H${x + 20} L${x + 40} ${y}Z" stroke="${COL.gold}" stroke-width="4" fill="#000"/><path d="M${x - 40} ${y} L${x - 130} 430 H${x + 130} L${x + 40} ${y}Z" fill="${COL.gold}" fill-opacity="${.13 * on}" stroke="none"/></g>`;
const crown = (x, y, s = 1, c = COL.gold) => `<path transform="translate(${x} ${y}) scale(${s})" d="M-24 10 L-28 -18 L-12 -4 L0 -24 L12 -4 L28 -18 L24 10Z" stroke="${c}" stroke-width="${4 / s}" fill="${c}" fill-opacity=".25"/>`;
const dots = (x, y, t, c = COL.cyan, s = 1) => [0, 1, 2].map(i => `<circle cx="${x + (i - 1) * 22 * s}" cy="${y - Math.max(0, Math.sin(t * 7 - i * .9)) * 8}" r="${7 * s}" fill="${c}"/>`).join('');
const bigWord = (txt, c, p, y = 210) => `<text x="260" y="${y}" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="${130 + 20 * ease(p)}" fill="${c}" fill-opacity="${.22 * ease(p * 2)}" stroke="${c}" stroke-opacity="${.55 * ease(p * 2)}" stroke-width="2">${txt}</text>`;

// ============================================================
// المحرك
// ============================================================
function setupVideo(cfg) {
  const T = window.TIMING; const words = T.words;
  // ربط المشاهد بالكلمات: كل مشهد يبدأ بعبارة
  let pos = 0;
  const norm = s => s.replace(/[^؀-ۿ0-9]|[،؛؟]/g, '');
  cfg.scenes.forEach(sc => {
    const first = sc.at.split(' ').map(norm);
    for (let i = pos; i < words.length; i++) {
      if (first.every((f, k) => words[i + k] && norm(words[i + k].w) === f)) { sc.wi = i; pos = i + 1; break; }
    }
    if (sc.wi == null) throw new Error('scene not found: ' + sc.at);
  });
  cfg.scenes.forEach((sc, i) => {
    sc.t0 = i === 0 ? 0 : words[sc.wi].t - 0.05;
    const nx = cfg.scenes[i + 1];
    sc.wEnd = nx ? nx.wi : words.length;
    sc.t1 = nx ? words[nx.wi].t - 0.05 : T.duration;
  });
  const hl = new Set(cfg.highlight.map(norm));
  const END = T.duration + 0.15, TOTAL = END + 3.2;
  window.TOTAL = TOTAL; window.SCN = cfg.scenes.map(s => ({ t: s.t0, f: !!s.flash, cta: !!s.cta })); window.VEND = T.duration;
  document.getElementById('title').innerHTML = cfg.title;
  const ctaAt = cfg.scenes.find(s => s.cta);

  window.render = function (t) {
    const $ = id => document.getElementById(id);
    const endA = ease((t - END) / 0.5);
    $('end').style.opacity = endA;
    $('ring').style.background = `conic-gradient(#F3C969 ${clamp((t - END) / 1.4) * 360}deg, rgba(243,201,105,.15) 0)`;
    $('title').style.opacity = 1 - endA;
    $('title').style.transform = `scale(${1 + Math.sin(t * 2.4) * 0.012})`;
    // المشهد الحالي
    let si = 0; cfg.scenes.forEach((s, i) => { if (t >= s.t0) si = i; });
    const sc = cfg.scenes[si], lt = t - sc.t0, dur = sc.t1 - sc.t0;
    const ctx = {
      t, lt, dur, p: clamp(lt / dur),
      w: k => words[sc.wi + k] ? words[sc.wi + k].t - sc.t0 : dur,       // وقت الكلمة k داخل المشهد
      after: k => clamp((lt - ctx.w(k)) / 0.35),                         // تقدم الظهور بعد الكلمة k
    };
    let inner = '';
    try { inner = sc.draw(ctx); } catch (e) { inner = ''; console.error(e); }
    const enter = ease(lt / 0.22);
    if (cfg.pro) {
      // مونتاج احترافي: دفع كاميرا، ضربة زوم، انتقال سريع بضبابية حركة، نبضة على الكلمات المهمة
      const dir = si % 2 ? -1 : 1, cam = sc.cam || (si % 3 === 2 ? 'out' : 'in');
      const push = cam === 'out' ? 1.1 - 0.08 * ease(ctx.p) : 1 + 0.09 * ease(ctx.p);
      const punch = sc.flash ? 1 + 0.22 * (1 - ease(lt / 0.35)) : 1;
      let beat = 1; for (const w of words) if (hl.has(norm(w.w)) && t >= w.t && t < w.t + .25) beat = 1 + .035 * (1 - (t - w.t) / .25);
      const tin = clamp(lt / 0.2), slide = (1 - ease(tin)) * 140 * dir, drift = Math.sin(t * .6) * 6 + (ctx.p - .5) * 14 * dir;
      $('scene').style.filter = tin < 1 ? `blur(${(1 - tin) * 9}px) drop-shadow(0 0 3px rgba(255,255,255,.3))` : '';
      $('scene').innerHTML = `<g transform="translate(${260 + slide + drift} 235) scale(${push * punch * beat}) translate(-260 -235)" opacity="${clamp(tin * 2) * (1 - endA)}">${inner}</g>`;
      // خلفية: جزيئات بوكيه + خط ضوء عند الانتقال
      const bc = sc.color || '#FF6FA5';
      $('bg').innerHTML = [...Array(22)].map((_, i) => { const sp = .15 + (i * 37 % 10) / 40, y = (960 - ((t * 40 * sp * 3 + i * 97) % 1060)); const x = (i * 131 % 540) + Math.sin(t * sp + i) * 20; const r = 2 + (i * 7 % 9);
        return `<circle cx="${x}" cy="${y}" r="${r}" fill="${i % 3 ? bc : '#F3C969'}" opacity="${.05 + (i % 4) * .03}" filter="url(#bk)"/>`; }).join('') +
        `<defs><filter id="sb"><feGaussianBlur stdDeviation="18"/></filter><filter id="bk"><feGaussianBlur stdDeviation="2.5"/></filter><linearGradient id="sw" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="${bc}" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>` +
        (lt < .35 && si > 0 ? `<rect x="${-300 + ease(lt / .35) * 1100 * (dir > 0 ? 1 : 1)}" y="-100" width="200" height="1160" fill="url(#sw)" filter="url(#sb)" transform="skewX(-14)" opacity="${1 - lt / .35}"/>` : '') +
        `<ellipse cx="270" cy="${540 + Math.sin(t * .8) * 10}" rx="300" ry="260" fill="${bc}" opacity="${.05 + .02 * Math.sin(t * 2)}" filter="url(#gl)"/><defs><filter id="gl"><feGaussianBlur stdDeviation="60"/></filter></defs>`;
    } else {
    const zoom = 1 + 0.035 * ctx.p;
    $('scene').innerHTML = `<g transform="translate(260 235) scale(${(0.94 + 0.06 * enter) * zoom}) translate(-260 -235)" opacity="${enter * (1 - endA)}">${inner}</g>`;
    }
    // الوميض
    const fl = sc.flash ? (lt < .1 ? lt / .1 : clamp(1 - (lt - .1) / .8)) : 0;
    $('flash').style.opacity = fl * .8;
    if (sc.flash) $('flash').style.background = `radial-gradient(ellipse at 50% 50%, transparent 30%, ${sc.flash}55 70%, ${sc.flash}aa 100%)`;
    // الكابشن: الكلمة الحالية
    let cw = null; for (const w of words) if (t >= w.t - 0.02) cw = w;
    const cap = $('cap');
    if (cw && t < END) {
      const isHl = hl.has(norm(cw.w));
      const c = isHl ? (sc.color || '#FFD54A') : '#fff';
      cap.textContent = cw.w.replace(/["]/g, '');
      cap.style.color = c;
      cap.style.opacity = ease((t - cw.t) / 0.08);
      cap.style.transform = cfg.pro ? `scale(${0.7 + 0.3 * easeBack((t - cw.t) / 0.16)}) rotate(${isHl ? (1 - clamp((t - cw.t) / .2)) * -4 : 0}deg)` : `scale(${0.85 + 0.15 * easeBack((t - cw.t) / 0.18)})`;
      cap.style.textShadow = isHl ? `0 0 18px ${c}, 0 3px 0 #000` : '0 3px 0 #000';
    } else cap.style.opacity = 0;
    $('cta').style.opacity = ctaAt && t >= ctaAt.t0 ? ease((t - ctaAt.t0) / 0.4) * (1 - endA) : 0;
  };
  window.render(0);
}
