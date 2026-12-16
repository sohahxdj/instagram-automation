import { useEffect, useState } from "react";
import { AnimatePresence, motion } from "framer-motion";
import {
  PRICE, RIP, ACCOUNT_HOLDER, ACCOUNT_LABEL,
  CHARGILY_URL, RECEIPT_URL, RECEIPT_LABEL,
} from "./config.js";

const fmt = (r) => `${r.slice(0, 8)} ${r.slice(8, 18)} ${r.slice(18)}`;

async function copy(text) {
  try {
    await navigator.clipboard.writeText(text);
    return true;
  } catch {
    const t = document.createElement("textarea");
    t.value = text; t.setAttribute("readonly", ""); t.style.position = "fixed"; t.style.opacity = "0";
    document.body.appendChild(t); t.select();
    const ok = document.execCommand("copy");
    t.remove();
    return ok;
  }
}

function CopyBtn({ value, label }) {
  const [done, setDone] = useState(false);
  return (
    <button
      type="button"
      className={"pay__copy" + (done ? " pay__copy--done" : "")}
      onClick={async () => { if (await copy(value)) { setDone(true); setTimeout(() => setDone(false), 2200); } }}
    >
      {done ? "تنسخ ✓" : label}
    </button>
  );
}

export default function PayModal({ open, onClose }) {
  useEffect(() => {
    if (!open) return;
    const k = (e) => e.key === "Escape" && onClose();
    window.addEventListener("keydown", k);
    document.documentElement.style.overflow = "hidden";
    return () => { window.removeEventListener("keydown", k); document.documentElement.style.overflow = ""; };
  }, [open, onClose]);

  return (
    <AnimatePresence>
      {open && (
        <motion.div className="pay" initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }} onClick={onClose}>
          <motion.div
            className="pay__sheet" role="dialog" aria-modal="true" aria-label="الدفع عبر بريدي موب"
            data-lenis-prevent
            initial={{ y: 60, opacity: 0 }} animate={{ y: 0, opacity: 1 }} exit={{ y: 60, opacity: 0 }}
            transition={{ duration: 0.35, ease: [0.2, 0.7, 0.2, 1] }}
            onClick={(e) => e.stopPropagation()}
          >
            <div className="pay__head">
              <div>
                <span className="pay__kicker">BaridiMob • CCP</span>
                <h3>الدفع عبر بريدي موب</h3>
              </div>
              <button type="button" className="pay__x" onClick={onClose} aria-label="إغلاق">×</button>
            </div>

            <div className="pay__amount">
              <span>المبلغ اللي تبعتيه</span>
              <b>{PRICE}</b>
            </div>

            <div className="pay__card">
              <div className="pay__row">
                <span className="pay__chip" aria-hidden="true" />
                <span className="pay__brand">{ACCOUNT_LABEL}</span>
              </div>
              <span className="pay__lbl">رقم الحساب RIP</span>
              <div className="pay__rip" dir="ltr">{fmt(RIP)}</div>
              <div className="pay__row pay__row--end">
                <div>
                  <span className="pay__lbl">صاحبة الحساب</span>
                  <div className="pay__name">{ACCOUNT_HOLDER}</div>
                </div>
              </div>
            </div>

            <CopyBtn value={RIP} label="انسخي رقم الـRIP" />

            <ol className="pay__steps">
              <li>انسخي رقم الـ<b>RIP</b> بالزر اللي فوق.</li>
              <li>حلّي <b>بريدي موب</b> ← تحويل ← لصقي الرقم وابعتي <b>{PRICE}</b>.</li>
              <li>ديري <b>سكرين للوصل</b> وابعتيه في <b>واتساب</b>، ونبعتولك الكتاب والتطبيق طول.</li>
            </ol>

            {RECEIPT_URL ? (
              <a className="pay__receipt" href={RECEIPT_URL} target="_blank" rel="noopener">{RECEIPT_LABEL} ←</a>
            ) : (
              <p className="pay__note">ابعتي صورة الوصل في الخاص على الحساب اللي جيتي منو.</p>
            )}

            {CHARGILY_URL && (
              <>
                <div className="pay__or"><span>ولا</span></div>
                <a className="pay__card-btn" href={CHARGILY_URL} target="_blank" rel="noopener">
                  خلّصي بالبطاقة الذهبية / CIB
                </a>
              </>
            )}

            <p className="pay__safe">🔒 ما نطلبو منك حتى رقم سري ولا معلومات بطاقة. غير التحويل والوصل.</p>
          </motion.div>
        </motion.div>
      )}
    </AnimatePresence>
  );
}
