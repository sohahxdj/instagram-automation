// كاروسيل A: ٧ جمل ما ينساها
const Q=(n,q,note)=>({t:n%2?'light':'dark',big:'١٢٣٤٥٦٧'[n-1],html:`<div class="kick">جملة ${'١٢٣٤٥٦٧'[n-1]}</div><div class="q">«</div><div class="quote">${q}</div>${note?`<div class="note">${note}</div>`:''}`});
window.CAR={slides:[
 {t:'dark',swipe:'اسحبي للجمل',html:`<div class="kick">للمتزوجات فقط 🤫</div><div class="h">٧ جمل<br>لو قلتيها لزوجك<br><span class="mk ul">ما بينساها</span><br>أسبوع كامل</div><div class="p" style="margin-top:34px">والخامسة بالذات.. لا تقولينها إلا إذا كنتي تقصدينها</div>`},
 Q(1,'حسّيت بفراغ اليوم..<br>وعرفت إنه <span class="mk">مكانك</span>','قوليها بصوت هادي وأنتي تطالعينه'),
 Q(2,'أحب الطريقة اللي<br><span class="mk">تنطق فيها اسمي</span>','تفصيلة صغيرة.. بس تخليه يحس إنك تلاحظينه'),
 Q(3,'الحمدلله<br>إنك <span class="mk">نصيبي</span>','قبل النوم.. وبعدها اسكتي'),
 Q(4,'فيك شي<br><span class="mk">يخليني أهدى</span>','الرجل يحب يحس إنه أمانك'),
 Q(5,'لو يرجع فيني الزمن..<br><span class="mk">بختارك مرة ثانية</span>','هذي الجملة تعيش معه أسابيع'),
 Q(6,'أفتخر فيك..<br><span class="mk">حتى قدام نفسي</span>','بعد ما يخلص شي تعب عليه'),
 Q(7,'أنا ما أشتاق لك بس..<br>أنا <span class="mk">أفتقدك</span>','أرسليها رسالة وهو في الدوام'),
 {t:'gold',html:`<div style="display:flex;align-items:center;gap:50px"><div style="flex:1"><div class="h2" style="font-size:78px">وهذي ٧<br>من <span class="mk">١٠٠ رسالة</span><br>جاهزة</div><div class="p" style="margin-top:24px;opacity:1">لكل موقف ولكل مزاج..<br>بس انسخي وأرسلي</div></div><div class="tab"><div><img src="product.png"></div></div></div><div style="margin-top:60px;display:flex;flex-direction:column;align-items:flex-start;gap:22px"><div class="cta">الرابط في البايو 👆</div><div class="p" style="opacity:1">📌 احفظي البوست.. وأرسليه لصديقتك المتزوجة</div></div>`},
]};
