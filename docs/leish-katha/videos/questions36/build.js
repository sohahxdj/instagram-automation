const fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const md=fs.readFileSync(path.join(__dirname,'../٣٦-سؤال.md'),'utf8');
const sets=[];let cur;
for(const l of md.split('\n')){let m;
 if(m=l.match(/^## (.+)/)){cur={t:m[1],q:[]};sets.push(cur);}
 else if(cur&&(m=l.match(/^(\d+)\. (.+)/)))cur.q.push([m[1],m[2]]);}
const F=p=>'data:font/woff2;base64,'+fs.readFileSync(path.join(__dirname,p)).toString('base64');
const logo='data:image/png;base64,'+fs.readFileSync(path.join(__dirname,'../../شعار-ليش-كذا.png')).toString('base64');
const ar=s=>String(s).replace(/\d/g,d=>'٠١٢٣٤٥٦٧٨٩'[d]);
const html=`<!DOCTYPE html><html dir="rtl"><head><meta charset="utf-8"><style>
@font-face{font-family:M;src:url(${F('../../reel-cover/fonts/marhey-700.woff2')})}
@font-face{font-family:T;src:url(${F('../engine/fonts/tajawal-500.woff2')});font-weight:500}
@font-face{font-family:T;src:url(${F('../../reel-cover/fonts/tajawal-700.woff2')});font-weight:700}
@page{size:148mm 210mm;margin:0}
*{box-sizing:border-box}body{margin:0;font-family:T;color:#1B2433;background:#FFF8EC}
.pg{width:148mm;height:210mm;padding:14mm 13mm;page-break-after:always;position:relative;overflow:hidden}
.cover{background:#1B2433;color:#FFF8EC;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.cover img{width:34mm;border-radius:50%;margin-bottom:8mm}
.cover h1{font-family:M;font-size:58pt;color:#E0465E;margin:0;line-height:1}
.cover h2{font-family:M;font-size:20pt;margin:4mm 0 8mm;font-weight:700}
.cover p{font-size:11pt;line-height:1.9;max-width:110mm;opacity:.9}
.how{background:#FFF8EC;color:#1B2433;border-radius:6mm;padding:5mm 7mm;margin-top:6mm;font-size:10.5pt;line-height:1.9;text-align:right}
.how b{color:#E0465E}
h3{font-family:M;font-size:19pt;color:#E0465E;margin:0 0 5mm;border-bottom:1.2mm solid #F6E1D3;padding-bottom:2mm}
.q{display:flex;gap:3.5mm;margin-bottom:3mm;font-size:11pt;line-height:1.6;font-weight:500}
.n{flex:none;width:8mm;height:8mm;border-radius:50%;background:#E0465E;color:#fff;font-weight:700;font-size:10pt;display:flex;align-items:center;justify-content:center;margin-top:.6mm}
.ft{position:absolute;bottom:7mm;left:0;right:0;text-align:center;font-size:9pt;color:#8a8170}
.end{background:#1B2433;color:#FFF8EC;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.end h2{font-family:M;font-size:24pt;color:#E0465E;margin:0 0 5mm}
.end p{font-size:12pt;line-height:2;max-width:115mm}
.end .s{font-size:9pt;opacity:.6;margin-top:10mm}
</style></head><body>
<div class="pg cover"><img src="${logo}"><h1>٣٦</h1><h2>سؤال تقرّب أي اثنين</h2>
<p>من دراسة عالم النفس آرثر آرون — الأسئلة اللي خلّت ناس ما يعرفون بعض يحسون بقرب كبير خلال ٤٥ دقيقة بس 🤍</p>
<div class="how"><b>طريقة اللعب:</b> اقعدوا وجه لوجه، وتناوبوا: واحد يسأل والثاني يجاوب، وبعدين العكس.<br>لا تستعجلون، ولا تنطّون أي سؤال. الأسئلة ثلاث مجموعات، وكل مجموعة أعمق من اللي قبلها.</div></div>
${sets.filter(s=>s.q.length).map(s=>{return [s.q].map((qs,i)=>`<div class="pg"><h3>${s.t.replace(/ — /,' · ')}${i?' (تكملة)':''}</h3>${qs.map(([n,t])=>`<div class="q"><div class="n">${ar(n)}</div><div>${t}</div></div>`).join('')}<div class="ft">@leish_katha · ليش كذا؟</div></div>`).join('')}).join('')}
<div class="pg end"><h2>✨ الخطوة الأخيرة</h2><p>بعد ما تخلصون الأسئلة… طالعوا بعيون بعض <b>أربع دقايق</b> بدون ولا كلمة.</p>
<p style="font-size:10pt;opacity:.75">(هذي الخطوة مو من الدراسة الأصلية، بس انتشرت معها)</p>
<p style="margin-top:8mm">تبين تفهمين عقله أكثر؟<br>تابعي <b>@leish_katha</b> 🤍</p>
<div class="s">المصدر: Aron et al. (1997), Personality and Social Psychology Bulletin</div></div>
</body></html>`;
fs.writeFileSync(path.join(__dirname,'36.html'),html);
(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.setContent(html,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:path.join(__dirname,'٣٦-سؤال-ليش-كذا.pdf'),preferCSSPageSize:true,printBackground:true});await b.close();})();
