// Checks the library for broken references and missing fields. Run: node scripts/validate-library.js
const lib = require("../lib/library");

const errors = [];
const cats = new Set(lib.categories.map((c) => c.id));
const prins = new Set(lib.principles.map((p) => p.id));
const srcs = new Set(lib.sources.map((s) => s.id));
const ids = new Set();

for (const p of lib.principles) for (const s of p.src) if (!srcs.has(s)) errors.push(`principle ${p.id}: unknown source ${s}`);

for (const s of lib.situations) {
  if (ids.has(s.id)) errors.push(`duplicate id ${s.id}`);
  ids.add(s.id);
  if (!cats.has(s.cat)) errors.push(`${s.id}: unknown category ${s.cat}`);
  for (const f of ["t", "brain"]) if (!s[f]) errors.push(`${s.id}: missing ${f}`);
  for (const f of ["q", "now", "say", "avoid", "after", "p"]) if (!Array.isArray(s[f]) || !s[f].length) errors.push(`${s.id}: empty ${f}`);
  if (!Array.isArray(s.age) || s.age.length !== 2 || s.age[0] >= s.age[1]) errors.push(`${s.id}: bad age range`);
  for (const a of s.avoid || []) if (!Array.isArray(a) || a.length !== 2) errors.push(`${s.id}: avoid entries must be [phrase, why]`);
  for (const p of s.p || []) if (!prins.has(p)) errors.push(`${s.id}: unknown principle ${p}`);
}

const perCat = {};
for (const s of lib.situations) perCat[s.cat] = (perCat[s.cat] || 0) + 1;

console.log(`Situations: ${lib.situations.length} | Principles: ${lib.principles.length} | Sources: ${lib.sources.length}`);
for (const c of lib.categories) console.log(`  ${c.emoji} ${c.name}: ${perCat[c.id] || 0}`);
if (errors.length) { console.error("\nERRORS:\n" + errors.join("\n")); process.exit(1); }
console.log("\nLibrary OK ✓");
