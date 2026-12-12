const M=(o)=>Object.assign({k:'m',x:2560,s:1.1,pose:'wave',face:'smile',top:'#3E6E8E',flip:1},o);
const W=(o)=>Object.assign({k:'w',x:2250,s:1.1,pose:'arms',face:'bored'},o);
setup({beats:[
 {d:3.4,big:1,cap:'أكثر جملة *تقتل الحب*.. وانتي تقولينها كل يوم 😳',cam:{x:2400,y:520,z:1.15},act:[M({}),W({}),{k:'bubble',x:2470,y:330,txt:'بطلع مع الشباب الليلة',at:.3,s:.8,tail:40,w:280}]},
 {d:3.0,cap:'مو «ما أحبك».. ولا «طلقني»..',cam:{x:2400,y:520,z:1.3},act:[M({pose:'stand'}),W({face:'neutral'})]},
 {d:2.6,cap:'هي كلمة وحدة.. *صغيرة*:',cam:{x:2270,y:520,z:2.0},act:[M({pose:'stand'}),W({face:'bored'})]},
 {d:3.0,big:1,cap:'*«براحتك»* 🙂',cam:{x:2380,y:500,z:1.3},act:[M({pose:'stand',face:'neutral'}),W({face:'angry'}),{k:'bubble',x:2260,y:330,txt:'براحتك',at:.2,s:1.2,bg:'#B0456F',fg:'#fff'}]},
 {d:3.6,cap:'انتي تقصدين: _«زعلانة.. انتبه لي»_',cam:{x:2300,y:480,z:1.55},act:[M({pose:'stand',face:'neutral'}),W({face:'sad'}),{k:'think',x:2290,y:320,txt:'انتبه لي 💔',at:.4}]},
 {d:3.6,cap:'وهو يسمع: *«عادي.. روح»* 🚪',cam:{x:2450,y:520,z:.95},tr:1.2,act:[M({pose:'wave',face:'smile',mv:{x:2440,at:.6,d:1.6}}),W({face:'sad'})]},
 {d:3.4,cap:'ويطلع.. وانتي تقعدين *تستنين*',cam:{x:960,y:520,z:1.25},tr:1.6,act:[{k:'w',x:960,y:712,s:1.1,pose:'sit',face:'sad'},{k:'tears',x:972,y:520,at:.8}]},
 {d:3.8,cap:'وكل «براحتك».. _طوبة_ في *جدار* بينكم',cam:{x:1050,y:520,z:.85},act:[{k:'w',x:960,y:712,s:1.1,pose:'sit',face:'sad'},{k:'wall',x:1110,y:610,at:.6},{k:'m',x:1260,s:1.1,pose:'sitphone',face:'neutral',y:712,flip:1,top:'#3E6E8E',scr:{k:'feed'}}]},
 {d:3.4,big:1,cap:'الرجل *ما يقرأ الأفكار*.. يقرأ الكلام',cam:{x:1110,y:500,z:1.4},act:[{k:'w',x:960,y:712,s:1.1,pose:'sit',face:'sad'},{k:'wall',x:1110,y:610},{k:'m',x:1260,s:1.1,pose:'sitphone',face:'neutral',y:712,flip:1,top:'#3E6E8E',scr:{k:'feed'}}]},
 {d:4.0,cap:'قوليها كذا: _«أبيك معي الليلة.. ونطلع بكرة سوا؟»_',cam:{x:3150,y:500,z:1.05},tr:1.6,act:[{k:'w',x:3060,s:1.1,pose:'talk',face:'smile'},{k:'m',x:3240,s:1.1,pose:'stand',face:'neutral',flip:1,top:'#3E6E8E'},{k:'bubble',x:3080,y:300,txt:'أبيك معي الليلة 🤍',at:.5,s:.95}]},
 {d:3.4,cap:'وشوفي كيف *يبقى* بنفسه 😍',cam:{x:3150,y:500,z:1.45},act:[{k:'w',x:3110,s:1.1,pose:'hug',face:'laugh'},{k:'m',x:3190,s:1.1,pose:'hug',face:'laugh',flip:1,top:'#3E6E8E'},{k:'heart',x:3150,y:330,s:2,at:.3},{k:'heart',x:3100,y:300,s:1.2,at:.7,c:'#F2B8C9'},{k:'heart',x:3200,y:290,s:1.4,at:1,c:'#EFD3A0'}]},
 {d:3.0,cap:'وعشان تعرفين *وش تقولين* بالضبط..',cam:{x:3850,y:520,z:.95},tr:1.5,act:[]},
 {d:4.4,cap:'*صندوق الشوق*: ١٠٠ رسالة جاهزة تقولين فيها اللي بقلبك.. _بدون نكد_',cam:{x:3850,y:540,z:1.25},act:[]},
 {d:4.2,cap:'+٦٠ تحدّي +٦٠ سؤال +خطة ٣٠ يوم.. بـ _16.99$_ 👇',cam:{x:3850,y:560,z:1.05},pill:1,act:[]}
]});
document.addEventListener('DOMContentLoaded',()=>render(0));
