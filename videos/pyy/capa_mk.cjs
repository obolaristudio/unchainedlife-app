const {chromium}=require('playwright');const fs=require('fs');
const css=`@font-face{font-family:B;src:url(hf/assets/fonts/Bric-800.ttf);font-weight:800}
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:B,sans-serif;background:#0E0E0E}
.ph{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}
.sh{position:absolute;inset:0;background:linear-gradient(rgba(14,14,14,.92) 0%,rgba(14,14,14,.6) 38%,rgba(14,14,14,.1) 55%,rgba(0,0,0,.2) 82%,rgba(14,14,14,.75) 100%)}
.tag{position:absolute;top:84px;left:0;right:0;text-align:center;color:#fff;font-weight:800;font-size:25px;letter-spacing:8px}.tag b{color:#CBEF4B}
.w{position:absolute;left:50px;right:50px;text-align:center}
.chip{display:inline-block;background:#CBEF4B;color:#141414;font-weight:800;font-size:48px;padding:8px 28px;border-radius:20px;transform:rotate(-3deg);box-shadow:0 14px 40px rgba(0,0,0,.5)}
.box{display:inline-block;background:#0E0E0E;color:#fff;font-weight:800;font-size:92px;line-height:1.04;padding:26px 34px 30px;border-radius:26px;border:5px solid #CBEF4B;box-shadow:0 24px 70px rgba(0,0,0,.65);letter-spacing:-3px}
.box span{color:#CBEF4B}
.sub{display:inline-block;background:#FBFAF6;color:#141414;font-weight:800;font-size:40px;padding:10px 26px;border-radius:14px}
.fr{position:absolute;inset:26px;border:4px solid #CBEF4B;border-radius:34px;box-shadow:0 0 0 40px #0E0E0E}`;
const h=process.env.CAPA_HTML;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
fs.writeFileSync('t.html',`<html><head><meta charset="utf-8"><style>${css}</style></head><body><img class="ph" src="base.jpg"><div class="sh"></div>${h}<div class="fr"></div></body></html>`);
await p.goto('file://'+process.cwd()+'/t.html');await p.waitForTimeout(800);await p.screenshot({path:'capa.jpg',type:'jpeg',quality:92});await b.close()})();
