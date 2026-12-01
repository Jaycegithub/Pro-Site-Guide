const {chromium}=require('playwright');const slugs=require('./slugs.json');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:630},deviceScaleFactor:2});
for(const s of slugs){await p.goto('file://'+process.cwd()+'/card-'+s+'.html');await p.waitForTimeout(300);await p.screenshot({path:'card-'+s+'.png'});}
await b.close()})();
