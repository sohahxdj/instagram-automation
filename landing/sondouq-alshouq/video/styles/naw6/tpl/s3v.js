// نوع 6 - فيديو 3: سبع حركات بعيونك
const w=i=>W[i];const HANDLE='@sandouq.alshouq';
const POOL=['eye','heart1','star','magnet','sparkle','crown','butterfly','bulb','flower','gift','moon','key'],OFF=0;
const T=(n,s,a,ask,q,pc,bg,sub)=>({s:w(s)-.25,bg,type:'topic',n,pill:'الحركة '+['الأولى','الثانية','الثالثة','الرابعة','الخامسة','السادسة','السابعة'][' ١٢٣٤٥٦٧'.indexOf(n)-1],pc,bub:{a:w(a),ask,q},sub});
const SC=[
 {s:0,bg:'#e9e1cc',type:'text',lines:[{a:0,t:'سبع حركات بعيونك',c:'title',y:154},{a:w(3),t:'تخليه ما يشيل',c:'pur big',y:225},{a:w(6),t:'عينه عنك!',c:'hl big',y:290}]},
 T('١',8,9,'ناظريه وهو يسولف','وابتسمي بدون سبب','#6f5aa0','#e3d8eb'),
 T('٢',15,16,'لما يمدحك','نزلي عيونك واضحكي بخجل','#3f9a6e','#f5d9dd'),
 T('٣',22,23,'أول ما تدخلين أي مكان','دوري عليه هو','#e0566b','#dee4dc'),
 T('٤',31,32,'طالعيه ثانيتين زيادة','ولفي وجهك','#e3a21a','#f1e7c7'),
 {s:w(37)-.2,bg:'#f3e3ea',type:'ipad',ipad:{a:w(37)+.05},lines:[{a:w(38),t:'صندوق الشوق',c:'hl big',y:118}],
   chips:[{a:w(40),t:'١٠٠ رسالة'},{a:w(42),t:'٦٠ تحدي'},{a:w(44),t:'٦٠ سؤال'},{a:w(46),t:'خطة ٣٠ يوم'}]},
 T('٥',48,49,'غمزة صغيرة','وكملي كلامك عادي','#3a86c8','#dbe3ef'),
 T('٦',54,55,'قبل النوم','طالعيه بصمت','#c0569a','#f9e1ca'),
 T('٧',59,60,'وإذا سألك: وش فيك؟','قولي: أحبك بس','#6f5aa0','#e1daee'),
 {s:w(67)-.2,bg:'#dbe3ef',type:'text',lines:[{a:w(67),t:'جربي وحدة',c:'blk2 b',y:160},{a:w(69),t:'الليلة!',c:'hl big',y:222},{a:w(70),t:'الرابط بالبايو',c:'btn',y:310}]},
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
