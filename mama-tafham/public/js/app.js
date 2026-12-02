/* ماما تفهم — واجهة التطبيق (JavaScript خام، بدون أدوات بناء). */
(function () {
  "use strict";

  const store = {
    get(k, fb) { try { const v = localStorage.getItem("mt_" + k); return v == null ? fb : JSON.parse(v); } catch { return fb; } },
    set(k, v) { try { localStorage.setItem("mt_" + k, JSON.stringify(v)); } catch { /* ignore */ } },
    del(k) { try { localStorage.removeItem("mt_" + k); } catch { /* ignore */ } },
  };
  const S = {
    welcomed: store.get("welcomed", false), library: null, index: null, profile: store.get("profile", null),
    saved: new Set(store.get("saved", [])), favs: new Set(store.get("favs", [])), log: store.get("log", []), recent: store.get("recent", []),
    plans: store.get("plans", {}), draft: { text: "", place: null },
  };
  const $app = document.getElementById("app"), $tabs = document.getElementById("tabs"), $toast = document.getElementById("toast");

  // ───────── helpers ─────────
  const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const byId = (arr) => Object.fromEntries(arr.map((x) => [x.id, x]));
  let CAT = {}, PRIN = {}, SRC = {}, SIT = {}, PH = {}, PLAN = {};
  const childName = () => (S.profile && S.profile.name && S.profile.name.trim()) || "";
  const isGirl = () => !!(S.profile && S.profile.gender === "f");
  function ageMonths() {
    if (!S.profile || !S.profile.birth) return null;
    const [y, m] = S.profile.birth.split("-").map(Number); if (!y || !m) return null;
    const now = new Date(); return Math.max(0, (now.getFullYear() - y) * 12 + (now.getMonth() + 1 - m));
  }
  function ageLabel(mo) {
    if (mo == null) return "";
    if (mo < 24) return mo <= 2 ? (mo === 1 ? "شهر" : mo === 2 ? "شهرين" : "أقل من شهر") : mo <= 10 ? `${mo} أشهر` : `${mo} شهراً`;
    const y = Math.floor(mo / 12), r = mo % 12, half = r >= 6 ? " ونصف" : "";
    return y === 2 ? `سنتين${half}` : y <= 10 ? `${y} سنوات${half}` : `${y} سنة${half}`;
  }
  function g(text) { // gender + name personalization
    const n = childName(); let t = String(text);
    t = t.replace(/\{([^{}|]*)\|([^{}|]*)\}/g, (_, m, f) => (isGirl() ? f : m));
    t = n ? t.replace(/\{name\}/g, n) : t.replace(/\{name\}[،,]?\s*/g, (isGirl() ? "حبيبتي " : "حبيبي ")).replace(/\{name\}/g, isGirl() ? "حبيبتي" : "حبيبي");
    return t;
  }
  function toast(msg) { $toast.textContent = msg; $toast.hidden = false; clearTimeout(toast._t); toast._t = setTimeout(() => { $toast.hidden = true; }, 2200); }
  function copy(text) {
    const done = () => toast("تم النسخ ✓");
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, () => fallbackCopy(text, done)); else fallbackCopy(text, done);
  }
  function fallbackCopy(text, done) { const ta = document.createElement("textarea"); ta.value = text; ta.style.position = "fixed"; ta.style.opacity = "0"; document.body.appendChild(ta); ta.select(); try { document.execCommand("copy"); done(); } catch { /* ignore */ } ta.remove(); }
  function route() { const h = location.hash.replace(/^#\/?/, ""); const [path, qs] = h.split("?"); return { parts: path.split("/").filter(Boolean).map(decodeURIComponent), params: new URLSearchParams(qs || "") }; }
  function go(hash) { if (location.hash === hash) render(); else location.hash = hash; }
  const num = (n) => String(n).replace(/\d/g, (d) => "٠١٢٣٤٥٦٧٨٩"[d]);

  function useLibrary(lib) {
    S.library = lib; CAT = byId(lib.categories); PRIN = byId(lib.principles); SRC = byId(lib.sources); SIT = byId(lib.situations); PH = byId(lib.phrases); PLAN = byId(lib.plans);
    S.index = window.MTSearch.createIndex(lib);
  }
  function boot() { if (window.MT_LIBRARY) useLibrary(window.MT_LIBRARY); render(); }

  let installPrompt = null;
  window.addEventListener("beforeinstallprompt", (e) => { e.preventDefault(); installPrompt = e; });
  const isStandalone = () => window.matchMedia("(display-mode: standalone)").matches || window.navigator.standalone === true;
  const isIOS = () => /iphone|ipad|ipod/i.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);

  // ───────── render ─────────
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
      case "s": html = viewSituation(parts[1]); break;
      case "browse": html = viewBrowse(); break;
      case "cat": html = viewCategory(parts[1]); break;
      case "phrases": html = parts[1] ? viewPhraseGroup(parts[1]) : viewPhrases(params.get("q") || ""); break;
      case "plans": html = parts[1] ? viewPlan(parts[1]) : viewPlans(); break;
      case "saved": html = viewSaved(); break;
      case "insights": html = viewInsights(); break;
      case "calm": html = viewCalm(); break;
      case "profile": html = viewProfile(!S.profile); break;
      case "me": html = viewMe(); break;
      case "science": html = viewScience(); break;
      case "install": html = viewInstall(); break;
      default: html = viewHome();
    }
    show(html, S.welcomed && !!S.profile && parts[0] !== "calm");
    const active = { result: "home", s: "browse", cat: "browse", science: "me", install: "me", calm: "home", saved: "me", insights: "me", profile: "me" }[tab] || tab;
    for (const a of $tabs.querySelectorAll("a")) a.classList.toggle("active", a.dataset.tab === active);
    if (parts[0] === "calm") startCalm();
    const ta = document.getElementById("what"); if (ta && !parts[0]) ta.value = S.draft.text;
  }
  function show(html, tabs) { $app.innerHTML = html; $app.classList.toggle("no-tabs", !tabs); $tabs.hidden = !tabs; }
  function header(back) {
    if (back) return `<div class="top"><button class="back" data-act="back"><span aria-hidden="true">→</span> ${esc(back)}</button></div>`;
    return `<div class="top"><a class="brand" href="#/"><img class="brand-logo" src="/icons/icon-192.png" alt="" /><div class="brand-name">ماما تفهم<small>الكلمات الصحيحة للمواقف الصعبة</small></div></a><a class="top-link" href="#/calm" aria-label="تهدئة سريعة">💛</a></div>`;
  }

  // ── Welcome ──
  function viewWelcome() {
    return `<section class="unlock">
      <div class="unlock-hero">
        <img class="big" src="/icons/icon-512.png" alt="" />
        <h1>ماما <span class="mark">تفهم</span></h1>
        <p class="muted">اكتبي ما حدث مع طفلك كما تكتبين لصديقتك، واحصلي فوراً على ما يحدث في دماغه، وماذا تفعلين الآن، و<b>الكلمات بالحرف</b>.</p>
        <div class="demo-bubble" aria-hidden="true">
          <div class="q">رمى الصحن لما قلت ما في حلاوة 😩</div>
          <div class="a">«كنت تبغاها مرة. ما راح أخليك ترمي. تقدر تضرب برجلك على الأرض.»</div>
        </div>
      </div>
      <div class="stack">
        <button class="btn btn-primary btn-block" data-act="welcome">ابدئي الآن ←</button>
        ${isStandalone() ? "" : `<a class="btn btn-line btn-block" href="#/install">📲 أضيفيه للشاشة الرئيسية</a>`}
      </div>
      <p class="disclaimer">أداة تعليمية مبنية على أبحاث نمو الطفل، وليست استشارة طبية.</p>
    </section>`;
  }
  function viewInstall() {
    const ios = isIOS();
    const steps = ios
      ? ["افتحي هذه الصفحة في <b>Safari</b> (وليس داخل إنستغرام أو تيك توك).", "اضغطي زر <b>المشاركة</b> <span class='tag'>⬆︎</span> أسفل الشاشة.", "اختاري <b>«إضافة إلى الشاشة الرئيسية»</b>.", "اضغطي <b>إضافة</b>. ستظهر أيقونة التطبيق وتعمل حتى بدون إنترنت."]
      : ["افتحي هذه الصفحة في <b>Chrome</b> (وليس داخل إنستغرام أو تيك توك).", "اضغطي <b>⋮</b> أعلى الشاشة.", "اختاري <b>«تثبيت التطبيق»</b> أو <b>«إضافة للشاشة الرئيسية»</b>.", "اضغطي <b>تثبيت</b>. ستظهر أيقونة التطبيق وتعمل حتى بدون إنترنت."];
    return `${header("رجوع")}<div class="stack-lg">
      <div><div class="eyebrow">${ios ? "آيفون / آيباد" : "أندرويد"}</div><h1 style="margin-top:6px">ثبّتي التطبيق</h1><p class="muted">عشر ثوانٍ فقط، وبدون متجر تطبيقات.</p></div>
      ${isStandalone() ? `<div class="note note-sky">✅ أنتِ تستخدمين التطبيق المثبّت.</div>` : ""}
      ${installPrompt && !isStandalone() ? `<button class="btn btn-primary btn-block" data-act="install">📲 ثبّتي الآن</button>` : ""}
      <div class="card"><ol class="steps">${steps.map((x) => `<li>${x}</li>`).join("")}</ol></div>
      <p class="hint" style="text-align:center">${ios ? "على أندرويد؟ Chrome ← ⋮ ← تثبيت التطبيق." : "على آيفون؟ Safari ← مشاركة ← إضافة إلى الشاشة الرئيسية."}</p>
      ${S.welcomed ? "" : `<button class="btn btn-ghost btn-block" data-act="welcome">متابعة ←</button>`}
    </div>`;
  }
  function viewOffline() { return `${header()}<div class="card empty"><div class="ico">📡</div><h2>تعذّر تحميل المكتبة</h2><p class="muted">أعيدي تحميل الصفحة.</p><button class="btn btn-primary" data-act="retry">إعادة التحميل</button></div>`; }

  // ── Profile ──
  const TEMPERAMENTS = [["sensitive", "حساس"], ["strong", "قوي الإرادة / عنيد"], ["shy", "خجول ويحتاج وقتاً"], ["energetic", "كثير الحركة"], ["easy", "هادئ وسهل"]];
  function viewProfile(onboarding) {
    const p = S.profile || { name: "", birth: "", gender: "m", temperament: [], verbal: "words", siblings: false };
    const mo = ageMonths(), maxMonth = new Date().toISOString().slice(0, 7);
    return `${onboarding ? "" : header("رجوع")}
    <form class="stack-lg" data-form="profile">
      <div>${onboarding ? `<div class="eyebrow">خطوة واحدة</div>` : `<div class="eyebrow">طفلك</div>`}
        <h1 style="margin-top:6px">${onboarding ? "عرّفينا على طفلك" : "ملف الطفل"}</h1>
        <p class="muted">لتناسب كل إجابة عمر طفلك وشخصيته، وتصل الجمل بصيغة الولد أو البنت. البيانات تبقى على جهازك فقط.</p></div>
      <div class="card stack">
        <label class="field"><span>اسمه أو اسم الدلع</span><input class="input" name="name" value="${esc(p.name)}" placeholder="مثلاً: يوسف" maxlength="30" /></label>
        <div class="field"><span>ولد أم بنت؟</span><div class="seg">
          <label><input type="radio" name="gender" value="m" ${p.gender !== "f" ? "checked" : ""}/><span>👦 ولد</span></label>
          <label><input type="radio" name="gender" value="f" ${p.gender === "f" ? "checked" : ""}/><span>👧 بنت</span></label></div></div>
        <label class="field"><span>شهر الميلاد</span><input class="input" type="month" name="birth" value="${esc(p.birth)}" max="${maxMonth}" min="2014-01" required />
          ${mo != null ? `<div class="hint">العمر: ${esc(ageLabel(mo))}</div>` : ""}</label>
        <div class="field"><span>شخصيته (اختاري ما يناسب)</span><div class="chips">${TEMPERAMENTS.map(([id, label]) => `<button type="button" class="chip" data-temp="${id}" aria-pressed="${(p.temperament || []).includes(id)}">${label}</button>`).join("")}</div></div>
        <label class="field"><span>الكلام</span><select class="select" name="verbal">
          <option value="none" ${p.verbal === "none" ? "selected" : ""}>كلمات قليلة أو لا يتكلم بعد</option>
          <option value="words" ${p.verbal === "words" ? "selected" : ""}>كلمات وجمل قصيرة</option>
          <option value="sentences" ${p.verbal === "sentences" ? "selected" : ""}>يتكلم بجمل كاملة</option></select></label>
        <label class="row" style="cursor:pointer"><input type="checkbox" name="siblings" ${p.siblings ? "checked" : ""} style="width:20px;height:20px" /><span class="grow"><b>عنده أخ أو أخت (أو في الطريق)</b></span></label>
      </div>
      <button class="btn btn-primary btn-block" type="submit">${onboarding ? "ابدئي ←" : "حفظ"}</button>
    </form>`;
  }
  function viewMe() {
    const n = childName();
    return `${header()}<div class="stack-lg"><div><h1>أنا</h1><p class="muted">${n ? `ملف ${esc(n)}، والمحفوظات، والأنماط.` : "الملف والمحفوظات والأنماط."}</p></div>
      <div class="list">
        <a class="row" href="#/profile"><span class="ico-row">👶</span><span class="grow"><b>ملف الطفل</b><small>${esc(n || "")} ${ageMonths() != null ? "· " + esc(ageLabel(ageMonths())) : ""}</small></span><span class="chev">‹</span></a>
        <a class="row" href="#/saved"><span class="ico-row">♥</span><span class="grow"><b>المحفوظات</b><small>${num(S.saved.size)} موقف · ${num(S.favs.size)} جملة</small></span><span class="chev">‹</span></a>
        <a class="row" href="#/insights"><span class="ico-row">📊</span><span class="grow"><b>الأنماط</b><small>متى تحدث المواقف الصعبة ولماذا</small></span><span class="chev">‹</span></a>
        <a class="row" href="#/calm"><span class="ico-row">💛</span><span class="grow"><b>إعادة الضبط في 90 ثانية</b><small>تهدئة سريعة لكِ قبل الرد</small></span><span class="chev">‹</span></a>
        <a class="row" href="#/science"><span class="ico-row">📚</span><span class="grow"><b>العلم وراء التطبيق</b><small>المبادئ ومصادر الأبحاث</small></span><span class="chev">‹</span></a>
        <button class="row" data-act="theme"><span class="ico-row">🌓</span><span class="grow"><b>المظهر</b><small>${esc(themeLabel())}</small></span><span class="chev">‹</span></button>
        <a class="row" href="#/install"><span class="ico-row">📲</span><span class="grow"><b>التثبيت على الشاشة الرئيسية</b><small>استخدميه كتطبيق، حتى بدون إنترنت</small></span><span class="chev">‹</span></a>
        <button class="row" data-act="clear-data"><span class="ico-row">🧹</span><span class="grow"><b>مسح سجلي</b><small>يحذف المحفوظات والأنماط وتقدم الخطط من هذا الجهاز</small></span></button>
      </div>
      <p class="disclaimer">«ماما تفهم» أداة تعليمية مبنية على أبحاث منشورة في نمو الطفل. ليست استشارة طبية أو نفسية أو إسعافية. إن كنتِ قلقة على صحة طفلك أو نموه أو سلامته، تواصلي مع طبيب الأطفال أو الطوارئ في بلدك.</p></div>`;
  }
  function themeLabel() { const t = store.get("theme", "auto"); return t === "auto" ? "حسب الجوال" : t === "dark" ? "داكن" : "فاتح"; }
  function applyTheme() { const t = store.get("theme", "auto"); if (t === "auto") document.documentElement.removeAttribute("data-theme"); else document.documentElement.setAttribute("data-theme", t); }

  // ── Home ──
  const PLACES = [["home", "🏠 البيت"], ["public", "🛒 خارج البيت"], ["car", "🚗 السيارة"], ["bedtime", "🌙 وقت النوم"], ["meal", "🍽️ وقت الأكل"], ["daycare", "🎒 الحضانة"]];
  const PLACE_WORDS = { public: "السوق", car: "السياره", bedtime: "النوم", meal: "الاكل", daycare: "الحضانه", home: "" };
  const EXAMPLES = ["ضربني لما طفيت التلفزيون…", "تصيح كل ما نطلع من الحديقة…", "ما ياكل إلا الرز…", "يطلع من سريره كل شوي بعد ما أطفي النور…", "أبي أفطمه وما أعرف من وين أبدأ…", "أبي أنزع الحفاض…"];
  function viewHome() {
    const n = childName(), mo = ageMonths(), ex = EXAMPLES[Math.floor(Date.now() / 60000) % EXAMPLES.length];
    const activePlans = Object.keys(S.plans).filter((id) => PLAN[id] && !S.plans[id].done);
    return `${header()}
    <section class="stack-lg">
      <div class="hero"><h1>وش صار${n ? ` مع <span class="mark">${esc(n)}</span>` : ""}؟</h1>
        <p class="muted" style="margin-top:6px">اكتبي الموقف كأنك تكتبين لصديقتك. ${mo != null ? `الإجابة تناسب عمر ${esc(ageLabel(mo))}.` : ""}</p></div>
      <form class="card composer" data-form="ask">
        <label for="what" class="eyebrow" style="display:block;margin-bottom:4px">الموقف</label>
        <textarea id="what" name="what" class="textarea" placeholder="${esc(ex)}" maxlength="600" required></textarea>
        <div class="composer-foot">
          <div class="chips" role="group" aria-label="أين حدث؟">${PLACES.map(([id, label]) => `<button type="button" class="chip" data-place="${id}" aria-pressed="${S.draft.place === id}">${label}</button>`).join("")}</div>
          <button class="btn btn-primary btn-block" type="submit">افهمي طفلي ✨</button>
        </div>
      </form>
      <a class="calm-link" href="#/calm"><span class="ico">💛</span><span><b>أحتاج أهدأ أولاً</b><span class="muted small">إعادة ضبط في 90 ثانية قبل أن تردّي</span></span></a>
      ${activePlans.length ? `<div class="stack"><h3>خططك الحالية</h3><div class="list">${activePlans.map((id) => planRow(PLAN[id])).join("")}</div></div>` : ""}
      <div class="quick-grid">
        <a class="quick" href="#/phrases"><span>💬</span><b>جُمل جاهزة</b><small>${num(totalPhrases())} جملة لكل لحظة</small></a>
        <a class="quick" href="#/plans"><span>🗓️</span><b>خطط خطوة بخطوة</b><small>فطام، حفاض، نوم…</small></a>
      </div>
      ${S.recent.length ? `<div class="stack"><h3>آخر ما كتبتِ</h3><div class="list">${S.recent.slice(0, 4).map((r) => `<a class="row" href="#/result?q=${encodeURIComponent(r)}"><span class="grow"><b style="font-weight:500">${esc(r)}</b></span><span class="chev">‹</span></a>`).join("")}</div></div>` : ""}
      <div class="stack"><h3>أو تصفّحي المواقف</h3>${catGrid()}</div>
      <p class="disclaimer">أداة تعليمية وليست استشارة طبية. في الطوارئ اتصلي بالإسعاف فوراً.</p>
    </section>`;
  }
  const totalPhrases = () => S.library.phrases.reduce((a, g2) => a + g2.items.length, 0);
  function catGrid() {
    const counts = {}; for (const s of S.library.situations) counts[s.cat] = (counts[s.cat] || 0) + 1;
    return `<div class="cat-grid">${S.library.categories.map((c) => `<a class="cat-tile" href="#/cat/${c.id}"><span class="emoji">${c.emoji}</span><b>${esc(c.name)}</b><small>${num(counts[c.id] || 0)} موقف</small></a>`).join("")}</div>`;
  }

  // ── Result ──
  function viewResult(q, place) {
    if (!q.trim()) return viewHome();
    const safety = window.MTSafety.check(q);
    const results = window.MTSearch.search(S.index, q + " " + (PLACE_WORDS[place] || ""), { ageMonths: ageMonths(), limit: 6 });
    const top = results[0], low = !top || top.confidence < 55;
    let html = `${header("موقف جديد")}<div class="stack-lg">` + safety.map(alertCard).join("");
    if (!top) return html + `<div class="card empty"><div class="ico">🤔</div><h2>لم نجد موقفاً مطابقاً</h2><p class="muted">صفي ماذا فعل طفلك، وماذا حدث قبلها، وأين كنتم.</p><a class="btn btn-primary" href="#/">جرّبي مرة أخرى</a></div><div class="stack"><h3>تصفّحي المواقف</h3>${catGrid()}</div></div>`;
    if (low) html += `<div class="note note-sun"><b>ليس مطابقاً تماماً؟</b> اخترنا أقرب موقف. أضيفي تفاصيل (ماذا فعل، ماذا حدث قبلها، أين) لنتيجة أدق، أو انظري الخيارات بالأسفل.</div>`;
    html += situationBody(top.situation, { confidence: top.confidence, query: q });
    const others = results.slice(1).filter((r) => r.confidence >= 25);
    if (others.length) html += `<div class="stack"><h3>مواقف قريبة أخرى</h3><div class="list">${others.map((r) => situationRow(r.situation, r.confidence)).join("")}</div></div>`;
    return html + "</div>";
  }
  function alertCard(a) {
    return `<div class="alert alert-${a.level}" role="alert"><h3>${a.level === "emergency" ? "🚨 " : a.level === "crisis" ? "💙 " : "🩺 "}${esc(a.title)}</h3><p>${esc(a.body)}</p>
      ${a.links.length ? `<div class="links">${a.links.map((l) => `<a href="${esc(l.href)}">${esc(l.label)}</a>`).join("")}</div>` : ""}</div>`;
  }
  function situationRow(s, pct) { const c = CAT[s.cat] || {}; return `<a class="row" href="#/s/${s.id}"><span style="font-size:20px">${c.emoji || "•"}</span><span class="grow"><b>${esc(s.t)}</b><small>${esc(c.name || "")}</small></span>${pct != null ? `<span class="pct">${num(pct)}٪</span>` : `<span class="chev">‹</span>`}</a>`; }
  function viewSituation(id) { const s = SIT[id]; if (!s) return `${header("رجوع")}<div class="card empty"><h2>الموقف غير موجود</h2><a class="btn btn-primary" href="#/browse">تصفّحي</a></div>`; return `${header("رجوع")}<div class="stack-lg">${situationBody(s, {})}</div>`; }

  const TEMP_TIPS = {
    sensitive: "الطفل الحساس يشعر بكل شيء بقوة أكبر. خففي الإضاءة والأصوات والكلام في اللحظات الصعبة، ونبّهيه قبل التغييرات بوقت كافٍ.",
    strong: "الطفل قوي الإرادة يحتاج أن يشعر ببعض السيطرة. أعطيه خيارات حقيقية ودعيه «يفوز» في الأمور الصغيرة، فيتقبل حدودك في الأمور الكبيرة.",
    shy: "الطفل الخجول يحتاج وقتاً. هيئيه للأماكن والأشخاص الجدد، ولا تجبريه على السلام أو الحضن أو الأداء أمام الناس.",
    energetic: "الطفل كثير الحركة يهدأ بالحركة. أضيفي قفزاً ودفعاً وجرياً قبل أن تطلبي منه الجلوس.",
    easy: "الطفل الهادئ قد لا يُلاحظ حين يتعب. مشاعره الكبيرة أقل ظهوراً لكنها تحتاج نفس الاحتواء.",
  };
  function situationBody(s, { confidence, query }) {
    const c = CAT[s.cat] || {}, n = childName(), mo = ageMonths(), saved = S.saved.has(s.id);
    const youngNote = s.young && (mo == null || mo < 24 || (S.profile && S.profile.verbal === "none"));
    const outOfRange = mo != null && (mo < s.age[0] - 2 || mo > s.age[1] + 6);
    const tempTip = ((S.profile && S.profile.temperament) || []).map((t) => TEMP_TIPS[t]).filter(Boolean)[0];
    const relPlan = PLAN_FOR[s.id] && PLAN[PLAN_FOR[s.id]];
    return `
      <div class="card result-head"><span class="tag">${c.emoji || ""} ${esc(c.name || "")}</span><h1>${esc(s.t)}</h1>
        ${query ? `<div class="you-said">كتبتِ: «${esc(query.length > 140 ? query.slice(0, 140) + "…" : query)}»</div>` : ""}
        ${confidence != null ? `<div class="match"><span>التطابق</span><div class="match-bar"><i style="width:${confidence}%"></i></div><span>${num(confidence)}٪</span></div>` : ""}</div>
      ${outOfRange ? `<div class="note note-sun">هذا الإرشاد مكتوب لعمر ${esc(ageLabel(s.age[0]))} إلى ${esc(ageLabel(s.age[1]))}، و${n ? esc(n) : "طفلك"} عمره ${esc(ageLabel(mo))}، فكيّفي الكلمات لمستواه.</div>` : ""}
      <div class="card"><div class="section-title"><span class="ico ico-brain">🧠</span><h2>ماذا يحدث في دماغ ${n ? esc(n) : "طفلك"}</h2></div><p style="margin:0">${esc(g(s.brain))}</p></div>
      <div class="card"><div class="section-title"><span class="ico ico-now">⚡</span><h2>افعلي هذا الآن</h2></div><ol class="steps">${s.now.map((x) => `<li>${esc(g(x))}</li>`).join("")}</ol></div>
      <div class="card"><div class="section-title"><span class="ico ico-say">💬</span><h2>قولي هذا</h2></div>
        ${s.say.map((x, i) => `<div class="say"><q>${esc(g(x))}</q><button class="copy" data-copy="${i}" data-sid="${s.id}" aria-label="نسخ الجملة">نسخ</button></div>`).join("")}
        ${youngNote ? `<div class="note note-sky" style="margin-top:12px"><b>للصغار / قليلي الكلام:</b> ${esc(g(s.young))}</div>` : ""}</div>
      <div class="card"><div class="section-title"><span class="ico ico-avoid">✋</span><h2>تجنّبي قول</h2></div>${s.avoid.map(([say, why]) => `<div class="avoid"><b>${esc(g(say))}</b><span>${esc(why)}</span></div>`).join("")}</div>
      <div class="card"><div class="section-title"><span class="ico ico-next">🔁</span><h2>المرة القادمة (الوقاية)</h2></div><ul class="clean">${s.after.map((x) => `<li>${esc(g(x))}</li>`).join("")}</ul>
        ${tempTip ? `<div class="note note-sun" style="margin-top:12px"><b>لشخصية ${n ? esc(n) : "طفلك"}:</b> ${esc(tempTip)}</div>` : ""}</div>
      ${relPlan ? `<a class="card plan-cta" href="#/plans/${relPlan.id}"><span class="emoji">${relPlan.emoji}</span><span class="grow"><b>خطة خطوة بخطوة: ${esc(relPlan.name)}</b><small>${esc(relPlan.desc)}</small></span><span class="chev">‹</span></a>` : ""}
      <div class="card"><div class="section-title"><span class="ico ico-sci">📚</span><h2>العلم وراءها</h2></div>${s.p.map((pid) => principleBlock(PRIN[pid])).join("")}</div>
      <div class="actions">
        <button class="btn btn-ghost" data-act="save" data-sid="${s.id}" aria-pressed="${saved}"><span>${saved ? "♥" : "♡"}</span>${saved ? "محفوظ" : "حفظ"}</button>
        <button class="btn btn-ghost" data-act="log" data-sid="${s.id}"><span>✎</span>سجّليه</button>
        <button class="btn btn-ghost" data-act="share" data-sid="${s.id}"><span>↗</span>مشاركة</button>
      </div>
      <p class="disclaimer">أداة تعليمية مبنية على أبحاث نمو الطفل، وليست استشارة طبية.</p>`;
  }
  const PLAN_FOR = { "wean-start": "plan-wean", "wean-cries": "plan-wean", "wean-sleep-without": "plan-wean", "wean-guilt": "plan-wean", "wean-night": "plan-night-wean", "wean-cosleep-feed": "plan-night-wean", "sleep-night-wake": "plan-night-wean", "wean-bottle": "plan-bottle", "wean-pacifier": "plan-pacifier",
    "potty-start": "plan-potty", "potty-refuses": "plan-potty", "potty-tell": "plan-potty", "sleep-own-bed": "plan-own-bed", "sleep-only-with-me": "plan-own-bed", "screen-asks-all-day": "plan-screens", "screen-turn-off": "plan-screens", "eat-screen": "plan-screens", "sib-new-baby-prep": "plan-new-sibling", "sib-jealous": "plan-new-sibling" };
  function principleBlock(p) {
    if (!p) return "";
    const cites = p.src.map((id) => SRC[id]).filter(Boolean).map((x) => `${esc(x.author)}، <i dir="ltr">${esc(x.title)}</i> (${x.year})`).join(" · ");
    return `<details class="principle"><summary><b>${esc(p.name)}</b><span>${esc(p.line)}</span></summary><p>${esc(p.detail)}</p><div class="cite">مبني على: ${cites}</div></details>`;
  }

  // ── Browse ──
  function viewBrowse() { return `${header()}<div class="stack-lg"><div><h1>المواقف</h1><p class="muted">${num(S.library.situations.length)} موقفاً من الحياة اليومية، مرتبة حسب الموضوع.</p></div>${catGrid()}</div>`; }
  function viewCategory(id) {
    const c = CAT[id]; if (!c) return viewBrowse();
    const mo = ageMonths(), fits = (s) => (mo == null || (mo >= s.age[0] && mo <= s.age[1]) ? 1 : 0);
    const list = S.library.situations.filter((s) => s.cat === id).sort((a, b) => fits(b) - fits(a));
    return `${header("المواقف")}<div class="stack-lg"><div><div style="font-size:34px">${c.emoji}</div><h1>${esc(c.name)}</h1></div><div class="list">${list.map((s) => situationRow(s)).join("")}</div></div>`;
  }

  // ── Phrases ──
  function viewPhrases(q) {
    const res = q.trim() ? window.MTSearch.searchPhrases(S.library, q) : [];
    return `${header()}<div class="stack-lg"><div><h1>جُمل جاهزة</h1><p class="muted">${num(totalPhrases())} جملة مكتوبة بصيغة ${isGirl() ? "البنت" : "الولد"}${childName() ? " وباسم " + esc(childName()) : ""}. انسخيها أو احفظي ما تحبين.</p></div>
      <form class="search-box" data-form="phrase-search"><input class="input" name="pq" value="${esc(q)}" placeholder="ابحثي: نوم، أكل، حمام، غضب…" /><button class="btn btn-primary btn-sm" type="submit">بحث</button></form>
      ${q.trim() ? (res.length ? `<div class="card">${res.map((r) => phraseItem(r.group, r.item)).join("")}</div>` : `<div class="note note-sun">لا نتائج. جرّبي كلمة أخرى أو تصفّحي المجموعات.</div>`) : ""}
      <div class="ph-grid">${S.library.phrases.map((pg) => `<a class="ph-tile" href="#/phrases/${pg.id}"><span class="emoji">${pg.emoji}</span><b>${esc(pg.name)}</b><small>${num(pg.items.length)} جملة</small></a>`).join("")}</div></div>`;
  }
  const phKey = (gid, it) => gid + "::" + it.t;
  function phraseItem(pg, it) {
    const k = phKey(pg.id, it), fav = S.favs.has(k);
    return `<div class="say ph"><div class="grow"><q>${esc(g(it.t))}</q>${it.n ? `<small class="ph-note">${esc(it.n)}</small>` : ""}</div>
      <div class="ph-acts"><button class="copy" data-pcopy="${esc(k)}" aria-label="نسخ">نسخ</button><button class="fav" data-fav="${esc(k)}" aria-pressed="${fav}" aria-label="حفظ">${fav ? "♥" : "♡"}</button></div></div>`;
  }
  function viewPhraseGroup(id) {
    const pg = PH[id]; if (!pg) return viewPhrases("");
    return `${header("الجُمل")}<div class="stack-lg"><div><div style="font-size:34px">${pg.emoji}</div><h1>${esc(pg.name)}</h1><p class="muted">${esc(pg.desc)}</p></div>
      <div class="card ph-list">${pg.items.map((it) => phraseItem(pg, it)).join("")}</div>
      <button class="btn btn-ghost btn-block" data-act="share-group" data-gid="${pg.id}">↗ مشاركة المجموعة</button></div>`;
  }

  // ── Plans ──
  function planProgress(p) { const st = S.plans[p.id]; if (!st) return 0; return Math.round((st.done ? p.stages.length : (st.checked || []).length) / p.stages.length * 100); }
  function planRow(p) { const pr = planProgress(p); return `<a class="row" href="#/plans/${p.id}"><span style="font-size:22px">${p.emoji}</span><span class="grow"><b>${esc(p.name)}</b><small>${S.plans[p.id] ? `التقدم ${num(pr)}٪` : esc(p.age)}</small></span><span class="chev">‹</span></a>`; }
  function viewPlans() {
    return `${header()}<div class="stack-lg"><div><h1>خطط خطوة بخطوة</h1><p class="muted">خطط متدرجة لأكبر التحولات: الفطام، نزع الحفاض، النوم في سريره، اللهّاية، الشاشات، والأخ الجديد. في كل مرحلة: ماذا تفعلين، وماذا تقولين، وهمسة قبل النوم.</p></div>
      <div class="list">${S.library.plans.map(planRow).join("")}</div></div>`;
  }
  function viewPlan(id) {
    const p = PLAN[id]; if (!p) return viewPlans();
    const st = S.plans[id], checked = new Set((st && st.checked) || []), pr = planProgress(p);
    return `${header("الخطط")}<div class="stack-lg">
      <div class="card result-head"><span class="tag">${p.emoji} خطة ${p.days ? num(p.days) + " يوماً" : "متدرجة"}</span><h1>${esc(p.name)}</h1><div class="you-said" style="font-style:normal">${esc(p.desc)}</div>
        <div class="match"><span>التقدم</span><div class="match-bar"><i style="width:${pr}%"></i></div><span>${num(pr)}٪</span></div></div>
      <div class="note note-sky"><b>العمر المناسب:</b> ${esc(p.age)}</div>
      ${st ? "" : `<button class="btn btn-primary btn-block" data-act="plan-start" data-pid="${p.id}">ابدئي الخطة</button>`}
      <div class="card"><div class="section-title"><span class="ico ico-next">🧰</span><h2>قبل البدء</h2></div><ul class="clean">${p.prep.map((x) => `<li>${esc(g(x))}</li>`).join("")}</ul></div>
      ${p.stages.map((s2, i) => `<div class="card stage ${checked.has(i) ? "is-done" : ""}">
        <div class="stage-head"><span class="stage-num">${num(i + 1)}</span><h2>${esc(s2.title)}</h2></div>
        <h3 class="sub">افعلي</h3><ul class="clean">${s2.do.map((x) => `<li>${esc(g(x))}</li>`).join("")}</ul>
        ${s2.say.length ? `<h3 class="sub">قولي</h3>${s2.say.map((x) => `<div class="say"><q>${esc(g(x))}</q><button class="copy" data-raw="${esc(g(x))}">نسخ</button></div>`).join("")}` : ""}
        ${s2.night.length ? `<h3 class="sub">🌙 همسة قبل النوم</h3>${s2.night.map((x) => `<div class="say night"><q>${esc(g(x))}</q><button class="copy" data-raw="${esc(g(x))}">نسخ</button></div>`).join("")}` : ""}
        ${st ? `<button class="btn ${checked.has(i) ? "btn-ghost" : "btn-line"} btn-block" style="margin-top:14px" data-act="plan-check" data-pid="${p.id}" data-i="${i}">${checked.has(i) ? "✓ أنجزنا هذه المرحلة" : "علّمي المرحلة كمنجزة"}</button>` : ""}
      </div>`).join("")}
      <div class="card"><div class="section-title"><span class="ico ico-say">💡</span><h2>نصائح</h2></div><ul class="clean">${p.tips.map((x) => `<li>${esc(g(x))}</li>`).join("")}</ul></div>
      <div class="card"><div class="section-title"><span class="ico ico-avoid">⚠️</span><h2>انتبهي</h2></div><ul class="clean">${p.warn.map((x) => `<li>${esc(g(x))}</li>`).join("")}</ul></div>
      ${st ? `<button class="btn btn-ghost btn-block" data-act="plan-reset" data-pid="${p.id}">إعادة الخطة من البداية</button>` : ""}
      <p class="disclaimer">أداة تعليمية. استشيري الطبيب في أي أمر صحي أو غذائي.</p></div>`;
  }

  // ── Saved ──
  function viewSaved() {
    const items = [...S.saved].map((id) => SIT[id]).filter(Boolean);
    const favs = [...S.favs].map((k) => { const [gid, t] = k.split("::"); return PH[gid] ? { pg: PH[gid], it: PH[gid].items.find((x) => x.t === t) } : null; }).filter((x) => x && x.it);
    return `${header("أنا")}<div class="stack-lg"><div><h1>المحفوظات</h1><p class="muted">مواقفك وجملك المفضلة، جاهزة عند الحاجة.</p></div>
      <h3>المواقف</h3>${items.length ? `<div class="list">${items.map((s) => situationRow(s)).join("")}</div>` : `<div class="card empty"><div class="ico">♡</div><p class="muted">اضغطي «حفظ» في أي موقف ليظهر هنا.</p></div>`}
      <h3>الجمل المفضلة</h3>${favs.length ? `<div class="card">${favs.map((f) => phraseItem(f.pg, f.it)).join("")}</div>` : `<div class="card empty"><div class="ico">💬</div><p class="muted">اضغطي ♡ بجانب أي جملة في «جُمل جاهزة».</p></div>`}</div>`;
  }

  // ── Insights ──
  const BUCKETS = [["الصباح", 5, 11], ["الظهر", 11, 15], ["العصر", 15, 19], ["المساء", 19, 24], ["الليل", 0, 5]];
  function viewInsights() {
    const log = S.log, n = childName() || "طفلك";
    if (log.length < 3) return `${header("أنا")}<div class="stack-lg"><div><h1>الأنماط</h1><p class="muted">اكتشفي ما وراء المواقف الصعبة عند ${esc(n)}.</p></div>
      <div class="card empty"><div class="ico">📊</div><h2>سجّلي ${num(3 - log.length)} ${3 - log.length === 1 ? "موقفاً" : "مواقف"} أخرى</h2><p class="muted">بعد كل إجابة اضغطي <b>«سجّليه»</b>. بعد عدة مواقف سترين متى تحدث أكثر، وماذا تفعلين حيال ذلك.</p></div>${log.length ? logList(log) : ""}</div>`;
    const now = Date.now(), week = log.filter((e) => now - e.ts < 7 * 864e5).length;
    const byBucket = BUCKETS.map(([l, a, b]) => [l, log.filter((e) => { const h = new Date(e.ts).getHours(); return h >= a && h < b; }).length]);
    const byCat = {}; for (const e of log) byCat[e.cat] = (byCat[e.cat] || 0) + 1;
    const cats = Object.entries(byCat).sort((a, b) => b[1] - a[1]).slice(0, 5);
    const max = Math.max(...byBucket.map((x) => x[1]), 1), maxC = Math.max(...cats.map((x) => x[1]), 1);
    return `${header("أنا")}<div class="stack-lg"><div><h1>الأنماط</h1><p class="muted">ما الذي يجمع المواقف الصعبة عند ${esc(n)}.</p></div>
      <div class="stat-row"><div class="stat"><b>${num(log.length)}</b><small>موقفاً مسجلاً</small></div><div class="stat"><b>${num(week)}</b><small>هذا الأسبوع</small></div><div class="stat"><b>${num(Object.keys(byCat).length)}</b><small>مواضيع</small></div></div>
      ${buildInsights(log, byBucket, cats).map((t) => `<div class="note note-sky">💡 ${t}</div>`).join("")}
      <div class="card stack"><h3>متى يحدث</h3><div class="bars">${byBucket.map(([l, v]) => `<div class="bar"><span>${l}</span><div class="track"><i style="width:${(v / max) * 100}%"></i></div><b>${num(v)}</b></div>`).join("")}</div></div>
      <div class="card stack"><h3>عن ماذا</h3><div class="bars">${cats.map(([id, v]) => `<div class="bar"><span>${esc((CAT[id] || {}).emoji || "")} ${esc(((CAT[id] || {}).name || id).split(/[و،]/)[0].trim())}</span><div class="track"><i style="width:${(v / maxC) * 100}%"></i></div><b>${num(v)}</b></div>`).join("")}</div></div>
      ${logList(log)}</div>`;
  }
  function buildInsights(log, byBucket, cats) {
    const out = [], total = log.length, [peakLabel, peak] = byBucket.slice().sort((a, b) => b[1] - a[1])[0];
    if (peak / total >= 0.4) {
      const tips = { "العصر": "هذه «ساعة الانهيار» المعروفة: الجوع والتعب في ذروتهما. جرّبي سناكاً فيه بروتين حوالي 3:30، وساعة هادئة قليلة الطلبات قبل العشاء.", "المساء": "صعوبات المساء غالباً تعني جسداً مرهقاً. قدّمي روتين النوم 20–30 دقيقة لأسبوع.", "الصباح": "صعوبات الصباح غالباً من الاستعجال. جهّزي من الليل وأضيفي خمس دقائق حضن قبل اللبس.", "الظهر": "صعوبات الظهر ترتبط غالباً بالجوع أو تأخر القيلولة. راجعي موعد الغداء والراحة.", "الليل": "صعوبات الليل مرتبطة بالنوم غالباً. انظري قسم النوم وخطة النوم في سريره." };
      out.push(`<b>${num(Math.round((peak / total) * 100))}٪ من المواقف الصعبة تحدث في ${peakLabel}.</b> ${tips[peakLabel]}`);
    }
    if (cats[0] && cats[0][1] / total >= 0.4) out.push(`<b>أغلب المواقف عن «${esc((CAT[cats[0][0]] || {}).name || "")}».</b> <a href="#/cat/${cats[0][0]}">كل مواقف هذا الموضوع ←</a>`);
    const recent = log.filter((e) => Date.now() - e.ts < 7 * 864e5).length, prior = log.filter((e) => { const d = Date.now() - e.ts; return d >= 7 * 864e5 && d < 14 * 864e5; }).length;
    if (prior >= 3 && recent < prior) out.push(`<b>مواقف صعبة أقل هذا الأسبوع (${num(recent)}) من الأسبوع الماضي (${num(prior)}).</b> ما تفعلينه ينجح. 💛`);
    if (!out.length) out.push("لا يوجد نمط واضح بعد. استمري في التسجيل؛ غالباً يظهر النمط بعد 7–10 مواقف.");
    return out;
  }
  function logList(log) {
    return `<div class="stack"><h3>آخر ما سجّلتِ</h3><div class="list">${log.slice().reverse().slice(0, 15).map((e) => { const s = SIT[e.sid], d = new Date(e.ts);
      return `<div class="row"><span class="grow"><b>${esc(s ? s.t : "موقف")}</b><small>${d.toLocaleDateString("ar", { month: "short", day: "numeric" })} · ${d.toLocaleTimeString("ar", { hour: "numeric", minute: "2-digit" })}</small></span><button class="copy" style="color:var(--muted)" data-act="unlog" data-ts="${e.ts}" aria-label="حذف">✕</button></div>`; }).join("")}</div></div>`;
  }

  // ── Calm ──
  const MANTRAS = ["هذا صعب، وأنا أقدر على الصعب.", "طفلي لا يصعّب عليّ… طفلي يمر بوقت صعب.", "لا يلزمني أن أحل هذا في عشر ثوانٍ.", "هدوئي أقوى أداة أملكها.", "أقدر أكون حازمة ولطيفة في نفس الوقت."];
  function viewCalm() {
    return `${header("رجوع")}<section class="calm"><div class="eyebrow">إعادة ضبط في 90 ثانية</div><h1 style="margin-top:6px">تنفّسي مع الدائرة</h1>
      <p class="muted">المشاعر الكبيرة في الجسد تستمر حوالي 90 ثانية إن لم نغذّها. لنعبر هذه الموجة معاً.</p>
      <div class="breath" id="breath"><div class="breath-core" id="breath-label">جاهزة</div></div>
      <div class="mantra" id="mantra">${esc(MANTRAS[0])}</div><p class="muted small" id="calm-timer">90 ثانية</p>
      <div class="stack" style="margin-top:18px"><a class="btn btn-primary btn-block" href="#/">أنا جاهزة للرد ←</a></div></section>`;
  }
  let calmTimer = null;
  function startCalm() {
    clearInterval(calmTimer);
    const el = document.getElementById("breath"), label = document.getElementById("breath-label"), mantra = document.getElementById("mantra"), timer = document.getElementById("calm-timer");
    if (!el) return; let t = 0;
    const tick = () => {
      if (!document.getElementById("breath")) return clearInterval(calmTimer);
      const ph = t % 10; if (ph === 0) { el.className = "breath in"; label.textContent = "شهيق"; } if (ph === 4) { el.className = "breath out"; label.textContent = "زفير"; }
      if (t % 20 === 0) mantra.textContent = MANTRAS[(t / 20) % MANTRAS.length];
      const left = Math.max(0, 90 - t); timer.textContent = left ? `${num(left)} ثانية` : "أحسنتِ. 💛";
      if (!left) { clearInterval(calmTimer); label.textContent = "أحسنتِ"; el.className = "breath"; } t++;
    };
    tick(); calmTimer = setInterval(tick, 1000);
  }

  function viewScience() {
    return `${header("رجوع")}<div class="stack-lg"><div><h1>العلم وراء التطبيق</h1><p class="muted">كل إجابة ترتبط بمبدأ أو أكثر، ملخّصة بكلماتنا من أبحاث وكتب منشورة لمختصين في نمو الطفل. لسنا تابعين لهؤلاء المؤلفين ولا يتبنّون التطبيق.</p></div>
      <div class="card">${S.library.principles.map(principleBlock).join("")}</div>
      <div class="card stack"><h3>المصادر</h3><ul class="clean small">${S.library.sources.map((s) => `<li>${esc(s.author)} — <i dir="ltr">${esc(s.title)}</i> (${s.year})${s.note ? ` · <span class="muted">${esc(s.note)}</span>` : ""}</li>`).join("")}</ul></div></div>`;
  }

  // ───────── events ─────────
  document.addEventListener("submit", (e) => {
    const form = e.target.closest("form[data-form]"); if (!form) return; e.preventDefault();
    const kind = form.dataset.form;
    if (kind === "profile") {
      const temperament = [...form.querySelectorAll("[data-temp][aria-pressed=true]")].map((b) => b.dataset.temp);
      S.profile = { name: form.name.value.trim(), birth: form.birth.value, gender: (form.querySelector("[name=gender]:checked") || {}).value || "m", temperament, verbal: form.verbal.value, siblings: form.siblings.checked };
      store.set("profile", S.profile); toast("تم الحفظ ✓"); go("#/");
    }
    if (kind === "ask") {
      const q = form.what.value.trim(); if (!q) return;
      S.recent = [q, ...S.recent.filter((r) => r !== q)].slice(0, 8); store.set("recent", S.recent);
      const place = S.draft.place; S.draft = { text: "", place: null };
      go(`#/result?q=${encodeURIComponent(q)}${place ? "&place=" + place : ""}`);
    }
    if (kind === "phrase-search") go(`#/phrases?q=${encodeURIComponent(form.pq.value.trim())}`);
  });
  document.addEventListener("input", (e) => { if (e.target.id === "what") S.draft.text = e.target.value; });
  document.addEventListener("click", (e) => {
    const t = e.target.closest("[data-act],[data-place],[data-temp],[data-copy],[data-pcopy],[data-fav],[data-raw]"); if (!t) return;
    if (t.dataset.place) { S.draft.place = S.draft.place === t.dataset.place ? null : t.dataset.place; for (const b of document.querySelectorAll("[data-place]")) b.setAttribute("aria-pressed", String(b.dataset.place === S.draft.place)); return; }
    if (t.dataset.temp) { t.setAttribute("aria-pressed", String(t.getAttribute("aria-pressed") !== "true")); return; }
    if (t.dataset.copy != null && t.dataset.sid) { const s = SIT[t.dataset.sid]; if (s) copy(g(s.say[+t.dataset.copy])); return; }
    if (t.dataset.raw != null) { copy(t.dataset.raw); return; }
    if (t.dataset.pcopy) { const [gid, txt] = t.dataset.pcopy.split("::"); if (PH[gid]) copy(g(txt)); return; }
    if (t.dataset.fav) { const k = t.dataset.fav; if (S.favs.has(k)) { S.favs.delete(k); toast("أُزيلت من المفضلة"); } else { S.favs.add(k); toast("أُضيفت للمفضلة ♥"); } store.set("favs", [...S.favs]); t.setAttribute("aria-pressed", String(S.favs.has(k))); t.textContent = S.favs.has(k) ? "♥" : "♡"; return; }
    const act = t.dataset.act, sid = t.dataset.sid, pid = t.dataset.pid;
    if (act === "back") { if (history.length > 1) history.back(); else go("#/"); }
    if (act === "retry") location.reload();
    if (act === "welcome") { S.welcomed = true; store.set("welcomed", true); go(S.profile ? "#/" : "#/profile"); }
    if (act === "install" && installPrompt) { installPrompt.prompt(); installPrompt.userChoice.finally(() => { installPrompt = null; render(); }); }
    if (act === "save") { if (S.saved.has(sid)) { S.saved.delete(sid); toast("أُزيل من المحفوظات"); } else { S.saved.add(sid); toast("تم الحفظ ♥"); } store.set("saved", [...S.saved]); t.setAttribute("aria-pressed", String(S.saved.has(sid))); t.innerHTML = `<span>${S.saved.has(sid) ? "♥" : "♡"}</span>${S.saved.has(sid) ? "محفوظ" : "حفظ"}`; }
    if (act === "log") { const s = SIT[sid]; S.log.push({ sid, cat: s.cat, ts: Date.now() }); if (S.log.length > 500) S.log = S.log.slice(-500); store.set("log", S.log); toast("سُجّل، راجعي «الأنماط» لاكتشاف المحفّزات"); }
    if (act === "unlog") { S.log = S.log.filter((x) => String(x.ts) !== t.dataset.ts); store.set("log", S.log); render(); }
    if (act === "share") shareText(SIT[sid] && `${SIT[sid].t}\n\nقولي:\n${SIT[sid].say.map((x) => "• " + g(x)).join("\n")}\n\nتجنّبي:\n${SIT[sid].avoid.map((a) => "• " + g(a[0])).join("\n")}\n\n— من تطبيق «ماما تفهم»`, SIT[sid] && SIT[sid].t);
    if (act === "share-group") { const pg = PH[t.dataset.gid]; if (pg) shareText(`${pg.name}\n\n${pg.items.map((it) => "• " + g(it.t)).join("\n")}\n\n— من تطبيق «ماما تفهم»`, pg.name); }
    if (act === "plan-start") { S.plans[pid] = { start: Date.now(), checked: [] }; store.set("plans", S.plans); toast("بدأت الخطة. بالتوفيق 💛"); render(); }
    if (act === "plan-check") { const st = S.plans[pid]; const i = +t.dataset.i; const set = new Set(st.checked || []); set.has(i) ? set.delete(i) : set.add(i); st.checked = [...set]; st.done = set.size === PLAN[pid].stages.length; store.set("plans", S.plans); if (st.done) toast("أنجزتِ الخطة كاملة! 🎉"); render(); }
    if (act === "plan-reset") { if (confirm("إعادة الخطة من البداية؟")) { delete S.plans[pid]; store.set("plans", S.plans); render(); } }
    if (act === "theme") { const order = ["auto", "light", "dark"], cur = store.get("theme", "auto"); store.set("theme", order[(order.indexOf(cur) + 1) % 3]); applyTheme(); render(); }
    if (act === "clear-data") { if (confirm("مسح المحفوظات والبحث الأخير والمواقف المسجلة وتقدم الخطط من هذا الجهاز؟")) { S.saved = new Set(); S.favs = new Set(); S.log = []; S.recent = []; S.plans = {}; ["saved", "favs", "log", "recent", "plans"].forEach(store.del); toast("تم المسح"); render(); } }
  });
  function shareText(text, title) { if (!text) return; if (navigator.share) navigator.share({ title, text }).catch(() => { /* cancelled */ }); else copy(text); }

  window.addEventListener("hashchange", render);
  applyTheme(); boot();
  if ("serviceWorker" in navigator && (location.protocol === "https:" || location.hostname === "localhost")) window.addEventListener("load", () => navigator.serviceWorker.register("/sw.js").catch(() => { /* optional */ }));
})();
