// Renders profile pictures and highlight covers for she.became.her
const {chromium}=require('playwright');
const F='<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,500&family=Cormorant+Garamond:ital,wght@1,500&family=Inter:wght@500&display=swap" rel="stylesheet">';
const pfp=(bg,fg,acc)=>`<html><head>${F}<style>body{margin:0;width:1080px;height:1080px;background:${bg};display:flex;align-items:center;justify-content:center}
.c{width:760px;height:760px;border-radius:50%;border:3px solid ${acc};display:flex;flex-direction:column;align-items:center;justify-content:center;color:${fg}}
.m{font:italic 500 400px/1 'Playfair Display';margin-top:-40px}.t{font:500 30px Inter;letter-spacing:14px;margin-top:6px;color:${acc}}</style></head>
<body><div class="c"><div class="m">S</div><div class="t">SHE.BECAME.HER</div></div></body></html>`;
const hl=(w)=>`<html><head>${F}<style>body{margin:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 45%,#f6d6d8,#f3ece6 75%);display:flex;align-items:center;justify-content:center}
.c{width:620px;height:620px;border-radius:50%;border:3px solid #c48a90;display:flex;align-items:center;justify-content:center;font:italic 500 150px 'Cormorant Garamond';color:#2b1d1f}</style></head><body><div class="c">${w}</div></body></html>`;
(async()=>{const b=await chromium.launch();
const shot=async(html,w,h,out)=>{const p=await b.newPage({viewport:{width:w,height:h}});await p.setContent(html,{waitUntil:'networkidle'});await p.screenshot({path:out,type:'jpeg',quality:94});await p.close();};
await shot(pfp('#141213','#f6d6d8','#c48a90'),1080,1080,'profile/profile_pic_dark.jpg');
await shot(pfp('radial-gradient(circle at 40% 35%,#f6d6d8,#f3ece6 75%)','#2b1d1f','#c48a90'),1080,1080,'profile/profile_pic_pink.jpg');
const H=[['01_free','Free'],['02_kit','The Kit'],['03_replies','Replies'],['04_walls','Walls'],['05_healing','Healing']];
for(const [f,w] of H) await shot(hl(w),1080,1920,`highlights/${f}.jpg`);
await b.close();})();
