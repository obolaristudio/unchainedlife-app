import json
T=89.8; SERIE="PEPTÍDEOS · APELINA"
REP={'peptídio':'peptídeo','Incerna,':'Inserm,','contrae,':'contrai,','Obolária':'Obolari'}
_W=json.load(open('apelina/vwords.json'))
FIX={}
for i,w in enumerate(_W):
    if w['w']=='um' and i>0 and _W[i-1]['w']=='procuraram': FIX[i]='no'
KEY={'treina','músculo','peptídeo','exercício','velhice','apelina','colar','1998','japão','fechadura','chave','apj','boi','2018','nature','medicine','idade','cai','treinar','ganhos','fortes','mitocôndrias','regenerar','tratamento','fda','anvisa','estudo','fabrica','movimento','obolari','próximo?'}
def hd(id,a,b,inner): return f'<div id="{id}" class="clip hd" data-start="{a}" data-duration="{round(b-a,2)}">{inner}</div>'
def ov(id,a,b,inner,top=1200): return f'<div id="{id}" class="clip ov" data-start="{a}" data-duration="{round(b-a,2)}" style="top:{top}px">{inner}</div>'
BODY='\n'.join([
hd('h0',0,9.35,'<div class="m">O <span>hormônio</span><br>do exercício 🏋️</div><div class="s">e a perda de músculo na velhice</div>'),
hd('h1',9.35,14.9,'<div class="m"><span>Apelina</span></div><div class="s">uma corrente curtinha de aminoácidos 📿</div>'),
hd('h2',14.9,26.1,'<div class="m">Japão, <span>1998</span> 🇯🇵</div><div class="s">uma fechadura sem chave: o receptor APJ</div>'),
'<div id="ic1" class="clip icon" data-start="19.7" data-duration="6.4" style="top:840px">🔒❓</div>',
hd('h3',26.1,31.9,'<div class="m">A chave estava no<br><span>estômago do boi</span> 🐄</div>'),
'<div id="st1" class="clip stamp" data-start="28.42" data-duration="2.5"><span>ACHARAM<br>A CHAVE 🔑</span></div>',
hd('h4',31.9,40.5,'<div class="m">França, <span>2018</span> 🇫🇷</div><div class="s">Inserm · revista Nature Medicine</div>'),
ov('o0',31.94,35.4,'<div class="big"><span id="ny" style="color:#CBEF4B">1998</span></div><div style="font-size:44px">+20 anos de pesquisa</div>',980),
hd('h5',40.5,47.75,'<div class="m">Músculo contrai →<br><span>apelina</span> 💪</div>'),
ov('o1',43.88,47.75,'<span class="pill o">📉 com a idade, a produção <b>cai</b></span>'),
hd('h6',47.75,53.1,'<div class="m">Idosos que<br>começaram a <span>treinar</span></div>'),
ov('o2',50.88,53.1,'<span class="pill">📈 a apelina subiu com os <b>ganhos</b></span>'),
hd('h7',53.1,63.75,'<div class="m">E nos camundongos<br><span>velhos</span>? 🐭</div>'),
ov('o3',56.26,63.75,'<div class="chips"><span class="pill" id="o3a">💪 ficaram <b>mais fortes</b></span><span class="pill v" id="o3b">⚡ mais <b>mitocôndrias</b></span><span class="pill c" id="o3c">🔄 músculo se <b>regenera melhor</b></span></div>',1030),
hd('h8',63.75,75.3,'<div class="m">E a <span>regulação</span>? 🌎</div>'),
ov('o4',63.8,75.3,'<div class="chips"><span class="pill o" id="o4a">👥 em pessoas: <b>ainda não testada</b> como tratamento</span><span class="pill" id="o4b">🇺🇸 FDA · 🇧🇷 Anvisa: <b>área em estudo</b></span></div>',1060),
'<div id="st2" class="clip stamp v" data-start="75.32" data-duration="2.3"><span>SEU CORPO<br>JÁ FABRICA</span></div>',
hd('h9',75.3,85.9,'<div class="m">O gatilho:<br><span>músculo em movimento</span></div>'),
hd('h10',85.9,T,'<div class="m">Qual peptídeo eu<br>explico <span>no próximo</span>?</div>'),
f'<div id="cta" class="clip" data-start="88.0" data-duration="{round(T-88.0,2)}"><span>Comenta aqui 💬</span></div>',
])
HS=[('#h1',9.35),('#h2',14.9),('#h3',26.1),('#h4',31.9),('#h5',40.5),('#h6',47.75),('#h7',53.1),('#h8',63.75),('#h9',77.6),('#h10',85.9)]
SL=[('#o1',43.88),('#o2',50.88),('#o3a',56.26),('#o3b',58.84),('#o3c',61.96),('#o4a',64.0),('#o4b',69.56)]
PUNCH=[0.44,10.04,15.98,33.3,56.8,79.5]
NOFLASH=()
JS='''tl.fromTo("#flash",{opacity:0.6},{opacity:0,duration:0.25},0);
tl.fromTo("#h0 .m",{scale:1.5,opacity:0},{scale:1,opacity:1,duration:0.3,ease:"power4.out"},0.0);
tl.fromTo("#h0 .s",{opacity:0},{opacity:1,duration:0.3},6.0);
tl.fromTo("#h1 .m span",{scale:2.4,opacity:0},{scale:1,opacity:1,duration:0.35,ease:"back.out(2)"},10.04);
tl.fromTo("#ic1",{y:-700,rotation:-30},{y:0,rotation:0,duration:0.55,ease:"bounce.out"},19.7);
tl.to("#ic1",{rotation:8,duration:0.12,yoyo:true,repeat:5},23.6);
tl.fromTo("#bg",{filter:"brightness(1)"},{filter:"brightness(0.45)",duration:0.1},28.42);
tl.to("#bg",{filter:"brightness(1)",duration:0.3},30.8);
tl.fromTo("#flash",{opacity:0.8},{opacity:0,duration:0.3},28.42);
tl.fromTo("#st1 span",{scale:3,opacity:0,rotation:-14},{scale:1,opacity:1,rotation:-4,duration:0.25,ease:"power3.in"},28.45);
tl.fromTo("#o0",{opacity:0},{opacity:1,duration:0.2},31.94);
tl.fromTo("#ny",{textContent:1998},{textContent:2018,duration:1.4,ease:"power2.out",snap:{textContent:1}},32.2);
tl.fromTo("#flash",{opacity:0.7},{opacity:0,duration:0.3},75.32);
tl.fromTo("#st2 span",{scale:3,opacity:0},{scale:1,opacity:1,rotation:-4,duration:0.25,ease:"power3.in"},75.35);
tl.fromTo("#h10 .m span",{scale:2.4},{scale:1,duration:0.35,ease:"back.out(2)"},87.9);
tl.fromTo("#cta span",{scale:0.6,opacity:0},{scale:1,opacity:1,duration:0.4,ease:"back.out(2.2)"},88.0);'''
IMPACTS=[28.42,75.32]
