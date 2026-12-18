const { chromium } = require('/opt/node-tools/node_modules/playwright');
const path=require('path'); const d=path.resolve(__dirname,'..');
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});
 for (const [w,h] of [[1366,900],[390,844]]) { const pg=await b.newPage({viewport:{width:w,height:h}}); const errs=[];
  pg.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
  await pg.goto('file://'+d+'/comparison.html'); await pg.screenshot({path:`${d}/calc/shot-${w}.png`,fullPage:true});
  console.log(w,'scrollWidth',await pg.evaluate('document.documentElement.scrollWidth'),'errors',errs); }
 await b.close(); })();
