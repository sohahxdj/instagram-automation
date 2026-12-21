"""Menu of the montage/design types we build (for the client to pick from). Run here: python3 build.py"""
import subprocess, os
F="../../studio/fonts/"
# name, format, look, best for, images
G=[("ريلات نصية",[
("النص العنابي","5 ثواني، موسيقى","خلفية عنابية، العنوان داخل مستطيل أبيض، والنص كامل تحته. اسم الكتاب ذهبي داخل دائرة حمرا.","قوائم ❌✅، نصايح مرقمة، قصة وإجابة",["f1","f2","f3"]),
("النص الملوّن","5 ثواني، موسيقى","نفس النص العنابي بألوان ثانية: كحلي، بنفسجي، أخضر غامق، وأسود بعنوان أحمر.","إعادة نشر نص ناجح بشكل جديد",["x-navy","x-plum","x-emerald"]),
("النص الأسود","7 ثواني، موسيقى","خلفية سودا صافية، كلام أبيض، والخاتمة وردية أو داخل مربع أبيض.","قوائم الصفات والأخطاء والعلامات",["a3","a2","a1"]),
("الوردة","7 ثواني، موسيقى","رسمة ورد متحركة بألوان قوية، وسطرين بس بخط ناعم.","هوك غامض والشرح كامل بالكابشن",["c1","c2","c3"])]),
("ريلات كرتون",[
("كرتون العباية الأبيض","20 إلى 40 ثانية، بصوت","خلفية بيضا، بنت بعباية ورجل يمثلون الكلام، وشريط أحمر على الجملة المهمة.","مواقف يومية: يصرف، يبرد، يقارنك",["e2","e3","e1"]),
("كرتون العباية الملوّن","25 إلى 50 ثانية، بصوت","نفس الشخصيات على أصفر أو أخضر مزرق أو رمادي غامق، وحركة أسرع وبداية فيها صدمة.","مواضيع الجدل والصدمة",["l3","l2","l1"]),
("كرتون العباية الغامق","35 إلى 55 ثانية، بصوت","خلفية بنية غامقة، نص برتقالي، وإيموجي حول الشخصيات.","شرح موقف خطوة بخطوة",["j1","j2","j3"]),
("بطاقات الأسرار","30 ثانية، بدون صوت","3 بطاقات عليها علامة استفهام، وتنفتح وحدة وحدة.","«3 أشياء تسويها الذكية»",["m1","m2","m3"]),
("الكرتون الرومانسي","30 إلى 60 ثانية، بدون صوت","كوبل كرتوني على خلفية عنابية فيها لمعة، ولوحات بيج للخطوات، وموسيقى هادية.","خطوات هادية ومواضيع المصالحة",["b1","b3","b4"]),
("دفتر العبارات","38 إلى 60 ثانية، بصوت","ورقة دفتر بيج، بنت ورجل، وجمل جاهزة داخل فقاعات مرقمة.","«وش أقول له» وردود جاهزة",["i1","i2","i3"])]),
("ريلات رسم وسينما",[
("النيون","52 إلى 56 ثانية، بصوت","خلفية سودا، رسم خطوط بيضا بلمسة حمرا، وكل جملة لها رسمة. عنوان فوق وترجمة تحت.","«تكنيك..» وشرح علم النفس",["k1","k2","k3"]),
("الظل السينمائي","55 إلى 60 ثانية، بصوت","ظل بنت ورجل قدام ضوء ملوّن، والكلام يطلع كلمة كلمة.","الخيانة، الغيرة، المواضيع الثقيلة",["n1","n2","n3"]),
("المشاهد الواقعية","48 إلى 76 ثانية، بصوت","لقطات فيديو حقيقية غامقة بتأثير فيلم قديم، وكلام أبيض كبير.","قصة درامية طويلة",["o1","o2","o3"]),
("المشاهد المرسومة","76 ثانية، بصوت","نفس المشاهد الواقعية بس محولة لرسم بألوان نارية.","نفس المواضيع بشكل فني",["r1","r2","r3"])]),
("ريلات محادثات",[
("محادثة الواتساب","50 إلى 55 ثانية، بصوت","محادثة تنكتب قدامك، ودايرة حمرا على الرسالة الغلط، وبعدها التصحيح.","تحليل رسايله وغلطات الرد",["s1","s2","s3"]),
("آراء البنات","35 ثانية، موسيقى","رسايل المشتريات تنزل وحدة وحدة على خلفية فاتحة.","الثقة وبيع الباقة",["t1","t2","t3"])]),
("صور وستوري",[
("كاروسيل الشريط الأحمر","6 صور","خلفية سودا، «ليش الرجل..» كبير، والجواب داخل شريط أحمر عريض.","أسئلة «ليش» و«3 علامات»",["g1","g2","g3"]),
("كاروسيل الوهج الأحمر","6 إلى 7 صور","أسود مع وهج أحمر، نص فقط، وكلام مباشر منك.","«لا تسوين كذا.. سوي كذا»",["h1","h2","h3"]),
("كاروسيل آراء البنات","7 صور","خلفية فاتحة، صورة غلاف الكتاب، ورسايل المشتريات.","الثقة وبيع الباقة",["u1","u3","u5"]),
("ستوري تفاعلي","7 ستوريات ورا بعض","سؤال، ثم اختيار، ثم النتيجة، ثم الباقة. عنابي وبيج وأسود.","الردود بكلمة «سيطرة»",["v2","v3","v6"])]),
("ريلات كولاج",[
("الكولاج السينمائي","38 إلى 51 ثانية، بصوت وموسيقى","تماثيل وصور مقصوصة أبيض وأسود على أحمر وبيج، كل جملة لها مشهد، موسيقى سينمائية حسب الموضوع، وغلاف صادم بأول لحظة.","المواقف اللي تلمس القلب: الغيرة، الفتور، التلاعب",["w1","w2","w3"])])
]
css=f"""
@font-face{{font-family:R;src:url({F}ReadexPro.ttf);font-weight:200 700}}
@font-face{{font-family:T;src:url({F}Tajawal-Medium.ttf);font-weight:500}}
@page{{size:1080px 1620px;margin:0}}*{{box-sizing:border-box;margin:0}}
body{{direction:rtl;font-family:T;font-weight:500;color:#1b1214;font-size:29px;line-height:1.5}}
.p{{width:1080px;height:1620px;padding:56px 60px;background:#fff;page-break-after:always;overflow:hidden}}.p:last-child{{page-break-after:auto}}
h1,h2,b{{font-family:R;font-weight:700;line-height:1.3}}h1{{font-size:58px}}
.s{{color:#6d5a5e;font-size:30px;margin:6px 0 26px}}
.m{{display:grid;grid-template-columns:repeat(5,1fr);gap:22px 18px}}
.m div{{text-align:center;font-family:R;font-size:21px;font-weight:600;line-height:1.35}}
.m i{{display:block;height:218px;border-radius:12px;background:#f3eeee center/cover no-repeat;margin-bottom:8px}}
.m em{{font-style:normal;color:#a50e1c;font-size:28px;font-weight:700;display:block}}
.t{{height:740px}}.t+.t{{margin-top:28px;border-top:3px solid #eadfe0;padding-top:28px}}
.h{{display:flex;align-items:center;gap:20px}}.no{{font-family:R;font-weight:700;font-size:40px;color:#fff;background:#a50e1c;border-radius:16px;min-width:76px;height:76px;display:flex;align-items:center;justify-content:center;padding-top:2px}}
h2{{font-size:44px;line-height:1.55}}.h small{{display:block;color:#6d5a5e;font-size:26px;line-height:1.3}}
.im{{display:flex;gap:18px;height:428px;margin:14px 0 14px;justify-content:center;align-items:center;background:#f3eeee;border-radius:16px;padding:18px}}
.im img{{max-height:100%;max-width:32%;border-radius:8px}}.x{{color:#a50e1c;font-family:R;font-weight:600}}
"""
T=[(g,)+t for g,l in G for t in l]
h=f'<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8"><title>أنواع المونتاج</title><style>{css}</style><body><div class="p"><h1>أنواع المونتاج والتصاميم</h1><p class="s">اختاري الرقم أو الاسم وأرسليه لي. تفاصيل كل نوع في الصفحات الجاية.</p><div class="m">'
for i,t in enumerate(T,1): h+=f'<div><i style="background-image:url(img/{t[5][0]}.jpg)"></i><em>{i}</em>{t[1]}</div>'
h+='</div></div>'
def card(i,t):
    return f'<div class="t"><div class="h"><span class="no">{i}</span><div><h2>{t[1]}</h2><small>{t[0]} · {t[2]}</small></div></div><div class="im">{"".join(f"<img src=img/{x}.jpg>" for x in t[5])}</div><p>{t[3]}</p><p><span class="x">يناسب:</span> {t[4]}</p></div>'
for k in range(0,len(T),2): h+='<div class="p">'+"".join(card(k+j+1,t) for j,t in enumerate(T[k:k+2]))+'</div>'
open("catalog.html","w").write(h+"</body></html>")
js="""const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1620}});await p.goto('file://'+process.argv[1]+'/catalog.html');await p.evaluate(()=>document.fonts.ready);
console.log(JSON.stringify(await p.evaluate(()=>[[...document.querySelectorAll('.t')].map(e=>Math.round(e.getBoundingClientRect().bottom-e.lastElementChild.getBoundingClientRect().bottom)),[...document.querySelectorAll('.p')].map(e=>e.scrollHeight-e.clientHeight),[...document.images].filter(i=>!i.naturalWidth).length])));
await p.pdf({path:process.argv[2],printBackground:true,preferCSSPageSize:true});await b.close()})()"""
subprocess.run(["node","-e",js,os.getcwd(),"انواع-المونتاج-والتصاميم.pdf"],check=True)
