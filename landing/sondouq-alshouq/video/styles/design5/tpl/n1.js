document.write('<script src="w1.js"><\/script>');
document.addEventListener('DOMContentLoaded',()=>{
const M=(x,c,o={})=>Object.assign({k:'man',x,y:500,s:1.35,c},o), F=(x,c,o={})=>Object.assign({k:'woman',x,y:500,s:1.35,c},o);
const kc={1:'r',2:'r',4:'g',7:'r',12:'g',13:'r',17:'p',18:'p',21:'r',25:'g',30:'r',35:'g',39:'r',45:'g',50:'b',54:'b',60:'gr',63:'r',64:'r',69:'g',71:'g',72:'g',76:'g',82:'p',83:'r',87:'g',88:'g',90:'g',95:'r',96:'r',105:'g',110:'p',114:'p',119:'p',120:'p',121:'g',127:'g',132:'g',140:'g',145:'g',146:'g',147:'g',148:'g',149:'g',150:'g',154:'r',155:'r',158:'b',160:'b',164:'g'};
setup({words:WORDS,voiceEnd:VDUR,total:VDUR+2.6,endAt:VDUR+.2,kc,pill:156,
title:'الرجل الشهواني مستحيل يحبك بصدق..<br>حتى لو حلف لك بكل شي 😱🔥',
big:[{at:2,txt:'مستحيل',c:'r'},{at:17,txt:'قلب واحد',c:'p',d:1.3},{at:45,txt:'العمر',c:'g'},{at:71,txt:'الشجرة',c:'g'},{at:96,txt:'ويختفي',c:'r',d:1.2},{at:163,txt:'الليلة',c:'g',d:1.3}],
prod:{at:119,out:121},
shots:[
 {s:0,items:[M(160,'r',{at:0,m:'float'}),{k:'banheart',x:385,y:440,c:'r',at:4,m:'pop pulse'},{k:'bubble',txt:'أحلف لك',x:380,y:330,c:'p',at:7,m:'pop float'}]},
 {s:11,items:[{k:'hl',x:270,y:420,s:2.4,c:'g',at:11,to:{at:15,x:235,y:420}},{k:'hr',x:270,y:420,s:2.4,c:'r',at:13,to:{at:15,x:305,y:420}},{k:'txt',txt:'الحب',x:200,y:520,c:'g',at:12},{k:'txt',txt:'الشهوة',x:340,y:520,c:'r',at:13}]},
 {s:19,items:[M(150,'r',{at:19,out:22}),F(390,'w',{at:19}),{k:'eye',x:150,y:330,c:'b',at:20,m:'pop',out:22},{k:'sparks',x:390,y:330,c:'p',at:21,m:'pop',out:22},M(150,'g',{at:22,dd:.3}),{k:'dots',w:95,x:270,y:330,c:'p',at:23,sw:2},{k:'heart',x:270,y:330,s:.45,c:'p',at:24,m:'pop pulse'}]},
 {s:26,items:[M(150,'r',{at:26,out:31}),F(390,'w',{at:26}),{k:'think',x:200,y:300,c:'r',at:27,m:'pop float',out:31},{k:'hand',x:205,y:300,s:.7,c:'r',at:29,m:'pop',out:31},M(150,'g',{at:31,dd:.3}),{k:'gift',x:190,y:430,c:'p',at:35,m:'pop',to:{at:35.0,x:330,y:430,d:.8}}]},
 {s:37,items:[M(150,'r',{at:37,out:40}),{k:'clock',x:390,y:420,c:'r',at:38,spd:14,out:40},M(150,'g',{at:40,dd:.3}),F(390,'w',{at:41}),{k:'inf',x:270,y:320,c:'g',at:43,m:'pulse'}]},
 {s:46,items:[{k:'oldman',x:270,y:480,s:1.2,c:'w',at:46},{k:'bubble',txt:'...',x:400,y:320,c:'b',at:51,m:'pop float'},{k:'spark',x:150,y:330,c:'b',at:54,m:'pop'}]},
 {s:56,items:[M(140,'r',{at:56,m:'walk',wa:64,wd:1.5,wx:-260}),{k:'tree',x:390,y:440,s:1.3,c:'gr',at:59},{k:'fruit',x:375,y:395,c:'r',at:60,m:'pop',to:{at:61,x:170,y:400}},{k:'fruit',x:410,y:410,c:'r',at:60,m:'pop'},{k:'fruit',x:395,y:375,c:'r',at:60,m:'pop'}]},
 {s:65,items:[M(140,'g',{at:65}),{k:'cal',x:140,y:330,c:'w',at:72,m:'pop'},{k:'sapling',x:390,y:480,s:1,c:'gr',at:69,out:73},{k:'tree',x:390,y:440,s:1.3,c:'gr',at:73,m:'grow',gd:1.6}]},
 {s:77,items:[{k:'chat',x:200,y:360,s:1.4,c:'p',at:81,m:'pop float'},{k:'chat',x:330,y:340,s:1.4,c:'p',at:81.2,m:'pop float'},{k:'chat',x:250,y:460,s:1.4,c:'p',at:82,m:'pop float'},{k:'chat',x:350,y:470,s:1.4,c:'p',at:82,m:'pop float'},{k:'ban',x:275,y:410,s:2.6,c:'r',at:83,m:'shake'},{k:'clock',x:400,y:300,s:.7,c:'r',at:83,spd:14}]},
 {s:84,items:[M(150,'g',{at:84}),{k:'clock',x:380,y:400,c:'g',at:87,spd:.8},{k:'heart',x:380,y:475,s:.4,c:'g',at:89,m:'pop pulse'}]},
 {s:94,items:[M(270,'r',{at:94,m:'walk',wa:95,wd:2.4,wx:-330}),{k:'lines',x:320,y:430,c:'r',at:95,m:'walk',wa:95,wd:2.4,wx:-330}]},
 {s:102,items:[M(200,'g',{at:102}),F(340,'w',{at:102}),{k:'heart',x:270,y:320,s:.9,c:'p',at:104,m:'pop pulse'},{k:'sparks',x:270,y:250,c:'g',at:109,m:'pop'},{k:'cal',x:420,y:330,s:.7,c:'g',at:113,m:'pop'}]},
 {s:115,items:[{k:'gift',x:270,y:420,s:2.4,c:'g',at:117,m:'pop pulse'}]},
 {s:121,items:[{k:'env',x:180,y:340,s:1.2,c:'p',at:121,m:'pop'},{k:'txt',txt:'١٠٠ رسالة',x:180,y:410,c:'p',at:121},{k:'flag',x:370,y:340,s:1.2,c:'g',at:127,m:'pop'},{k:'txt',txt:'٦٠ تحدّي',x:370,y:410,c:'g',at:127},{k:'qm',x:180,y:490,s:1.1,c:'b',at:132,m:'pop'},{k:'txt',txt:'٦٠ سؤال',x:180,y:555,c:'b',at:132},{k:'cal',x:370,y:490,s:1.1,c:'gr',at:139,m:'pop'},{k:'txt',txt:'خطة ٣٠ يوم',x:370,y:555,c:'gr',at:139}]},
 {s:144,items:[{k:'tag',x:270,y:440,s:1.6,c:'g',at:144.0,m:'pulse'},{k:'plate',x:270,y:340,s:1.2,c:'dim',at:152,m:'pop'},{k:'txt',txt:'أقل من عشا برا',x:270,y:290,c:'w',at:153}]},
 {s:156,items:[F(130,'w',{at:156}),{k:'phone',x:360,y:420,s:1.25,c:'r',at:157},{k:'arrow',x:420,y:330,c:'g',at:161,m:'pop float'}]},
 {s:163,items:[{k:'moon',x:250,y:420,s:1.6,c:'g',at:163,m:'pulse'},{k:'sparks',x:340,y:330,c:'g',at:163.5,m:'pop'}]}
]});
render(0);});
