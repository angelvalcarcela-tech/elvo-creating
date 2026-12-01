const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const d=process.argv[2];const V=process.argv[3]||'22';
let p=await b.newPage({viewport:{width:1056,height:816},deviceScaleFactor:1.6});
await p.goto('file://'+d+'/manual'+V+'.html');await p.waitForTimeout(900);
await p.pdf({path:d+'/manual-alivio-'+V+'l.pdf',width:'11in',height:'8.5in',printBackground:true});
await p.close();await b.close()})();
