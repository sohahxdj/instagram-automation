# 🧠 The Toddler Translator

> **Type what happened. Get exactly what to do and say — based on child-development research.**
> المنتج الرقمي: تطبيق ويب (PWA) يُباع بـ **37$ وصول مدى الحياة**.

الأم تكتب الموقف بكلماتها ← محرك البحث يجد **أقرب موقف** من مكتبة 110 مواقف ← تحصل على:

| القسم | المحتوى |
|---|---|
| 🧠 What's happening in the brain | تفسير علمي مبسّط لسلوك الطفل |
| ⚡ Do this now | خطوات أول 30 ثانية |
| 💬 Say this | جمل جاهزة بالحرف (مع اسم الطفل + زر نسخ) |
| ✋ Avoid saying | ما لا يجب قوله ولماذا |
| 🔁 Next time | كيف تمنع تكرار الموقف |
| 📚 The science | المبدأ العلمي + المصدر (الكتاب/الباحث) |

**مزايا إضافية:** ملف الطفل (العمر، الطباع، الكلام) يُخصّص الإجابات · حفظ المفضلة · سجل المواقف + **تحليل الأنماط** (متى تحدث النوبات وما سببها) · تمرين تهدئة للأم 90 ثانية · نظام أمان يكشف الحالات الطارئة/الطبية · يعمل بدون إنترنت بعد أول تحميل · وضع داكن · يُثبَّت على الهاتف كتطبيق.

**بدون ذكاء اصطناعي = صفر تكلفة تشغيل.** كل البيانات محفوظة على جهاز الأم فقط (لا قاعدة بيانات، لا خصوصية للقلق منها).

---

## 📁 بنية المشروع

```
toddler-translator/
├── api/                    ← دوال السيرفر (Vercel)
│   ├── activate.js         ← تفعيل مفتاح الشراء → يعطي token
│   └── library.js          ← يعطي المكتبة فقط لمن لديه token صالح
├── lib/
│   ├── library/            ← ❤️ قلب المنتج: المواقف والمبادئ والمصادر
│   │   ├── situations-1..7.js
│   │   ├── principles.js   ← 36 مبدأ علمي
│   │   ├── sources.js      ← 20 مصدر (كتب وأبحاث)
│   │   └── categories.js   ← 15 فئة
│   ├── auth.js             ← توقيع الـ tokens
│   └── license.js          ← التحقق من Gumroad
├── public/                 ← التطبيق (ما يراه المستخدم)
│   ├── index.html
│   ├── js/app.js           ← الواجهة
│   ├── js/search.js        ← محرك البحث الذكي (بدون AI)
│   └── js/safety.js        ← كشف الحالات الطارئة
└── scripts/                ← أدوات الاختبار والتشغيل المحلي
```

> 🔒 **المكتبة غير مكشوفة للعامة**: موجودة في `lib/` وتُرسل فقط بعد التحقق من الشراء.

---

## 🚀 خطوات الإطلاق (مرة واحدة، ~30 دقيقة)

### 1) أنشئ المنتج على Gumroad
1. ادخل [gumroad.com](https://gumroad.com) ← **New product** ← نوع **Digital product**.
2. الاسم: `The Toddler Translator — Lifetime Access`، السعر: **$37**.
3. في إعدادات المنتج فعّل **"Generate a unique license key per sale"**.
4. انسخ **Product ID** (يظهر في قسم License key داخل صفحة المنتج).
5. في محتوى المنتج (Content) اكتب رسالة للمشترية:
   > *Open https://YOUR-APP.vercel.app on your phone, paste your license key, then tap Share → "Add to Home Screen".*

### 2) انشر التطبيق على Vercel (مجاني)
1. ادخل [vercel.com](https://vercel.com) ← **Add New Project** ← اختر هذا المستودع.
2. **Root Directory:** `toddler-translator` ← (مهم جداً).
3. Framework Preset: **Other**.
4. أضف **Environment Variables**:

| المتغير | القيمة |
|---|---|
| `TOKEN_SECRET` | نص عشوائي طويل (40+ حرف) — لا تشاركه أبداً |
| `GUMROAD_PRODUCT_ID` | من الخطوة 1 |
| `ACCESS_CODES` | (اختياري) أكواد مجانية للمؤثرين، مثل: `MOMGIFT2026,REVIEWER1` |
| `MAX_ACTIVATIONS` | `5` (عدد الأجهزة لكل مفتاح) |

5. **Deploy** ✅ — ضع الرابط في رسالة Gumroad.

### 3) اختبر قبل البيع
- افتح الرابط ← أدخل أحد `ACCESS_CODES` ← تأكد أن كل شيء يعمل.
- اشترِ المنتج بنفسك (Gumroad يسمح بخصم 100% عبر كود خصم) ← جرّب المفتاح الحقيقي.

---

## 🛠️ للتطوير المحلي

```bash
cd toddler-translator
npm test                                # يتحقق من المكتبة + يختبر محرك البحث
DEV_OPEN_ACCESS=1 npm run dev           # http://localhost:3030 — أي مفتاح يعمل
```

## ✍️ إضافة مواقف جديدة
أضف كائناً جديداً في أي ملف `lib/library/situations-*.js`:

```js
{
  id: "unique-id", cat: "tantrums", t: "Title of the situation", age: [18, 60],
  q: ["how a mom would describe it", "another way to say it"],   // ← كلما زادت، تحسّن البحث
  brain: "What's happening in the child's brain…",
  now: ["Step 1", "Step 2"],
  say: ["Exact phrase to say", "{name}, you can use the child's name"],
  avoid: [["Phrase to avoid", "Why it backfires"]],
  after: ["Prevention tip"],
  p: ["connect-redirect"],            // ← ids من principles.js
  young: "Optional: adaptation for under 2"
}
```
ثم: `npm test` ← وغيّر `VERSION` في `lib/library/index.js` حتى تتحدث نسخ المستخدمين.

---

## ⚖️ ملاحظات قانونية مهمة
- كل المحتوى **مكتوب بكلماتنا** — لا نسخ نصوص من الكتب. نذكر "Based on" وليس "Endorsed by".
- التطبيق يعرض تنبيه: *Educational tool, not medical advice* في كل صفحة.
- نظام الأمان يوجّه لـ 911 / 988 / Poison Control / Childhelp عند الحاجة (أرقام أمريكية — الجمهور المستهدف).
- يُنصح بمراجعة المحتوى من مختص (أخصائي نفسي أطفال) قبل حملة إعلانية كبيرة — يمكن ذكر ذلك لاحقاً كميزة تسويقية: *"Reviewed by a child psychologist"* (فقط إن حدث فعلاً).
