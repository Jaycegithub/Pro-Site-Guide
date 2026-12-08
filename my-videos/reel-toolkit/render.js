const {chromium}=require('playwright');(async()=>{const [s,e]=process.argv.slice(2).map(Number);const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
await p.goto('file://'+process.cwd()+'/build.html');await p.waitForTimeout(800);
for(let i=s;i<e;i++){await p.evaluate(t=>render(t),i/30);await p.screenshot({path:`frames/f${String(i).padStart(4,'0')}.png`});}
await b.close();console.log('done',s,e)})();
