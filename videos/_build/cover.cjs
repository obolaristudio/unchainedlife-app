const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{
 const dir=process.argv[2];
 const cfg=JSON.parse(fs.readFileSync(path.join(dir,'cover.json'),'utf8'));
 const b=await chromium.launch({args:['--no-sandbox']});
 const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
 const html=`<!doctype html><html><head><meta charset="utf-8"><style>
 *{margin:0;padding:0;box-sizing:border-box}
 body{width:1080px;height:1920px;font-family:"DejaVu Sans","Liberation Sans",sans-serif;background:#0E0E0E;overflow:hidden}
 #ph{position:absolute;inset:0;background:url('file://${cfg.frame}') center/cover no-repeat;filter:brightness(.52) saturate(1.1)}
 #g{position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,14,14,.85) 0,rgba(14,14,14,.25) 420px,rgba(14,14,14,.3) 1250px,rgba(14,14,14,.92) 1700px)}
 #frame{position:absolute;inset:26px;border:5px solid #CBEF4B;border-radius:34px}
 #tag{position:absolute;top:150px;left:0;right:0;text-align:center;color:#fff;font-weight:700;font-size:23px;letter-spacing:6px}
 #tag i{color:#CBEF4B;font-style:normal}
 #box{position:absolute;top:620px;left:80px;right:80px;text-align:center;color:#fff}
 #box .t{font-weight:800;font-size:112px;line-height:.98;letter-spacing:-4px;text-shadow:0 6px 26px rgba(0,0,0,.9)}
 #box .t b{background:#CBEF4B;color:#141414;padding:0 20px;border-radius:16px;box-shadow:10px 10px 0 #141414;display:inline-block;margin-top:14px}
 #box .s{margin-top:34px;font-weight:700;font-size:44px;color:#F2EFE6;text-shadow:0 4px 16px rgba(0,0,0,.9)}
 #lab{position:absolute;top:1360px;left:0;right:0;text-align:center}
 #lab span{display:inline-block;background:#CBEF4B;color:#141414;border:4px solid #141414;font-weight:800;font-size:34px;letter-spacing:4px;padding:12px 30px;border-radius:14px}
 #ft{position:absolute;top:1500px;left:0;right:0;text-align:center;color:rgba(255,255,255,.85);font-weight:700;font-size:26px;letter-spacing:3px}
 </style></head><body>
 <div id="ph"></div><div id="g"></div><div id="frame"></div>
 <div id="tag">● OBOLARI ACADEMY <i>· ${cfg.serie}</i></div>
 <div id="box"><div class="t">${cfg.title}</div><div class="s">${cfg.sub}</div></div>
 <div id="lab"><span>${cfg.label}</span></div>
 <div id="ft">@OBOLARI_ACADEMY · CONTEÚDO EDUCATIVO</div>
 </body></html>`;
 const hp=path.join(dir,'_capa.html'); fs.writeFileSync(hp,html); await p.goto('file://'+hp,{waitUntil:'load'}); await p.waitForTimeout(900);
 await p.screenshot({path:path.join(dir,'capa.jpg'),type:'jpeg',quality:92});
 await b.close(); console.log('capa ok');
})();
