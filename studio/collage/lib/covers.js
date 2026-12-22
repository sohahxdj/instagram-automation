// Scroll-stopping covers, one per reel: cover.html#key.  Burned into the first frames so TikTok/IG auto-publishing picks them.  Key text stays inside the 3:4 grid crop (|y| < 700).
const D = '#8f0716', K = '#19191c', id = decodeURIComponent(location.hash.slice(1));
const cov = (bg, l1, l2, art, o = {}) => scene({ a: -10, b: 99, bg, pulseIn: 0, pulseOut: 0, cam: () => ({ x: 0, y: 0, s: 1, r: 0 }), build(S) {
  const a = S.layer(1), L = S.layer(1), g = $('div'); art(S, a, L); const f = S.layer(1); g.style.cssText = 'width:1200px;height:1100px;background:linear-gradient(transparent,rgba(8,0,1,.82) 42%,rgba(8,0,1,.97))'; S.add(f, g, { x: 0, y: 560 }, null);
  tagBox(S, f, l1, 0, 285, o.z1 || 150, -5, '#fff', D, -3); const w = $('div', 'w'); w.innerHTML = l2; w.dataset.fit = 1000; w.style.cssText = `font-size:${o.z2 || 330}px;color:#fff;text-shadow:0 0 44px rgba(255,30,45,.95),0 10px 0 #7a0412,0 0 120px rgba(255,0,20,.8)`; S.add(f, w, { x: 0, y: 510, r: -3 }, null);
  tagBox(S, f, 'د. مهــا أحمــد', 0, 690, 50, -5, D, '#fff', 0); } });
const glowEyes = (S, L, pts, r = 26) => pts.forEach(([x, y]) => { const d = $('div'); d.style.cssText = `width:${r * 2}px;height:${r * 1.3}px;border-radius:50%;background:#fff;box-shadow:0 0 30px 16px #ff1c30,0 0 90px 40px rgba(255,0,25,.75)`; S.add(L, d, { x, y }, null); });
const C = {
  '01-almuqarana': () => cov('red', 'لا تفتحيــن', 'حسابهــا!', (S, a, L) => { rays(S, a, 0, -150); S.img(L, 'phone_eye', 60, -60, 1330, null, [50, 60, .6]); }),
  '02-alfutat': () => cov('red', 'عايشــة علــى', 'الفتــات!', (S, a, L) => { rays(S, a, 0, -250); S.img(L, 'plate', 0, -260, 1330, null, [40, 50, .6]); bub(S, L, 'صبــاح الخيــر', 0, -270, 120, -5, { r: -4 }); S.img(L, 'crumb0', -150, -120, 110, null, 0); S.img(L, 'crumb2', 170, -140, 90, null, 0); }),
  '03-aqwa-wahda': () => cov('red', 'قويّــة؟', 'لا.. تعبانــة!', (S, a, L) => { rays(S, a, 0, -200); S.img(L, 'head', 0, 210, 1330, null, [50, 60, .7]); S.svg(L, 60, -380, 10, 10, cracks(460), null); [[-122, -330, 480], [170, -330, 520]].forEach(([x, y, h]) => S.svg(L, x, y, 10, 10, `<path d="M0 0 C16 ${h * .3} -12 ${h * .6} 8 ${h}" fill="none" stroke="#ff1f33" stroke-width="30" stroke-linecap="round"/>`, null)); }),
  '04-albab-almaftuh': () => cov('red', 'يدخــل ويطلــع', 'متى مــا يبي!', (S, a, L) => { rays(S, a, 0, -200); S.img(L, 'head', 0, 180, 1300, null, [50, 60, .7]); door(S, L, 10, -200, 760, () => 1, () => ({ s: 1 })); }),
  '05-alnuskha': () => cov('black', 'يحبّــك انتــي؟', 'ولا القنــاع؟', (S, a, L) => { S.svg(a, 0, -150, 10, 10, `<circle r="560" fill="${D}"/>`, null); S.img(L, 'mask', 20, 0, 1050, null, 0); glowEyes(S, L, [[-206, -204], [40, -268]], 32); }),
  '06-baad-ma-yitghayar': () => cov('black', 'لمتــى', 'تنتظرينــه؟', (S, a, L) => { S.svg(a, 0, -120, 10, 10, `<circle r="600" fill="${D}"/>`, null); S.img(L, 'hourglass', 0, 0, 1150, null, 0); S.img(L, 'head', 0, 190, 480, null, 0); }),
  '07-yikhsarik': () => cov('red', 'مــا يخــاف', 'يخســـرك!', (S, a, L) => { rays(S, a, 80, -250); S.img(L, 'handL', -60, 180, 1350, null, [40, 50, .6]); S.img(L, 'head', 170, -400, 560, null, [40, 50, .6]); }),
  '08-latif': () => cov('black', 'لطيــف مــع الكــل', 'إلا معــك!', (S, a, L) => { rays(S, a, 0, -200, 1250); S.img(L, 'man2red', 235, -130, 760, () => ({ sx: -1 }), 0); S.img(L, 'man2', -235, -130, 760, null, [40, 50, .6]); glowEyes(S, L, [[305, -241]], 22); }, { z1: 125 }),
  '09-yirja3': () => cov('black', 'مــا يرجــع', 'إلا إذا بردتــي', (S, a, L) => { spiral(S, a, 0, -200, 3300, () => ({ r: 20 })); S.img(L, 'head', 0, -330, 620, () => ({ r: 160 }), 0); }),
  '10-altawla': () => cov('red', 'زعلتــي منــه', 'واعتذرتــي؟!', (S, a, L) => { rays(S, a, 0, -250); S.img(L, 'head', 0, -270, 760, () => ({ r: 180 }), [40, 50, .6]); [[205, 0], [335, 0], [165, 0], [15, 0], [245, 0], [295, 0]].forEach(([g]) => finger(S, L, 0, -200, g, 270, 300, -5)); }),
  '11-zawaj': () => cov('red', 'متزوّجيــن..', 'بــدون حــب!', (S, a, L) => { rays(S, a, 0, -200); S.img(L, 'man2', 330, -110, 880, () => ({ sx: -1 }), [36, 46, .6]); S.img(L, 'head', -320, -90, 720, null, [36, 46, .6]); S.svg(L, 0, -250, 10, 10, '<path d="M20 -900 L-70 -560 L60 -320 L-80 -40 L70 220 L-40 700 L160 700 L170 240 L50 -20 L180 -300 L50 -540 L140 -900Z" fill="#080001" stroke="#ff2a38" stroke-width="7"/>', null); }),
  '12-samahti': () => cov('red', 'سامحتيــه؟', 'لا.. تكذبيــن!', (S, a, L) => { rays(S, a, 0, -200); S.img(L, 'head', 0, 210, 1330, null, [50, 60, .7]); S.svg(L, 60, -330, 10, 10, cracks(420), null); plaster(S, L, 'سامحتــك', 0, -105, 700, null, -7); }),
  // --- batch 13-18 (noir cast) ---
  't-shahwa': () => cov('black', 'يبيــك شهــوة', 'ولا يحبــك؟!', (S, a, L) => { full(S, 'p_eyes', () => ({ y: -170, s: 1.1 })); }),
  't-ikhtibarat': () => cov('red', 'قبــل مــا تتعلّقيــن', '5 اختبــارات!', (S, a, L) => { rays(S, a, 0, -250); S.img(L, 'noface', 0, 60, 900, null, [50, 60, .6]); }),
  't-ghair': () => cov('black', 'قــال لــك «انتــي غيــر»؟', 'انتبهــي!', (S, a, L) => { full(S, 'p_blind', () => ({ y: -130, s: 1.1 })); }, { z1: 125 }),
  'neon-03-samt': () => cov('red', 'سكوتــك يوجعــه', 'أكثــر مــن كلامــك!', (S, a, L) => { full(S, 'p_lips', () => ({ y: -150, s: 1.1 })); }),
  'neon-04-istithmar': () => cov('black', 'الرجــل يتمســك', 'باللــي تعــب عليهــا!', (S, a, L) => { full(S, 'p_hat', () => ({ y: -130, s: 1.05 })); }),
  '13-hadiya': () => cov('red', 'جملــة حرمتــك', 'مــن الهدايــا!', (S, a, L) => { full(S, 'p_lips', () => ({ y: -250 })); plaster(S, S.layer(1), 'مــا أبــي شــي', 0, -230, 940, null, -7, .36); }),
  '14-3eed-milad': () => cov('black', 'نســى يومــك..', 'وانتي ساكتــة؟!', (S, a, L) => { moon(S, a, 0, -330, 520, -10); S.img(L, 'raven', -170, -420, 900, null, 0); S.img(L, 'cake', 0, 110, 760, null, 0); }),
  '15-yishtaq': () => cov('black', 'عطيــه فرصــة', 'يفقــدك!', (S, a, L) => { full(S, 'p_mistred', () => ({ y: -120 })); }),
  '16-karim': () => cov('red', 'بخيــل معــك', 'انتــي بــس؟!', (S, a, L) => { rays(S, a, 0, -250); S.img(L, 'noface', 0, 40, 860, null, [50, 60, .6]); S.img(L, 'wallet', 20, 50, 520, () => ({ r: -8 }), [40, 50, .6]); }),
  '17-yitghazzal': () => cov('black', 'مــن اللــي قتــل', 'الغــزل؟!', (S, a, L) => { full(S, 'p_shard', () => ({ y: -260, s: 1.2 })); }),
  '18-yikhtarik': () => cov('black', 'ليــش مــو انتــي', 'رقــم 1؟!', (S, a, L) => { full(S, 'p_hands', () => ({ y: -140, s: 1.05 })); }),
  // --- covers for text reels ---
  't-la-tbadlin': () => cov('red', 'لا تبدّليــن', 'الأدوار!', (S, a, L) => { rays(S, a, 0, -200); S.img(L, 'queen', 0, -240, 1000, null, [50, 60, .7]); }, { z2: 260 }),
  't-tajahul': () => cov('black', 'يتجاهلــك؟', 'لا تلاحقينــه!', (S, a, L) => { S.svg(a, 0, -200, 10, 10, petals(12, 850, 110, D), null); S.img(L, 'phone_off', 60, -90, 1150, null, [50, 60, .6]); bub(S, L, 'وينــك؟', -120, -420, 100, -5, { r: -14 }); bub(S, L, 'رد علــي..', -80, -240, 100, -5, { r: -14 }); bub(S, L, '؟؟؟', -40, -60, 100, -5, { r: -14 }); }),
  't-raghabat': () => cov('black', 'رغبــات الرجــل', 'العميقــة!', (S, a, L) => { rays(S, a, 0, -200, 1250); S.img(L, 'man2red', 0, 30, 1120, null, 0); glowEyes(S, L, [[-104, -132]], 32); }),
  't-dala3': () => cov('red', 'دلعــك الزايــد', 'يطفيــه!', (S, a, L) => { rays(S, a, 0, -200); S.img(L, 'man2', 0, 0, 1050, null, [50, 60, .7]); S.img(L, 'ice', 0, -560, 1500, null, 0); }),
  't-3ashiqa': () => cov('black', 'ليــه العشيقــة', 'تسعــده أكثــر؟', (S, a, L) => { S.svg(a, 0, -200, 10, 10, `<circle r="620" fill="#5a000b"/>`, null); const i = $('img'); i.src = 'img/shush.png'; i.style.width = '1250px'; S.add(L, i, { x: 0, y: -60 }, null); }),
  't-layl': () => cov('black', 'يرســل لــك', 'بــس بالليــل؟!', (S, a, L) => { S.svg(a, 0, -200, 10, 10, petals(12, 850, 110, D), null); S.img(L, 'phone_off', 60, -90, 1150, null, [50, 60, .6]); bub(S, L, 'صاحيــة؟ 🌙', -90, -300, 125, -5, { r: -14 }); }),
  't-kizba': () => cov('red', '«تجاهليــه بيرجــع»', 'كذبــــة!', (S, a, L) => { rays(S, a, 0, -200); S.img(L, 'mask', 20, 0, 1050, null, 0); glowEyes(S, L, [[-206, -204], [40, -268]], 32); }, { z1: 125 }),
  't-yiqarnich': () => cov('red', 'يقارنــك', 'بغيــرك؟!', (S, a, L) => { rays(S, a, 0, -200); S.img(L, 'mirror', 40, 20, 900, null, [50, 60, .6]); }),
};
C[id](); start();
