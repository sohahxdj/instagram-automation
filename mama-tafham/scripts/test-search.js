// اختبارات محرك البحث العربي. تشغيل: node scripts/test-search.js
const lib = require("../lib/library");
const S = require("../public/js/search.js");
const idx = S.createIndex(lib);
const cases = [
  ["ولدي يضربني لما اطفي التلفزيون", ["hits-parent", "screen-hits-when-taken"]],
  ["بنتي تصيح كل ما نطلع من البارك", ["pub-leave-park"]],
  ["عض طفل في الحضانة اليوم", ["biting", "aggression-daycare"]],
  ["ما ياكل الا رز ونودلز", ["eat-picky"]],
  ["يطلع من سريره كل شوي بعد ما اطفي النور", ["sleep-gets-out"]],
  ["انهار في السوبرماركت لاني ما اشتريت له لعبة", ["pub-store-tantrum"]],
  ["رمى الصحن على الارض وقت الغدا", ["throws-food"]],
  ["صرخت على ولدي وحاسة بذنب", ["parent-yelled"]],
  ["يغار من البيبي الجديد ويضربه", ["hits-sibling-baby", "sib-jealous"]],
  ["ينهار لما اسحب الايباد", ["screen-turn-off", "screen-hits-when-taken"]],
  ["يبكي عند باب الروضة ويتمسك فيني", ["sep-daycare-dropoff"]],
  ["يقول لي اكرهك", ["words-i-hate-you"]],
  ["ترفض تفرش اسنانها", ["rout-teeth"]],
  ["يخاف من الظلام ويقول في وحش", ["sleep-fear-dark"]],
  ["ما يشارك العابه مع ولد خالته", ["soc-wont-share"]],
  ["ابي افطم بنتي عمرها سنتين", ["wean-start"]],
  ["يصحى بالليل يبي يرضع كل ساعة", ["wean-night", "wean-cosleep-feed"]],
  ["كيف انزع الحفاض", ["potty-start"]],
  ["ابي ابطل اللهاية", ["wean-pacifier"]],
  ["يرفس وانا اغير الحفاظ", ["kicking"]],
  ["يهرب مني في المواقف", ["listen-runs-away"]],
  ["تعبت ما اقدر اكمل", ["parent-overwhelmed"]],
  ["جدته تكسر كلامي قدامه", ["fam-grandma-undermines"]],
  ["كيف اخليه يسمع الكلام ويتعاون", ["listen-ask-do", "listen-ignores"]],
  ["كلام قبل النوم يبرمج عقله الباطن", ["sleep-bed-talk"]],
  ["يطنشني اناديه وما يرد", ["listen-ignores"]],
  ["يكذب علي", ["words-lying"]],
  ["يحبس الكاكا", ["potty-poop-holding"]],
  ["يبلل الفراش بالليل", ["potty-night"]],
  ["ما ينام الا وهو يرضع", ["wean-sleep-without"]],
  ["يصيييح عشان الشوكولاته", ["eat-sweets", "pub-store-tantrum"]],
  ["ما ياكل الا قدام اليوتيوب", ["eat-screen"]],
];
let pass = 0;
for (const [q, exp] of cases) {
  const r = S.search(idx, q, { ageMonths: 30 }); const top = r[0] ? r[0].situation.id : "(none)"; const ok = exp.includes(top); if (ok) pass++;
  console.log(`${ok ? "✓" : "✗"} ${q}\n    → ${top} (${r[0] ? r[0].confidence : 0}%)${ok ? "" : "  expected " + exp.join("|") + " | next: " + r.slice(1, 3).map((x) => x.situation.id).join(", ")}`);
}
console.log(`\n${pass}/${cases.length} passed`);
process.exit(pass >= cases.length - 1 ? 0 : 1);
