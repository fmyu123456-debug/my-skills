// 사용: node render_end.js end.html end.png   (720x1280 PNG)
const {chromium}=require('playwright');const path=require('path');
(async()=>{const [src,out]=process.argv.slice(2);const b=await chromium.launch();
const p=await b.newPage({viewport:{width:720,height:1280}});
await p.goto('file://'+path.resolve(src));await p.waitForTimeout(600);
await p.screenshot({path:out});await b.close();console.log('saved',out)})();
