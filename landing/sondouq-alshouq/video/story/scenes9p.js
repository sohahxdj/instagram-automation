// sample: adult characters (peeps) — v9 opening scenes
const W = COL.woman, M = COL.man;
const F = { neutral: 'Calm', happy: 'Smile', laugh: 'SmileLOL', sad: 'Solemn', cry: 'ConcernedFear', angry: 'Angry', love: 'LoveGrinTeeth', shock: 'Awe', smirk: 'Cheeky', bored: 'Tired', think: 'Suspicious', stress: 'Hectic' };
const wife = (o) => peep({ head: 'Hijab', c: W, h: 330, t: window.__t, ...o, face: F[o.face] || o.face || 'Calm' });
const man = (o) => peep({ head: 'ShortOne', beard: 'Full', c: M, h: 345, t: window.__t, ...o, face: F[o.face] || o.face || 'Calm' });
const floor = `<ellipse cx="260" cy="432" rx="250" ry="14" fill="url(#fl)"/><defs><radialGradient id="fl"><stop offset="0" stop-color="#ff6fa5" stop-opacity=".35"/><stop offset="1" stop-color="#ff6fa5" stop-opacity="0"/></radialGradient></defs>`;
const shake = (lt, dur = .45, amp = 14) => { const k = 1 - clamp(lt / dur); return `translate(${Math.sin(lt * 90) * amp * k} ${Math.cos(lt * 70) * amp * k})`; };
const adi = (x, y, p, fs = 30) => bubble(x, y, 'عادي', { c: COL.grey, fs, tail: 'left', pop: p });
setupVideo({
  pro: true,
  title: `أخطر كلمة<br><span class="p">تقولينها لزوجك</span><br><span class="bar">وتقولينها كل يوم! 😱</span>`,
  highlight: ['تبعده', '"عادي".', 'أفرق'],
  scenes: [
    { at: 'فيه كلمة', color: COL.red, flash: COL.red, draw: c => { window.__t = c.t; const hit = c.lt > c.w(9);
      return `<g transform="${hit ? shake(c.lt - c.w(9)) : ''}">` + floor +
        wife({ x: 130, body: 'standing/PointingFingerColorPants', face: 'angry' }) +
        man({ x: hit ? 400 + ease((c.lt - c.w(9)) / .8) * 60 : 390, body: hit ? 'standing/WalkingColorPants' : 'standing/ShirtColorPants', face: hit ? 'sad' : 'shock', flip: true }) +
        (hit ? broken(390, 90, 1.6, COL.red, 8) : '') + `</g>`; } },
    { at: 'يتأخر', color: COL.grey, draw: c => (window.__t = c.t, '') + floor + clock(440, 70, 44, 11, 45, COL.red) + moon(80, 60, 26) +
        wife({ x: 150, body: 'standing/CrossArmColorPants', face: 'bored' }) +
        man({ x: lerp(560, 380, ease(c.lt / .8)), body: 'standing/WalkingColorPants', walk: c.lt < .8, face: 'neutral', flip: true }) + adi(220, 140, (c.lt - c.w(1)) / .3) },
    { at: 'وهو يفهم', color: COL.red, draw: c => (window.__t = c.t, '') + floor + man({ x: 150, body: 'standing/RestingColorPants', face: 'Concerned' }) +
        thought(350, 130, 260, 150, `<text x="0" y="12" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="34" fill="${COL.red}">ما أفرق معها 💔</text>`, COL.red, 230, 220) },
    { at: 'بدل "عادي"', color: COL.pink, draw: c => (window.__t = c.t, '') + floor +
        wife({ x: 140, body: 'standing/ShirtColorPants', face: 'happy' }) + man({ x: 390, body: 'standing/ShirtColorPants', face: c.lt > c.w(5) ? 'love' : 'neutral', flip: true }) +
        bubble(250, 70, 'تأخرت.. والبيت كان ناقصه شي 🤍', { c: COL.pink, fs: 21, tail: 'left', pop: (c.lt - c.w(3)) / .3 }) },
  ],
});
