import { lazy, Suspense, useEffect, useState } from "react";
import { AnimatePresence, motion, useScroll, useTransform } from "framer-motion";
import Lenis from "lenis";
import { CHECKOUT_URL, INSTAGRAM, PRICE, REFUND_DAYS } from "./config.js";
import { CHAPTERS, DEMO } from "./demo.js";

const Scene = lazy(() => import("./Scene.jsx"));

const up = {
  hidden: { opacity: 0, y: 28 },
  show: { opacity: 1, y: 0, transition: { duration: 0.8, ease: [0.22, 1, 0.36, 1] } },
};
const Reveal = ({ children, className, delay = 0 }) => (
  <motion.div className={className} variants={up} initial="hidden" whileInView="show"
    viewport={{ once: true, margin: "-60px" }} transition={{ delay }}>
    {children}
  </motion.div>
);

function Buy({ label = `Get the Kit · $${PRICE}`, dark = true }) {
  return (
    <motion.a href={CHECKOUT_URL} className={`buy ${dark ? "" : "light"}`} whileHover={{ y: -2 }} whileTap={{ scale: 0.97 }}>
      {label} <span aria-hidden>→</span>
    </motion.a>
  );
}

function Hero() {
  const { scrollY } = useScroll();
  const y = useTransform(scrollY, [0, 600], [0, 120]);
  const [ready, setReady] = useState(false);
  return (
    <header className="hero">
      <div className="hero-copy">
        <motion.p className="kicker" initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ delay: 0.2 }}>
          For the anxious girl who over-explains
        </motion.p>
        <motion.h1 initial={{ opacity: 0, y: 30 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 1, ease: [0.22, 1, 0.36, 1] }}>
          Stop typing the paragraph.<br /><em>Send the reply.</em>
        </motion.h1>
        <motion.p className="lede" initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ delay: 0.5 }}>
          120 calm, copy-paste replies for when he goes quiet, comes back, or keeps you guessing.
          Pick the situation. Pick your tone. Send once. Put the phone down.
        </motion.p>
        <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ delay: 0.7 }}>
          <Buy />
          <p className="micro">Instant download · PDF made for your phone · Printables + 26 wallpapers</p>
        </motion.div>
      </div>
      <motion.div className="hero-3d" style={{ y }}>
        <img className={`hero-fallback ${ready ? "hide" : ""}`} src="./img/hero3d.png" alt="The Cold Reply Kit on a phone" />
        <Suspense fallback={null}><Scene onReady={() => setTimeout(() => setReady(true), 600)} /></Suspense>
      </motion.div>
    </header>
  );
}

function Marquee() {
  const items = [...CHAPTERS, ...CHAPTERS];
  return (
    <div className="marquee" aria-hidden>
      <div className="track">{items.map((t, i) => <span key={i}>{t}<i>✦</i></span>)}</div>
    </div>
  );
}

function Problem() {
  return (
    <section className="problem">
      <Reveal className="card">
        <p className="kicker">01 · The pattern</p>
        <h3>You over-explained.</h3>
        <p>The long paragraph. The apology. The heart emoji. Then: read, no reply. Not because you cared too much, but because you answered your anxiety instead of answering him.</p>
      </Reveal>
      <Reveal className="card dark" delay={0.1}>
        <p className="kicker">02 · The window</p>
        <h3>The 7 minutes that feel like 7 hours.</h3>
        <p>Between his message and your reply is where you lose yourself. The Kit fills that gap with a calm, short answer that's already written.</p>
      </Reveal>
      <Reveal className="quote">"You don't need to be meaner. <em>You need to be calmer than the message.</em>"</Reveal>
    </section>
  );
}

function Demo() {
  const [i, setI] = useState(0);
  const [tone, setTone] = useState("Queen");
  const [copied, setCopied] = useState(-1);
  const s = DEMO[i];
  const copy = (t, k) => { navigator.clipboard?.writeText(t); setCopied(k); setTimeout(() => setCopied(-1), 1200); };
  return (
    <section className="demo" id="try">
      <Reveal><p className="kicker center">Try it</p><h2 className="center">What did he send?</h2></Reveal>
      <div className="chips">
        {DEMO.map((d, k) => (
          <button key={k} className={k === i ? "on" : ""} onClick={() => setI(k)}>{d.title}</button>
        ))}
      </div>
      <div className="tones">
        {["Soft", "Queen", "Vanish"].map((t) => (
          <button key={t} className={t === tone ? "on" : ""} onClick={() => setTone(t)}>{t}</button>
        ))}
      </div>
      <div className="phone-ui">
        <AnimatePresence mode="wait">
          <motion.div key={i + tone} initial={{ opacity: 0, y: 14 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: -10 }} transition={{ duration: 0.35 }}>
            <p className="when">{s.when}</p>
            <p className="rule"><em>{s.rule}</em></p>
            {s.replies[tone].map((r, k) => (
              <button key={k} className={`bubble ${tone.toLowerCase()}`} onClick={() => copy(r, k)}>
                {r}<span>{copied === k ? "Copied ✓" : "Tap to copy"}</span>
              </button>
            ))}
            <p className="more">+ 10 more for this situation inside the Kit</p>
          </motion.div>
        </AnimatePresence>
      </div>
    </section>
  );
}

const INSIDE = [
  { img: "./img/shots/vault.jpg", t: "The Reply Vault", d: "120 replies for 10 real situations, each in 3 tones: Soft, Queen, Vanish. A PDF made to read on your phone at 11pm." },
  { img: "./img/shots/cover.jpg", t: "The 72-Hour Pause Plan", d: "What to do with your hands, your phone and your head between his message and your reply. Hour by hour." },
  { img: "./img/shots/prints.jpg", t: "Printables", d: "30-day no-contact tracker, the pause plan, and a 7-question \"before you hit send\" checklist to keep by your bed." },
  { img: "./img/shots/walls.jpg", t: "26 Premium Wallpapers", d: "26 lock-screen designs, from black satin and roses to soft sunsets. A reminder every time you reach for the phone." },
];

function Inside() {
  return (
    <section className="inside">
      <Reveal><p className="kicker center">What you get</p><h2 className="center">Everything in <em>The Cold Reply Kit</em></h2></Reveal>
      <Reveal className="banner"><img src="./img/shots/banner.jpg" alt="The Cold Reply Kit: phone Vault, printables and wallpapers" loading="lazy" /></Reveal>
      <div className="grid">
        {INSIDE.map((x, k) => (
          <Reveal key={k} className="item" delay={k * 0.08}>
            <motion.div className="thumb" whileHover={{ rotateX: 6, rotateY: -8, scale: 1.03 }} transition={{ type: "spring", stiffness: 200, damping: 18 }}>
              <img src={x.img} alt={x.t} loading="lazy" />
            </motion.div>
            <h4>{x.t}</h4>
            <p>{x.d}</p>
          </Reveal>
        ))}
      </div>
      <Reveal className="walls">
        <p className="kicker center">26 premium lock-screen wallpapers</p>
        <div className="wtrack">{[...Array(26).keys(), ...Array(26).keys()].map((i, k) => (
          <img key={k} src={`./img/walls/${String(i + 1).padStart(2, "0")}.jpg`} alt="" loading="lazy" />
        ))}</div>
      </Reveal>
      <Reveal className="sits">
        <p className="kicker center">The 10 situations</p>
        <ol>{CHAPTERS.map((c, k) => <li key={k}><span>{String(k + 1).padStart(2, "0")}</span>{c}</li>)}</ol>
      </Reveal>
    </section>
  );
}

function Honest() {
  return (
    <section className="honest">
      <Reveal className="col">
        <h3>This is for you if…</h3>
        <ul>
          <li>You reread his texts more than you'd admit.</li>
          <li>You write paragraphs, then regret them.</li>
          <li>You want to stay kind without being a doormat.</li>
          <li>You want words ready before the panic starts.</li>
        </ul>
      </Reveal>
      <Reveal className="col dark" delay={0.1}>
        <h3>This is not…</h3>
        <ul>
          <li>A manipulation playbook or a "make him obsessed" trick.</li>
          <li>Therapy, or a replacement for it.</li>
          <li>A promise about what he'll do. It's about what you do.</li>
        </ul>
      </Reveal>
    </section>
  );
}

function Price() {
  return (
    <section className="price" id="buy">
      <Reveal className="box">
        <p className="kicker">One time · Yours forever</p>
        <div className="amount">${PRICE}</div>
        <ul>
          <li>The Reply Vault: 120 replies, 10 situations, 3 tones</li>
          <li>The 72-Hour Pause Plan</li>
          <li>Printables: 30-day tracker + send-check</li>
          <li>26 premium lock-screen wallpapers</li>
          <li>Instant download, keep it forever</li>
        </ul>
        <Buy dark={false} />
        <p className="micro">Secure checkout · Card or PayPal · {REFUND_DAYS}-day refund if it's not for you</p>
      </Reveal>
    </section>
  );
}

const FAQ = [
  ["How do I get it?", "Right after checkout you get a download link by email. Save the Vault PDF to your phone's Books or Files app so it's one tap away."],
  ["Does it work on my phone?", "Yes. The Vault is designed in a phone-sized format. The printables are US Letter and also print fine on A4."],
  ["Is this about playing games?", "No. Every reply is short, calm and honest. The goal is to protect your peace, not to control him."],
  ["What if it's not for me?", `Message us within ${REFUND_DAYS} days of purchase and you'll get a full refund.`],
  ["Is it therapy?", "No. It's a self-help tool. If you're struggling, please reach out to a licensed professional."],
];

function Faq() {
  const [o, setO] = useState(0);
  return (
    <section className="faq">
      <Reveal><h2 className="center">Questions</h2></Reveal>
      {FAQ.map(([q, a], k) => (
        <div key={k} className={`qa ${o === k ? "open" : ""}`}>
          <button onClick={() => setO(o === k ? -1 : k)}>{q}<span>{o === k ? "–" : "+"}</span></button>
          <AnimatePresence initial={false}>
            {o === k && (
              <motion.p initial={{ height: 0, opacity: 0 }} animate={{ height: "auto", opacity: 1 }} exit={{ height: 0, opacity: 0 }}>{a}</motion.p>
            )}
          </AnimatePresence>
        </div>
      ))}
    </section>
  );
}

const LEGAL = {
  Privacy: `We don't run trackers on this page beyond standard hosting logs. Payments are processed by Payhip and its payment partners (Stripe / PayPal); we never see your full card details. Your email is used to deliver your purchase and, only if you opt in, occasional updates. To ask for your data to be deleted, message @she.became_her on Instagram.`,
  Terms: `The Cold Reply Kit is a digital product for personal use. You may not resell, share or redistribute the files. The content is educational self-help and is not medical, psychological or legal advice. Results depend on you; no outcome in any relationship is promised.`,
  Refunds: `If the Kit isn't for you, message @she.became_her on Instagram within ${REFUND_DAYS} days of purchase with your order email, and you'll get a full refund.`,
};

function Footer() {
  const [m, setM] = useState(null);
  return (
    <footer>
      <p className="brand">SHE.BECAME.HER</p>
      <nav>
        {Object.keys(LEGAL).map((k) => <button key={k} onClick={() => setM(k)}>{k}</button>)}
        <a href={INSTAGRAM}>Contact: DM @she.became_her</a>
      </nav>
      <p className="tiny">© {new Date().getFullYear()} She.Became.Her · Self-help content, not therapy.</p>
      <AnimatePresence>
        {m && (
          <motion.div className="modal" initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }} onClick={() => setM(null)}>
            <motion.div className="sheet" initial={{ y: 40 }} animate={{ y: 0 }} exit={{ y: 40 }} onClick={(e) => e.stopPropagation()}>
              <h3>{m}</h3><p>{LEGAL[m]}</p><button onClick={() => setM(null)}>Close</button>
            </motion.div>
          </motion.div>
        )}
      </AnimatePresence>
    </footer>
  );
}

function StickyBar() {
  const { scrollY } = useScroll();
  const [show, setShow] = useState(false);
  useEffect(() => scrollY.on("change", (v) => setShow(v > 700)), [scrollY]);
  return (
    <AnimatePresence>
      {show && (
        <motion.div className="sticky" initial={{ y: 80 }} animate={{ y: 0 }} exit={{ y: 80 }}>
          <span>The Cold Reply Kit · <b>${PRICE}</b></span><Buy label="Get it" />
        </motion.div>
      )}
    </AnimatePresence>
  );
}

export default function App() {
  useEffect(() => {
    const lenis = new Lenis({ lerp: 0.1 });
    let id; const raf = (t) => { lenis.raf(t); id = requestAnimationFrame(raf); };
    id = requestAnimationFrame(raf);
    return () => { cancelAnimationFrame(id); lenis.destroy(); };
  }, []);
  return (
    <>
      <div className="topbar">Instant download · ${PRICE} · Lifetime access</div>
      <Hero />
      <Marquee />
      <Problem />
      <Demo />
      <Inside />
      <Honest />
      <Price />
      <Faq />
      <Footer />
      <StickyBar />
    </>
  );
}
