import json,sys; sys.path.insert(0,'.')
from common import *
d='setm'; T=89.6
W=words(d,{'10':' '},{'Sete':'set','mc4r.':'MC4R.','10 %':'10%'})
# merge "Sete" + "Melanotida"
W2=[]
for w in W:
    if W2 and W2[-1]['w']=='set': W2[-1]['w']='set'+w['w'].lower(); W2[-1]['e']=w['e']; continue
    W2.append(w)
W=W2
for w in W:
    if w['w']=='no' and abs(w['s']-5.06)<0.05: w['w']='num'
KEY={'fome','gene','saciedade','mc4r','fechadura','chave','raras','pomc','leptina','desliga','setmelanotida','oito','anel','caiu','10%','surpresa','bronzeado','escura','melanotan','fda','2020','europa','2021','anvisa','pequenos'}
S=json.load(open(f'{d}/scenes.json')); starts=[s[0] for s in S]
cols=['#CBEF4B','#F4C430','#4FC3F7','#B388FF','#FF8A65','#81C784','#F06292','#FFD54F']
import math
beads=''.join(f'<i id="bd{i}" style="background:{c};left:{212+200*math.cos(i*math.pi/4):.0f}px;top:{212+200*math.sin(i*math.pi/4):.0f}px"></i>' for i,c in enumerate(cols))
body=hd('h0',0,6.6,'<div class="m">Fome que<br><span>não desliga</span> 🍽️</div>')
body+=ov('o0',3.9,6.6,'<span class="pill">🧬 a causa: <b>um único gene</b></span>')
body+=hd('h1',6.6,20.4,'<div class="m">O interruptor<br>da <span>saciedade</span> 🧠</div>')
body+=ov('o1',10.2,20.4,'<div class="chips"><span class="pill" id="o1a">🔒 receptor <b>MC4R</b> = uma fechadura</span><span class="pill" id="o1b">🔑 chave certa → <b>“chega, estou satisfeito”</b></span></div>')
body+=hd('h2',20.4,31.5,'<div class="m">Quando a chave<br><span>nunca chega</span></div><div class="s">doenças genéticas raras</div>')
body+=ov('o2',22.5,31.5,'<div class="chips"><span class="chip" id="o2a">🧬 falta de POMC</span><span class="chip" id="o2b">🧬 falha no receptor de leptina</span><span class="pill v" id="o2c">🔓 fechadura vazia → <b>a fome não desliga</b></span></div>',top=1060)
body+=hd('h3',31.5,43.5,'<div class="m"><span>Setmelanotida</span></div><div class="s">peptídeo criado em laboratório 🧪</div>')
body+=ov('o3r',35.6,39.7,f'<div class="ring" id="ring">{beads}<b>8</b></div>',top=880)
body+=ov('o3',39.8,43.5,'<span class="pill">🔑 imita a chave que faltava e <b>liga o interruptor</b></span>')
body+=hd('h4',43.5,53.8,'<div class="m">O que os<br><span>estudos</span> mostraram 📊</div>')
body+=ov('o4a',45.2,48.2,'<span class="pill">😌 a fome <b>caiu</b></span>')
body+=ov('o4b',48.2,53.8,'<div class="big"><span id="cnt">8</span> em 10</div><span class="pill">com falta de POMC: <b>≥10% do peso</b> em ~1 ano</span>',top=1060)
body+=hd('h5',55.4,66.8,'<div class="m">A fechadura tem<br>uma <span>prima na pele</span> ☀️</div>')
body+=ov('o5',57.3,66.8,'<div class="chips"><span class="pill" id="o5a">☀️ a que controla o <b>bronzeado</b></span><span class="pill" id="o5b">muita gente notou a <b>pele mais escura</b></span><span class="pill v" id="o5c">👀 parente do <b>Melanotan</b></span></div>',top=1060)
body+=hd('h6',66.8,80.6,'<div class="m">Status pelo<br><span>mundo</span> 🌎</div>')
body+=ov('o6',67.0,77.1,'<div class="chips"><span class="chip" id="o6a">🇺🇸 FDA: aprovada em 2020 · doenças raras</span><span class="chip" id="o6b">🇪🇺 Europa: aprovada em 2021</span><span class="chip" id="o6c">🇧🇷 Anvisa: sem registro encontrado</span></div>',top=1040)
body+=ov('o7',77.1,80.6,'<span class="pill v">📏 estudos <b>pequenos</b>: as doenças são raras</span>')
body+=hd('h7',80.6,T,'<div class="m">Qual peptídeo eu<br>explico no <span>próximo</span>? 💬</div>')
body+=ov('o8',80.7,86.2,'<span class="pill" style="font-size:36px">⚠️ Conteúdo educativo.<br>Não é recomendação médica nem sugestão de uso.</span>')
body+=f'<div id="cta" class="clip" data-start="86.2" data-duration="{round(T-86.2,2)}"><span>Comenta aqui 👇</span></div><div id="handle" class="clip" data-start="80.6" data-duration="{round(T-80.6,2)}"><span>@obolari_academy</span></div>'
A='tl.fromTo("#flash",{opacity:0.6},{opacity:0,duration:0.25},0);tl.fromTo("#h0 .m",{scale:1.6,opacity:0},{scale:1,opacity:1,duration:0.3,ease:"power4.out"},0);\n'
for h,t in [('#h1',6.6),('#h2',20.4),('#h3',31.5),('#h4',43.5),('#h5',55.4),('#h6',66.8),('#h7',80.6)]: A+=head(h,t)
for s,t in [('#o0',3.9),('#o1a',10.2),('#o1b',15.2),('#o2c',27.6),('#o3',39.8),('#o4a',45.2),('#o5a',57.3),('#o5b',60.6),('#o5c',63.0),('#o7',77.1),('#o8',80.7)]: A+=slide(s,t)
for s,t in [('#o2a',22.6),('#o2b',24.5),('#o6a',67.0),('#o6b',72.0),('#o6c',74.5)]: A+=drop(s,t)
for i in range(8): A+=f'tl.fromTo("#bd{i}",{{y:-900,opacity:0}},{{y:0,opacity:1,duration:0.45,ease:"bounce.out"}},{35.7+i*0.18:.2f});\n'
A+='tl.fromTo("#ring",{rotation:0},{rotation:90,duration:3.5,ease:"none"},36.2);tl.fromTo("#ring b",{scale:0},{scale:1,duration:0.3,ease:"back.out(3)"},37.6);\n'
A+='tl.fromTo("#o4b .big",{scale:2.4,opacity:0},{scale:1,opacity:1,duration:0.3,ease:"power4.out"},48.2);\n'
A+=popin('#cta span',86.2)+'tl.to("#cta span",{scale:1.06,duration:0.4,yoyo:true,repeat:3,ease:"sine.inOut"},86.7);\n'+popin('#handle span',80.8)
build(d,T,'SETMELANOTIDA',W,KEY,body,A,starts,punch=(5.6,35.74,48.2,68.0),stamp_t=(53.8,55.4))
json.dump(W,open(f'{d}/capwords.json','w'),ensure_ascii=False)
