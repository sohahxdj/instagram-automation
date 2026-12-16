# -*- coding: utf-8 -*-
"""DZ reels — direction for the 10 Algerian scripts (voice: Gemini Kore).
Each scene = one spoken line. say: TTS text; chunks split on '..' (shown in sync, pairs white/pink).
cast: 'wm' | 'w' | 'm' | 'c'(coach Siham) | 'wx'(woman+other woman) | 'wy'(woman+mother-in-law) | 'my' | 'mx' | 'lock' | 'product'
step: numeral card. acts[i] applies when chunk i starts: tokens
  w:expr[/pose]  m:..  x:..  y:..  c:..   e:EMOJI@who   b:TEXT@who (speech bubble)   t:EMOJI@who (thought bubble)
  fx:shake|punch|flash|glitch|slam   no@who (red X)   hearts   rain   zzz"""
CTA = dict(say="كل الأساليب النفسية خطوة بخطوة في باقة «الهالة المسيطرة».. كتاب «سيكولوجية السيطرة» وتطبيق «طوارئ العلاقة».. الرابط في البايو.",
           cast="product", acts=["e:✨@c", "", "e:👆@c fx:punch"])
S = {}
S["dz01-barid"] = dict(title="البارد", tag="#الرجل_البارد", hook="إذا برد عليك فجأة.. ما تسقسيهش «واش بيك؟»", scenes=[
 dict(say="إذا برد عليك فجأة.. ما تسقسيهش «واش بيك؟».. ديري هادي.", cast="wm",
      acts=["m:bored/cross e:🧊@m fx:slam", "w:talk/point b:واش بيك؟@w no@w fx:punch", "w:smirk/hips e:🤫@w"]),
 dict(say="كان يبعتلك كل شوية.. وفجأة ولّى يردّ «واه» و«أوكي».", cast="wm",
      acts=["w:happy/phone m:smile/phone e:💬@m hearts", "m:bored/phone w:worried/phone b:أوكي@m e:🧊@m"]),
 dict(say="أغلب البنات هنا يديرو نفس الغلطة.. «واش بيك؟ راك زعفان مني؟ تبدّلت عليا».. ومن بعد ميساج طويل تشرح فيه مشاعرها.", cast="wm",
      acts=["w:worried/phone e:⚠️@c", "w:cry/face b:راك زعفان مني؟@w m:bored/cross", "w:sad/phone e:📜@w e:📱@w"]),
 dict(say="وكل ميساج.. يبعّدو خطوة زيادة.", cast="wm", acts=["w:sad/phone e:📩@w", "m:bored/down walk fx:punch e:🚶‍♂️@m"]),
 dict(say="المشكل ماشي فيك.. الراجل كي يحس بلي القلق تاعك عليه مضمون.. يرتاح ويبعد كثر.", cast="c",
      acts=["c:smile/heart e:💛@c", "m:smirk/cross t:🧠@m", "m:bored/hips e:😌@m e:➡️@m"]),
 dict(say="اللولة: حبسي الأسئلة كامل.. كأنو ما صرا والو.", cast="w", step="١", acts=["w:smirk/hips no@w e:❓@w", "w:smile/down e:🙂@w"]),
 dict(say="الثانية: خلّي الردود تاعك لايت وحلوين.. وحياتك ماشية نورمال.", cast="w", step="٢", acts=["w:happy/phone e:✨@w", "w:happy/wave e:☕@w e:💃@w"]),
 dict(say="بصح كاين خطوة ثالثة.. هي اللي تخليه يرجع يجري موراك.. وإذا درتيها بكري تخسّري كلش.", cast="lock",
      acts=["e:🔐@c fx:flash", "m:shock/give e:🏃‍♂️@m hearts", "fx:shake e:⏳@c e:💥@c"]),
 CTA])
S["dz02-okay"] = dict(title="أوكي", tag="#ميساجات_الراجل", hook="ردّ عليك غير بـ«أوكي»؟", scenes=[
 dict(say="ردّ عليك غير بـ«أوكي»؟.. ما تكتبيلوش ميساج طويل.", cast="wm",
      acts=["m:bored/phone b:أوكي@m w:shock/phone fx:slam", "w:worried/phone no@w e:📜@w fx:punch"]),
 dict(say="بعتيلو حكاية من قلبك.. وردّ: «أوكي».", cast="wm", acts=["w:love/phone e:💌@w hearts", "m:bored/phone b:أوكي@m w:sad/phone e:💔@w"]),
 dict(say="وانتي تكتبي، وتمسحي، وتكتبي.. «علاش راك ترد هكا؟».", cast="w", acts=["w:worried/phone e:⌨️@w e:🗑️@w", "w:angry/phone b:علاش ترد هكا؟@w fx:shake"]),
 dict(say="الراجل ما يقراش الميساج الطويل كي حب.. يقراه كي بريسيون.", cast="m", acts=["m:bored/phone e:❤️@m no@m", "m:worried/face e:🏋️@m e:😮‍💨@m fx:punch"]),
 dict(say="وكل ما زادت الهدرة تاعك.. نقصت الهدرة تاعو.", cast="wm", acts=["w:talk/point e:📈@w", "m:bored/cross e:📉@m"]),
 dict(say="القاعدة: اللي يكتب قل.. هو اللي يتحكم في الهدرة.", cast="c", acts=["c:smirk/point e:📏@c", "c:smirk/hips e:🎮@c e:👑@c"]),
 dict(say="اللولة: ردّي بكلمة وحدة.. وفيها الحنانة.", cast="w", step="١", acts=["w:smirk/phone e:1️⃣@w", "w:smile/phone e:🤍@w"]),
 dict(say="الثانية: سكّري الكونفيرساسيون انتي الأولى.", cast="wm", step="٢", acts=["w:smirk/phone e:🔚@w m:shock/phone e:😳@m"]),
 dict(say="والثالثة؟ ميساج من سطر واحد تبعتيه من بعد بنهار.. يخليه هو اللي يحلّ الهدرة.. بصح الكلمات تاعو لازم يكونو بالضبط.", cast="lock",
      acts=["e:🔐@c fx:flash", "m:happy/phone e:📲@m", "fx:shake e:🎯@c"]),
 CTA])
S["dz03-collegue"] = dict(title="الكوليغة", tag="#الخيانة_الزوجية", hook="علاش يضحك مع الكوليغة تاعو كثر منك؟", scenes=[
 dict(say="علاش يضحك مع الكوليغة تاعو كثر منك؟.. ماشي باسكو هي شابة كثر منك.", cast="mx",
      acts=["m:happy/point x:happy/down e:😂@m fx:slam", "x:smile/hips no@x e:💄@x"]),
 dict(say="ما تقوليش «راهي تلعب عليه».. ولا «فارغة».", cast="w", acts=["w:angry/point b:راهي تلعب عليه@w no@w", "w:angry/cross b:فارغة@w no@w fx:punch"]),
 dict(say="هي غير تدير حوايج.. انتي نسيتيهم من بكري.", cast="wx", acts=["x:smile/give e:✨@x", "w:sad/down e:🕰️@w"]),
 dict(say="اللولة: هي تسمعلو وهو فرحان بالحاجة.. وانتي تقوليلو «واه ومن بعد؟ ما تنساش الفاكتورات».", cast="wm", step="١",
      acts=["m:happy/wave e:🤩@m x:smile", "w:bored/cross b:ما تنساش الفاكتورات@w e:🧾@w m:sad/down fx:punch"]),
 dict(say="الثانية: هي تشوف فيه راجل ناجح.. وانتي وليتي تعامليه كي وليدك.. «ما تسهرش، ما تنساش، علاش عطّلت؟».", cast="wm", step="٢",
      acts=["m:happy/hips e:🏆@m", "w:angry/point e:👶@m", "w:talk/point b:علاش عطّلت؟@w m:sad/face fx:shake"]),
 dict(say="الثالثة: هي ماشي ديسبونيبل ليه في كل وقت.", cast="mx", step="٣", acts=["x:smirk/phone e:⏳@x m:worried/phone"]),
 dict(say="الحل ماشي تولّي كيفها.. الحل تاخذي الذكاء تاعها وتحطيه في دارك.", cast="w", acts=["w:smirk/hips no@w", "w:happy/heart e:🧠@w e:🏠@w"]),
 dict(say="الراجل يهرب من البلاصة اللي يحس فيها روحو تحت التقييم.. ويجري للبلاصة اللي يحس فيها روحو مرغوب.", cast="c",
      acts=["m:worried/face e:📋@m e:🏃‍♂️@m", "m:love/heart e:❤️‍🔥@m hearts"]),
 dict(say="وكاين حاجة رابعة.. أغلب النسا المزوجين ما يردوش بالهم ليها.. وهي الأخطر فيهم كامل.", cast="lock",
      acts=["e:🔐@c fx:flash", "e:👀@c", "fx:shake e:⚠️@c e:💥@c"]),
 CTA])
S["dz04-yebadir"] = dict(title="يبادر غصبا عليه", tag="#كيفاش_تخليه_يبادر", hook="خليه هو اللي يبعت الأول.. غصبا عليه", scenes=[
 dict(say="خليه هو اللي يبعت الأول.. غصبا عليه، وبلا ما تلمّحي.", cast="wm",
      acts=["m:shock/phone e:📲@m fx:slam", "w:smirk/cross e:🤐@w no@w"]),
 dict(say="قالولك: «الراجل يحب الطفلة الواضحة».. وبديتي انتي.", cast="w", acts=["w:worried/chin b:الراجل يحب الواضحة@w", "w:happy/phone e:💬@w"]),
 dict(say="مرة، وجوج، وعشرة.. وانتي ديما اللي تبداي، وهو غير يردّ.", cast="wm", acts=["w:worried/phone e:🔟@w e:📨@w", "m:bored/phone e:😐@m w:sad/phone"]),
 dict(say="المشكل ماشي بلي انتي ماكيش كافية.. المشكل بلي هاد الطريقة حطّاتك مع البنات اللي ما يخافش يخسرهم.", cast="c",
      acts=["c:smile/heart e:💛@c", "c:worried/point e:🗂️@c fx:punch"]),
 dict(say="الراجل ما يتحركش لحاجة متأكد بلي راهي عندو.. يتحرك كي يحس بلي كاين حاجة تقدر تفوتو.", cast="m",
      acts=["m:bored/cross e:🔒@m e:😴@m", "m:shock/give e:⏰@m e:🏃‍♂️@m fx:shake"]),
 dict(say="وهادي ما تصراش بالتسنية.. ولا بالزعاف.. ولا بالتلميح.", cast="w", acts=["w:sad/chin e:⏳@w no@w", "w:angry/cross e:😤@w no@w", "w:shy/face e:😉@w no@w"]),
 dict(say="تصرا بحركة نفسية في السكات.. أول خطوة فيها: تحبسي ما تبداي والو يومين كاملين.. بلا ما يتبدّل لوطون تاعك.", cast="w", step="١",
      acts=["w:smirk/hips e:🤫@w", "w:smile/phone e:📵@w e:2️⃣@w", "w:smile/down e:🎚️@w"]),
 dict(say="بصح الخطوة الثانية عندها توقيت.. إذا جات قبلو بنهار ما تخدمش.", cast="lock", acts=["e:⏱️@c fx:flash", "fx:shake e:❌@c e:📅@c"]),
 CTA])
S["dz05-yemmah"] = dict(title="يمّاه", tag="#أهل_الراجل", hook="إذا يمّاه انتقداتك قدامو", scenes=[
 dict(say="إذا يمّاه انتقداتك قدامو.. ما تشكيلوش في الطوموبيل.", cast="wy",
      acts=["y:angry/point b:ما تعرفش تطيّب@y w:shock/down fx:slam", "w:angry/point e:🚗@w no@w fx:punch"]),
 dict(say="خرجتو من دار أهلو.. وأول ما يسكّر الباب.. «شفت يمّاك واش قالت؟ وانت ساكت!».", cast="wm",
      acts=["e:🏠@c m:smile/down", "e:🚪@c fx:punch", "w:angry/point b:وانت ساكت!@w m:shock/down fx:shake"]),
 dict(say="والنتيجة؟ يدافع عليها كثر.. ويقولك «كبّري عقلك».", cast="wm", acts=["m:angry/point e:🛡️@m", "m:angry/cross b:كبّري عقلك@m w:cry/face"]),
 dict(say="تعرفي علاش؟ باسكو حطيتيه بين جوج اختيارات.. وهو ما يحبش يخسر حتى واحد.. فيختار الأسهل: يسكت.", cast="m",
      acts=["m:worried/shrug e:⚖️@m", "m:worried/face e:😣@m", "m:bored/cross e:🤐@m fx:punch"]),
 dict(say="الراجل ما يوقفش مع اللي تشكي.. يوقف مع اللي يحس بلي راح يخسرها.", cast="c", acts=["c:smile/point no@c e:😩@c", "c:smirk/hips e:💎@c"]),
 dict(say="اللولة: لا شكوى، لا مقارنة، ولا كلمة على أهلو.", cast="w", step="١", acts=["w:smirk/cross no@w e:🤐@w"]),
 dict(say="الثانية: ردّي على يمّاه بالهدوء والابتسامة.. قدامو.", cast="wy", step="٢", acts=["w:happy/down e:😊@w y:shock/down", "m:love/down e:👀@m"]),
 dict(say="والخطوة الثالثة؟ جملة وحدة تقوليهالو من بعد.. تخليه هو اللي يوقفلهم، بلا ما تطلبي.", cast="lock",
      acts=["e:🔐@c fx:flash", "m:angry/point e:🛡️@c fx:shake"]),
 CTA])
S["dz06-zawaj"] = dict(title="قبل الزواج ومن بعد", tag="#الحياة_الزوجية", hook="كان يغازلك قبل الزواج.. ومن بعد سكت؟", scenes=[
 dict(say="كان يغازلك قبل الزواج.. ومن بعد سكت؟.. ماشي باسكو ما يحبكش.", cast="wm",
      acts=["m:love/give w:shy/heart hearts e:💍@c fx:slam", "m:bored/phone w:sad/down e:🔇@m fx:punch", "e:❤️@m"]),
 dict(say="قبل: «واش لابسة؟ توحّشتك».. ومن بعد: «واش راكي طايبة؟».", cast="wm",
      acts=["m:love/give b:توحّشتك@m w:love/heart hearts", "m:bored/phone b:واش راكي طايبة؟@m w:sad/down e:🍲@w"]),
 dict(say="وانتي تقوليلو: «تبدّلت.. ما وليتش تقولي كلام حلو».", cast="wm", acts=["w:angry/point b:تبدّلت!@w", "w:cry/face e:💔@w m:bored/cross"]),
 dict(say="وكل مرة تقوليها.. يسكت كثر.", cast="m", acts=["e:🔁@c", "m:bored/cross e:🔇@m fx:punch"]),
 dict(say="باسكو الراجل كي يسمع «راك مقصّر».. ما يسمعش طلب.. يسمع فشل.. والراجل يهرب من البلاصة اللي يفشل فيها.", cast="m",
      acts=["m:worried/down b:راك مقصّر@c", "m:sad/down no@m e:🙏@m", "m:sad/face e:📉@m fx:shake", "m:worried/down e:🏃‍♂️@m"]),
 dict(say="المشكل ماشي ما يحبكش.. المشكل بلي ولّى مرتاح.. والراحة تقتل المطاردة.", cast="c",
      acts=["c:smile/heart e:❤️@c", "m:smile/hips e:🛋️@m", "c:smirk/point e:🎯@c fx:punch"]),
 dict(say="اللولة: ما تطلبيش الكلام الحلو.. شكري أصغر كلمة حلوة يقولها.", cast="wm", step="١", acts=["w:smirk/cross no@w", "w:happy/heart m:happy/down e:🌟@m"]),
 dict(say="الثانية: خليه يشوف فيك حاجة جديدة.. ما كانش يعرفها.", cast="wm", step="٢", acts=["w:smirk/hips e:✨@w", "m:shock/down e:😳@m"]),
 dict(say="والثالثة هي اللي ترجّع المطاردة.. بصح إذا درتيها وانتي زعفانة تنقلب عليك.", cast="lock", acts=["e:🔐@c m:love/give hearts fx:flash", "fx:shake e:🔄@c e:⚠️@c"]),
 CTA])
S["dz07-yqarnek"] = dict(title="يقارنك", tag="#المقارنة", hook="إذا قارنك بغيرك.. ما تقوليلوش «روح ديها»", scenes=[
 dict(say="إذا قارنك بغيرك.. ما تقوليلوش «روح ديها».", cast="wm",
      acts=["m:smirk/point e:⚖️@m w:shock/down fx:slam", "w:angry/point b:روح ديها!@w no@w fx:punch"]),
 dict(say="قال: «شوفي فلانة كيفاش تطيّب».. وانتي تفرقعتي.. «روح تزوجها إذا عجباتك!».", cast="wm",
      acts=["m:smirk/point b:شوفي فلانة كيفاش تطيّب@m e:🍳@m", "w:angry/hips e:💣@w fx:shake", "w:angry/point b:روح تزوجها!@w e:🤬@w"]),
 dict(say="ربح هو.. باسكو وليتي انتي الزعفانة، وهو اللي «يمزح».", cast="wm", acts=["m:happy/hips e:🏆@m", "w:angry/cross m:happy/shrug b:نمزح برك@m e:😏@m"]),
 dict(say="أغلب البنات يا يزعفو.. يا يحاولو يوليو كيفها.. والجوج يهبّطوك.", cast="w", acts=["w:angry/cross e:😤@w", "w:worried/chin e:🪞@w", "w:sad/down e:📉@w fx:punch"]),
 dict(say="القاعدة: الراجل يقارن كي يحس بلي راكي تتأثري.. وإذا ما لقاش لا رياكسيون، يحبس.", cast="c", acts=["m:smirk/point e:🎣@m", "c:smirk/hips e:🧊@c m:shock/down e:🛑@m"]),
 dict(say="اللولة: ما تدافعيش على روحك.. وما تقارنيش عليه.", cast="w", step="١", acts=["w:smile/down no@w e:🛡️@w", "w:smirk/cross no@w e:⚖️@w"]),
 dict(say="الثانية: ابتسمي وردّي بجملة قصيرة فيها الكونفيونس.", cast="wm", step="٢", acts=["w:smirk/hips e:😌@w m:shock/down e:😶@m"]),
 dict(say="والجملة بالضبط؟ جوج كلمات برك.. تخليه يحشم من المقارنة، وما يعاودهاش.", cast="lock", acts=["e:🔐@c fx:flash", "m:shy/face e:😳@c fx:shake"]),
 CTA])
S["dz08-vu"] = dict(title="شاف وما ردّش", tag="#التجاهل", hook="شاف الميساج تاعك وما ردّش؟", scenes=[
 dict(say="شاف الميساج تاعك وما ردّش؟.. ما تبعتيش علامة استفهام.", cast="wm",
      acts=["m:bored/phone e:👀@m w:worried/phone b:Vu@m fx:slam", "w:worried/phone e:❓@w no@w fx:punch"]),
 dict(say="«؟».. «وصلك الميساج تاعي؟».. «أوكي».", cast="w", acts=["w:worried/phone b:؟@w", "w:sad/phone b:وصلك الميساج تاعي؟@w", "w:angry/phone b:أوكي@w fx:shake"]),
 dict(say="كل وحدة من هادو.. تقولو حاجة وحدة: انتي قاعدة تستنّاي.", cast="wm", acts=["w:sad/phone e:📨@w", "m:smirk/phone e:⏳@w e:😏@m"]),
 dict(say="والراجل ما يتوحّشش اللي تستنّى.. يتوحّش اللي ممكن ما تستنّاش.", cast="m", acts=["m:bored/cross e:🪑@m", "m:worried/chin t:💭@m e:🏃‍♀️@m fx:punch"]),
 dict(say="المشكل ماشي فيك.. انتي غير حابة تطمّني.. بصح الطريقة غالطة.", cast="c", acts=["c:smile/heart e:💛@c", "c:smile/give e:🤍@c", "c:worried/point no@c"]),
 dict(say="اللولة: ما تبعتي والو من بعد «فو».", cast="w", step="١", acts=["w:smirk/cross e:📵@w no@w"]),
 dict(say="الثانية: خلّي الستوريات والتصاور يحكيو حياة حلوة.. بلا بيه.", cast="w", step="٢", acts=["w:happy/phone e:📸@w e:🌸@w", "w:happy/wave e:💃@w e:☕@w"]),
 dict(say="ومن بعد كاين ميساج واحد.. تبعتيه في وقت معيّن.. يخليه هو اللي يعتذر.. بصح إذا بعتيه وانتي مقلقة.. يبان.", cast="lock",
      acts=["e:🔐@c fx:flash", "e:🕘@c", "m:shy/give e:🙏@c", "e:😰@c", "fx:shake e:⚠️@c"]),
 CTA])
S["dz09-anniv"] = dict(title="نسى لانيفيرسار", tag="#عيد_الميلاد", hook="نسى لانيفيرسار تاعك؟", scenes=[
 dict(say="نسى لانيفيرسار تاعك؟.. ما تزعفيش.. ديري هادي.", cast="wm",
      acts=["w:sad/down e:🎂@w m:bored/phone fx:slam", "w:angry/cross no@w fx:punch", "w:smirk/hips e:🤫@w"]),
 dict(say="نهار عيد ميلادك.. وهو حتى كلمة.", cast="wm", acts=["w:happy/heart e:🎈@w e:🎉@w", "m:bored/phone e:🔇@m w:sad/down"]),
 dict(say="وانتي ساكتة النهار كامل.. وفي الليل: «نورمال، أنا ولّفت».", cast="w", acts=["w:sad/down e:🌙@w rain", "w:cry/face b:نورمال، أنا ولّفت@w"]),
 dict(say="وهو يحس بالذنب.. والذنب ما يولّدش الحب.. يولّد الهروب.", cast="m", acts=["m:worried/face e:😔@m", "m:sad/down no@m e:❤️@m", "m:worried/down e:🏃‍♂️@m fx:punch"]),
 dict(say="الراجل ما يتفكّرش بالعتاب.. يتفكّر بالإحساس اللي ربطتيه بالمناسبة.", cast="c", acts=["c:smile/point no@c e:🗯️@c", "c:smirk/heart e:🔗@c e:💖@c"]),
 dict(say="اللولة: ما تلمّحيش وما تزعفيش في السكات.", cast="w", step="١", acts=["w:smile/cross no@w e:😶@w"]),
 dict(say="الثانية: احتفلي بروحك.. وخليه يشوفك فرحانة.", cast="wm", step="٢", acts=["w:happy/wave e:🥳@w e:🎂@w", "m:shock/down e:👀@m"]),
 dict(say="والخطوة الثالثة؟ جملة تقوليهالو من بعد.. تخليه ما ينسى حتى مناسبة من بعدها.. طول عمرو.", cast="lock",
      acts=["e:🔐@c fx:flash", "m:love/give e:🎁@c hearts", "e:📅@c fx:shake"]),
 CTA])
S["dz10-tayba"] = dict(title="الطفلة الطيبة", tag="#الطفلة_الطيبة", hook="الراجل ما يخافش يخسر الطفلة الطيبة", scenes=[
 dict(say="الراجل ما يخافش يخسر الطفلة الطيبة.. يخاف يخسر هاد النوع.", cast="wm",
      acts=["w:smile/heart m:bored/cross e:😇@w fx:slam", "w:smirk/hips e:👑@w m:shock/down fx:punch"]),
 dict(say="كنتي طيبة.. وتعطي.. وتسامحي أول ما يعتذر.", cast="wm", acts=["w:smile/heart e:🤍@w", "w:happy/give e:🎁@w", "m:shy/face b:سماحلي@m w:smile/down e:🕊️@w"]),
 dict(say="وفي اللخر قالك: «انتي أطيب وحدة عرفتها».. وراح.", cast="wm", acts=["m:smile/down b:انتي أطيب وحدة عرفتها@m", "m:bored/down e:🚶‍♂️@m w:cry/face fx:punch"]),
 dict(say="الطيبة ماشي هي المشكل.. المشكل بلي وليتي مضمونة.", cast="c", acts=["c:smile/heart e:🤍@c", "c:worried/point e:🔒@c"]),
 dict(say="الراجل يفوتو بزاف بنات طيبين.. بصح يتعلّق غير بوحدة.. ما يقدرش ينحّيها من راسو.", cast="m",
      acts=["m:bored/down e:👭@m e:👭@m", "m:love/heart e:☝️@m", "m:worried/face t:👩@m"]),
 dict(say="ماشي باسكو هي شابة كثر.. ولا باسكو عطات كثر.. باسكو كسرت التوقع اللي في عقلو.", cast="m",
      acts=["m:bored/down no@m e:💄@m", "m:bored/cross no@m e:🎁@m", "m:shock/down e:🧠@m e:💥@m fx:shake"]),
 dict(say="كي تتصرفي كيما الناس كامل.. يحطك مع الناس كامل.", cast="wm", acts=["w:smile/down e:👥@w", "m:bored/cross e:🗂️@m"]),
 dict(say="وكي تديري الحاجة اللي ما يتوقعهاش.. يتعلّق بيك.", cast="wm", acts=["w:smirk/hips e:⚡@w", "m:love/give hearts fx:punch"]),
 dict(say="بصح واش هي هاد الحاجة بالضبط؟.. كاين ثلاث حركات.. واللولة هي الأصعب على الطفلة الطيبة.", cast="lock",
      acts=["e:🔐@c fx:flash", "e:3️⃣@c", "fx:shake e:💪@c"]),
 CTA])
