T=89.08; SERIE="VASOPRESSINA"
REP={'vasoprecina.':'vasopressina.','vasoprecina,':'vasopressina,','vasoprecina':'vasopressina','desmoprecina,':'desmopressina,','desmoprecina':'desmopressina','bichiga':'bexiga','ossitocina,':'ocitocina,','Vinieu':'Vigneaud','Obolária':'Obolari','Espera,':'Espera…','gêmeas,':'gêmeas:'}
JOIN={('E','por'):'Por'}
KEY={'cerveja','banheiro','peptídeo','nove','vasopressina','colar','contas','cérebro','rins','chave','portas','água','xixi','álcool','freia','bexiga','espera','1953','ocitocina','abraço','nobel','1955','gêmeas','duas','desmopressina','fda','hospital','anvisa','brasil','complexo','história','educativo','próximo'}
PUNCH=[0.4,5.1,26.5,37.2,49.5,54.5,64.6,72.5]
EL=[
 (0,6.5,'<div class="s">Por que a cerveja 🍺</div><div class="m">te manda pro<br><span>banheiro</span>?</div>','hd',None),
 (3.6,6.5,'<span class="pill">culpa de um <b>peptídeo</b> de <b>9 peças</b> 🧩</span>','pill',None),
 (6.5,14.6,'<div class="m"><span>Vasopressina</span></div><div class="s">o hormônio que segura a água</div>','hd',None),
 (8.9,11.0,'<div class="beads">'+''.join(f'<i style="background:{c}">{n}</i>' for n,c in zip(range(1,10),['#E53935','#F4C430','#CBEF4B','#4FC3F7','#B388FF','#E53935','#F4C430','#CBEF4B','#4FC3F7']))+'</div>','drop',1150),
 (11.0,14.6,'<span class="pill">🧠 nasce no cérebro → 🩸 sangue → <b>rins</b></span>','pill',None),
 (14.6,25.8,'<div class="m">Nos rins, ela<br>é uma <span>chave</span> 🔑</div>','hd',None),
 (17.1,20.9,'<span class="pill">🚪 abre portinhas que <b>puxam a água de volta</b></span>','pill',None),
 (20.9,25.8,'<span class="pill">✅ com ela: <b>guarda água</b></span><br><span class="pill v">🚽 sem ela: <b>vai no xixi</b></span>','pill',1150),
 (25.8,37.2,'<div class="m">E a <span>cerveja</span>? 🍺</div>','hd',None),
 (27.1,33.3,'<span class="pill">🍺 álcool <b>freia</b> a vasopressina</span><br><span class="pill">🧪 estudos com voluntários desde os <b>anos 1950</b></span>','pill',1120),
 (33.3,37.2,'<span class="pill v">💧 rins soltam a água → <b>bexiga enche</b></span>','pill',None),
 (37.2,38.9,'ESPERA…','stamp',None),
 (38.9,52.1,'<div class="s">Prêmio Nobel 🏅</div><div class="m">a molécula feita<br><span>em laboratório</span></div>','hd',None),
 (39.0,43.3,'<div class="big"><b id="ny">0</b></div><span class="pill">monta a <b>ocitocina</b> em laboratório</span>','pop',1080),
 (46.9,52.1,'<span class="pill">depois, a <b>vasopressina</b> → Nobel de <b>1955</b></span>','pill',None),
 (52.1,55.6,'<div class="m">Quase <span>gêmeas</span> 👯</div><div class="s">só 2 das 9 contas mudam</div>','hd',None),
 (52.1,55.6,'<div class="beads">'+''.join(f'<i style="background:{c}">{n}</i>' for n,c in zip(['C','Y','I','Q','N','C','P','L','G'],['#CBEF4B','#CBEF4B','#E53935','#CBEF4B','#CBEF4B','#CBEF4B','#CBEF4B','#E53935','#CBEF4B']))+'</div><span class="pill" style="margin-top:14px">ocitocina × vasopressina: <b>2 trocas</b></span>','pill',1120),
 (55.6,62.4,'<div class="m">A versão<br><span>modificada</span> 🧪</div>','hd',None),
 (58.3,62.4,'<span class="pill"><b>desmopressina</b>: dura mais tempo no corpo ⏳</span>','pill',None),
 (62.4,75.9,'<div class="m">Status pelo <span>mundo</span> 🌎</div>','hd',None),
 (63.4,67.9,'<span class="pill">🇺🇸 FDA: vasopressina aprovada <b>para hospital</b></span>','pill',None),
 (67.9,72.4,'<span class="pill">🇺🇸 desmopressina: <b>diabetes insípido</b> (perde água demais)</span>','pill',None),
 (72.4,75.9,'<span class="pill">🇧🇷 Anvisa: desmopressina <b>tem registro</b></span>','pill',None),
 (75.9,82.6,'<div class="m">A ciência<br><span>continua</span> 🔬</div>','hd',None),
 (82.6,88.6,'<div class="m">Conteúdo<br><span>educativo</span></div>','hd',None),
 (84.0,88.6,'<span class="pill">não é recomendação médica nem sugestão de uso</span>','pill',None),
 (88.6,92,'<div class="m">Qual o<br><span>próximo</span>? 💬</div>','hd',None),
 (88.6,92,'<span class="pill">comenta qual peptídeo eu explico 👇</span><br><span class="pill" style="background:#CBEF4B;color:#141414">@obolari_academy</span>','pop',1120),
]
COUNT=[('#ny',39.0,1953,1.4)]
