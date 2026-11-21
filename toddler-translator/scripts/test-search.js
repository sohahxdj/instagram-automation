// Sanity tests for the matching engine. Run: node scripts/test-search.js
const lib = require("../lib/library");
const S = require("../public/js/search.js");
const idx = S.createIndex(lib);

const cases = [
  ["he hit me in the face when I turned off the tv", ["hits-parent"]],
  ["my daughter screams every time we leave the playground", ["trans-leave-park"]],
  ["She bit a kid at daycare today", ["biting", "aggression-daycare-report"]],
  ["won't eat anything except chicken nuggets and pasta", ["eat-picky"]],
  ["keeps getting out of bed over and over", ["sleep-gets-out"]],
  ["meltdown at target because I said no to a toy", ["pub-store-tantrum", "pub-wants-toy", "tantrum-told-no"]],
  ["threw his cup on the floor at dinner", ["eat-throws-food", "throws-things"]],
  ["I yelled at my son and now I feel awful", ["parent-yelled"]],
  ["he's jealous of the new baby and hit her", ["hits-sibling-baby"]],
  ["tantrm when ipad goes off", ["screen-turn-off"]],
  ["cries at preschool drop off and clings to me", ["sep-daycare-dropoff"]],
  ["says I hate you mommy", ["words-i-hate-you"]],
  ["refuses to brush her teeth", ["rout-teeth"]],
  ["scared of the dark and monsters", ["sleep-fear-dark"]],
  ["wont share his toys with his cousin", ["soc-wont-share"]],
  ["pooping in her pants again after being trained", ["potty-accidents", "potty-poop-withholding"]],
  ["kicks me when I change his diaper", ["kicking"]],
  ["runs away in the parking lot", ["listen-runs-away"]],
  ["fights the car seat every single time", ["trans-car-seat"]],
  ["I'm so overwhelmed I can't do this", ["parent-overwhelmed"]],
  ["whining all afternoon", ["words-whining"]],
  ["only wants daddy at bedtime and screams at me", ["tantrum-wants-mommy-only"]],
];

let pass = 0;
for (const [q, expected] of cases) {
  const r = S.search(idx, q, { ageMonths: 30 });
  const top = r[0] ? r[0].situation.id : "(none)";
  const ok = expected.includes(top);
  if (ok) pass++;
  console.log(`${ok ? "✓" : "✗"} ${q}\n    → ${top} (${r[0] ? r[0].confidence : 0}%)${ok ? "" : "  expected " + expected.join("|") + " | next: " + r.slice(1, 3).map((x) => x.situation.id).join(", ")}`);
}
console.log(`\n${pass}/${cases.length} passed`);
process.exit(pass === cases.length ? 0 : 1);
