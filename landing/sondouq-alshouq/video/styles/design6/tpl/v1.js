const MAN={k:'m',x:960,y:712,s:1.1,pose:'sitphone',face:'laugh',top:'#3E6E8E'};
const CHAT={k:'chat',name:'الشباب',m:[['o','هههههه 😂'],['me','شفت المقطع؟'],['o','أسطورة يا رجل'],['me','نطلع بكرة؟'],['o','أكيييد 🔥']]};
const A=(o)=>Object.assign({},MAN,o);
setup({beats:[
 {d:3.4,big:1,cap:'جوال زوجك *يعرف عنه أشياء*.. انتي ما تعرفينها 😳',cam:{x:985,y:560,z:1.7},act:[A({scr:{k:'feed'}})]},
 {d:3.4,cap:'يضحك معه.. يحكي له.. *ويسولف* بالساعات',cam:PH(A({}),19),tr:1.3,act:[A({scr:{k:'feed'}})]},
 {d:3.4,cap:'وأول ما تقربين منه.. *يقفله* 😶',cam:{x:1060,y:520,z:.9},tr:1.3,act:[A({pose:'sit',face:'bored'}),{k:'w',x:1330,mv:{x:1180,d:1.2},s:1.1,pose:'stand',face:'neutral',flip:1}]},
 {d:3.4,cap:'وتقولين في نفسك: *أكيد يخبي شي*..',cam:{x:1160,y:470,z:1.45},act:[A({pose:'sit',face:'bored'}),{k:'w',x:1180,s:1.1,pose:'arms',face:'angry',flip:1},{k:'think',x:1240,y:330,txt:'يكلم مين؟؟',at:.5}]},
 {d:3.2,cap:'الصدمة؟ الجوال *ما يعرف عنه أكثر منك*..',cam:{x:1150,y:470,z:.62},act:[A({pose:'sit',face:'bored'}),{k:'w',x:1180,s:1.1,pose:'arms',face:'shock',flip:1}]},
 {d:3.4,cap:'بس الجوال *يسمعه*.. بدون ما يقاطعه',cam:PH(A({}),19),tr:1.3,act:[A({scr:CHAT})]},
 {d:3.8,cap:'وعندك؟ صار كل كلامكم: _فواتير.. طلبات.. مشاكل_',cam:{x:1660,y:500,z:.95},tr:1.4,act:[{k:'w',x:1560,s:1.1,pose:'talk',face:'angry'},{k:'m',x:1780,s:1.1,pose:'arms',face:'bored',flip:1,top:'#3E6E8E'},{k:'notes',x:1610,y:380,list:['فواتير','أغراض','المدرسة']}]},
 {d:3.4,cap:'والرجل *يحكي* للمكان اللي *يرتاح* فيه..',cam:{x:3120,y:520,z:1.0},tr:1.5,act:[{k:'m',x:3150,s:1.1,pose:'phone',face:'neutral',top:'#3E6E8E',scr:CHAT}]},
 {d:3.8,cap:'جرّبي الليلة: _سؤال واحد_ ما له دخل بالبيت..',cam:{x:3150,y:470,z:1.1},act:[{k:'m',x:3200,s:1.1,pose:'phone',face:'neutral',top:'#3E6E8E',scr:CHAT,flip:1},{k:'w',x:3020,mv:{x:3080,d:.8},s:1.1,pose:'talk',face:'smile'},{k:'bubble',x:3080,y:300,txt:'وش أكثر شي ضحّكك اليوم؟',at:.6,s:.9}]},
 {d:3.6,cap:'وشوفي كيف *يقفل الجوال* بنفسه 😍',cam:{x:3140,y:520,z:1.45},act:[{k:'m',x:3200,s:1.1,pose:'talk',face:'laugh',top:'#3E6E8E',flip:1},{k:'w',x:3080,s:1.1,pose:'heart',face:'laugh'},{k:'heart',x:3140,y:330,s:2,at:.4},{k:'heart',x:3100,y:300,s:1.2,at:.8,c:'#F2B8C9'},{k:'heart',x:3185,y:290,s:1.4,at:1.1,c:'#EFD3A0'}]},
 {d:3.0,cap:'وعشان ما تحتارين *وش تسألينه*..',cam:{x:3850,y:520,z:.95},tr:1.5,act:[]},
 {d:4.4,cap:'*صندوق الشوق*: ٦٠ سؤال يفتح قلبه، ١٠٠ رسالة جاهزة، ٦٠ تحدّي، وخطة ٣٠ يوم',cam:{x:3850,y:540,z:1.25},act:[]},
 {d:4.2,cap:'كله بـ _16.99$_ بس.. ابدئي الليلة 👇',cam:{x:3850,y:560,z:1.05},pill:1,act:[]}
]});
document.addEventListener('DOMContentLoaded',()=>render(0));
