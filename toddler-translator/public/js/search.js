/* The Toddler Translator — matching engine (no AI).
 * Finds the library situation most similar to what a parent types.
 * Combines: synonym concepts, light stemming, typo tolerance, BM25 ranking,
 * and phrase-overlap with the "how parents describe it" examples.
 * Works in the browser (window.TTSearch) and in Node (module.exports).
 */
(function (root) {
  "use strict";

  const STOP = new Set(("a an the and or but if so to of in on at for from by with about into over after before " +
    "is am are was were be been being do does did doing have has had having i me my mine myself we our us you your " +
    "he him his she her they them their it its this that these those there here then than when while what which who " +
    "whom why how all any some just very really too also again only own same can could would should will shall may might " +
    "get got gets getting make makes made keep keeps kept every everytime time times day days today yesterday always " +
    "even still now one two lot lots much many more most like want wants wanted say says said tell told toddler toddlers " +
    "kid kids child son daughter year years old month months boy girl little").split(" "));
  // Note: words like "no", "not", "won't" are meaningful here and are NOT stopwords.

  // Concept groups: any member maps to the concept (first word). Write members unstemmed.
  const GROUPS = [
    ["hit", "hit", "hits", "hitting", "smack", "slap", "punch", "whack", "beat", "beats", "swat", "smacked", "slapped", "punched"],
    ["bite", "bite", "bites", "biting", "bit", "chomp", "nip"],
    ["kick", "kick", "kicks", "kicking", "kicked"],
    ["push", "push", "pushes", "pushing", "pushed", "shove", "shoved", "tackle"],
    ["throw", "throw", "throws", "threw", "throwing", "toss", "tossed", "chuck", "hurl", "launches"],
    ["tantrum", "tantrum", "tantrums", "meltdown", "meltdowns", "fit", "fits", "freak", "freaks", "freakout", "outburst", "breakdown", "explodes", "rage", "loses", "melts"],
    ["scream", "scream", "screams", "screaming", "screamed", "yell", "yells", "yelling", "shriek", "shout", "shouting", "holler", "screech", "loud"],
    ["cry", "cry", "cries", "crying", "cried", "sob", "sobbing", "tears", "wail", "wailing", "weep", "whimper"],
    ["screen", "ipad", "tablet", "tv", "television", "screen", "screens", "youtube", "video", "videos", "show", "shows", "cartoon", "cartoons", "cocomelon", "netflix", "device", "devices", "kindle", "games"],
    ["phone", "phone", "phones", "cellphone", "iphone", "smartphone"],
    ["sleep", "sleep", "sleeps", "sleeping", "bed", "bedtime", "asleep", "crib", "night", "nights", "nighttime"],
    ["nap", "nap", "naps", "napping", "naptime"],
    ["eat", "eat", "eats", "eating", "ate", "food", "foods", "dinner", "lunch", "breakfast", "meal", "meals", "mealtime", "plate"],
    ["veg", "vegetable", "vegetables", "veggies", "veggie", "broccoli", "carrot", "carrots"],
    ["picky", "picky", "fussy", "selective"],
    ["snack", "snack", "snacks", "snacking", "grazing"],
    ["sweet", "candy", "sweets", "sugar", "cookie", "cookies", "chocolate", "dessert", "treat", "treats", "lollipop"],
    ["park", "park", "playground", "swing", "swings", "slide"],
    ["leave", "leave", "leaves", "leaving", "left", "depart", "goodbye"],
    ["store", "store", "shop", "shopping", "target", "walmart", "grocery", "supermarket", "costco", "mall", "checkout", "aisle"],
    ["restaurant", "restaurant", "restaurants", "cafe", "diner", "eating out"],
    ["mom", "mom", "mommy", "mama", "mum", "mummy", "mother", "momma"],
    ["dad", "dad", "daddy", "papa", "father", "husband", "dada"],
    ["baby", "baby", "babies", "newborn", "infant"],
    ["sibling", "brother", "sister", "sibling", "siblings", "sis", "bro", "twin", "twins"],
    ["daycare", "daycare", "preschool", "school", "nursery", "kindergarten", "childcare", "teacher", "teachers", "dropoff"],
    ["potty", "potty", "toilet", "pee", "peed", "pees", "poop", "pooped", "poops", "pooping", "wee", "peepee", "pooh", "bathroom", "accident", "accidents"],
    ["diaper", "diaper", "diapers", "nappy", "nappies"],
    ["teeth", "teeth", "tooth", "toothbrush", "toothbrushing", "toothpaste", "brushing"],
    ["hair", "hair", "comb", "combing", "haircut", "barber", "nails"],
    ["dress", "dressed", "dressing", "clothes", "shirt", "pants", "socks", "sock", "outfit", "pajamas", "pajama", "pjs"],
    ["shoe", "shoe", "shoes", "sneakers", "boots"],
    ["coat", "coat", "jacket", "hat", "sunscreen", "mittens"],
    ["bath", "bath", "bathtub", "tub", "shower", "bathtime"],
    ["car", "car", "carseat", "seat", "buckle", "stroller"],
    ["pet", "dog", "dogs", "puppy", "cat", "cats", "kitty", "pet", "pets"],
    ["afraid", "afraid", "scared", "fear", "fears", "terrified", "frightened", "scary", "panics", "panic"],
    ["dark", "dark", "monster", "monsters", "shadow", "shadows"],
    ["share", "share", "shares", "sharing", "mine"],
    ["grab", "grab", "grabs", "grabbing", "snatch", "snatches", "takes", "took"],
    ["friend", "friend", "friends", "playdate", "playdates", "classmate", "cousin", "others"],
    ["whine", "whine", "whines", "whining", "whiny", "whinge"],
    ["hate", "hate", "hates"],
    ["lie", "lie", "lies", "lying", "lied", "liar"],
    ["swear", "swear", "swears", "curse", "cursing", "cuss", "fword"],
    ["refuse", "refuse", "refuses", "refusing", "refused", "wont", "doesnt", "wont", "fights", "fighting", "resists"],
    ["ignore", "ignore", "ignores", "ignoring", "listen", "listens", "listening", "hear", "deaf"],
    ["run", "run", "runs", "running", "ran", "bolt", "bolts", "runaway", "escapes"],
    ["climb", "climb", "climbs", "climbing"],
    ["tired", "tired", "overtired", "exhausted", "sleepy", "cranky", "grumpy"],
    ["hungry", "hungry", "starving", "hangry"],
    ["angry", "angry", "mad", "furious", "frustrated", "frustration", "annoyed", "upset"],
    ["sad", "sad", "devastated", "heartbroken", "disappointed"],
    ["spit", "spit", "spits", "spitting"],
    ["jealous", "jealous", "jealousy", "envious"],
    ["clingy", "clingy", "clings", "clinging", "attached", "follows"],
    ["overwhelm", "overwhelmed", "overwhelming", "burnout", "burned", "breaking", "limit", "touched"],
    ["spank", "spank", "spanking", "spanked"],
    ["toy", "toy", "toys", "truck", "blocks", "doll", "lego", "puzzle"],
    ["break", "broke", "broken", "breaks", "ruin", "ruins", "ruined", "destroy", "destroys", "rip", "rips", "tore"],
    ["wake", "wake", "wakes", "waking", "woke", "awake"],
    ["grandma", "grandma", "grandpa", "grandparents", "grandmother", "grandfather", "nana", "granny", "inlaws"],
    ["partner", "partner", "spouse", "wife", "boyfriend", "coparent"],
  ];

  const ACTIONS = new Set(["#hit", "#bite", "#kick", "#push", "#throw", "#spit", "#run", "#climb", "#grab", "#lie", "#swear", "#whine"]);

  function stem(w) {
    if (w.length <= 3) return w;
    if (w.endsWith("ies") && w.length > 4) return w.slice(0, -3) + "y";
    if (w.endsWith("ing") && w.length > 5) { w = w.slice(0, -3); }
    else if (w.endsWith("ed") && w.length > 4) { w = w.slice(0, -2); }
    else if (w.endsWith("es") && /(sh|ch|x|ss|z)es$/.test(w)) { w = w.slice(0, -2); }
    else if (w.endsWith("s") && !w.endsWith("ss") && w.length > 3) { w = w.slice(0, -1); }
    if (/([bdgklmnprt])\1$/.test(w)) w = w.slice(0, -1); // hitt -> hit
    return w;
  }

  function normalize(text) {
    return String(text || "")
      .toLowerCase()
      .replace(/[’‘`]/g, "'")
      .replace(/won't/g, "wont").replace(/can't/g, "cant").replace(/n't/g, "nt").replace(/'s\b/g, "")
      .replace(/f[\s-]?word/g, "fword")
      .replace(/[^a-z0-9\s]/g, " ")
      .replace(/\s+/g, " ")
      .trim();
  }

  // Build concept lookup keyed on stemmed member.
  const CONCEPT = new Map();
  for (const g of GROUPS) {
    const c = "#" + g[0];
    for (const m of g.slice(1)) CONCEPT.set(stem(normalize(m)), c);
  }

  // Tokens: stems (minus stopwords) + concept tokens.
  function tokens(text) {
    const out = [];
    for (const raw of normalize(text).split(" ")) {
      if (!raw || STOP.has(raw)) continue;
      const s = stem(raw);
      if (!s || STOP.has(s)) continue;
      out.push(s);
      const c = CONCEPT.get(s) || CONCEPT.get(raw);
      if (c) out.push(c);
    }
    return out;
  }

  function lev(a, b, max) {
    if (Math.abs(a.length - b.length) > max) return max + 1;
    const prev = new Array(b.length + 1);
    for (let j = 0; j <= b.length; j++) prev[j] = j;
    for (let i = 1; i <= a.length; i++) {
      let diag = prev[0]; prev[0] = i; let rowMin = prev[0];
      for (let j = 1; j <= b.length; j++) {
        const tmp = prev[j];
        prev[j] = Math.min(prev[j] + 1, prev[j - 1] + 1, diag + (a[i - 1] === b[j - 1] ? 0 : 1));
        diag = tmp; if (prev[j] < rowMin) rowMin = prev[j];
      }
      if (rowMin > max) return max + 1;
    }
    return prev[b.length];
  }

  function addWeighted(map, toks, w) { for (const t of toks) map.set(t, (map.get(t) || 0) + w); }

  function createIndex(library) {
    const catName = Object.fromEntries(library.categories.map((c) => [c.id, c.name]));
    const docs = library.situations.map((s) => {
      const tf = new Map();
      addWeighted(tf, tokens(s.t), 3);
      for (const q of s.q) addWeighted(tf, tokens(q), 2);
      addWeighted(tf, tokens(catName[s.cat] || ""), 1);
      addWeighted(tf, tokens(s.brain), 0.25);
      addWeighted(tf, tokens(s.now.join(" ")), 0.15);
      let len = 0; for (const v of tf.values()) len += v;
      const phrases = [s.t, ...s.q].map((p) => new Set(tokens(p)));
      const titleTok = new Set(tokens(s.t));
      return { s, tf, len, phrases, titleTok };
    });
    const N = docs.length;
    const df = new Map();
    for (const d of docs) for (const t of d.tf.keys()) df.set(t, (df.get(t) || 0) + 1);
    const avgLen = docs.reduce((a, d) => a + d.len, 0) / N;
    const vocab = [...df.keys()].filter((t) => t[0] !== "#");
    const idf = (t) => { const n = df.get(t) || 0; return Math.log(1 + (N - n + 0.5) / (n + 0.5)); };
    return { docs, df, idf, avgLen, vocab, library };
  }

  // Replace unknown words with the closest known word (typo tolerance).
  function correct(index, tok) {
    if (tok[0] === "#" || index.df.has(tok) || tok.length < 5) return tok;
    const max = tok.length >= 9 ? 2 : 1;
    let best = null, bestD = max + 1;
    for (const v of index.vocab) {
      if (Math.abs(v.length - tok.length) > max) continue;
      const d = lev(tok, v, max);
      if (d < bestD) { bestD = d; best = v; if (d === 1 && max === 1) break; }
    }
    return best || tok;
  }

  function queryTokens(index, text) {
    const base = tokens(text).map((t) => correct(index, t));
    const out = [];
    for (const t of base) {
      out.push(t);
      if (t[0] !== "#") { const c = CONCEPT.get(t); if (c && !base.includes(c)) out.push(c); }
    }
    return out;
  }

  /**
   * search(index, text, opts) → [{ situation, score, confidence }]
   * opts: { ageMonths, category, limit }
   */
  function search(index, text, opts) {
    opts = opts || {};
    const qt = queryTokens(index, text);
    if (!qt.length) return [];
    const qset = new Set(qt);
    // Group each typed word with its concept so coverage counts words, not tokens.
    const groups = [];
    for (const t of qt) {
      if (t[0] === "#") { if (groups.length) groups[groups.length - 1].push(t); continue; }
      groups.push([t]);
    }
    const k1 = 1.2, b = 0.75;
    const results = [];
    for (const d of index.docs) {
      let score = 0;
      for (const t of qset) {
        const f = d.tf.get(t); if (!f) continue;
        const w = t[0] === "#" ? 0.9 : 1; // concepts slightly lower than exact stems
        score += w * index.idf(t) * (f * (k1 + 1)) / (f + k1 * (1 - b + b * d.len / index.avgLen));
      }
      // Phrase overlap: how well the query matches one of the example descriptions.
      let best = 0;
      for (const p of d.phrases) {
        if (!p.size) continue;
        let hit = 0; for (const t of p) if (qset.has(t)) hit++;
        const cover = hit / p.size, precision = hit / qset.size;
        const f1 = hit ? (2 * cover * precision) / (cover + precision) : 0;
        if (f1 > best) best = f1;
      }
      score += best * 6;
      if (score <= 0) continue;
      // Coverage: share of the parent's words this situation accounts for.
      let covered = 0;
      for (const g of groups) if (g.some((t) => d.tf.has(t))) covered++;
      const coverage = groups.length ? covered / groups.length : 0;
      // What the child DID (hit, bite, throw…) matters more than the trigger (TV, park…).
      for (const t of qset) if (ACTIONS.has(t) && d.titleTok.has(t)) { score *= 1.3; break; }
      if (opts.ageMonths != null) {
        const [lo, hi] = d.s.age;
        if (opts.ageMonths < lo - 2 || opts.ageMonths > hi + 6) score *= 0.75;
      }
      if (opts.category && d.s.cat === opts.category) score *= 1.4;
      results.push({ situation: d.s, score, phrase: best, coverage });
    }
    results.sort((a, b) => b.score - a.score);
    const top = results[0];
    const limit = opts.limit || 6;
    return results.slice(0, limit).map((r) => ({
      situation: r.situation,
      score: r.score,
      confidence: confidenceOf(r, top),
    }));
  }

  function confidenceOf(r, top) {
    // Blend: absolute strength, how many of the parent's words were matched,
    // closeness to an example description, and rank relative to the best result.
    const abs = Math.min(1, r.score / 24);
    const rel = top ? r.score / top.score : 0;
    const c = (0.35 * abs + 0.3 * r.coverage + 0.2 * Math.min(1, r.phrase * 1.6) + 0.15 * rel) * 100;
    return Math.max(5, Math.min(97, Math.round(c)));
  }

  const api = { createIndex, search, tokens, normalize, stem };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.TTSearch = api;
})(typeof window !== "undefined" ? window : globalThis);
