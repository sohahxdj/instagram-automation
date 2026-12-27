// Adult neon characters built from Open Peeps (CC0 art, MIT package) parts.
// peep({body:'standing/ShirtColorPants', head:'Hijab', face:'Smile', beard:null, c:'#FF6FA5', x, y, h, flip, alpha})
(function () {
  const D = window.PEEPS;
  const recolor = (svg, o) => svg
    .replace(/(fill|stroke)="(?!#00000[1-8]|none|url)([^"]+)"/g, (m, a, v) => {
      if (a === 'stroke') return 'stroke="#000001"';
      const s = v.toLowerCase();
      if (s === '#000' || s === 'black' || s === '#000000' || s === '#191847' || s === '#1f1f1f') return 'fill="#000001"';
      return 'fill="#000007"';
    })
    .replace(/#000001/g, o.line).replace(/#000002/g, o.skin).replace(/#000003/g, o.hair)
    .replace(/#000004/g, o.pants).replace(/#000005/g, o.shoes).replace(/#000006/g, o.top).replace(/#000007/g, o.cloth2).replace(/#000008/g, o.outer);
  const tint = (hex, k) => { const n = parseInt(hex.slice(1), 16); const r = n >> 16, g = (n >> 8) & 255, b = n & 255; const m = v => Math.round(v * k).toString(16).padStart(2, '0'); return '#' + m(r) + m(g) + m(b); };
  window.peep = function (o) {
    const c = o.c || '#FF6FA5';
    const col = { line: c, skin: o.skin || tint(c, .16), hair: o.hairC || tint(c, .32), pants: o.pants || tint(c, .1), shoes: tint(c, .22), top: o.top || tint(c, .5), outer: o.outer || tint(c, .26), cloth2: tint(c, .14), ...(o.pal || {}) };
    const bk = 'body/' + o.body, B = D.parts[bk], nk = D.necks[bk];
    const [, , bw, bh] = B.vb.split(' ').map(Number);
    const neckX = (nk[1] + nk[2]) / 2, neckY = nk[0], hs = (o.headScale || 1) * (nk[2] - nk[1]) / 130;
    const part = (k, tr, off) => { const p = D.parts[k]; return p ? `<g fill="${col.line}" transform="${tr} ${off || ''}">${recolor(p.svg, col)}</g>` : ''; };
    const head =
      part('head/' + o.head, 'translate(342 190)', D.off.hair[o.head]) +
      part('face/' + (o.face || 'Calm'), 'translate(531 366)') +
      (o.beard ? part('beard/' + o.beard, 'translate(495 518)', D.off.beard[o.beard]) : '') +
      (o.acc ? part('accessory/' + o.acc, 'translate(419 421)', D.off.acc[o.acc]) : '');
    const fig = `<g fill="${col.line}">${recolor(B.svg, col)}</g>` +
      `<g transform="translate(${neckX + (o.hx || 0)} ${neckY + (o.hy || 18)}) scale(${hs}) rotate(${(o.tilt || 0) + (o.t != null ? Math.sin(o.t * 1.7 + (o.x || 0)) * 2.5 : 0)}) translate(-608 -639)">${head}</g>`;
    const s = (o.h || 300) / (bh + 470), fx = o.flip ? -1 : 1;
    const t = o.t || 0, br = o.t != null ? 1 + Math.sin(t * 2.2 + (o.x || 0)) * .008 : 1;
    const bob = o.walk ? -Math.abs(Math.sin(t * 7)) * 6 : 0, lean = o.walk ? Math.sin(t * 7) * 1.5 : (o.lean || 0);
    return `<g opacity="${o.alpha == null ? 1 : o.alpha}" transform="translate(${o.x || 0} ${(o.y || 430) + bob}) rotate(${lean}) scale(${s * fx} ${s * br}) translate(${-bw / 2} ${-bh})" style="${o.noglow ? '' : `filter:drop-shadow(0 0 ${3 / s}px ${c}aa)`}">${fig}</g>`;
  };
})();
