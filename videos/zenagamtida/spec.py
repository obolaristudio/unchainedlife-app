import json
T=90.6; SERIE="PEPTÍDEOS · ZENAGAMTIDA"
REP={'Wozenpik':'Ozempic','Amicretina,':'amicretina,','Zenagamtida.':'zenagamtida.','Zenagamtida':'zenagamtida','GLP1,':'GLP-1,',',6':'','%':'','enjou,':'enjoo,','ANVISA':'Anvisa','Obolária':'Obolari'}
_W=json.load(open('zenagamtida/vwords.json'))
FIX={}
KEY={'ozempic','sucessor','hormônios','zenagamtida','peptídeo','colar','glp-1','comi','amilina','pâncreas','chaves','lancet','36','24%','1%','14,6%','enjoo','3','estudo','fda','anvisa','obolari','próximo?','saciedade','injetável'}
def hd(id,a,b,inner): return f'<div id="{id}" class="clip hd" data-start="{a}" data-duration="{round(b-a,2)}">{inner}</div>'
def ov(id,a,b,inner,top=1200): return f'<div id="{id}" class="clip ov" data-start="{a}" data-duration="{round(b-a,2)}" style="top:{top}px">{inner}</div>'
BODY='\n'.join([
hd('h0',0,5.95,'<div class="m">O <span>sucessor</span><br>do Ozempic? 💉➡️❓</div><div class="s">2 hormônios numa molécula só</div>'.replace('💉➡️',''),),
hd('h1',5.95,12.3,'<div class="m">amicretina →<br><span>zenagamtida</span></div><div class="s">o nome oficial desde 2026</div>'),
hd('h2',12.3,17.05,'<div class="m">Um <span>peptídeo</span> 📿</div><div class="s">aminoácidos em fila, como contas de colar</div>'),
hd('h3',17.05,23.2,'<div class="m">GLP-1: <span>“já comi”</span></div><div class="s">o hormônio do intestino que o Ozempic imita</div>'),
hd('h4',23.2,36.3,'<div class="m">+ <span>amilina</span></div><div class="s">sai do pâncreas junto com a insulina</div>'),
'<div id="st1" class="clip stamp" data-start="31.1" data-duration="2.0"><span>2 CHAVES<br>EM 1 🔑🔑</span></div>',
ov('o1',33.1,36.3,'<div class="chips"><span class="pill" id="o1a">🔒 fechadura 1: <b>GLP-1</b></span><span class="pill v" id="o1b">🔒 fechadura 2: <b>amilina</b></span></div>',1080),
hd('h5',36.3,53.8,'<div class="m">The <span>Lancet</span>, 2025 📰</div><div class="s">injeção semanal · 36 semanas · estudo inicial</div>'),
ov('o2',39.8,46.8,'<span class="pill c">👥 adultos com <b>sobrepeso ou obesidade</b></span>'),
ov('o3',46.8,53.8,'<div class="big">-<span id="nz" style="color:#CBEF4B">0</span>%</div><div style="font-size:40px;margin-bottom:14px">perda média de peso · dose mais alta</div><span class="pill o" id="o3b">placebo: cerca de <b>-1%</b></span>',1010),
hd('h6',53.8,63.3,'<div class="m">2026: <span>diabetes tipo 2</span></div><div class="s">novo estudo, fase 2</div>'),
ov('o4',57.7,63.3,'<div class="chips"><span class="pill" id="o4a">🩸 açúcar no sangue <b>caiu</b></span><span class="pill v" id="o4b">⚖️ até <b>-14,6%</b> de peso</span></div>',1080),
hd('h7',63.3,67.9,'<div class="m">Mais comum:<br><span>enjoo</span> 🤢</div><div class="s">principalmente nas doses altas</div>'),
hd('h8',67.9,81.1,'<div class="m">E a <span>regulação</span>? 🌎</div>'),
ov('o5',69.1,81.1,'<div class="chips"><span class="pill" id="o5a">🧪 próxima etapa: <b>fase 3</b></span><span class="pill o" id="o5b">🇺🇸 FDA · 🇧🇷 Anvisa: <b>em estudo</b></span></div>',1080),
hd('h9',81.1,T,'<div class="m">Qual peptídeo eu<br>explico <span>no próximo</span>?</div>'),
f'<div id="cta" class="clip" data-start="88.6" data-duration="{round(T-88.6,2)}"><span>Comenta aqui 💬</span></div>',
])
HS=[('#h1',5.95),('#h2',12.3),('#h3',17.05),('#h4',23.2),('#h5',36.3),('#h6',53.8),('#h7',63.3),('#h8',67.9),('#h9',81.1)]
SL=[('#o1a',33.6),('#o1b',34.3),('#o2',39.8),('#o3b',51.7),('#o4a',58.4),('#o4b',60.2),('#o5a',69.2),('#o5b',75.8)]
PUNCH=[1.04,11.0,23.34,49.98,60.22,79.2]
NOFLASH=(31.1,)
JS='''tl.fromTo("#flash",{opacity:0.6},{opacity:0,duration:0.25},0);
tl.fromTo("#h0 .m",{scale:1.5,opacity:0},{scale:1,opacity:1,duration:0.3,ease:"power4.out"},0.0);
tl.fromTo("#h0 .s",{opacity:0},{opacity:1,duration:0.3},3.1);
tl.fromTo("#h1 .m span",{scale:2.2},{scale:1,duration:0.35,ease:"back.out(2)"},11.0);
tl.fromTo("#bg",{filter:"grayscale(0) brightness(1)"},{filter:"grayscale(1) brightness(0.5)",duration:0.12},31.1);
tl.to("#bg",{filter:"grayscale(0) brightness(1)",duration:0.3},33.0);
tl.fromTo("#flash",{opacity:0.8},{opacity:0,duration:0.3},31.1);
tl.fromTo("#st1 span",{scale:3,opacity:0,rotation:-14},{scale:1,opacity:1,rotation:-4,duration:0.25,ease:"power3.in"},31.15);
tl.fromTo("#bg",{x:0},{x:-26,duration:0.04,yoyo:true,repeat:5},31.4);
tl.fromTo("#o3",{opacity:0},{opacity:1,duration:0.2},46.8);
tl.fromTo("#nz",{textContent:0},{textContent:24,duration:2.4,ease:"power2.out",snap:{textContent:1}},47.5);
tl.fromTo("#o3 .big",{scale:1},{scale:1.15,duration:0.2,yoyo:true,repeat:1},49.98);
tl.fromTo("#h7 .m span",{scale:2.4},{scale:1,duration:0.35,ease:"back.out(2)"},65.1);
tl.fromTo("#h9 .m span",{scale:2.4},{scale:1,duration:0.35,ease:"back.out(2)"},88.6);
tl.fromTo("#cta span",{scale:0.6,opacity:0},{scale:1,opacity:1,duration:0.4,ease:"back.out(2.2)"},88.6);'''
IMPACTS=[31.1]
