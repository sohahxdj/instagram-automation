// يتحقق من المكتبة: حقول ناقصة، روابط مكسورة، صيغ الجنس. تشغيل: node scripts/validate-library.js
const lib = require("../lib/library");
const errors = [];
const cats = new Set(lib.categories.map((c) => c.id)), prins = new Set(lib.principles.map((p) => p.id)), srcs = new Set(lib.sources.map((s) => s.id));
const ids = new Set();
const checkG = (where, s) => { const open = (s.match(/\{/g) || []).length, close = (s.match(/\}/g) || []).length; if (open !== close) errors.push(`${where}: braces mismatch in «${s}»`);
  for (const m of s.match(/\{[^{}]*\}/g) || []) if (m !== "{name}" && m.split("|").length !== 2) errors.push(`${where}: bad gender token ${m}`); };
for (const p of lib.principles) for (const s of p.src) if (!srcs.has(s)) errors.push(`principle ${p.id}: unknown source ${s}`);
for (const s of lib.situations) {
  if (ids.has(s.id)) errors.push(`duplicate id ${s.id}`); ids.add(s.id);
  if (!cats.has(s.cat)) errors.push(`${s.id}: unknown category ${s.cat}`);
  for (const f of ["t", "brain"]) if (!s[f]) errors.push(`${s.id}: missing ${f}`);
  for (const f of ["q", "now", "say", "avoid", "after", "p"]) if (!Array.isArray(s[f]) || !s[f].length) errors.push(`${s.id}: empty ${f}`);
  if (!Array.isArray(s.age) || s.age.length !== 2 || s.age[0] >= s.age[1]) errors.push(`${s.id}: bad age range`);
  for (const a of s.avoid || []) if (!Array.isArray(a) || a.length !== 2) errors.push(`${s.id}: avoid entries must be [phrase, why]`);
  for (const p of s.p || []) if (!prins.has(p)) errors.push(`${s.id}: unknown principle ${p}`);
  for (const t of [...s.say, ...s.now, ...s.after, ...(s.young ? [s.young] : [])]) checkG(s.id, t);
}
let nPh = 0; const phIds = new Set();
for (const c of lib.phrases) { if (phIds.has(c.id)) errors.push(`dup phrase group ${c.id}`); phIds.add(c.id); for (const it of c.items) { nPh++; if (!it.t) errors.push(`${c.id}: empty phrase`); checkG(c.id, it.t); } }
for (const p of lib.plans) for (const st of p.stages) { if (!st.title || !st.do.length) errors.push(`${p.id}: bad stage`); for (const t of [...st.say, ...st.night]) checkG(p.id, t); }
const perCat = {}; for (const s of lib.situations) perCat[s.cat] = (perCat[s.cat] || 0) + 1;
console.log(`المواقف: ${lib.situations.length} | الجمل الجاهزة: ${nPh} في ${lib.phrases.length} مجموعة | الخطط: ${lib.plans.length} | المبادئ: ${lib.principles.length}`);
for (const c of lib.categories) console.log(`  ${c.emoji} ${c.name}: ${perCat[c.id] || 0}`);
if (errors.length) { console.error("\nERRORS:\n" + errors.join("\n")); process.exit(1); }
console.log("\nLibrary OK ✓");
