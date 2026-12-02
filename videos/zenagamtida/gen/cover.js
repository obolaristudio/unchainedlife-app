const {chromium}=require('playwright');const fs=require('fs');
const [img,out,kicker,title,sub]=process.argv.slice(2);
const font='data:font/ttf;base64,'+fs.readFileSync('/mnt/skills/examples/canvas-design/canvas-fonts/BricolageGrotesque-Bold.ttf').toString('base64');
const b64=fs.readFileSync(img).toString('base64');
const h=`<html><head><style>@font-face{font-family:B;src:url(${font})}*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;font-family:B;background:#0E0E0E url(data:image/jpeg;base64,${b64}) center/cover;color:#fff;position:relative}
.sh{position:absolute;inset:0;background:linear-gradient(rgba(0,0,0,.25),rgba(0,0,0,.15) 30%,rgba(0,0,0,.7) 70%)}
.box{position:absolute;left:70px;right:70px;top:640px;text-align:center}
.k{display:inline-block;background:#141414;color:#CBEF4B;font-size:36px;letter-spacing:6px;padding:10px 26px;border-radius:14px;border:3px solid #CBEF4B}
.t{font-size:118px;line-height:1.0;letter-spacing:-3px;margin-top:26px;text-shadow:0 10px 40px rgba(0,0,0,.7)}.t span{background:#CBEF4B;color:#141414;padding:0 16px;border-radius:16px}
.s{font-size:46px;margin-top:26px;color:#F2EFE6;text-shadow:0 4px 20px rgba(0,0,0,.8)}
.f{position:absolute;inset:26px;border:4px solid #CBEF4B;border-radius:34px}.tag{position:absolute;top:80px;left:0;right:0;text-align:center;font-size:26px;letter-spacing:8px}.tag b{color:#CBEF4B}</style></head><body><div class=sh></div><div class=f></div>
<div class=tag>● OBOLARI ACADEMY <b>· PEPTÍDEOS</b></div><div class=box><div class=k>${kicker}</div><div class=t>${title}</div><div class=s>${sub}</div></div></body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});await p.setContent(h);await p.waitForTimeout(500);await p.screenshot({path:out,type:'jpeg',quality:92});await b.close();})();
