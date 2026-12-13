const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/'+(process.env.PAGE||'shoot-bill.html')+'');await p.evaluate(()=>window.ready);
const times=process.env.TIMES?process.env.TIMES.split(',').map(Number):null;const out=process.argv[2];
require('fs').mkdirSync(out,{recursive:true});
const list=times||[...Array(14*24).keys()].map(i=>i/24);
for(let k=0;k<list.length;k++){await p.evaluate(t=>window.seek(t),list[k]);await p.screenshot({path:`${out}/${times?list[k]:String(k).padStart(4,'0')}.png`,type:'png'})}
await b.close()})();
