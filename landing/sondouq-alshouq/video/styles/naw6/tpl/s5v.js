// نوع 6 - فيديو 5: خمس رسايل صباحية
const w=i=>W[i];const HANDLE='@sandouq.alshouq';
const POOL=['sun','cup','heart1','sparkle','flower','phone','star','butterfly','gift','chat','crown','key'],OFF=0;
const T=(n,pill,s,a,q,pc,bg)=>({s:w(s)-.25,bg,type:'topic',n,pill,pc,bub:{a:w(a),ask:'أرسلي له',q}});
const SC=[
 {s:0,bg:'#e9e1cc',type:'text',lines:[{a:0,t:'خمس رسايل صباحية',c:'title',y:154},{a:w(3),t:'ترسلينها لزوجك',c:'pur big',y:225},{a:w(5),t:'وتخلي يومه كله يبتسم!',c:'hl',y:288}]},
 T('١','الرسالة الأولى',9,10,'صباح الخير..<br>لأحلى شي صار في حياتي','#6f5aa0','#f1e7c7'),
 T('٢','الرسالة الثانية',17,18,'صحيت وأنا مبتسمة<br>وعرفت إنك السبب','#3f9a6e','#f5d9dd'),
 T('٣','الرسالة الثالثة',24,25,'انتبه على نفسك اليوم<br>ترى ما عندي غيرك','#e0566b','#dee4dc'),
 {s:w(33)-.2,bg:'#f3e3ea',type:'ipad',ipad:{a:w(33)+.05},lines:[{a:w(34),t:'صندوق الشوق',c:'hl big',y:118}],
   chips:[{a:w(36),t:'١٠٠ رسالة'},{a:w(38),t:'٦٠ تحدي'},{a:w(40),t:'٦٠ سؤال'},{a:w(42),t:'خطة ٣٠ يوم'}]},
 T('٤','الرسالة الرابعة',43,44,'قهوتك جاهزة..<br>بس ناقصها أنت','#e3a21a','#e3d8eb'),
 T('٥','الرسالة الخامسة',49,50,'لا تنسى إن فيه وحدة<br>تفكر فيك الحين','#3a86c8','#f9e1ca'),
 {s:w(58)-.2,bg:'#dbe3ef',type:'text',lines:[{a:w(58),t:'اختاري وحدة',c:'blk2 b',y:149},{a:w(60),t:'وأرسليها بكرة الصبح!',c:'hl',y:210},{a:w(63),t:'الرابط بالبايو',c:'btn',y:300}]},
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
