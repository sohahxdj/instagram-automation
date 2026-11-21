/* The Toddler Translator — app shell (vanilla JS, no build step). */
(function () {
  "use strict";

  // ───────────────────────── storage (always guarded) ─────────────────────────
  const store = {
    get(k, fallback) { try { const v = localStorage.getItem("tt_" + k); return v == null ? fallback : JSON.parse(v); } catch { return fallback; } },
    set(k, v) { try { localStorage.setItem("tt_" + k, JSON.stringify(v)); } catch { /* storage full or blocked */ } },
    del(k) { try { localStorage.removeItem("tt_" + k); } catch { /* ignore */ } },
  };

  const S = {
    welcomed: store.get("welcomed", false),
    library: null,
    index: null,
    profile: store.get("profile", null),
    saved: new Set(store.get("saved", [])),
    log: store.get("log", []),
    recent: store.get("recent", []),
    draft: { text: "", place: null },
  };

  const $app = document.getElementById("app");
  const $tabs = document.getElementById("tabs");
  const $toast = document.getElementById("toast");

  // ───────────────────────── helpers ─────────────────────────
  const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const byId = (arr) => Object.fromEntries(arr.map((x) => [x.id, x]));
  let CAT = {}, PRIN = {}, SRC = {}, SIT = {};

  function childName() { return (S.profile && S.profile.name && S.profile.name.trim()) || ""; }
  function nameOr(fallback) { return esc(childName() || fallback); }
  function ageMonths() {
    if (!S.profile || !S.profile.birth) return null;
    const [y, m] = S.profile.birth.split("-").map(Number);
    if (!y || !m) return null;
    const now = new Date();
    return Math.max(0, (now.getFullYear() - y) * 12 + (now.getMonth() + 1 - m));
  }
  function ageLabel(mo) {
    if (mo == null) return "";
    if (mo < 24) return `${mo} months`;
    const y = Math.floor(mo / 12), r = mo % 12;
    return r >= 6 ? `${y}½ years` : `${y} years`;
  }
  function personalize(text) {
    const n = childName();
    let t = String(text);
    t = n ? t.replace(/\{name\}/g, n) : t.replace(/\{name\},\s*/g, "").replace(/\{name\}/g, "sweetie");
    return t;
  }
  function toast(msg) {
    $toast.textContent = msg; $toast.hidden = false;
    clearTimeout(toast._t); toast._t = setTimeout(() => { $toast.hidden = true; }, 2200);
  }
  function copy(text) {
    const done = () => toast("Copied ✓");
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, () => fallbackCopy(text, done));
    else fallbackCopy(text, done);
  }
  function fallbackCopy(text, done) {
    const ta = document.createElement("textarea"); ta.value = text; ta.style.position = "fixed"; ta.style.opacity = "0";
    document.body.appendChild(ta); ta.select(); try { document.execCommand("copy"); done(); } catch { /* ignore */ } ta.remove();
  }
  function route() {
    const h = location.hash.replace(/^#\/?/, "");
    const [path, qs] = h.split("?");
    return { parts: path.split("/").filter(Boolean), params: new URLSearchParams(qs || "") };
  }
  function go(hash) { if (location.hash === hash) render(); else location.hash = hash; }

  // ───────────────────────── data loading ─────────────────────────
  function useLibrary(lib) {
    S.library = lib;
    CAT = byId(lib.categories); PRIN = byId(lib.principles); SRC = byId(lib.sources); SIT = byId(lib.situations);
    S.index = window.TTSearch.createIndex(lib);
  }

  function boot() {
    if (window.TT_LIBRARY) useLibrary(window.TT_LIBRARY);
    render();
  }

  // Android/Chrome "Install app" prompt (iPhone uses Share → Add to Home Screen).
  let installPrompt = null;
  window.addEventListener("beforeinstallprompt", (e) => { e.preventDefault(); installPrompt = e; });
  const isStandalone = () => window.matchMedia("(display-mode: standalone)").matches || window.navigator.standalone === true;
  const isIOS = () => /iphone|ipad|ipod/i.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);

  // ───────────────────────── rendering ─────────────────────────
  function render() {
    const { parts, params } = route();
    window.scrollTo(0, 0);

    if (!S.library) return show(viewOffline(), false);
    if (!S.welcomed && parts[0] !== "install") return show(viewWelcome(), false);
    if (!S.profile && parts[0] !== "profile" && parts[0] !== "install") return show(viewProfile(true), false);

    const tab = parts[0] || "home";
    let html;
    switch (parts[0]) {
      case undefined: html = viewHome(); break;
      case "result": html = viewResult(params.get("q") || "", params.get("place")); break;
      case "s": html = viewSituation(parts[1], params.get("from")); break;
      case "browse": html = viewBrowse(); break;
      case "cat": html = viewCategory(parts[1]); break;
      case "saved": html = viewSaved(); break;
      case "insights": html = viewInsights(); break;
      case "calm": html = viewCalm(); break;
      case "profile": html = viewProfile(!S.profile); break;
      case "science": html = viewScience(); break;
      case "install": html = viewInstall(); break;
      default: html = viewHome();
    }
    show(html, S.welcomed && !!S.profile && parts[0] !== "calm");
    for (const a of $tabs.querySelectorAll("a")) a.classList.toggle("active", a.dataset.tab === ({ result: "home", s: "browse", cat: "browse", science: "profile", install: "profile", calm: "home" }[tab] || tab));
    if (parts[0] === "calm") startCalm();
    const ta = document.getElementById("what");
    if (ta && !parts[0]) ta.value = S.draft.text;
  }

  function show(html, tabs) {
    $app.innerHTML = html;
    $app.classList.toggle("no-tabs", !tabs);
    $tabs.hidden = !tabs;
  }

  function header(back) {
    if (back) return `<div class="top"><button class="back" data-act="back">← ${esc(back)}</button></div>`;
    return `<div class="top"><a class="brand" href="#/"><div class="brand-logo">🧠</div><div class="brand-name">The Toddler Translator<small>Science-backed words for hard moments</small></div></a></div>`;
  }

  // ── Welcome (first open) ──
  function viewWelcome() {
    return `<section class="unlock">
      <div class="unlock-hero">
        <div class="big">🧠</div>
        <h1>The Toddler <span class="mark">Translator</span></h1>
        <p class="muted">Type what happened. Get exactly what to <b>do</b> and what to <b>say</b> — based on child-development research.</p>
        <div class="demo-bubble" aria-hidden="true">
          <div class="q">He threw his plate when I said no more cookies 😩</div>
          <div class="a">“You really wanted another cookie. I won't let you throw. You can stomp your feet.”</div>
        </div>
      </div>
      <div class="stack">
        <button class="btn btn-primary btn-block" data-act="welcome">Get started →</button>
        ${isStandalone() ? "" : `<a class="btn btn-line btn-block" href="#/install">📲 Add it to my home screen</a>`}
      </div>
      <p class="disclaimer">Educational tool, not medical advice.</p>
    </section>`;
  }

  // ── Install help ──
  function viewInstall() {
    const ios = isIOS();
    const steps = ios
      ? ["Open this page in <b>Safari</b> (not inside Instagram/TikTok/Gmail).", "Tap the <b>Share</b> button <span class='tag'>⬆︎</span> at the bottom of the screen.", "Scroll and tap <b>“Add to Home Screen”</b>.", "Tap <b>Add</b>. The app icon appears on your home screen — open it from there anytime, even offline."]
      : ["Open this page in <b>Chrome</b> (not inside Instagram/TikTok/Gmail).", "Tap the <b>⋮ menu</b> at the top right.", "Tap <b>“Install app”</b> or <b>“Add to Home screen”</b>.", "Tap <b>Install</b>. The app icon appears on your home screen — open it from there anytime, even offline."];
    return `${header("Back")}<div class="stack-lg">
      <div><div class="eyebrow">${ios ? "iPhone / iPad" : "Android"}</div><h1 style="margin-top:6px">Install the app</h1>
      <p class="muted">It takes 10 seconds — no app store needed.</p></div>
      ${isStandalone() ? `<div class="note note-sky">✅ You're already using the installed app.</div>` : ""}
      ${installPrompt && !isStandalone() ? `<button class="btn btn-primary btn-block" data-act="install">📲 Install now</button>` : ""}
      <div class="card"><ol class="steps">${steps.map((x) => `<li>${x}</li>`).join("")}</ol></div>
      <p class="hint" style="text-align:center">${ios ? "On Android? Use Chrome → ⋮ → Install app." : "On iPhone? Use Safari → Share → Add to Home Screen."}</p>
      ${S.welcomed ? "" : `<button class="btn btn-ghost btn-block" data-act="welcome">Continue →</button>`}
    </div>`;
  }

  function viewOffline() {
    return `${header()}<div class="card empty"><div class="ico">📡</div><h2>Couldn't load your library</h2>
      <p class="muted">Please reload the page.</p>
      <button class="btn btn-primary" data-act="retry">Reload</button></div>`;
  }

  // ── Profile ──
  const TEMPERAMENTS = [
    ["sensitive", "Sensitive"], ["strong", "Strong-willed"], ["shy", "Slow to warm up"], ["energetic", "High-energy"], ["easy", "Easy-going"],
  ];
  function viewProfile(onboarding) {
    const p = S.profile || { name: "", birth: "", temperament: [], verbal: "words", siblings: false };
    const mo = ageMonths();
    const maxMonth = new Date().toISOString().slice(0, 7);
    return `${onboarding ? "" : header()}
    <form class="stack-lg" data-form="profile">
      <div>
        ${onboarding ? `<div class="eyebrow">Step 1 of 1</div>` : `<div class="eyebrow">Your child</div>`}
        <h1 style="margin-top:6px">${onboarding ? "Let's meet your little one" : "Child profile"}</h1>
        <p class="muted">This makes every answer fit your child's age and personality. It stays on this device only.</p>
      </div>
      <div class="card stack">
        <label class="field"><span>First name (or nickname)</span><input class="input" name="name" value="${esc(p.name)}" placeholder="e.g. Leo" maxlength="30" /></label>
        <label class="field"><span>Birth month</span><input class="input" type="month" name="birth" value="${esc(p.birth)}" max="${maxMonth}" min="2018-01" required />
          ${mo != null ? `<div class="hint">${esc(ageLabel(mo))} old</div>` : ""}</label>
        <div class="field"><span>Personality (pick any)</span>
          <div class="chips">${TEMPERAMENTS.map(([id, label]) => `<button type="button" class="chip" data-temp="${id}" aria-pressed="${(p.temperament || []).includes(id)}">${label}</button>`).join("")}</div>
        </div>
        <label class="field"><span>Talking</span>
          <select class="select" name="verbal">
            <option value="none" ${p.verbal === "none" ? "selected" : ""}>Not many words yet</option>
            <option value="words" ${p.verbal === "words" ? "selected" : ""}>Single words & short phrases</option>
            <option value="sentences" ${p.verbal === "sentences" ? "selected" : ""}>Talks in sentences</option>
          </select></label>
        <label class="row" style="cursor:pointer"><input type="checkbox" name="siblings" ${p.siblings ? "checked" : ""} style="width:20px;height:20px" /><span class="grow"><b>Has a sibling (or one on the way)</b></span></label>
      </div>
      <button class="btn btn-primary btn-block" type="submit">${onboarding ? "Start translating →" : "Save"}</button>
    </form>
    ${onboarding ? "" : `<div class="stack" style="margin-top:28px">
      <a class="row" href="#/science"><span class="grow"><b>📚 The science behind the app</b><small>Principles & research sources</small></span><span class="chev">›</span></a>
      <button class="row" data-act="theme"><span class="grow"><b>🌓 Appearance</b><small>${esc(themeLabel())}</small></span><span class="chev">›</span></button>
      <button class="row" data-act="clear-data"><span class="grow"><b>🧹 Clear my history</b><small>Removes saved items and patterns from this device</small></span></button>
      <a class="row" href="#/install"><span class="grow"><b>📲 Install on my home screen</b><small>Use it like an app, even offline</small></span><span class="chev">›</span></a>
      <p class="disclaimer">The Toddler Translator is an educational tool based on published child-development research. It is not medical, psychological or emergency advice. If you're worried about your child's health, development or safety, contact your pediatrician or local emergency services.</p>
    </div>`}`;
  }
  function themeLabel() { const t = store.get("theme", "auto"); return t === "auto" ? "Match my phone" : t === "dark" ? "Dark" : "Light"; }
  function applyTheme() { const t = store.get("theme", "auto"); if (t === "auto") document.documentElement.removeAttribute("data-theme"); else document.documentElement.setAttribute("data-theme", t); }

  // ── Home ──
  const PLACES = [["home", "🏠 Home"], ["public", "🛒 Out in public"], ["car", "🚗 Car"], ["bedtime", "🌙 Bedtime"], ["meal", "🍽️ Mealtime"], ["daycare", "🏫 Daycare"]];
  const PLACE_WORDS = { public: "store public", car: "car seat", bedtime: "bedtime sleep", meal: "dinner meal eating", daycare: "daycare", home: "" };
  const EXAMPLES = [
    "He hit me when I turned off the TV…",
    "She screams every time we leave the park…",
    "Won't eat anything but crackers…",
    "Keeps getting out of bed after lights out…",
    "Bit a kid at daycare today…",
  ];

  function viewHome() {
    const n = childName();
    const mo = ageMonths();
    const ex = EXAMPLES[Math.floor(Date.now() / 60000) % EXAMPLES.length];
    return `${header()}
    <section class="stack-lg">
      <div class="hero">
        <h1>What happened${n ? ` with <span class="mark">${esc(n)}</span>` : ""}?</h1>
        <p class="muted" style="margin-top:6px">Describe it like you'd text a friend. ${mo != null ? `We'll tailor it for ${esc(ageLabel(mo))}.` : ""}</p>
      </div>
      <form class="card composer" data-form="ask">
        <label for="what" class="eyebrow" style="display:block;margin-bottom:4px">The situation</label>
        <textarea id="what" name="what" class="textarea" placeholder="${esc(ex)}" maxlength="600" required></textarea>
        <div class="composer-foot">
          <div class="chips" role="group" aria-label="Where did it happen?">
            ${PLACES.map(([id, label]) => `<button type="button" class="chip" data-place="${id}" aria-pressed="${S.draft.place === id}">${label}</button>`).join("")}
          </div>
          <button class="btn btn-primary btn-block" type="submit">Translate my toddler ✨</button>
        </div>
      </form>
      <a class="calm-link" href="#/calm"><span class="ico">💛</span><span><b>I need to calm down first</b><span class="muted small">90-second reset before you respond</span></span></a>
      ${S.recent.length ? `<div class="stack"><h3>Recent</h3><div class="list">${S.recent.slice(0, 4).map((r) =>
        `<a class="row" href="#/result?q=${encodeURIComponent(r)}"><span class="grow"><b style="font-weight:500">${esc(r)}</b></span><span class="chev">›</span></a>`).join("")}</div></div>` : ""}
      <div class="stack"><h3>Or browse by situation</h3>${catGrid()}</div>
      <p class="disclaimer">Educational tool, not medical advice. In an emergency call 911.</p>
    </section>`;
  }

  function catGrid() {
    const counts = {};
    for (const s of S.library.situations) counts[s.cat] = (counts[s.cat] || 0) + 1;
    return `<div class="cat-grid">${S.library.categories.map((c) =>
      `<a class="cat-tile" href="#/cat/${c.id}"><span class="emoji">${c.emoji}</span><b>${esc(c.name)}</b><small>${counts[c.id] || 0} situations</small></a>`).join("")}</div>`;
  }

  // ── Result ──
  function viewResult(q, place) {
    if (!q.trim()) return viewHome();
    const safety = window.TTSafety.check(q);
    const text = q + " " + (PLACE_WORDS[place] || "");
    const results = window.TTSearch.search(S.index, text, { ageMonths: ageMonths(), limit: 6 });
    const top = results[0];
    const low = !top || top.confidence < 55;
    let html = `${header("New situation")}<div class="stack-lg">`;
    html += safety.map(alertCard).join("");
    if (!top) {
      html += `<div class="card empty"><div class="ico">🤔</div><h2>We couldn't match that one</h2>
        <p class="muted">Try describing what your child did, what happened right before, and where you were.</p>
        <a class="btn btn-primary" href="#/">Try again</a></div><div class="stack"><h3>Browse situations</h3>${catGrid()}</div>`;
      return html + "</div>";
    }
    if (low) html += `<div class="note note-sun"><b>Not a perfect match?</b> We picked the closest situation. Add details (what they did, what happened before, where) for a better match — or check the other options below.</div>`;
    html += situationBody(top.situation, { confidence: top.confidence, query: q });
    const others = results.slice(1).filter((r) => r.confidence >= 25);
    if (others.length) {
      html += `<div class="stack"><h3>Not quite right? Closest situations</h3><div class="list">${others.map((r) => situationRow(r.situation, r.confidence)).join("")}</div></div>`;
    }
    return html + "</div>";
  }

  function alertCard(a) {
    return `<div class="alert alert-${a.level}" role="alert"><h3>${a.level === "emergency" ? "🚨 " : a.level === "crisis" ? "💙 " : "🩺 "}${esc(a.title)}</h3>
      <p>${esc(a.body)}</p><div class="links">${a.links.map((l) => `<a href="${esc(l.href)}" ${l.href.startsWith("http") ? 'target="_blank" rel="noopener"' : ""}>${esc(l.label)}</a>`).join("")}</div></div>`;
  }

  function situationRow(s, pct) {
    const c = CAT[s.cat] || {};
    return `<a class="row" href="#/s/${s.id}"><span style="font-size:20px">${c.emoji || "•"}</span><span class="grow"><b>${esc(s.t)}</b><small>${esc(c.name || "")}</small></span>${pct != null ? `<span class="pct">${pct}%</span>` : `<span class="chev">›</span>`}</a>`;
  }

  function viewSituation(id) {
    const s = SIT[id];
    if (!s) return `${header("Back")}<div class="card empty"><h2>Situation not found</h2><a class="btn btn-primary" href="#/browse">Browse</a></div>`;
    return `${header("Back")}<div class="stack-lg">${situationBody(s, {})}</div>`;
  }

  const TEMP_TIPS = {
    sensitive: "Sensitive kids feel everything more intensely. Lower lights, sound and words during hard moments, and give extra warning before changes.",
    strong: "Strong-willed kids need to feel some control. Offer real choices and let them 'win' small things — it makes your firm limits on big things easier to accept.",
    shy: "Slow-to-warm-up kids need time. Preview new places and people, and never force greetings, hugs or performances.",
    energetic: "High-energy kids calm down through movement. Build in jumping, pushing and running before asking them to sit still.",
    easy: "Easy-going kids can be overlooked when they're struggling. Their big feelings may come out less often but need the same validation.",
  };

  function situationBody(s, { confidence, query }) {
    const c = CAT[s.cat] || {};
    const n = childName();
    const mo = ageMonths();
    const whose = n ? `${esc(n)}'s` : "your child's";
    const saved = S.saved.has(s.id);
    const youngNote = s.young && (mo == null || mo < 24 || (S.profile && S.profile.verbal === "none"));
    const outOfRange = mo != null && (mo < s.age[0] - 2 || mo > s.age[1] + 6);
    const temps = (S.profile && S.profile.temperament) || [];
    const tempTip = temps.map((t) => TEMP_TIPS[t]).filter(Boolean)[0];
    const sayAll = s.say.map(personalize);

    return `
      <div class="card result-head">
        <span class="tag">${c.emoji || ""} ${esc(c.name || "")}</span>
        <h1>${esc(s.t)}</h1>
        ${query ? `<div class="you-said">You said: “${esc(query.length > 140 ? query.slice(0, 140) + "…" : query)}”</div>` : ""}
        ${confidence != null ? `<div class="match"><span>Match</span><div class="match-bar"><i style="width:${confidence}%"></i></div><span>${confidence}%</span></div>` : ""}
      </div>

      ${outOfRange ? `<div class="note note-sun">This guidance is written for ages ${esc(ageLabel(s.age[0]))}–${esc(ageLabel(s.age[1]))}. ${n ? esc(n) + " is" : "Your child is"} ${esc(ageLabel(mo))}, so adapt the words to their level.</div>` : ""}

      <div class="card">
        <div class="section-title"><span class="ico ico-brain">🧠</span><h2>What's happening in ${whose} brain</h2></div>
        <p style="margin:0">${esc(s.brain)}</p>
      </div>

      <div class="card">
        <div class="section-title"><span class="ico ico-now">⚡</span><h2>Do this now</h2></div>
        <ol class="steps">${s.now.map((x) => `<li>${esc(personalize(x))}</li>`).join("")}</ol>
      </div>

      <div class="card">
        <div class="section-title"><span class="ico ico-say">💬</span><h2>Say this</h2></div>
        ${sayAll.map((x, i) => `<div class="say"><q>${esc(x)}</q><button class="copy" data-copy="${i}" data-sid="${s.id}" aria-label="Copy phrase">Copy</button></div>`).join("")}
        ${youngNote ? `<div class="note note-sky" style="margin-top:12px"><b>For little ones / fewer words:</b> ${esc(s.young)}</div>` : ""}
      </div>

      <div class="card">
        <div class="section-title"><span class="ico ico-avoid">✋</span><h2>Avoid saying</h2></div>
        ${s.avoid.map(([say, why]) => `<div class="avoid"><b>${esc(personalize(say))}</b><span>${esc(why)}</span></div>`).join("")}
      </div>

      <div class="card">
        <div class="section-title"><span class="ico ico-next">🔁</span><h2>Next time (prevention)</h2></div>
        <ul class="clean">${s.after.map((x) => `<li>${esc(personalize(x))}</li>`).join("")}</ul>
        ${tempTip ? `<div class="note note-sun" style="margin-top:12px"><b>For ${n ? esc(n) : "your child"}'s personality:</b> ${esc(tempTip)}</div>` : ""}
      </div>

      <div class="card">
        <div class="section-title"><span class="ico ico-sci">📚</span><h2>The science behind it</h2></div>
        ${s.p.map((pid) => principleBlock(PRIN[pid])).join("")}
      </div>

      <div class="actions">
        <button class="btn btn-ghost" data-act="save" data-sid="${s.id}" aria-pressed="${saved}"><span>${saved ? "♥" : "♡"}</span>${saved ? "Saved" : "Save"}</button>
        <button class="btn btn-ghost" data-act="log" data-sid="${s.id}"><span>✎</span>Log it</button>
        <button class="btn btn-ghost" data-act="share" data-sid="${s.id}"><span>↗</span>Share</button>
      </div>
      <p class="disclaimer">Educational tool based on child-development research — not medical advice.</p>`;
  }

  function principleBlock(p) {
    if (!p) return "";
    const cites = p.src.map((id) => SRC[id]).filter(Boolean).map((x) => `${esc(x.author)}, <i>${esc(x.title)}</i> (${x.year})`).join(" · ");
    return `<details class="principle"><summary><b>${esc(p.name)}</b><span>${esc(p.line)}</span></summary>
      <p>${esc(p.detail)}</p><div class="cite">Based on: ${cites}</div></details>`;
  }

  // ── Browse ──
  function viewBrowse() {
    return `${header()}<div class="stack-lg"><div><h1>Browse</h1><p class="muted">${S.library.situations.length} real-life situations, sorted by topic.</p></div>${catGrid()}</div>`;
  }
  function viewCategory(id) {
    const c = CAT[id];
    if (!c) return viewBrowse();
    const mo = ageMonths();
    const list = S.library.situations.filter((s) => s.cat === id)
      .sort((a, b) => (fits(b, mo) - fits(a, mo)) || a.t.localeCompare(b.t));
    return `${header("Browse")}<div class="stack-lg"><div><div style="font-size:34px">${c.emoji}</div><h1>${esc(c.name)}</h1></div>
      <div class="list">${list.map((s) => situationRow(s)).join("")}</div></div>`;
  }
  const fits = (s, mo) => (mo == null || (mo >= s.age[0] && mo <= s.age[1]) ? 1 : 0);

  // ── Saved ──
  function viewSaved() {
    const items = [...S.saved].map((id) => SIT[id]).filter(Boolean);
    return `${header()}<div class="stack-lg"><div><h1>Saved</h1><p class="muted">Your go-to scripts, ready when you need them.</p></div>
      ${items.length ? `<div class="list">${items.map((s) => situationRow(s)).join("")}</div>`
        : `<div class="card empty"><div class="ico">♡</div><h2>Nothing saved yet</h2><p class="muted">Tap “Save” on any answer to keep it here for quick access.</p></div>`}</div>`;
  }

  // ── Insights ──
  const BUCKETS = [["Morning", 5, 11], ["Midday", 11, 15], ["Late afternoon", 15, 19], ["Evening", 19, 24], ["Night", 0, 5]];
  function viewInsights() {
    const log = S.log;
    const n = childName() || "your child";
    if (log.length < 3) {
      return `${header()}<div class="stack-lg"><div><h1>Patterns</h1><p class="muted">Spot what's really behind ${esc(n)}'s hard moments.</p></div>
        <div class="card empty"><div class="ico">📊</div><h2>Log ${3 - log.length} more moment${3 - log.length === 1 ? "" : "s"}</h2>
        <p class="muted">After each answer, tap <b>“Log it”</b>. After a few entries, you'll see when hard moments happen most — and what to do about it.</p></div>
        ${log.length ? logList(log) : ""}</div>`;
    }
    const now = Date.now(), week = log.filter((e) => now - e.ts < 7 * 864e5).length;
    const byBucket = BUCKETS.map(([label, a, b]) => [label, log.filter((e) => { const h = new Date(e.ts).getHours(); return h >= a && h < b; }).length]);
    const byCat = {};
    for (const e of log) byCat[e.cat] = (byCat[e.cat] || 0) + 1;
    const cats = Object.entries(byCat).sort((a, b) => b[1] - a[1]).slice(0, 5);
    const max = Math.max(...byBucket.map((x) => x[1]), 1), maxC = Math.max(...cats.map((x) => x[1]), 1);
    const insights = buildInsights(log, byBucket, cats);
    return `${header()}<div class="stack-lg"><div><h1>Patterns</h1><p class="muted">What ${esc(n)}'s hard moments have in common.</p></div>
      <div class="stat-row"><div class="stat"><b>${log.length}</b><small>moments logged</small></div><div class="stat"><b>${week}</b><small>this week</small></div><div class="stat"><b>${Object.keys(byCat).length}</b><small>topics</small></div></div>
      ${insights.map((t) => `<div class="note note-sky">💡 ${t}</div>`).join("")}
      <div class="card stack"><h3>When it happens</h3><div class="bars">${byBucket.map(([l, v]) => `<div class="bar"><span>${l}</span><div class="track"><i style="width:${(v / max) * 100}%"></i></div><b>${v}</b></div>`).join("")}</div></div>
      <div class="card stack"><h3>What it's about</h3><div class="bars">${cats.map(([id, v]) => `<div class="bar"><span>${esc((CAT[id] || {}).emoji || "")} ${esc(shortCat(id))}</span><div class="track"><i style="width:${(v / maxC) * 100}%"></i></div><b>${v}</b></div>`).join("")}</div></div>
      ${logList(log)}</div>`;
  }
  const shortCat = (id) => ((CAT[id] || {}).name || id).split(/[&,]/)[0].trim();

  function buildInsights(log, byBucket, cats) {
    const out = [], total = log.length;
    const [peakLabel, peak] = byBucket.slice().sort((a, b) => b[1] - a[1])[0];
    if (peak / total >= 0.4) {
      const tips = {
        "Late afternoon": "This is the classic “witching hour”: hunger and fatigue peak. Try a protein snack around 3:30–4pm and a calmer, low-demand hour before dinner.",
        "Evening": "Evening struggles usually mean an overtired body. Try starting the bedtime routine 20–30 minutes earlier for a week.",
        "Morning": "Morning struggles often come from rushing. Prepare the night before and add 5 minutes of cuddle time before getting dressed.",
        "Midday": "Midday struggles often line up with hunger or a missed nap. Check lunch timing and rest time.",
        "Night": "Night-time struggles are almost always about sleep. See the Sleep & Bedtime section for a step-by-step plan.",
      };
      out.push(`<b>${Math.round((peak / total) * 100)}% of hard moments happen in the ${peakLabel.toLowerCase()}.</b> ${tips[peakLabel]}`);
    }
    if (cats[0] && cats[0][1] / total >= 0.4) out.push(`<b>Most moments are about ${esc(shortCat(cats[0][0]).toLowerCase())}.</b> <a href="#/cat/${cats[0][0]}">See all situations in this topic →</a>`);
    const recent = log.filter((e) => Date.now() - e.ts < 7 * 864e5).length, prior = log.filter((e) => { const d = Date.now() - e.ts; return d >= 7 * 864e5 && d < 14 * 864e5; }).length;
    if (prior >= 3 && recent < prior) out.push(`<b>Fewer hard moments this week (${recent}) than last week (${prior}).</b> What you're doing is working. 💛`);
    if (!out.length) out.push("No strong pattern yet — keep logging. Most families see a clear pattern after 7–10 entries.");
    return out;
  }
  function logList(log) {
    return `<div class="stack"><h3>Recent log</h3><div class="list">${log.slice().reverse().slice(0, 15).map((e) => {
      const s = SIT[e.sid]; const d = new Date(e.ts);
      return `<div class="row"><span class="grow"><b>${esc(s ? s.t : "Situation")}</b><small>${d.toLocaleDateString(undefined, { month: "short", day: "numeric" })} · ${d.toLocaleTimeString(undefined, { hour: "numeric", minute: "2-digit" })}</small></span><button class="copy" style="color:var(--muted)" data-act="unlog" data-ts="${e.ts}" aria-label="Delete entry">✕</button></div>`;
    }).join("")}</div></div>`;
  }

  // ── Calm ──
  const MANTRAS = ["This is hard. I can handle hard things.", "My child isn't giving me a hard time. They're having a hard time.", "I don't have to fix this in the next 10 seconds.", "My calm is the most powerful tool I have.", "I can be firm and kind at the same time."];
  function viewCalm() {
    return `${header("Back")}<section class="calm"><div class="eyebrow">90-second reset</div><h1 style="margin-top:6px">Breathe with the circle</h1>
      <p class="muted">Big feelings in the body last about 90 seconds if we don't feed them. Let's ride this one out together.</p>
      <div class="breath" id="breath"><div class="breath-core" id="breath-label">Ready</div></div>
      <div class="mantra" id="mantra">${esc(MANTRAS[0])}</div>
      <p class="muted small" id="calm-timer">90 seconds</p>
      <div class="stack" style="margin-top:18px"><a class="btn btn-primary btn-block" href="#/">I'm ready to respond →</a></div></section>`;
  }
  let calmTimer = null;
  function startCalm() {
    clearInterval(calmTimer);
    const el = document.getElementById("breath"), label = document.getElementById("breath-label"), mantra = document.getElementById("mantra"), timer = document.getElementById("calm-timer");
    if (!el) return;
    let t = 0;
    const tick = () => {
      if (!document.getElementById("breath")) return clearInterval(calmTimer);
      const phase = t % 10; // 4s in, 6s out
      if (phase === 0) { el.className = "breath in"; label.textContent = "Breathe in"; }
      if (phase === 4) { el.className = "breath out"; label.textContent = "Breathe out"; }
      if (t % 20 === 0) mantra.textContent = MANTRAS[(t / 20) % MANTRAS.length];
      const left = Math.max(0, 90 - t);
      timer.textContent = left ? `${left} seconds` : "You did it. 💛";
      if (left === 0) { clearInterval(calmTimer); label.textContent = "Well done"; el.className = "breath"; }
      t++;
    };
    tick(); calmTimer = setInterval(tick, 1000);
  }

  // ── Science ──
  function viewScience() {
    return `${header("Back")}<div class="stack-lg"><div><h1>The science</h1><p class="muted">Every answer links to one or more of these principles, summarized in our own words from published research and books by child-development experts. We are not affiliated with or endorsed by these authors.</p></div>
      <div class="card">${S.library.principles.map(principleBlock).join("")}</div>
      <div class="card stack"><h3>Sources</h3><ul class="clean small">${S.library.sources.map((s) => `<li>${esc(s.author)} — <i>${esc(s.title)}</i> (${s.year})</li>`).join("")}</ul></div></div>`;
  }

  // ───────────────────────── events ─────────────────────────
  document.addEventListener("submit", async (e) => {
    const form = e.target.closest("form[data-form]");
    if (!form) return;
    e.preventDefault();
    const kind = form.dataset.form;

    if (kind === "profile") {
      const temperament = [...form.querySelectorAll("[data-temp][aria-pressed=true]")].map((b) => b.dataset.temp);
      S.profile = { name: form.name.value.trim(), birth: form.birth.value, temperament, verbal: form.verbal.value, siblings: form.siblings.checked };
      store.set("profile", S.profile);
      toast("Saved ✓");
      go("#/");
    }

    if (kind === "ask") {
      const q = form.what.value.trim();
      if (!q) return;
      S.recent = [q, ...S.recent.filter((r) => r !== q)].slice(0, 8);
      store.set("recent", S.recent);
      const place = S.draft.place;
      S.draft = { text: "", place: null };
      go(`#/result?q=${encodeURIComponent(q)}${place ? "&place=" + place : ""}`);
    }
  });

  document.addEventListener("input", (e) => { if (e.target.id === "what") S.draft.text = e.target.value; });

  document.addEventListener("click", (e) => {
    const t = e.target.closest("[data-act],[data-place],[data-temp],[data-copy]");
    if (!t) return;

    if (t.dataset.place) {
      S.draft.place = S.draft.place === t.dataset.place ? null : t.dataset.place;
      for (const b of document.querySelectorAll("[data-place]")) b.setAttribute("aria-pressed", String(b.dataset.place === S.draft.place));
      return;
    }
    if (t.dataset.temp) { t.setAttribute("aria-pressed", String(t.getAttribute("aria-pressed") !== "true")); return; }
    if (t.dataset.copy != null) { const s = SIT[t.dataset.sid]; if (s) copy(personalize(s.say[+t.dataset.copy])); return; }

    const act = t.dataset.act, sid = t.dataset.sid;
    if (act === "back") { if (history.length > 1) history.back(); else go("#/"); }
    if (act === "retry") location.reload();
    if (act === "welcome") { S.welcomed = true; store.set("welcomed", true); go(S.profile ? "#/" : "#/profile"); }
    if (act === "install" && installPrompt) { installPrompt.prompt(); installPrompt.userChoice.finally(() => { installPrompt = null; render(); }); }
    if (act === "save") {
      if (S.saved.has(sid)) { S.saved.delete(sid); toast("Removed from saved"); } else { S.saved.add(sid); toast("Saved ♥"); }
      store.set("saved", [...S.saved]);
      t.setAttribute("aria-pressed", String(S.saved.has(sid)));
      t.innerHTML = `<span>${S.saved.has(sid) ? "♥" : "♡"}</span>${S.saved.has(sid) ? "Saved" : "Save"}`;
    }
    if (act === "log") {
      const s = SIT[sid];
      S.log.push({ sid, cat: s.cat, ts: Date.now() });
      if (S.log.length > 500) S.log = S.log.slice(-500);
      store.set("log", S.log);
      toast("Logged — check Patterns to spot triggers");
    }
    if (act === "unlog") { S.log = S.log.filter((x) => String(x.ts) !== t.dataset.ts); store.set("log", S.log); render(); }
    if (act === "share") shareSituation(SIT[sid]);
    if (act === "theme") {
      const order = ["auto", "light", "dark"], cur = store.get("theme", "auto");
      store.set("theme", order[(order.indexOf(cur) + 1) % 3]); applyTheme(); render();
    }
    if (act === "clear-data") {
      if (confirm("Clear saved items, recent searches and logged moments from this device?")) {
        S.saved = new Set(); S.log = []; S.recent = []; store.del("saved"); store.del("log"); store.del("recent"); toast("Cleared"); render();
      }
    }
  });

  function shareSituation(s) {
    if (!s) return;
    const text = `${s.t}\n\nSay this:\n${s.say.map((x) => "• " + personalize(x)).join("\n")}\n\nAvoid:\n${s.avoid.map((a) => "• " + personalize(a[0])).join("\n")}\n\n— from The Toddler Translator`;
    if (navigator.share) navigator.share({ title: s.t, text }).catch(() => { /* cancelled */ });
    else copy(text);
  }

  window.addEventListener("hashchange", render);
  applyTheme();
  boot();

  if ("serviceWorker" in navigator && (location.protocol === "https:" || location.hostname === "localhost")) {
    window.addEventListener("load", () => navigator.serviceWorker.register("/sw.js").catch(() => { /* optional */ }));
  }
})();
