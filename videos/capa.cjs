const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
const D={adipotida:{serie:'PEPTÍDEOS · ADIPOTIDE',k:'10%',t1:'do peso em',t2:'28 dias',sub:'em macacos — e o remédio<br>nunca chegou a uma farmácia'},
         enfuvirtida:{serie:'PEPTÍDEOS · ENFUVIRTIDA',k:'36',t1:'contas de um',t2:'colar',sub:'copiaram um pedaço do vírus<br>e usaram contra ele'}};
(async()=>{const d=process.argv[2],c=D[d];
const html=`<!doctype html><meta charset="utf-8"><style>
@font-face{font-family:"Bric";src:url("data:font/ttf;base64,${fs.readFileSync('assets/fonts/BricolageGrotesque-Bold.ttf').toString('base64')}");font-weight:700}
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;font-family:"Bric",sans-serif;overflow:hidden}
#r{position:relative;width:1080px;height:1920px;background:#0E0E0E}
#bg{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}
#v{position:absolute;inset:0;background:linear-gradient(rgba(14,14,14,.88) 0%,rgba(14,14,14,.30) 30%,rgba(14,14,14,.62) 58%,rgba(14,14,14,.92) 100%)}
#safe{position:absolute;left:0;top:285px;width:1080px;height:1350px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 70px}
.tag{font-size:26px;letter-spacing:7px;color:#CBEF4B;font-weight:700;margin-bottom:28px}
.k{font-size:250px;line-height:.92;font-weight:700;color:#CBEF4B;text-shadow:0 14px 48px rgba(0,0,0,.75)}
.t{font-size:92px;line-height:1.03;font-weight:700;color:#fff;letter-spacing:-2px;margin-top:6px}
.t em{font-style:normal;background:#CBEF4B;color:#141414;padding:2px 20px;border-radius:14px;box-shadow:7px 7px 0 #141414;display:inline-block}
.s{margin-top:34px;font-size:44px;line-height:1.26;font-weight:700;color:#F2EFE6}
.at{position:absolute;left:0;right:0;bottom:150px;text-align:center}
.at span{display:inline-block;background:#141414;color:#CBEF4B;font-weight:700;font-size:36px;letter-spacing:3px;padding:14px 34px;border-radius:40px;border:3px solid #CBEF4B}
#fr{position:absolute;inset:26px;border:4px solid #CBEF4B;border-radius:34px}
</style><div id="r"><img id="bg" src="data:image/jpeg;base64,${fs.readFileSync(d+'/work/capa_bg.jpg').toString('base64')}"><div id="v"></div>
<div id="safe"><div class="tag">● ${c.serie}</div><div class="k">${c.k}</div><div class="t">${c.t1} <em>${c.t2}</em></div><div class="s">${c.sub}</div></div>
<div class="at"><span>@OBOLARI_ACADEMY</span></div><div id="fr"></div></div>`;
const b=await chromium.launch({args:['--no-sandbox']});const pg=await b.newPage({viewport:{width:1080,height:1920}});
await pg.setContent(html);await pg.waitForTimeout(1200);
await pg.screenshot({path:`${d}/capa.jpg`,type:'jpeg',quality:92});await b.close();console.log(d,'capa ok');})();
