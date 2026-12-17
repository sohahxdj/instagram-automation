// صندوق الشوق - نوع 6 - فيديو 2: حيلة نفسية تخلي زوجك لاصق فيك
const w=i=>W[i];
const HANDLE='@sandouq.alshouq';
const SC=[
 {s:0,bg:'#e9e1cc',type:'text',lines:[
   {a:0,t:'حيلة نفسية',c:'title',y:154},
   {a:w(2),t:'تخلي زوجك لاصق فيك',c:'pur big',y:225},
   {a:w(6),t:'زي الطفل!',c:'hl big',y:290}]},
 {s:w(8)-.2,bg:'#f9e1ca',type:'text',lines:[
   {a:w(8),t:'الرجل يتعلق بالمكان',c:'blk2 b',y:149},
   {a:w(11),t:'اللي يحس فيه إنه',c:'pur',y:205},
   {a:w(15),t:'بطل',c:'hl big',y:265}]},
 {s:w(16)-.25,bg:'#e3d8eb',type:'topic',n:'١',pill:'أول حركة',pc:'#6f5aa0',
   bub:{a:w(18),ask:'اطلبي رأيه في شي صغير وقولي له',q:'«محد يفهم فيها مثلك»'}},
 {s:w(29)-.25,bg:'#f5d9dd',type:'topic',n:'٢',pill:'ثاني حركة',pc:'#3f9a6e',
   bub:{a:w(31),ask:'لما يسوي لك شي',q:'اشكريه قدام أحد'},sub:{a:w(38),t:'مو بينكم بس'}},
 {s:w(41)-.25,bg:'#dee4dc',type:'topic',n:'٣',pill:'ثالث حركة',pc:'#e0566b',
   bub:{a:w(43),ask:'اسأليه عن يومه',q:'واسمعيه كأنه أهم خبر'}},
 {s:w(50)-.2,bg:'#f3e3ea',type:'ipad',ipad:{a:w(50)+.05},lines:[
   {a:w(51),t:'صندوق الشوق',c:'hl big',y:118}],
   chips:[{a:w(55),t:'١٠٠ رسالة'},{a:w(57),t:'٦٠ تحدي'},{a:w(59),t:'٦٠ سؤال'},{a:w(61),t:'خطة ٣٠ يوم'}]},
 {s:w(63)-.25,bg:'#f1e7c7',type:'topic',n:'٤',pill:'رابع حركة',pc:'#e3a21a',
   bub:{a:w(65),ask:'لا تكونين متاحة دايم',q:'خلي له مساحة يشتاق فيها'}},
 {s:w(74)-.2,bg:'#dbe3ef',type:'text',lines:[
   {a:w(74),t:'جربيها أسبوع',c:'blk2 b',y:149},
   {a:w(76),t:'وشوفي كيف بيصير',c:'pur',y:205},
   {a:w(78),t:'يدوّرك!',c:'hl big',y:262},
   {a:w(80),t:'الرابط بالبايو',c:'btn',y:345}]},
];
const TOTAL=VDUR+1.4, OUTRO=TOTAL+99;
const EXP=[[0,'w','wink'],[0,'m','o'],[w(4),'w','laugh'],[w(6),'m','hearts'],
 [w(8),'w','smile'],[w(8),'m','smile'],[w(15),'m','happy'],[w(15),'w','wink'],
 [w(16),'w','smile'],[w(16),'m','smile'],[w(25),'m','happy'],[w(25),'w','happy'],
 [w(29),'w','smile'],[w(29),'m','smile'],[w(35),'m','hearts'],[w(35),'w','laugh'],
 [w(41),'w','smile'],[w(41),'m','o'],[w(46),'w','happy'],[w(46),'m','happy'],
 [w(50),'w','happy'],[w(50),'m','o'],[w(55),'m','hearts'],[w(55),'w','wink'],
 [w(63),'w','smile'],[w(63),'m','smile'],[w(69),'w','wink'],[w(71),'m','sad'],[w(72),'m','hearts'],
 [w(74),'w','happy'],[w(74),'m','smile'],[w(79),'w','laugh'],[w(79),'m','hearts']];
const IC=[[.3,'m','magnet',w(8)-.6],[w(4),'w','heart1',w(8)-w(4)-.5],[w(6),'h','hearts',1.5],
 [w(9),'w','key',w(16)-w(9)-.5],[w(15),'m','crown',w(16)-w(15)-.1],[w(15),'h','hearts',1.4],
 [w(18),'m','bulb',w(29)-w(18)-.5],[w(25),'w','medal',w(29)-w(25)-.4],[w(26),'h','hearts',1.5],
 [w(31),'w','gift',w(41)-w(31)-.5],[w(35),'m','star',w(41)-w(35)-.5],[w(36),'h','hearts',1.5],
 [w(43),'m','chat',w(50)-w(43)-.4],[w(46),'w','eye',w(50)-w(46)-.4],
 [w(56),'h','hearts',1.6],
 [w(65),'m','phone',w(74)-w(65)-.5],[w(69),'w','butterfly',w(74)-w(69)-.4],[w(72),'h','hearts',1.5],
 [w(75),'w','sparkle',OUTRO-w(75)],[w(78),'m','magnet',OUTRO-w(78)],[w(79),'h','hearts',1.6]];
