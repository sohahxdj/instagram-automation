import { Suspense, lazy, useEffect, useRef, useState } from "react";
import { motion } from "framer-motion";
import Lenis from "lenis";
import { BUY_LABEL, PRICE, SOCIAL_URL, SOCIAL_LABEL, TESTIMONIALS, ASK_URL } from "./config.js";
import PayModal from "./PayModal.jsx";

const Scene = lazy(() => import("./Scene.jsx"));

const up = {
  initial: { opacity: 0, y: 28 },
  whileInView: { opacity: 1, y: 0 },
  viewport: { once: true, margin: "-60px" },
  transition: { duration: 0.7, ease: [0.2, 0.7, 0.2, 1] },
};

const PAINS = [
  ["👻", "يغبر فجأة", "ويرجع كأنو ما صرا والو.. وانتي تتحرقي بالتسنية"],
  ["🧊", "بارد معاك", "وحنين وضحوك مع الناس الكل غير انتي"],
  ["💔", "تعطيه كلش", "وكل ما زدتي عطيتي.. نقص قدرك عندو"],
  ["📱", "الميساج تاعو يحيّرك", "تكتبي الرد وتمسحيه عشر مرات وما تعرفيش واش تقولي"],
];

const APP_FEATURES = [
  ["تحليل الميساجات تاعو", "افهمي واش يقصد من ورا كل ميساج في دقايق"],
  ["ردود واجدة", "واش تقولي بالضبط.. بثقة وهدوء"],
  ["60 لعبة لكشف نية الشريك", "اختبارات تفاعلية تبيّنلك مشاعرو ونيتو"],
  ["تفعيل هالة الجذب", "تمارين كل يوم تزيد جاذبيتك وطاقتك"],
  ["بروتوكول 60 ثانية", "خطة إنقاذ فورية وقت الزعاف ولا التوتر"],
];

const FAQ = [
  ["لمين هاد الباقة؟", "لكل امرأة حابة تفهم كيفاش يخمّم الراجل، وتحبس تكون هي اللي تجري ورا الاهتمام."],
  ["شحال السومة وكيفاش نخلّص؟", "1500 دج برك، الكتاب والتطبيق مع بعض. تخلّصي بـ بريدي موب ولا CCP: تنسخي الـRIP، تبعتي المبلغ، وتبعتيلنا صورة الوصل."],
  ["كيفاش نستلم الباقة؟", "تبعتيلنا صورة الوصل في واتساب، وكي نتأكدو منو نبعتولك الكتاب والتطبيق طول في واتساب."],
  ["نقدر نسقسي قبل ما نشري؟", "أكيد، اضغطي على زر واتساب اللي تحت وسقسي واش حبيتي، ولا علّقي «سيطرة» على أي فيديو."],
];

let openPay = () => {};

function Cta({ big, label = BUY_LABEL }) {
  return (
    <button type="button" className={"cta" + (big ? " cta--big" : "")} onClick={() => openPay()}>
      <span>{label}</span>
      <span className="cta__arrow">←</span>
    </button>
  );
}

function Price() {
  return <p className="price"><b>{PRICE}</b> فقط <span>الكتاب + التطبيق</span></p>;
}

export default function App() {
  const scroll = useRef(0);
  const [showBar, setShowBar] = useState(false);
  const [allMsgs, setAllMsgs] = useState(false);
  const [pay, setPay] = useState(false);
  openPay = () => setPay(true);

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
        <span className="brand">أ. سهام مقراني</span>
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
          <h1>علاش هو يتعلّق <em>بغيرك</em>..<br />وانتي اللي معطيتلو كلش؟</h1>
          <p className="lead">
            كتاب <b>«سيكولوجية السيطرة»</b> + تطبيق <b>«طوارئ العلاقة»</b>.
            فهمي واش يدور في راسو، واعرفي واش تقولي في كل موقف.. وولّي المرأة اللي ما يقدرش يستغنى عليها.
          </p>
          <Price />
          <Cta big />
          <p className="micro">الدفع بـ بريدي موب / CCP • كلش يوصلك في الخاص وبسرية</p>
        </motion.div>
      </section>

      {/* 2. PAIN */}
      <section className="sec">
        <motion.h2 {...up}>إذا وحدة من هادو <em>راهي تصرالك</em>..</motion.h2>
        <div className="pains">
          {PAINS.map(([e, t, d], i) => (
            <motion.div className="pain" key={t} {...up} transition={{ ...up.transition, delay: i * 0.08 }}>
              <span className="pain__e">{e}</span>
              <h3>{t}</h3>
              <p>{d}</p>
            </motion.div>
          ))}
        </div>
        <motion.p className="turn" {...up}>المشكل ماشي فيك.. المشكل بلي حتى واحد ما علّمك <b>كيفاش يخمّم هو</b>.</motion.p>
      </section>

      {/* 3. SOLUTION */}
      <section className="sec sec--dark">
        <motion.h2 {...up}>الحل بين يديك: <em>جوج حوايج</em> يكمّلو بعضاهم</motion.h2>
        <div className="duo">
          <motion.div className="duo__card" {...up}>
            <img src="cover.jpg" alt="كتاب سيكولوجية السيطرة" className="duo__book" />
            <div>
              <span className="tag">الكتاب</span>
              <h3>«سيكولوجية السيطرة»</h3>
              <p>يحلّك عقل الراجل من الداخل: واش يخليه يتعلّق، وواش يخليه يبرد ويبعد.. وكيفاش تقلبي اللعبة لصالحك.</p>
            </div>
          </motion.div>
          <motion.div className="duo__card" {...up} transition={{ ...up.transition, delay: 0.1 }}>
            <img src="app.png" alt="تطبيق طوارئ العلاقة" className="duo__phone" />
            <div>
              <span className="tag">التطبيق</span>
              <h3>«طوارئ العلاقة»</h3>
              <p>كأنك عندك صاحبتك خبيرة في جيبك.. تحليه في أي لحظة وتعرفي واش ديري.</p>
              <ul className="feats">
                {APP_FEATURES.map(([t, d]) => (<li key={t}><b>{t}</b><span>{d}</span></li>))}
              </ul>
            </div>
          </motion.div>
        </div>
        <motion.div className="center" {...up}><Price /><Cta big /></motion.div>
      </section>

      {/* 4. TESTIMONIALS (real only) */}
      {TESTIMONIALS.length > 0 && (
        <section className="sec">
          <motion.h2 {...up}>ميساجات البنات <em>بعد الباقة</em></motion.h2>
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
          <button className="more" onClick={() => setAllMsgs(true)}>شوفي ميساجات كثر ({TESTIMONIALS.length})</button>
          <motion.div className="center" {...up}><Cta big /></motion.div>
        </section>
      )}

      {/* 5. FAQ */}
      <section className="sec">
        <motion.h2 {...up}>أسئلة <em>تهمّك</em></motion.h2>
        <div className="faq">
          {FAQ.map(([q, a]) => (
            <motion.details key={q} {...up}><summary>{q}</summary><p>{a}</p></motion.details>
          ))}
        </div>
        <motion.div className="center" {...up}>
          <a className="wa" href={ASK_URL} target="_blank" rel="noopener">💬 سقسي أ. سهام في واتساب</a>
        </motion.div>
      </section>

      {/* 6. FINAL */}
      <section className="final">
        <motion.div {...up}>
          <h2>ما تستنايش <em>حتى يتبدّل هو</em>..<br />بدّلي اللعبة انتي.</h2>
          <Price />
          <Cta big />
          <p className="micro">عندك سؤال؟ <a href={ASK_URL} target="_blank" rel="noopener">سقسينا في واتساب</a></p>
        </motion.div>
      </section>

      <footer className="foot">
        {SOCIAL_URL && <a href={SOCIAL_URL} target="_blank" rel="noopener">{SOCIAL_LABEL}</a>}
        <a href={ASK_URL} target="_blank" rel="noopener">واتساب</a>
        <span>© أ. سهام مقراني</span>
      </footer>

      <div className={"bar" + (showBar ? " bar--on" : "")}>
        <span>الباقة كاملة • {PRICE}</span>
        <Cta label="نحبها" />
      </div>

      <PayModal open={pay} onClose={() => setPay(false)} />
    </>
  );
}
