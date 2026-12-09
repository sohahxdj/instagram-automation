// كاروسيل C: لا ترسلين له هالرسائل
const R=(n,no,yes,why)=>({t:n%2?'light':'dark',big:'١٢٣٤٥'[n-1],html:`<div class="kick">رسالة ${'١٢٣٤٥'[n-1]}</div><div class="pair"><div class="row no"><div class="ic">✕</div><div>${no}</div></div><div class="row yes"><div class="ic">✓</div><div>${yes}</div></div></div><div class="note">${why}</div>`});
window.CAR={slides:[
 {t:'dark',swipe:'اسحبي',html:`<div class="kick">وقفي قبل ترسلين ✋</div><div class="h">٥ رسايل<br>ترسلينها لزوجك<br><span class="mk ul">وتبعده</span> عنك</div><div class="p" style="margin-top:34px">وهذا البديل اللي يخليه يرد وهو مبتسم</div>`},
 R(1,'وينك؟؟','تذكرتك فجأة.. وابتسمت 🤍','السؤال يحسسه بمحاسبة.. والتذكر يحسسه إنه مرغوب'),
 R(2,'ليش ما رديت؟','لا تنسى تاكل.. انتبه لنفسك','الهدوء يطمّنه.. فيرد وهو مشتاق مو مضغوط'),
 R(3,'طيب','لما ترجع عندي لك سالفة 👀','«طيب» تقفل الكلام.. والفضول يفتحه'),
 R(4,'إنت ما تهتم فيني','اشتقت لاهتمامك اليوم','قولي احتياجك.. بدون ما تتهمينه'),
 R(5,'خلاص براحتك','أنا زعلانة.. بس أبي نتكلم بهدوء','الوضوح الهادي أقوى من ألف انسحاب'),
 {t:'rose',html:`<div class="kick">القاعدة الذهبية</div><div class="h2">خليه يحس إن<br>الرد عليك<br><span class="mk">راحة.. مو واجب</span></div>`},
 {t:'gold',html:`<div style="display:flex;align-items:center;gap:50px"><div style="flex:1"><div class="h2" style="font-size:78px"><span class="mk">١٠٠ رسالة</span><br>جاهزة<br>لكل موقف</div><div class="p" style="margin-top:24px;opacity:1">للشوق.. للصلح.. للغزل..<br>وحتى لما يغيب</div></div><div class="tab"><div><img src="product.png"></div></div></div><div style="margin-top:60px;display:flex;flex-direction:column;align-items:flex-start;gap:22px"><div class="cta">صندوق الشوق.. الرابط في البايو 👆</div><div class="p" style="opacity:1">🔁 أرسليه لصديقة تحتاجه</div></div>`},
]};
