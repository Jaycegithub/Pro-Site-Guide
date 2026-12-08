const {chromium}=require('playwright');(async()=>{const ts=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:1});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+process.cwd()+'/build.html');await p.waitForTimeout(800);
for(const t of ts){await p.evaluate(t=>render(t),Number(t));await p.screenshot({path:`pv_${t}.png`});}
console.log(errs.join('\n')||'ok');await b.close()})();
