// نوع 6 - فيديو 4: أول دقيقتين يدخل فيها زوجك البيت
const w=i=>W[i];const HANDLE='@sandouq.alshouq';
const POOL=['phone','heart1','sun','cup','sparkle','key','star','butterfly','gift','moon','crown','flower'],OFF=1;
const T=(n,pill,s,a,ask,q,pc,bg,sub)=>({s:w(s)-.25,bg,type:'topic',n,pill,pc,bub:{a:w(a),ask,q},sub});
const SC=[
 {s:0,bg:'#e9e1cc',type:'text',lines:[{a:0,t:'أول دقيقتين',c:'title',y:154},{a:w(2),t:'يدخل فيها زوجك البيت',c:'pur big',y:225},{a:w(6),t:'تحدد باقي يومكم!',c:'hl big',y:290}]},
 {s:w(11)-.2,bg:'#f5d9dd',type:'text',lines:[{a:w(11),t:'لا تستقبلينه',c:'blk2 b',y:149},{a:w(13),t:'بالطلبات والمشاكل',c:'pnk',y:205},{a:w(15),t:'تقدر تتأجل ساعة',c:'hl',y:262}]},
 T('١','أول شي',19,21,'أول ما يدخل','قومي له','#6f5aa0','#e3d8eb',{a:w(23),t:'حتى لو كنتي مشغولة'}),
 T('٢','ثاني شي',27,29,'ابتسامة وكلمة وحدة بس','«اشتقت لك»','#3f9a6e','#dee4dc'),
 T('٣','ثالث شي',35,37,'خليه يرتاح','عشر دقايق قبل أي سالفة','#e0566b','#f1e7c7'),
 {s:w(44)-.2,bg:'#f3e3ea',type:'ipad',ipad:{a:w(44)+.05},lines:[{a:w(52),t:'صندوق الشوق',c:'hl big',y:118}],
   chips:[{a:w(46),t:'١٠٠ رسالة'},{a:w(48),t:'٦٠ تحدي'},{a:w(50),t:'٦٠ سؤال'},{a:w(52),t:'خطة ٣٠ يوم'}]},
 {s:w(56)-.2,bg:'#dbe3ef',type:'text',lines:[{a:w(57),t:'الرجل يرجع بسرعة',c:'blk2 b',y:149},{a:w(60),t:'للبيت اللي يحس فيه إنه',c:'pur',y:205},{a:w(65),t:'مرتاح.. مو مطلوب',c:'hl big',y:265}]},
 {s:w(68)-.2,bg:'#e1daee',type:'text',lines:[{a:w(68),t:'جربيها بكرة!',c:'hl big',y:175},{a:w(70),t:'الرابط بالبايو',c:'btn',y:265}]},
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
