import { Suspense, lazy, useEffect, useRef, useState } from "react";
import { motion } from "framer-motion";
import Lenis from "lenis";
import { BUY_URL, BUY_LABEL, INSTAGRAM, TESTIMONIALS } from "./config.js";

const Scene = lazy(() => import("./Scene.jsx"));

const up = {
  initial: { opacity: 0, y: 28 },
  whileInView: { opacity: 1, y: 0 },
  viewport: { once: true, margin: "-60px" },
  transition: { duration: 0.7, ease: [0.2, 0.7, 0.2, 1] },
};

const PAINS = [
  ["👻", "يختفي فجأة", "ويرجع كأن ما صار شي.. وإنتِ تحترقين من الانتظار"],
  ["🧊", "بارد معك", "وحنون ودمه خفيف مع الكل إلا إنتِ"],
  ["💔", "تعطينه كل شي", "وكل ما عطيتي أكثر.. صار يقدّرك أقل"],
  ["📱", "رسالته تحيّرك", "تكتبين الرد وتمسحينه عشر مرات وما تدرين وش تقولين"],
];

const APP_FEATURES = [
  ["تحليل رسائله", "افهمي نيّته ورا كل رسالة خلال دقائق"],
  ["ردود جاهزة", "وش تقولين بالضبط.. بثقة وهدوء"],
  ["60 لعبة لكشف نية الشريك", "اختبارات تفاعلية تكشف مشاعره ونواياه"],
  ["تفعيل هالة الجذب", "تمارين يومية تعزز جاذبيتك وطاقتك"],
  ["بروتوكول 60 ثانية", "خطة إنقاذ فورية لحظة الخلاف أو التوتر"],
];

const FAQ = [
  ["لمين هالباقة؟", "لكل امرأة تبي تفهم كيف يفكر الرجل، وتوقف تكون الطرف اللي يركض ورا الاهتمام."],
  ["كيف أستلم الباقة؟", "اضغطي زر «أبي الباقة» وكمّلي الدفع، وتوصلك الباقة مباشرة بعد الشراء."],
  ["أقدر أسأل قبل ما أطلب؟", "أكيد، راسلينا بالخاص أو علّقي «سيطرة» على أي ريل ونرد عليك."],
];

function Cta({ big, label = BUY_LABEL }) {
  return (
    <a className={"cta" + (big ? " cta--big" : "")} href={BUY_URL} target="_blank" rel="noopener" onClick={() => { try { window.clarity && window.clarity("event", "buy_click"); window.va && window.va("event", { name: "buy_click" }); } catch (e) {} }}>
      <span>{label}</span>
      <span className="cta__arrow">←</span>
    </a>
  );
}

export default function App() {
  const scroll = useRef(0);
  const [showBar, setShowBar] = useState(false);
  const [allMsgs, setAllMsgs] = useState(false);

  useEffect(() => {
    const lenis = new Lenis({ lerp: 0.1 });
    let id;
    const raf = (t) => { lenis.raf(t); id = requestAnimationFrame(raf); };
    id = requestAnimationFrame(raf);
    const onScroll = () => {
      const y = window.scrollY, h = window.innerHeight;
      scroll.current = Math.min(1, y / h);
      setShowBar(y > h * 0.7);
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
    return () => { cancelAnimationFrame(id); lenis.destroy(); window.removeEventListener("scroll", onScroll); };
  }, []);

  return (
    <>
      <header className="top">
        <span className="brand">د. مها أحمد</span>
        <span className="badge">للنساء فقط</span>
      </header>

      {/* 1. HERO */}
      <section className="hero">
        <div className="hero__stage">
          <div className="hero__glow" />
          <Suspense fallback={<img className="hero__fallback" src="og.jpg" alt="" />}>
            <Scene scroll={scroll} />
          </Suspense>
        </div>
        <motion.div className="hero__copy" {...up}>
          <p className="eyebrow">باقة «الهالة المسيطرة»</p>
          <h1>ليش هو يتعلق <em>بغيرك</em>..<br />وإنتِ اللي تعطين كل شي؟</h1>
          <p className="lead">
            كتاب <b>«سيكولوجية السيطرة»</b> + تطبيق <b>«طوارئ العلاقة»</b>.
            افهمي عقله، واعرفي وش تقولين بكل موقف.. وصيري المرأة اللي ما يقدر يستغني عنها.
          </p>
          <Cta big />
          <p className="micro">يوصلك كل شي بالخاص وبسرية</p>
        </motion.div>
      </section>

      {/* 2. PAIN */}
      <section className="sec">
        <motion.h2 {...up}>إذا وحدة من هذي <em>تصير معك</em>..</motion.h2>
        <div className="pains">
          {PAINS.map(([e, t, d], i) => (
            <motion.div className="pain" key={t} {...up} transition={{ ...up.transition, delay: i * 0.08 }}>
              <span className="pain__e">{e}</span>
              <h3>{t}</h3>
              <p>{d}</p>
            </motion.div>
          ))}
        </div>
        <motion.p className="turn" {...up}>المشكلة مو فيك.. المشكلة إن محد علّمك <b>كيف يفكر هو</b>.</motion.p>
      </section>

      {/* 3. SOLUTION */}
      <section className="sec sec--dark">
        <motion.h2 {...up}>الحل بين يدينك: <em>جزئين</em> يكمّلون بعض</motion.h2>
        <div className="duo">
          <motion.div className="duo__card" {...up}>
            <img src="cover.jpg" alt="كتاب سيكولوجية السيطرة" className="duo__book" />
            <div>
              <span className="tag">الكتاب</span>
              <h3>«سيكولوجية السيطرة»</h3>
              <p>يفتح لك عقل الرجل من جوّا: وش اللي يخليه يتعلق، ووش اللي يخليه يبرد ويبتعد.. وكيف تقلبين المعادلة لصالحك.</p>
            </div>
          </motion.div>
          <motion.div className="duo__card" {...up} transition={{ ...up.transition, delay: 0.1 }}>
            <img src="app.png" alt="تطبيق طوارئ العلاقة" className="duo__phone" />
            <div>
              <span className="tag">التطبيق</span>
              <h3>«طوارئ العلاقة»</h3>
              <p>كأن عندك صديقة خبيرة بجيبك.. تفتحينه بأي لحظة وتعرفين وش تسوين.</p>
              <ul className="feats">
                {APP_FEATURES.map(([t, d]) => (<li key={t}><b>{t}</b><span>{d}</span></li>))}
              </ul>
            </div>
          </motion.div>
        </div>
        <motion.div className="center" {...up}><Cta big /></motion.div>
      </section>

      {/* 4. TESTIMONIALS (real only) */}
      {TESTIMONIALS.length > 0 && (
        <section className="sec">
          <motion.h2 {...up}>رسائل البنات <em>بعد الباقة</em></motion.h2>
          <motion.p className="msgs__note" {...up}>من تقييمات المشتريات الحقيقية • بدون أسماء احتراماً لخصوصيتهن</motion.p>
          <div className={"msgs" + (allMsgs ? " msgs--all" : "")}>
            {TESTIMONIALS.map((t, i) => (
              <motion.div className="msg" key={i} {...up} transition={{ ...up.transition, delay: (i % 3) * 0.06 }}>
                <span className="msg__av" style={{ "--h": (i * 37) % 360 }} aria-hidden="true" />
                <div className="msg__body">
                  <span className="msg__who">عميلة الباقة</span>
                  <p className="msg__bubble">{t}<span className="msg__react">❤️</span></p>
                </div>
              </motion.div>
            ))}
          </div>
          <button className="more" onClick={() => setAllMsgs(true)}>شوفي رسائل أكثر ({TESTIMONIALS.length})</button>
          <motion.div className="center" {...up}><Cta big /></motion.div>
        </section>
      )}

      {/* 5. FAQ */}
      <section className="sec">
        <motion.h2 {...up}>أسئلة <em>تهمك</em></motion.h2>
        <div className="faq">
          {FAQ.map(([q, a]) => (
            <motion.details key={q} {...up}><summary>{q}</summary><p>{a}</p></motion.details>
          ))}
        </div>
      </section>

      {/* 6. FINAL */}
      <section className="final">
        <motion.div {...up}>
          <h2>لا تنتظرين <em>يتغيّر هو</em>..<br />غيّري اللعبة إنتِ.</h2>
          <Cta big />
          <p className="micro">أو علّقي <b>«سيطرة»</b> على أي ريل ويوصلك كل شي بالخاص</p>
        </motion.div>
      </section>

      <footer className="foot">
        <a href={INSTAGRAM} target="_blank" rel="noopener">@dr.maha_psychology</a>
        <span>© د. مها أحمد</span>
      </footer>

      <div className={"bar" + (showBar ? " bar--on" : "")}>
        <span>باقة «الهالة المسيطرة»</span>
        <Cta label="أبيها" />
      </div>
    </>
  );
}
