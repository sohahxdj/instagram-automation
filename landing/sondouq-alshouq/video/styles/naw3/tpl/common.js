// shared ending scenes (product reveal -> what's inside -> words -> CTA)
function ENDING(o){return [
 {k:'prod',d:7,line:{at:0.9,out:2.3,t:o.line},tAt:2.4,title:'في صندوق الشوق',pills:[{at:3.0,t:'<b>100</b> رسالة شوق جاهزة'},{at:3.6,t:'<b>60</b> تحدّي يكسر الروتين'},{at:4.2,t:'<b>60</b> سؤال يفتح قلبه'},{at:4.8,t:'خطة <b>30</b> يوم خطوة بخطوة'}]},
 {k:'list',d:6.2,title:'راح تلقين فيه',cards:[{at:.6,a:'رسايل جاهزة لكل وقت',b:'تنسخينها وترسلينها'},{at:1.5,a:'تحديات حلوة بينكم',b:'تكسر الروتين وتضحّككم'},{at:2.4,a:'أسئلة تقرّبكم',b:'وتخليه يفتح قلبه لك'},{at:3.3,a:'خطة 30 يوم',b:'مهمة وحدة بسيطة كل يوم'}],st:{m:{x:200},w:{x:340},mh:1}},
 {k:'words',d:4.6,T2:o.wt,words:o.words.map((t,j)=>({at:.8+j*.55,t})),st:{m:{x:200},w:{x:340},flow:1}},
 {k:'cta',d:6.5,cta:'الرابط بالبايو<br>مثبت في أعلى الصفحة',line2:o.go,line3:'احفظي المقطع وتابعينا'}
]}
// voice-synced scenes: every time is absolute (seconds in the voice); scene i lasts until scene i+1's `a`
function ABSV(S){S.forEach((s,i)=>{const a=s.a;if(a==null)return;if(S[i+1]&&S[i+1].a!=null)s.d=S[i+1].a-a;const r=x=>x-a;
 (s.sub||[]).forEach(o=>o.at=r(o.at));(s.pills||[]).forEach(o=>o.at=r(o.at));if(s.tAt!=null)s.tAt=r(s.tAt);
 if(s.line){s.line.at=r(s.line.at);s.line.out=r(s.line.out)}if(s.tail)s.tail.at=r(s.tail.at);
 const st=s.st;if(!st)return;if(st.chat)st.chat=st.chat.map(r);if(st.q)st.q.at=r(st.q.at);
 if(st.think){st.think.at=r(st.think.at);st.think.rv=r(st.think.rv)}if(st.mw){st.mw[1]=r(st.mw[1]);st.mw[2]=r(st.mw[2])}
 if(st.mface)st.mface[0]=r(st.mface[0]);if(st.wface)st.wface[0]=r(st.wface[0]);if(st.wg!=null)st.wg=r(st.wg);
 if(st.door)st.door.at=r(st.door.at);if(st.wall)st.wall.at=r(st.wall.at);});}
function PRODV(o){return {k:'prod',a:o.a,line:{at:o.a+.2,out:o.tAt-.1,t:o.line},tAt:o.tAt,title:'في صندوق الشوق',pills:[{at:o.p[0],t:'<b>100</b> رسالة جاهزة'},{at:o.p[1],t:'<b>60</b> تحدّي'},{at:o.p[2],t:'<b>60</b> سؤال'},{at:o.p[3],t:'خطة <b>30</b> يوم'}],tail:{at:o.tail[0],t:o.tail[1]}}}
function CTAV(a,d,go){return {k:'cta',a,d,cta:'الرابط بالبايو<br>مثبت في أعلى الصفحة',line2:go,line3:'احفظي المقطع وتابعينا'}}
