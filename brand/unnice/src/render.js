const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const f=n=>`url(data:font/woff2;base64,${fs.readFileSync(path.join(__dirname,'fonts',n)).toString('base64')})`;
const css=`@font-face{font-family:A;src:${f('anton-latin-400-normal.woff2')}}@font-face{font-family:S;src:${f('instrument-serif-latin-400-italic.woff2')}}@font-face{font-family:T;src:${f('special-elite-latin-400-normal.woff2')}}
*{margin:0;box-sizing:border-box}body{overflow:hidden;position:relative;font-family:A}svg{display:block}.abs{position:absolute}`;
const RED='#C4111F',CR='#F1ECE2',BK='#0B0B0B';
// face drawn in a 1000x1000 box
const face=(fg=CR,ink=BK)=>`<circle cx="500" cy="500" r="430" fill="${fg}"/>
<g fill="${ink}"><path d="M285 372H425V420A70 82 0 0 1 285 420Z"/><path d="M575 372H715V420A70 82 0 0 1 575 420Z"/></g>
<path d="M262 372H448M552 372H738" stroke="${ink}" stroke-width="26" stroke-linecap="round"/>
<path d="M330 612H700" stroke="${ink}" stroke-width="30" stroke-linecap="round"/>
<g transform="rotate(17 235 640)"><path d="M205 582 L765 582 L748 606 L768 632 L746 660 L768 688 L748 716 L765 746 L205 746 L222 718 L202 690 L222 662 L202 634 L222 606Z" fill="#000" opacity=".28" transform="translate(8 16)"/>
<path d="M205 582 L765 582 L748 606 L768 632 L746 660 L768 688 L748 716 L765 746 L205 746 L222 718 L202 690 L222 662 L202 634 L222 606Z" fill="${RED}"/>
<path d="M330 628Q485 756 640 628" fill="none" stroke="${CR}" stroke-width="34" stroke-linecap="round"/></g>`;
const svg=(w,h,vb,inner,st='')=>`<svg class="abs" style="${st}" width="${w}" height="${h}" viewBox="${vb}">${inner}</svg>`;
const grain=`<svg class="abs" style="inset:0;opacity:.16;mix-blend-mode:overlay" width="100%" height="100%"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2"/><feColorMatrix type="saturate" values="0"/></filter><rect width="100%" height="100%" filter="url(#n)"/></svg>`;
const win=`<div class="abs" style="inset:-200px;transform:rotate(-24deg);filter:blur(26px);opacity:.2;background:repeating-linear-gradient(0deg,#000 0 60px,transparent 60px 480px),repeating-linear-gradient(90deg,#000 0 50px,transparent 50px 420px)"></div>`;
const word=(s,c)=>`<div style="font:${s}px/1 A;color:${c};letter-spacing:.01em;white-space:nowrap"><span style="color:${RED}">UN</span>NICE</div>`;
const tag=(t,top,bg,c)=>`<div class="abs" style="top:${top}px;left:0;right:0;text-align:center"><span style="display:inline-block;background:${bg};color:${c};font:52px/1 T;padding:26px 36px 18px;transform:rotate(-2deg)">${t}</span></div>`;
const line=(t,top,s,c,x='')=>`<div class="abs" style="top:${top}px;left:0;right:0;text-align:center;font:${s}px/1 A;color:${c};${x}">${t}</div>`;
const brand=(c)=>`<div class="abs" style="top:1640px;left:0;right:0;display:flex;justify-content:center">${word(64,c)}</div>`;
const rays=c=>Array.from({length:14},(_,i)=>`<path d="M500 500L425 -1000L575 -1000Z" fill="${c}" transform="rotate(${i*360/14} 500 500)"/>`).join('');
const strings=[[300,372],[500,75],[700,372]].map(([x,y])=>`<path d="M${x} ${y}V-105" stroke="${CR}" stroke-width="5"/>`).join('');
const crack=`<path d="M560 78L520 190L590 270L505 372L548 470L488 560" fill="none" stroke="${BK}" stroke-width="14" stroke-linejoin="bevel"/><path d="M590 270L670 300M505 372L455 330" stroke="${BK}" stroke-width="9"/>`;
const P={
'logo-avatar':[1080,1080,BK,svg(1080,1080,'-60 -60 1120 1120',face())],
'logo-avatar-red':[1080,1080,RED,svg(1080,1080,'-60 -60 1120 1120',face().replaceAll(RED,BK))],
'logo-horizontal':[2000,700,BK,svg(560,560,'0 0 1000 1000',face(),'left:90px;top:70px')+`<div class="abs" style="left:730px;top:130px">${word(400,CR)}</div>`],
'cover-1-scared':[1080,1920,'#D9D6D0',win+line("YOU'RE NOT",330,150,BK)+line('NICE.',480,330,RED)+svg(620,620,'0 0 1000 1000',face('#FFFDF8')+crack,'left:230px;top:850px')+tag("you're scared.",1480,BK,CR)+brand(BK)],
'cover-2-sorry':[1080,1920,RED,svg(1900,1900,'0 0 1000 1000',rays('#A50C18'),'left:-410px;top:210px;overflow:visible')+line('STOP SAYING',330,150,CR)+line('<span style="position:relative">SORRY<i class="abs" style="left:-24px;right:-24px;top:54%;height:30px;background:'+BK+';transform:rotate(-5deg)"></i></span>',480,330,CR)+svg(620,620,'0 0 1000 1000',face().replaceAll(RED,BK),'left:230px;top:850px')+tag('they hurt YOU.',1480,CR,BK)+brand(CR).replaceAll(RED,BK)],
'cover-3-yes':[1080,1920,BK,`<div class="abs" style="inset:0;background:radial-gradient(circle at 50% 60%,#5c0810,transparent 62%)"></div>`+svg(620,620,'0 0 1000 1000',strings+face(),'left:230px;top:850px;overflow:visible')+line('YOU SAID',330,150,CR)+line('YES',480,330,RED,'text-shadow:0 0 60px #c4111f99')+tag('you meant no.',1480,CR,RED)+brand(CR)],
};
(async()=>{const b=await chromium.launch();const out=path.join(__dirname,'..');
await Promise.all(Object.entries(P).map(async([n,[w,h,bg,body]])=>{const p=await b.newPage({viewport:{width:w,height:h}});
await p.setContent(`<style>${css}body{width:${w}px;height:${h}px;background:${bg}}</style>${body}${n.startsWith('cover')?grain:''}`);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${out}/${n}.png`});}));
await b.close()})();
