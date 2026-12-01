T=89.74; SERIE="LINACLOTIDA"
REP={'Obolária':'Obolari','calma':'acalma','petídeo':'peptídeo','Espera,':'Espera…','vezes':'vezes,','pensaram,':'pensaram:','detalhe,':'detalhe:'}
JOIN={('lina','clotida,'):'linaclotida,',('lina','clotida'):'linaclotida',('e','cole.'):'E. coli.',('1','.600'):'1.600',('de','arreia.'):'diarreia.'}
KEY={'intestino','bactéria','férias','diarreia','viagem','coli','toxina','peptídeo','água','contrário','linaclotida','14','aminoácidos','campainha','líquido','andar','dor','sangue','1.600','placebo','banheiro','fda','2012','europa','anvisa','brasil','espera','veio','educativo','próximo','todas'}
PUNCH=[0.4,3.5,9.7,20.2,22.1,34.1,51.3,67.0,79.5]
EL=[
 (0,4.8,'<div class="s">Um remédio inspirado</div><div class="m">na bactéria que<br><span>estraga as férias</span> ✈️</div>','hd',None),
 (4.8,16.2,'<div class="m">Diarreia de<br><span>viagem</span> 🧳</div>','hd',None),
 (6.8,10.5,'<span class="pill">🦠 culpa de certas <b>E. coli</b></span>','pill',None),
 (10.5,16.2,'<span class="pill">💣 soltam uma <b>toxina</b> = peptídeo pequeno</span><br><span class="pill v">💧 intestino <b>joga água para dentro</b></span>','pill',1120),
 (16.2,21.2,'<div class="m">E se usarmos o<br><span>truque ao contrário</span>? 🔄</div>','hd',None),
 (21.2,29.3,'<div class="m"><span>Linaclotida</span></div><div class="s">desenhada a partir da toxina</div>','hd',None),
 (22.4,25.2,'<div class="beads">'+''.join(f'<i style="background:{c}">{n}</i>' for n,c in zip(range(1,15),['#E53935','#F4C430','#CBEF4B','#4FC3F7','#B388FF','#E53935','#F4C430']*2))+'</div><span class="pill" style="margin-top:12px"><b>14</b> aminoácidos</span>','drop',1080),
 (25.2,29.3,'<span class="pill">🦠 toxina + 🧬 <b>hormônios do intestino</b></span>','pill',None),
 (29.3,39.7,'<div class="m">Uma <span>campainha</span><br>no intestino 🔔</div>','hd',None),
 (33.3,36.0,'<span class="pill">🔔 a linaclotida <b>toca a campainha</b></span>','pill',None),
 (36.0,39.7,'<span class="pill">💧 parede solta líquido → <b>intestino anda</b></span>','pill',None),
 (39.7,43.7,'<span class="pill v">🧠 estudos: <b>acalma nervos</b> que sentem dor</span>','pill',None),
 (43.7,49.2,'<div class="m">Fica no<br><span>intestino</span> 🎯</div><div class="s">pouquíssimo chega ao sangue</div>','hd',None),
 (49.2,63.6,'<div class="m">O que os<br><span>estudos</span> mostraram 📊</div>','hd',None),
 (50.7,55.4,'<div class="big"><b id="np">0</b></div><span class="pill">pessoas · <b>2 estudos</b> · 2012</span>','pop',1080),
 (55.4,60.4,'<span class="pill">🚽 mais idas ao banheiro</span><br><span class="pill">😌 menos dor na barriga</span><br><span class="pill v">vs. <b>placebo</b></span>','pill',1080),
 (60.4,63.6,'<span class="pill">ajudou <b>parte</b> das pessoas, não todas</span>','pill',None),
 (63.6,75.7,'<div class="m">Status pelo <span>mundo</span> 🌎</div>','hd',None),
 (64.7,68.2,'<span class="pill">🇺🇸 FDA: aprovada em <b>2012</b></span>','pill',None),
 (68.2,72.9,'<span class="pill">🇪🇺 Europa: <b>2012</b>, intestino irritável com prisão de ventre</span>','pill',None),
 (72.9,75.7,'<span class="pill v">🇧🇷 Anvisa: <b>sem registro</b> encontrado</span>','pill',None),
 (75.7,77.8,'ESPERA…','stamp',None),
 (77.8,83.9,'<div class="s">efeito colateral mais comum</div><div class="m"><span>diarreia</span> 😅</div>','hd',None),
 (81.4,83.9,'<span class="pill">a toxina <b>nunca esquece</b> de onde veio 🦠</span>','pill',None),
 (83.9,89.3,'<div class="m">Conteúdo<br><span>educativo</span></div>','hd',None),
 (85.5,89.3,'<span class="pill">não é recomendação médica nem sugestão de uso</span>','pill',None),
 (89.3,93,'<div class="m">Qual o<br><span>próximo</span>? 💬</div>','hd',None),
 (89.3,93,'<span class="pill">comenta qual peptídeo eu explico 👇</span><br><span class="pill" style="background:#CBEF4B;color:#141414">@obolari_academy</span>','pop',1120),
]
COUNT=[('#np',50.9,1600,1.4)]
