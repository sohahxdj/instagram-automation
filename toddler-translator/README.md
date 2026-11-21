# 🧠 The Toddler Translator

> **Type what happened. Get exactly what to do and say — based on child-development research.**
> منتج رقمي يُباع على **Payhip** بسعر **37$ وصول مدى الحياة**.
> موقع ثابت 100% (بدون سيرفر، بدون مفاتيح، بدون AI) يُثبَّت على الهاتف كتطبيق ويعمل بدون إنترنت.

الأم تكتب الموقف بكلماتها ← محرك البحث يجد **أقرب موقف** من مكتبة 110 مواقف ← تحصل على: تفسير ما يحدث في دماغ الطفل، ماذا تفعل الآن، الجمل بالحرف، ما تتجنّبه، الوقاية، والمصدر العلمي.

## 📁 البنية

```
toddler-translator/
├── lib/library/          ← ❤️ المحتوى: المواقف (situations-*.js)، المبادئ، المصادر، الفئات
├── public/               ← الموقع الجاهز للنشر (هذا ما يُرفع إلى Netlify)
│   ├── js/library.js     ← يُولَّد تلقائياً من lib/library (لا تعدّله يدوياً)
│   ├── js/search.js      ← محرك البحث (مرادفات + أخطاء إملائية + ترتيب ذكي)
│   ├── js/safety.js      ← كشف الحالات الطارئة/الطبية
│   └── js/app.js         ← الواجهة
└── scripts/              ← البناء والاختبار والمعاينة المحلية
```

## 🚀 النشر (Vercel — مجاني)
1. أنشئ مستودعاً جديداً على GitHub (مثلاً `toddler-translator-app`) وارفع **محتويات** مجلد `public` إلى جذره عبر **Add file → Upload files**.
2. على [vercel.com](https://vercel.com) ← **Add New → Project** ← اختر المستودع.
3. **Project Name:** `toddler-translator-k7q4` · **Framework Preset:** Other · لا Build Command ← **Deploy**.
4. الرابط النهائي: `https://toddler-translator-k7q4.vercel.app`.

**للتحديث لاحقاً:** ارفع الملفات الجديدة إلى نفس مستودع GitHub ← Vercel ينشر تلقائياً خلال دقيقة (الرابط لا يتغير).
`public/vercel.json` يخفي الموقع عن محركات البحث ويضمن وصول التحديثات فوراً.

## 💳 البيع على Payhip
- المنتج: **Digital Download** بسعر $37.
- الملف المرفق: **`Toddler-Translator-Access-Guide.pdf`** (فيه الرابط + QR + خطوات التثبيت).
- المشترية تدفع ← تحمّل الـ PDF ← تفتح الرابط ← تضيفه للشاشة الرئيسية.

> ⚠️ **صراحة:** بدون مفاتيح، أي شخص يملك الرابط يستطيع فتح التطبيق. لتقليل ذلك: اسم موقع غير قابل للتخمين + الموقع مخفي عن محركات البحث (`robots.txt` + `noindex`). إن انتشر الرابط، أضف نطاقاً جديداً في Vercel (Settings → Domains) واحذف القديم، وحدّث الـ PDF في Payhip (Payhip يسمح بتحديث الملف لكل المشترين).

## ✍️ إضافة/تعديل مواقف
عدّل أي ملف في `lib/library/situations-*.js` ثم:
```bash
cd toddler-translator
npm run build     # يتحقق من المكتبة ويولّد public/js/library.js
npm test          # يختبر محرك البحث
npm run dev       # معاينة على http://localhost:3030
```
ثم ارفع محتويات `public` من جديد إلى مستودع GitHub الخاص بالموقع. (غيّر `VERSION` في `lib/library/index.js` و `CACHE` في `public/sw.js` عند كل إصدار.)

## ⚖️ ملاحظات
- المحتوى مكتوب بكلماتنا — لا نسخ من الكتب. نذكر "Based on" وليس "Endorsed by".
- تنبيه *Educational tool, not medical advice* ظاهر في التطبيق.
- أرقام الطوارئ أمريكية (911 / 988 / Poison Control / Childhelp) لأن الجمهور المستهدف أمريكي.
- كل بيانات المستخدمة (الملف الشخصي، المحفوظات، السجل) تبقى على جهازها فقط.
