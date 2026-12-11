document.write('<script src="w2.js"><\/script>');
document.addEventListener('DOMContentLoaded',()=>{
Object.assign(I,{
 coin:()=>`<circle cx="0" cy="0" r="13"/><text x="0" y="6" text-anchor="middle" font-family="Tajawal" font-weight="900" font-size="17" stroke="none" fill="currentColor">$</text>`,
 brain:()=>`<path d="M0,-34 Q-14,-44 -26,-34 Q-42,-32 -40,-14 Q-52,0 -40,14 Q-40,32 -22,32 Q-10,42 0,32 Q10,42 22,32 Q40,32 40,14 Q52,0 40,-14 Q42,-32 26,-34 Q14,-44 0,-34 Z M0,-34 V32 M-22,-18 Q-12,-10 -22,0 M22,-18 Q12,-10 22,0 M-24,14 Q-14,18 -10,10 M24,14 Q14,18 10,10"/>`,
 bolt:()=>`<path d="M0,0 L10,-8 L6,-14 L18,-24 M0,0 L-12,6 L-8,14 L-20,22"/>`,
 cart:()=>`<path d="M-34,-24 H-22 L-12,14 H24 L32,-12 H-18"/><circle cx="-8" cy="26" r="5"/><circle cx="20" cy="26" r="5"/>`,
 crown:()=>`<path d="M-14,6 L-16,-10 L-7,-2 L0,-14 L7,-2 L16,-10 L14,6 Z"/>`,
 wallet:()=>`<path d="M-32,-20 H26 Q32,-20 32,-14 V22 Q32,28 26,28 H-32 Z M32,-4 H14 Q8,-4 8,4 Q8,12 14,12 H32 M-32,-20 L16,-34 L20,-20"/>`,
 press:()=>`<circle cx="0" cy="0" r="62"/><circle cx="0" cy="0" r="78" stroke-dasharray="0.04 0.03"/><path d="M-70,-70 L-50,-50 M-50,-50 V-62 M-50,-50 H-62 M70,-70 L50,-50 M50,-50 V-62 M50,-50 H62 M-70,70 L-50,50 M-50,50 V62 M-50,50 H-62 M70,70 L50,50 M50,50 V62 M50,50 H62"/>`,
 snow:()=>`<path d="M0,-24 V24 M-21,-12 L21,12 M-21,12 L21,-12 M0,-24 L-6,-30 M0,-24 L6,-30 M0,24 L-6,30 M0,24 L6,30"/>`,
 tap:()=>`<path d="M-6,30 L-20,6 Q-24,0 -18,-2 Q-12,-4 -8,4 V-26 Q-8,-32 -2,-32 Q4,-32 4,-26 V-4 Q10,-8 14,-4 Q20,-6 22,0 Q28,0 28,8 V16 Q28,26 20,30 Z"/><path d="M-2,-44 A14,14 0 0 1 12,-40 M-14,-38 A16,16 0 0 1 -2,-46" />`,
});
const M=(x,c,o={})=>Object.assign({k:'man',x,y:500,s:1.35,c},o), F=(x,c,o={})=>Object.assign({k:'woman',x,y:500,s:1.35,c},o);
const kc={2:'g',4:'r',5:'r',10:'v',11:'v',15:'r',18:'r',21:'r',30:'r',34:'r',37:'g',38:'g',40:'g',44:'g',45:'g',51:'p',55:'v',58:'v',59:'v',62:'g',64:'p',68:'g',72:'v',78:'g',83:'g',89:'b',93:'g',99:'b',104:'r',105:'r',111:'p',112:'p',113:'g',120:'g',122:'g',127:'g',129:'g',134:'g',135:'g',136:'g',137:'g',138:'g',139:'g',144:'g',146:'r',148:'r',152:'r',155:'b',157:'b',161:'p',163:'g',166:'b'};
setup({words:WORDS,voiceEnd:VDUR,total:VDUR+2.6,endAt:VDUR+.2,kc,pill:155,
title:'زوجك يصرف عليك..<br>بحركة وحدة بالعقل الباطن 😱🔥',
big:[{at:2,txt:'يصرف',c:'g',d:.9},{at:4,txt:'غصب عنه',c:'r',d:1.1},{at:30,txt:'مضغوط',c:'r'},{at:34,txt:'أبخل',c:'r'},{at:38,txt:'مدح قبل الطلب',c:'g',d:1.6},{at:105,txt:'تنقلب',c:'r'},{at:151,txt:'يا ريت',c:'r',d:1.2},{at:163,txt:'الليلة',c:'g',d:1},{at:166,txt:'يبرد',c:'b',d:1.2,fc:'#1d4f8f'}],
prod:{at:111,out:113},
shots:[
 {s:0,items:[M(150,'w',{at:0}),F(390,'w',{at:0.3}),...[0,1,2,3].map(k=>({k:'coin',x:165,y:330,c:'g',at:2+k*.12,m:'pop',to:{at:2.2+k*.12,x:230+k*45,y:300-(k%2)*30,d:.6}})),{k:'sparks',x:390,y:320,c:'g',at:5,m:'pop'}]},
 {s:6,items:[{k:'tap',x:170,y:420,s:1.6,c:'w',at:7,m:'pop'},{k:'brain',x:350,y:420,s:1.5,c:'v',at:10,m:'pop pulse'},{k:'bolt',x:410,y:370,c:'v',at:11,m:'pop'},{k:'bolt',x:290,y:470,s:-1,c:'v',at:11,m:'pop'}]},
 {s:12,items:[F(150,'w',{at:12}),{k:'bubble',txt:'جب لي',x:370,y:360,c:'r',at:15,m:'pop',out:17},{k:'x',x:370,y:350,s:.7,c:'r',at:16,m:'shake',out:17},{k:'cart',x:370,y:380,s:1.4,c:'r',at:18,m:'pop shake',out:20},{k:'x',x:370,y:375,s:.6,c:'w',at:19,out:20},F(390,'g',{at:20}),{k:'crown',x:390,y:362,s:1.2,c:'g',at:21,m:'pop'},{k:'gift',x:450,y:520,s:.8,c:'g',at:23,m:'pop'},{k:'x',x:330,y:470,s:1.6,c:'r',at:24,m:'shake'}]},
 {s:25,items:[M(270,'r',{at:25}),{k:'press',x:270,y:450,c:'r',at:29,m:'pulse'},{k:'wallet',x:270,y:330,s:1.2,c:'w',at:31,m:'pop',out:34}]},
 {s:35,items:[{k:'sparks',x:270,y:300,s:2,c:'g',at:36,m:'pop'},{k:'heart',x:270,y:520,s:.8,c:'p',at:39,m:'pop pulse'}]},
 {s:41,items:[F(150,'w',{at:41}),{k:'bubble',txt:'ذوقك غير',x:370,y:360,c:'g',at:43,m:'pop float'},{k:'bubble',txt:'من وين؟',x:300,y:260,s:.7,c:'p',at:50,m:'pop float'},{k:'bubble',txt:'من وين؟',x:440,y:480,s:.7,c:'p',at:51,m:'pop float'},{k:'bubble',txt:'من وين؟',x:260,y:540,s:.7,c:'p',at:52,m:'pop float'}]},
 {s:54,items:[{k:'brain',x:270,y:430,s:1.6,c:'v',at:54,m:'pulse'},{k:'think',x:270,y:300,s:2.2,c:'w',at:59,m:'pop'},{k:'txt',txt:'أنا رجل كريم',fs:24,x:270,y:280,c:'g',at:60,m:'pop',out:63},{k:'txt',txt:'أنا أدلع زوجتي',fs:24,x:270,y:280,c:'p',at:63,m:'pop',out:66},{k:'txt',txt:'أنا ذوقي أحلى',fs:24,x:270,y:280,c:'g',at:66,m:'pop'}]},
 {s:69,items:[{k:'brain',x:270,y:290,s:.9,c:'v',at:69,m:'pulse'},{k:'bolt',x:310,y:260,s:.7,c:'v',at:71,m:'pop'},M(150,'g',{at:73}),F(400,'w',{at:73}),{k:'gift',x:200,y:450,c:'g',at:74,m:'pop',to:{at:75,x:340,y:450,d:.9}},{k:'heart',x:270,y:370,s:.6,c:'p',at:78,m:'pop pulse'},{k:'crown',x:150,y:362,s:1.2,c:'g',at:82,m:'pop'}]},
 {s:88,items:[{k:'bubble',txt:'اسمعيني',x:270,y:300,c:'b',at:88,m:'pop',out:93},{k:'bubble',txt:'وش؟',x:190,y:420,c:'w',at:97,m:'pop'},{k:'clock',x:360,y:420,c:'b',at:99,spd:1.5},{k:'clock',x:360,y:420,c:'r',at:103,spd:16,m:'shake'},{k:'x',x:190,y:410,s:.7,c:'r',at:104,m:'shake'}]},
 {s:107,items:[{k:'gift',x:270,y:430,s:2.4,c:'g',at:109,m:'pop pulse'}]},
 {s:113,items:[{k:'env',x:180,y:340,s:1.2,c:'p',at:113,m:'pop'},{k:'txt',txt:'١٠٠ رسالة',x:180,y:410,c:'p',at:113},{k:'flag',x:370,y:340,s:1.2,c:'g',at:120,m:'pop'},{k:'txt',txt:'٦٠ تحدّي',x:370,y:410,c:'g',at:120},{k:'qm',x:180,y:490,s:1.1,c:'b',at:122,m:'pop'},{k:'txt',txt:'٦٠ سؤال',x:180,y:555,c:'b',at:122},{k:'cal',x:370,y:490,s:1.1,c:'gr',at:128,m:'pop'},{k:'txt',txt:'خطة ٣٠ يوم',x:370,y:555,c:'gr',at:128}]},
 {s:133,items:[{k:'tag',x:270,y:430,s:1.6,c:'g',at:133,m:'pulse'},{k:'sparks',x:380,y:350,c:'g',at:140,m:'pop'}]},
 {s:141,items:[F(150,'g',{at:141}),{k:'crown',x:150,y:362,s:1.2,c:'g',at:143,m:'pop'},{k:'sparks',x:90,y:330,c:'g',at:144,m:'pop'},{k:'gift',x:210,y:520,s:.8,c:'g',at:144,m:'pop'},M(390,'w',{at:145}),{k:'eye',x:390,y:330,c:'r',at:146,m:'pop'}]},
 {s:147,items:[F(270,'dim',{at:147,s:1.5}),{k:'dots',w:40,x:270,y:330,c:'dim',at:148}]},
 {s:153,items:[F(130,'w',{at:153}),{k:'phone',x:360,y:420,s:1.25,c:'r',at:155},{k:'arrow',x:420,y:330,c:'g',at:158,m:'pop float'},{k:'gift',x:360,y:530,s:.9,c:'g',at:160,m:'pop'}]},
 {s:162,items:[{k:'moon',x:250,y:420,s:1.6,c:'g',at:162,m:'pulse',out:165},F(170,'w',{at:165}),M(370,'b',{at:166}),{k:'snow',x:440,y:330,c:'b',at:166,m:'pop'}]}
]});
render(0);});
