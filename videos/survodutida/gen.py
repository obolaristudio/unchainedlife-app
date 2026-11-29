import json,sys; sys.path.insert(0,'.')
from common import *
d='surv'; T=86.0
W=words(d,{'reta':'','survo':'','GLP':'','sema':'','13':''},{'retatrutida':'retatrutida','peptídio':'peptídeo','sincronais.':'SYNCHRONIZE.','injou':'enjoo','13%':'13%'})
for w in W:
    if w['w']=='13%': pass
KEY={'retatrutida','prima','survodutida','laboratório','alemã','dinamarquesa','mestra','duas','glp-1','semaglutida','comeu','glucagon','fígado','estoque','guardada','2026','synchronize','obesidade','13%','placebo','5%','espera','nature','medicine','caiu','enjoo','fda','2027','anvisa'}
S=json.load(open(f'{d}/scenes.json')); starts=[s[0] for s in S]
body=hd('h0',0,7.0,'<div class="m">A <span>prima</span> da<br>retatrutida 🧬</div>')
body+=ov('o0',5.4,7.0,'<span class="pill" style="font-size:64px">SURVO<b>DUTIDA</b></span>')
body+=hd('h1',7.0,16.7,'<div class="m">Criada em<br><span>laboratório</span> 🧪</div>')
body+=ov('o1',9.0,16.7,'<div class="chips"><span class="chip" id="o1a">🇩🇪 empresa alemã</span><span class="chip" id="o1b">🇩🇰 + empresa dinamarquesa</span><span class="pill" id="o1c">🗝️ uma chave mestra para <b>2 fechaduras</b></span></div>',top=1040)
body+=hd('h2',16.7,25.2,'<div class="m">Fechadura 1:<br><span>GLP-1</span> 🔒</div>')
body+=ov('o2',19.4,25.2,'<div class="chips"><span class="pill" id="o2a">o mesmo caminho da <b>semaglutida</b></span><span class="pill" id="o2b">🧠 avisa o cérebro: <b>você já comeu</b></span></div>',top=1080)
body+=hd('h3',25.2,37.4,'<div class="m">Fechadura 2:<br><span>glucagon</span> 🔒</div>')
body+=ov('o3',28.3,37.4,'<div class="chips"><span class="pill" id="o3a">📦 o gerente do estoque do <b>fígado</b></span><span class="pill" id="o3b">⚡ manda usar a <b>energia guardada</b></span><span class="pill v" id="o3c">estudada também para <b>gordura no fígado</b></span></div>',top=1040)
body+=hd('h4',37.4,52.4,'<div class="m">Os estudos<br><span>SYNCHRONIZE</span> 📊</div><div class="s">2026 · adultos com obesidade · 1 ano e meio</div>')
body+=ov('o4',42.1,52.4,'<div class="bars"><div class="bar"><div class="n" style="color:#CBEF4B">~<span id="n1">13</span>%</div><div class="f" id="f1" style="background:#CBEF4B;height:390px"></div><div class="l">survodutida</div></div><div class="bar"><div class="n" id="n2w" style="color:#F2EFE6">~5%</div><div class="f" id="f2" style="background:#9E9E9E;height:150px"></div><div class="l">placebo</div></div></div><div style="margin-top:14px"><span class="pill" style="font-size:32px">perda média de peso</span></div>',top=860)
body+=hd('h5',53.8,64.3,'<div class="m">E o <span>fígado</span>? 🔬</div>')
body+=ov('o5',55.3,64.3,'<div class="chips"><span class="pill" id="o5a">📰 estudo na <b>Nature Medicine</b></span><span class="pill" id="o5b">a gordura do fígado <b>também caiu</b> 📉</span><span class="pill v" id="o5c">efeito mais comum: <b>enjoo</b> e estômago</span></div>',top=1040)
body+=hd('h6',64.3,76.9,'<div class="m">Status pelo<br><span>mundo</span> 🌎</div>')
body+=ov('o6',65.4,76.9,'<div class="chips"><span class="chip" id="o6a">🌍 ainda em estudo no mundo todo</span><span class="chip" id="o6b">🇺🇸 FDA: pedido previsto para 2027</span><span class="chip" id="o6c">🇧🇷 Anvisa: sem registro</span></div>',top=1040)
body+=hd('h7',76.9,T,'<div class="m">Qual peptídeo eu<br>explico no <span>próximo</span>? 💬</div>')
body+=ov('o8',77.0,82.3,'<span class="pill" style="font-size:36px">⚠️ Conteúdo educativo.<br>Não é recomendação médica nem sugestão de uso.</span>')
body+=f'<div id="cta" class="clip" data-start="82.3" data-duration="{round(T-82.3,2)}"><span>Comenta aqui 👇</span></div><div id="handle" class="clip" data-start="76.9" data-duration="{round(T-76.9,2)}"><span>@obolari_academy</span></div>'
A='tl.fromTo("#flash",{opacity:0.6},{opacity:0,duration:0.25},0);tl.fromTo("#h0 .m",{scale:1.6,opacity:0},{scale:1,opacity:1,duration:0.3,ease:"power4.out"},0);\n'
for h,t in [('#h1',7.0),('#h2',16.7),('#h3',25.2),('#h4',37.4),('#h5',53.8),('#h6',64.3),('#h7',76.9)]: A+=head(h,t)
for s,t in [('#o1c',13.2),('#o2a',19.4),('#o2b',21.6),('#o3a',28.3),('#o3b',30.2),('#o3c',33.1),('#o5a',55.3),('#o5b',57.6),('#o5c',59.8),('#o8',77.0)]: A+=slide(s,t)
for s,t in [('#o1a',9.0),('#o1b',10.6),('#o6a',65.4),('#o6b',67.6),('#o6c',74.3)]: A+=drop(s,t)
A+='tl.fromTo("#o0 .pill",{scale:3,opacity:0,rotation:-8},{scale:1,opacity:1,rotation:0,duration:0.35,ease:"power4.out"},5.45);\n'
A+=popin('#o4 .bars',42.1)
A+='tl.fromTo("#f1",{height:0},{height:390,duration:1.6,ease:"power2.out"},46.6);tl.fromTo("#n1",{innerText:0},{innerText:13,duration:1.6,snap:{innerText:1},ease:"power2.out"},46.6);\n'
A+='tl.fromTo("#f2",{height:0},{height:150,duration:0.8,ease:"power2.out"},50.0);tl.fromTo("#n2w",{opacity:0},{opacity:1,duration:0.2},50.0);\n'
A+=popin('#cta span',82.3)+'tl.to("#cta span",{scale:1.06,duration:0.4,yoyo:true,repeat:3,ease:"sine.inOut"},82.8);\n'+popin('#handle span',77.0)
build(d,T,'SURVODUTIDA',W,KEY,body,A,starts,punch=(5.5,17.7,48.2,72.9),stamp_t=(52.4,53.8))
json.dump(W,open(f'{d}/capwords.json','w'),ensure_ascii=False)
