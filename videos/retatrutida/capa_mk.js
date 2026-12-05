const {chromium}=require('playwright');const fs=require('fs');
const css=`@font-face{font-family:B;src:url(fonts/B800.woff2);font-weight:800}@font-face{font-family:B;src:url(fonts/B700.woff2);font-weight:700}
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:B;background:#0E0E0E}
.ph{position:absolute;inset:0;width:1080px;height:1920px}
.sh{position:absolute;inset:0;background:linear-gradient(rgba(14,14,14,.9) 0%,rgba(14,14,14,.55) 35%,rgba(14,14,14,0) 50%,rgba(0,0,0,0) 85%,rgba(14,14,14,.7) 100%)}
.tag{position:absolute;top:80px;left:0;right:0;text-align:center;color:#fff;font-weight:700;font-size:26px;letter-spacing:8px}.tag b{color:#CBEF4B}
.w{position:absolute;left:50px;right:50px;text-align:center}
.chip{display:inline-block;background:#CBEF4B;color:#141414;font-weight:800;font-size:50px;padding:8px 28px;border-radius:20px;transform:rotate(-3deg);box-shadow:0 14px 40px rgba(0,0,0,.5)}
.box{display:inline-block;background:#0E0E0E;color:#fff;font-weight:800;font-size:96px;line-height:1;padding:26px 36px 30px;border-radius:26px;border:5px solid #CBEF4B;box-shadow:0 24px 70px rgba(0,0,0,.6);letter-spacing:-3px}
.box span{color:#CBEF4B}
.sub{display:inline-block;background:#fff;color:#141414;font-weight:800;font-size:42px;padding:10px 26px;border-radius:14px}
.fr{position:absolute;inset:26px;border:4px solid #CBEF4B;border-radius:34px;box-shadow:0 0 0 40px #0E0E0E}`;
const h=`<div class="tag">● OBOLARI ACADEMY <b>· PEPTÍDEOS</b></div>
<div class="w" style="top:250px"><span class="chip">RETATRUTIDA 🧬</span></div>
<div class="w" style="top:350px"><span class="box">1 peptídeo,<br><span>3 hormônios</span><br>ao mesmo tempo</span></div>
<div class="w" style="top:760px"><span class="sub">ainda experimental · entenda ⚠️</span></div>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
fs.writeFileSync('t.html',`<html><head><style>${css}</style></head><body><img class="ph" src="base.jpg"><div class="sh"></div>${h}<div class="fr"></div></body></html>`);
await p.goto('file://'+process.cwd()+'/t.html');await p.waitForTimeout(600);await p.screenshot({path:'capa.jpg',type:'jpeg',quality:92});await b.close()})();
