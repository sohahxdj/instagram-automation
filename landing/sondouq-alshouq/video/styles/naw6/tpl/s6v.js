// نوع 6 - فيديو 6: مواضيع افتحيها مع زوجك
const w=i=>W[i];const HANDLE='@sandouq.alshouq';
const POOL=['chat','moon','bulb','qmark','sparkle','heart1','eye','star','gift','butterfly','key','crown'],OFF=0;
const T=(n,pill,s,a,q,pc,bg)=>({s:w(s)-.25,bg,type:'topic',n,pill,pc,bub:{a:w(a),q}});
const SC=[
 {s:0,bg:'#e9e1cc',type:'text',lines:[{a:0,t:'مواضيع افتحيها',c:'title',y:154},{a:w(2),t:'مع زوجك',c:'pur big',y:225},{a:w(4),t:'تخليه يسولف معك لآخر الليل!',c:'hl',y:288}]},
 T('١','أول موضوع',9,11,'وش أكثر شي تعلمته من أبوك؟','#6f5aa0','#e3d8eb'),
 T('٢','ثاني موضوع',18,20,'لو رجع فيك الزمن عشر سنين<br>وش بتغير؟','#3f9a6e','#f5d9dd'),
 {s:w(28)-.2,bg:'#f3e3ea',type:'ipad',ipad:{a:w(28)+.05},lines:[{a:w(29),t:'صندوق الشوق',c:'hl big',y:118}],
   chips:[{a:w(31),t:'١٠٠ رسالة'},{a:w(33),t:'٦٠ سؤال'},{a:w(35),t:'٦٠ تحدي'},{a:w(36),t:'خطة ٣٠ يوم'}]},
 T('٣','ثالث موضوع',38,40,'وش الشي اللي تحس<br>إن محد يفهمك فيه؟','#e0566b','#dee4dc'),
 T('٤','رابع موضوع',48,50,'وش أحلى ذكرى بيننا<br>تتمنى ترجع؟','#e3a21a','#f1e7c7'),
 {s:w(56)-.2,bg:'#dbe3ef',type:'text',lines:[{a:w(56),t:'واسمعيه بدون ما تقاطعينه',c:'blk2',y:149},{a:w(60),t:'وبتشوفين كيف',c:'pur',y:205},{a:w(62),t:'يقرب منك!',c:'hl big',y:262},{a:w(64),t:'الرابط بالبايو',c:'btn',y:345}]},
];
const TOTAL=VDUR+1.4, OUTRO=TOTAL+99;
// تعابير وأيقونات تلقائية حسب المشاهد
const EXP=[],IC=[];
SC.forEach((s,i)=>{const e=i<SC.length-1?SC[i+1].s:OUTRO;
 const k=s.bub?s.bub.a:s.ipad?s.ipad.a:(s.lines[Math.min(1,s.lines.length-1)].a);
 EXP.push([s.s,'w','smile'],[s.s,'m',i%2?'o':'smile'],[k+.5,'w',['happy','wink','laugh'][i%3]],[k+.5,'m',i%2?'hearts':'happy']);
 if(s.ipad){IC.push([k+.6,'h','hearts',1.6]);return}
 const n=POOL.length,a=POOL[(i*2+OFF)%n],b=POOL[(i*2+1+OFF)%n];
 IC.push([s.s+.3,'m',a,e-s.s-.8],[k+.2,'w',b,e-k-.6],[k+.4,'h','hearts',1.5])});
