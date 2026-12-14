// تصميم نوع 4 — طقم الشخصيات (SVG): الزوجة بحجاب وعباية، والزوج بثوب وشماغ أبيض وعقال
// كل دالة ترجع SVG مرسوم حول (0,0) = بين القدمين، وارتفاع الشخصية ~ 300 وحدة (s=1)
const C = {
  ink: '#3A1D2E', skinW: '#F4D3C2', skinH: '#E5B898', blush: '#F2A7BB',
  hijab: '#B0456F', hijab2: '#D98BA0', abaya: '#3A1D2E', abaya2: '#5A2B45',
  thobe: '#FBFAF7', thobe2: '#E9E4DC', agal: '#1E1418', beard: '#3B2A25'
};
function eyes(x, y, e, t) {
  const blink = ((t * 10) | 0) % 41 === 0;
  if (blink || e === 'sleep') return `<path d="M${x - 15} ${y}q5 3 10 0M${x + 5} ${y}q5 3 10 0" stroke="${C.ink}" stroke-width="2.6" fill="none" stroke-linecap="round"/>`;
  if (e === 'love') return `${heart(x - 10, y - 1, .62, '#C2577A')}${heart(x + 10, y - 1, .62, '#C2577A')}`;
  if (e === 'happy') return `<path d="M${x - 15} ${y + 1}q5 -6 10 0M${x + 5} ${y + 1}q5 -6 10 0" stroke="${C.ink}" stroke-width="2.8" fill="none" stroke-linecap="round"/>`;
  const r = e === 'surprised' ? 4.2 : 3.4;
  let s = `<ellipse cx="${x - 10}" cy="${y}" rx="${r}" ry="${r + .8}" fill="${C.ink}"/><ellipse cx="${x + 10}" cy="${y}" rx="${r}" ry="${r + .8}" fill="${C.ink}"/>`;
  s += `<circle cx="${x - 9}" cy="${y - 1.4}" r="1.2" fill="#fff"/><circle cx="${x + 11}" cy="${y - 1.4}" r="1.2" fill="#fff"/>`;
  if (e === 'tired') s += `<path d="M${x - 15} ${y - 3}h10M${x + 5} ${y - 3}h10" stroke="${C.ink}" stroke-width="2.4" stroke-linecap="round"/>`;
  return s;
}
function brows(x, y, e) {
  const k = { angry: [5, -5], sad: [-4, 4], surprised: [-3, -3], worried: [-4, 4] }[e] || [0, 0];
  if (e === 'love' || e === 'happy' || e === 'sleep') return '';
  return `<path d="M${x - 16} ${y + k[0] * .5 - 2}L${x - 5} ${y - k[0] * .5 - 2}M${x + 5} ${y + k[1] * .5 - 2}L${x + 16} ${y - k[1] * .5 - 2}" stroke="${C.ink}" stroke-width="2.6" stroke-linecap="round"/>`;
}
function mouth(x, y, e, talk) {
  if (talk) return `<ellipse cx="${x}" cy="${y}" rx="5" ry="${3 + talk * 3}" fill="#7A2C45"/>`;
  switch (e) {
    case 'happy': case 'love': return `<path d="M${x - 9} ${y - 2}q9 11 18 0z" fill="#7A2C45"/>`;
    case 'smile': return `<path d="M${x - 8} ${y - 1}q8 7 16 0" stroke="${C.ink}" stroke-width="2.6" fill="none" stroke-linecap="round"/>`;
    case 'sad': case 'worried': return `<path d="M${x - 7} ${y + 3}q7 -7 14 0" stroke="${C.ink}" stroke-width="2.6" fill="none" stroke-linecap="round"/>`;
    case 'angry': return `<path d="M${x - 8} ${y + 2}q8 -5 16 0" stroke="${C.ink}" stroke-width="2.8" fill="none" stroke-linecap="round"/>`;
    case 'surprised': return `<ellipse cx="${x}" cy="${y + 1}" rx="5" ry="6.5" fill="#7A2C45"/>`;
    default: return `<path d="M${x - 6} ${y}h12" stroke="${C.ink}" stroke-width="2.6" stroke-linecap="round"/>`;
  }
}
// ---------- الزوجة
function wife(o, t) {
  const e = o.e || 'smile', p = o.p || 'down', bob = Math.sin(t * 2.2 + (o.ph || 0)) * 2;
  const talk = o.talk ? Math.abs(Math.sin(t * 13)) : 0;
  let s = `<g transform="translate(${o.x},${o.y}) scale(${o.flip ? -o.s : o.s},${o.s})">`;
  // abaya body
  s += `<path d="M-46 -150 Q-58 -40 -66 0 L66 0 Q58 -40 46 -150 Q0 -170 -46 -150Z" fill="${C.abaya}"/>`;
  s += `<path d="M-6 -150 L-10 0 M6 -150 L10 0" stroke="${C.hijab2}" stroke-width="3" opacity=".7"/>`;
  // arms
  const arm = (d) => `<path d="${d}" stroke="${C.abaya2}" stroke-width="22" stroke-linecap="round" fill="none"/>`;
  const hand = (x, y) => `<circle cx="${x}" cy="${y}" r="10" fill="${C.skinW}"/>`;
  if (p === 'cross') s += arm('M-40 -128 Q-20 -92 26 -100') + arm('M40 -128 Q20 -100 -26 -92') + hand(30, -100) + hand(-30, -92);
  else if (p === 'phone') s += arm('M-40 -128 L-50 -60') + hand(-50, -56) + arm('M40 -128 Q46 -96 20 -112') + hand(16, -114) + `<rect x="2" y="-140" width="24" height="40" rx="5" fill="#241018" stroke="#D4AF72" stroke-width="2"/><rect x="5" y="-136" width="18" height="30" rx="2" fill="#F2B8C9" opacity=".7"/>`;
  else if (p === 'heart' || p === 'cheek') {}
  else if (p === 'wave') s += arm('M-40 -128 L-50 -60') + hand(-50, -56) + arm(`M40 -128 Q60 -150 62 ${-186 + Math.sin(t * 8) * 6}`) + hand(62, -190 + Math.sin(t * 8) * 6);
  else if (p === 'point') s += arm('M-40 -128 L-50 -60') + hand(-50, -56) + arm('M40 -128 L78 -150') + hand(82, -152);
  else s += arm('M-40 -128 L-50 -60') + arm('M40 -128 L50 -60') + hand(-50, -56) + hand(50, -56);
  // head + hijab
  const hy = -205 + bob;
  s += `<path d="M-44 ${hy + 6} C-50 ${hy - 52}, 50 ${hy - 52}, 44 ${hy + 6} L52 ${hy + 64} Q0 ${hy + 84} -52 ${hy + 64}Z" fill="${C.hijab}"/>`;
  s += `<ellipse cx="0" cy="${hy + 4}" rx="31" ry="35" fill="${C.skinW}"/>`;
  s += `<path d="M-33 ${hy - 6} C-30 ${hy - 40}, 30 ${hy - 40}, 33 ${hy - 6} C20 ${hy - 22}, -20 ${hy - 22}, -33 ${hy - 6}Z" fill="${C.hijab}"/>`;
  s += `<path d="M-33 ${hy - 6} C-20 ${hy - 22}, 20 ${hy - 22}, 33 ${hy - 6}" stroke="${C.hijab2}" stroke-width="3" fill="none"/>`;
  s += brows(0, hy - 4, e) + eyes(0, hy + 4, e, t);
  if (e !== 'angry' && e !== 'sad') s += `<ellipse cx="-19" cy="${hy + 16}" rx="6" ry="3.5" fill="${C.blush}" opacity=".6"/><ellipse cx="19" cy="${hy + 16}" rx="6" ry="3.5" fill="${C.blush}" opacity=".6"/>`;
  s += mouth(0, hy + 22, e, talk);
  if (p === 'heart') s += arm('M-40 -128 Q-34 -112 -14 -118') + arm('M40 -128 Q34 -112 14 -118') + heart(0, -122, 1.9, '#E0607E');
  if (p === 'cheek') s += arm('M-40 -128 Q-54 -150 -30 ' + (hy + 20)) + arm('M40 -128 Q54 -150 30 ' + (hy + 20)) + hand(-30, hy + 20) + hand(30, hy + 20);
  return s + `</g>`;
}
// ---------- الزوج
function husband(o, t) {
  const e = o.e || 'neutral', p = o.p || 'down', bob = Math.sin(t * 2 + (o.ph || 1)) * 2;
  const talk = o.talk ? Math.abs(Math.sin(t * 12)) : 0;
  let s = `<g transform="translate(${o.x},${o.y}) scale(${o.flip ? -o.s : o.s},${o.s})">`;
  s += `<path d="M-50 -150 Q-56 -40 -58 0 L58 0 Q56 -40 50 -150 Q0 -168 -50 -150Z" fill="${C.thobe}" stroke="${C.thobe2}" stroke-width="3"/>`;
  s += `<path d="M0 -150 V-96" stroke="${C.thobe2}" stroke-width="3"/><circle cx="0" cy="-128" r="2.5" fill="${C.thobe2}"/><circle cx="0" cy="-112" r="2.5" fill="${C.thobe2}"/>`;
  const arm = (d) => `<path d="${d}" stroke="#D9D1C6" stroke-width="26" stroke-linecap="round" fill="none"/><path d="${d}" stroke="${C.thobe}" stroke-width="21" stroke-linecap="round" fill="none"/>`;
  const hand = (x, y) => `<circle cx="${x}" cy="${y}" r="10" fill="${C.skinH}"/>`;
  if (p === 'phone') s += arm('M-44 -128 L-52 -60') + hand(-52, -56) + arm('M44 -128 Q50 -96 22 -112') + hand(18, -114) + `<rect x="4" y="-140" width="24" height="40" rx="5" fill="#141012"/><rect x="7" y="-136" width="18" height="30" rx="2" fill="#7FB3E0" opacity=".85"/>`;
  else if (p === 'bag') s += arm('M-44 -128 L-52 -60') + hand(-52, -56) + `<rect x="-78" y="-62" width="44" height="34" rx="5" fill="#6B4A3A"/><path d="M-66 -62v-8h20v8" stroke="#6B4A3A" stroke-width="4" fill="none"/>` + arm('M44 -128 L52 -60') + hand(52, -56);
  else if (p === 'open') s += arm('M-44 -128 L-76 -96') + hand(-80, -94) + arm('M44 -128 L76 -96') + hand(80, -94);
  else if (p === 'hug') s += arm('M-44 -128 Q-10 -96 30 -110') + arm('M44 -128 L60 -80') + hand(34, -110) + hand(60, -76);
  else if (p === 'head') s += arm('M-44 -128 L-52 -60') + hand(-52, -56);
  else s += arm('M-44 -128 L-52 -60') + arm('M44 -128 L52 -60') + hand(-52, -56) + hand(52, -56);
  const hy = -205 + bob;
  // shmagh back drape
  s += `<path d="M-46 ${hy - 14} L-60 ${hy + 70} Q-40 ${hy + 80} -30 ${hy + 40} M46 ${hy - 14} L60 ${hy + 70} Q40 ${hy + 80} 30 ${hy + 40}" fill="${C.thobe}" stroke="${C.thobe2}" stroke-width="2.5"/>`;
  s += `<ellipse cx="0" cy="${hy + 6}" rx="30" ry="35" fill="${C.skinH}"/>`;
  // beard
  s += `<path d="M-30 ${hy + 6} Q-30 ${hy + 44} 0 ${hy + 46} Q30 ${hy + 44} 30 ${hy + 6} Q26 ${hy + 28} 0 ${hy + 30} Q-26 ${hy + 28} -30 ${hy + 6}Z" fill="${C.beard}"/>`;
  s += `<path d="M-12 ${hy + 21} Q0 ${hy + 17} 12 ${hy + 21}" stroke="${C.beard}" stroke-width="5" fill="none" stroke-linecap="round"/>`;
  // shmagh top
  s += `<path d="M-48 ${hy + 2} C-52 ${hy - 54}, 52 ${hy - 54}, 48 ${hy + 2} L40 ${hy - 4} C30 ${hy - 26}, -30 ${hy - 26}, -40 ${hy - 4}Z" fill="${C.thobe}" stroke="${C.thobe2}" stroke-width="2.5"/>`;
  s += `<path d="M-40 ${hy - 30} Q0 ${hy - 44} 40 ${hy - 30}" stroke="${C.agal}" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M-38 ${hy - 22} Q0 ${hy - 36} 38 ${hy - 22}" stroke="${C.agal}" stroke-width="6" fill="none" stroke-linecap="round"/>`;
  s += brows(0, hy - 2, e) + eyes(0, hy + 6, e, t);
  s += mouth(0, hy + 26, e === 'neutral' ? 'neutral' : e, talk);
  if (p === 'head') s += arm('M44 -128 Q74 -170 34 ' + (hy - 30)) + hand(32, hy - 32);
  return s + `</g>`;
}
function heart(x, y, s, c, o = 1) { return `<path transform="translate(${x},${y}) scale(${s})" d="M0 5 C-8 -3,-12 -10,-6 -12 C-3 -13,-0.6 -11,0 -9 C0.6 -11,3 -13,6 -12 C12 -10,8 -3,0 5Z" fill="${c}" opacity="${o}"/>`; }
