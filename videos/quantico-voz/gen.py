# Camada gráfica do Reel (HyperFrames): marca Obolari, títulos, legenda palavra a palavra e gráficos.
import json, re, html
from scenes import S
T = 159.9
W = [w for s in json.load(open('words-seg.json')) for w in s['words']]
fix = {107:'Com',108:'pouca',113:'Com',204:'Com',144:'micro-ondas',346:'Shor',366:'qubit',382:'qubits.',415:'10%',416:None,446:None}
words = []
for i,w in enumerate(W):
    t = fix.get(i, w['w'].strip())
    if t is None: continue
    words.append({'w':t,'s':w['s'],'i':i})
KEY = {1,2,4,24,29,32,41,52,53,59,60,68,69,87,98,106,112,118,127,130,137,144,163,164,176,196,201,205,210,211,215,231,244,249,256,263,273,278,290,299,301,312,323,330,340,341,343,346,363,367,368,380,389,401,410,415,426,427,435,441,447,456,464}
RED = {4,130,215,273,299,301,367,368,410,415}
groups=[]; cur=[]
for w in words:
    cur.append(w)
    if len(cur)==3 or re.search(r'[,.?!:]$', w['w']): groups.append(cur); cur=[]
if cur: groups.append(cur)
caps=[]; js=[]
for gi,g in enumerate(groups):
    a = g[0]['s']; b = groups[gi+1][0]['s'] if gi+1<len(groups) else T-0.2
    sp = ''
    for j,w in enumerate(g):
        cls = 'w' + (' r' if w['i'] in RED else (' k' if w['i'] in KEY else ''))
        sp += f'<span class="{cls}" id="c{gi}_{j}">{html.escape(w["w"])}</span> '
        js.append(f'tl.fromTo("#c{gi}_{j}",{{opacity:0.25,y:8}},{{opacity:1,y:0,duration:0.12}},{w["s"]:.2f});')
    caps.append(f'<div class="clip cap" data-start="{a:.2f}" data-duration="{b-a:.2f}">{sp}</div>')

# títulos do topo: (inicio, html). Cada um dura até o próximo.
H = [
 (0.0,'<div class="s">a computação quântica vai</div><div class="m"><span class="r">destruir</span> a internet?</div>'),
 (3.72,'<div class="s">Agência de Segurança Nacional (EUA)</div><div class="m">“troquem o <span>cadeado</span>”</div>'),
 (9.0,'<div class="m">do seu <span>banco</span><br>e do <span>bitcoin</span></div>'),
 (12.1,'<div class="s">parte do susto:</div><div class="m">uma descoberta de <span>IA</span></div>'),
 (16.34,'<div class="s">a outra parte:</div><div class="m">o computador <span>quântico</span></div>'),
 (18.68,'<div class="m">então vamos<br><span>abrir um</span></div>'),
 (20.02,'<div class="m">esse <span>lustre dourado</span><br>é o computador</div>'),
 (22.32,'<div class="s">na verdade, é uma</div><div class="m"><span>geladeira gigante</span></div>'),
 (24.86,'<div class="m">cada andar,<br><span>mais frio</span></div>'),
 (28.70,'<div class="s">lá embaixo, o chip:</div><div class="m">mais frio que o <span>espaço</span></div>'),
 (32.20,'<div class="s">no chip ficam os</div><div class="b">qubits</div>'),
 (34.12,'<div class="m">circuito de metal<br><span>minúsculo</span></div>'),
 (36.92,'<div class="m">pouca energia = <span>0</span><br>mais energia = <span>1</span></div>'),
 (40.76,'<div class="m">calor =<br><span>vibração</span></div>'),
 (44.16,'<div class="m">vibração <span class="r">bagunça</span><br>o qubit</div>'),
 (46.24,'<div class="m">não tem<br><span>teclado</span></div>'),
 (48.18,'<div class="s">quem manda são</div><div class="m">pulsos de <span>micro-ondas</span></div>'),
 (51.96,'<div class="m">como uma<br><span>moeda girando</span></div>'),
 (56.34,'<div class="m">nem cara,<br>nem coroa</div>'),
 (61.10,'<div class="m">duas moedas<br><span>que combinam</span></div>'),
 (68.40,'<div class="s">cada qubit a mais</div><div class="m"><span>dobra</span> as combinações</div>'),
 (71.00,'<div class="s">com 300 qubits:</div><div class="m">um número de <span>91 dígitos</span></div>'),
 (73.92,'<div class="m"><span class="r">mas tem<br>um problema</span></div>'),
 (74.94,'<div class="s">pra ler a resposta,</div><div class="m">a moeda <span>para</span><br>num lado sorteado</div>'),
 (79.96,'<div class="m">não testa tudo<br><span class="r">ao mesmo tempo</span></div>'),
 (82.16,'<div class="s">o truque é a</div><div class="m"><span>interferência</span></div>'),
 (84.18,'<div class="m">sabe o fone com<br><span>cancelamento de ruído?</span></div>'),
 (85.90,'<div class="m">uma onda<br><span>contrária</span></div>'),
 (88.50,'<div class="m">e as duas<br><span>se apagam</span></div>'),
 (89.80,'<div class="s">o programa quântico</div><div class="m">faz isso com as <span>respostas</span></div>'),
 (92.30,'<div class="m"><span class="r">erradas</span> somem,<br>a <span>certa</span> cresce</div>'),
 (95.14,'<div class="m">a moeda cai<br><span>na certa</span></div>'),
 (96.82,'<div class="s">agora,</div><div class="b">o cadeado</div>'),
 (98.22,'<div class="m">fácil de fazer,<br><span class="r">difícil de desfazer</span></div>'),
 (101.86,'<div class="m">multiplicar<br>é <span>fácil</span></div>'),
 (103.84,'<div class="s">mas com um resultado de</div><div class="m"><span>617 dígitos</span>…</div>'),
 (108.68,'<div class="s">achar os dois de volta levaria</div><div class="m">uma <span class="r">eternidade</span></div>'),
 (111.42,'<div class="s">esse é o</div><div class="b">RSA</div>'),
 (113.08,'<div class="s">o bitcoin usa</div><div class="m"><span>curvas elípticas</span></div>'),
 (117.12,'<div class="s">em 1994,</div><div class="m"><span>Peter Shor</span> mostrou</div>'),
 (121.36,'<div class="m">o quântico <span>desfaz</span><br>as duas</div>'),
 (123.98,'<div class="m">então por que<br><span>ninguém abriu?</span></div>'),
 (125.42,'<div class="m">qubit<br><span class="r">erra muito</span></div>'),
 (127.20,'<div class="s">pra abrir o RSA</div><div class="m">menos de <span>1 milhão</span> de qubits</div>'),
 (132.00,'<div class="s">e o chip do Google</div><div class="m">tem <span>105</span></div>'),
 (134.22,'<div class="m">vai destruir a<br>nossa segurança?</div>'),
 (137.70,'<div class="b">um dia pode</div>'),
 (138.74,'<div class="s">nesta semana, a IA virou um</div><div class="m"><span class="r">segundo perigo</span></div>'),
 (141.64,'<div class="s">e o bitcoin caiu</div><div class="m"><span class="r">10%</span> num dia</div>'),
 (143.96,'<div class="m">o remédio<br>é o <span>mesmo</span></div>'),
 (146.24,'<div class="m"><span>cadeados novos</span><br>à prova de quântico</div>'),
 (149.62,'<div class="b">já existem</div>'),
 (150.62,'<div class="m">e a internet<br><span>tem pressa</span></div>'),
 (152.54,'<div class="s">manda pra quem tem</div><div class="m"><span>bitcoin</span></div>'),
 (156.32,'<div class="m">comenta: quer saber<br>o que a <span>IA</span> achou?</div>'),
]
heads=''
for k,(a,h) in enumerate(H):
    b = H[k+1][0] if k+1<len(H) else T
    heads += f'<div id="h{k}" class="clip hd" data-start="{a:.2f}" data-duration="{b-a:.2f}">{h}</div>\n'
    js.append(f'tl.fromTo("#h{k}",{{y:30,opacity:0}},{{y:0,opacity:1,duration:0.3,ease:"power3.out"}},{a:.2f});')
# flash curto em cada troca de cena
for a,*_ in S[1:]:
    js.append(f'tl.fromTo("#flash",{{opacity:0.28}},{{opacity:0,duration:0.18}},{a:.2f});')

# elementos gráficos no painel: (id, inicio, duracao, html, animacao_js)
G = []
def g(i,a,d,h,anim=''): G.append((i,a,d,h,anim))
g('badge1',4.2,4.8,'<div class="badge"><b>NSA</b> · comunicado de 2 dez 2026</div>')
g('st0',13.0,3.2,'<div class="stamp o"><span>AINDA NÃO DIVULGADA</span></div>')
g('temp',25.2,3.4,'<div class="big blue"><span id="tempn">20</span> °C</div>',
  'tl.to("#tempn",{innerText:-273,duration:2.4,snap:{innerText:1},ease:"power2.in"},25.3);')
g('x180',29.0,3.1,'<div class="big"><span id="n180">0</span>×</div><div class="sub">mais frio que o espaço</div>',
  'tl.to("#n180",{innerText:180,duration:1.4,snap:{innerText:1},ease:"power2.out"},29.2);')
g('bits',37.0,3.7,'<div class="bits"><div class="bit" id="b0">0</div><div class="bit on" id="b1">1</div></div>',
  'tl.fromTo("#b0",{scale:0},{scale:1,duration:0.3,ease:"back.out(2)"},37.1);tl.fromTo("#b1",{scale:0},{scale:1,duration:0.3,ease:"back.out(2)"},39.0);')
g('stx',46.6,1.5,'<div class="stamp"><span>✕ SEM TECLADO</span></div>')
g('sup',59.2,1.9,'<div class="label"><span>SUPERPOSIÇÃO</span></div>')
g('ema',66.7,1.7,'<div class="label"><span>EMARANHAMENTO</span></div>')
g('dbl',68.6,2.4,'<div class="big"><span id="dbn">2</span></div><div class="sub">combinações</div>',
  'tl.to("#dbn",{innerText:1024,duration:2.2,snap:{innerText:1},ease:"expo.in"},68.7);')
g('d91',71.4,2.5,'<div class="digits">2037035976334486086268445688409378161051468393665936250636140449354381299763336706183397376</div><div class="big">91 <small>dígitos</small></div>')
g('esp',73.95,0.95,'<div class="stamp"><span>ESPERA</span></div>')
g('nao',80.3,1.8,'<div class="stamp"><span>✕ NÃO TESTA TUDO</span></div>')
g('itf',82.4,1.7,'<div class="label"><span>INTERFERÊNCIA</span></div>')
g('wav',86.0,3.7,'<svg class="waves" viewBox="0 0 900 360"><path id="wa" d="" stroke="#CBEF4B" stroke-width="8" fill="none"/><path id="wb" d="" stroke="#E53935" stroke-width="8" fill="none"/><path id="wc" d="" stroke="#FFFFFF" stroke-width="6" fill="none"/></svg>',
  'const wobj={p:0,amp:1};function wd(ph,a,y){let s="";for(let x=0;x<=900;x+=10){s+=(x?"L":"M")+x+" "+(y+a*Math.sin(x/45+ph)).toFixed(1)}return s}'
  'function wr(){document.getElementById("wa").setAttribute("d",wd(wobj.p,60*wobj.amp+0.01,90));document.getElementById("wb").setAttribute("d",wd(wobj.p+Math.PI,60*wobj.amp+0.01,180));document.getElementById("wc").setAttribute("d",wd(wobj.p,60*(1-wobj.amp),290))}'
  'tl.to(wobj,{p:12,duration:3.7,ease:"none",onUpdate:wr},86.0);tl.fromTo(wobj,{amp:1},{amp:0,duration:1.0,onUpdate:wr},88.5);wr();')
g('ans',92.5,2.6,'<div class="ans"><div class="row x">resposta errada</div><div class="row x">resposta errada</div><div class="row ok">resposta certa</div></div>',
  'tl.to("#ans .x",{opacity:0.12,scale:0.9,duration:0.5,stagger:0.15},93.0);tl.fromTo("#ans .ok",{scale:1},{scale:1.15,duration:0.5,ease:"back.out(2)"},93.6);')
g('chk',95.4,1.4,'<div class="check">✓</div>')
g('eq',102.0,1.8,'<div class="eq">61 × 53 = <span>3.233</span></div>')
g('d617',104.2,4.4,'<div class="big"><span id="n617">0</span> <small>dígitos</small></div>',
  'tl.to("#n617",{innerText:617,duration:2.0,snap:{innerText:1},ease:"power2.out"},104.3);')
g('rsa',111.6,1.4,'<div class="label"><span>🔒 RSA</span></div>')
g('y94',117.4,3.9,'<div class="badge"><b>1994</b> · algoritmo de Shor · arXiv quant-ph/9508027</div>')
g('bars',127.6,6.5,'<div class="bars"><div class="row"><div class="lab">precisa</div><div class="bar" id="br1" style="width:600px;background:#E53935"></div><div class="v">~1.000.000</div></div><div class="row"><div class="lab">Google</div><div class="bar" id="br2" style="width:6px;background:#CBEF4B"></div><div class="v">105</div></div><div class="n">estimativa: Craig Gidney (Google), 2025 · ilustrativo</div></div>',
  'tl.fromTo("#br1",{scaleX:0},{scaleX:1,duration:0.9,ease:"power2.out"},127.9);tl.fromTo("#br2",{scaleX:0},{scaleX:1,duration:0.4},132.1);')
g('dia',137.75,1.0,'<div class="stamp o"><span>UM DIA</span></div>')
g('m10',141.9,2.0,'<div class="big red">−10%</div>')
g('pq',146.6,3.0,'<div class="label sm"><span>CRIPTOGRAFIA<br>PÓS-QUÂNTICA</span></div>')
g('chk2',149.7,0.9,'<div class="check">✓</div>')
g('cta',156.5,T-156.5,'<div class="cta"><span>Comenta aqui 👇</span></div><div class="handle">@obolari_academy</div>',
  'tl.to("#cta .cta span",{scale:1.06,duration:0.45,yoyo:true,repeat:5,ease:"sine.inOut"},157.0);')
gr=''
for i,a,d,h,anim in G:
    gr += f'<div id="{i}" class="clip gfx" data-start="{a:.2f}" data-duration="{d:.2f}">{h}</div>\n'
    js.append(f'tl.fromTo("#{i}",{{opacity:0,scale:0.85}},{{opacity:1,scale:1,duration:0.28,ease:"back.out(2)"}},{a:.2f});')
    if anim: js.append(anim)

CSS = '''
@font-face{font-family:"Bric";src:url("assets/fonts/Bric.ttf")}
@font-face{font-family:"Inter";src:url("assets/fonts/Inter.ttf")}
@font-face{font-family:"Mono";src:url("assets/fonts/Mono.ttf")}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#0E0E0E}
#root{position:relative;width:1080px;height:1920px;font-family:"Bric",sans-serif;color:#fff;overflow:hidden}
#bg{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:1}
#frame{position:absolute;inset:26px;z-index:9;border:4px solid #CBEF4B;border-radius:34px;box-shadow:0 0 0 40px #0E0E0E}
#tag{position:absolute;z-index:9;top:80px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:16px;font-family:"Mono";font-weight:700;font-size:26px;letter-spacing:7px}
#tag .d{width:18px;height:18px;border-radius:50%;background:#CBEF4B;box-shadow:0 0 14px #CBEF4B}#tag .c{color:#CBEF4B}
.hd{position:absolute;z-index:6;left:50px;right:50px;top:140px;height:280px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;font-variation-settings:"wght" 800}
.hd .s{font-family:"Inter";font-weight:600;font-size:40px;color:#F2EFE6;margin-bottom:6px}
.hd .m{font-weight:800;font-size:76px;line-height:1.02;letter-spacing:-2px}
.hd .b{font-weight:800;font-size:140px;line-height:.95;letter-spacing:-4px;color:#CBEF4B;text-shadow:0 0 40px rgba(203,239,75,.35)}
.hd span{color:#CBEF4B}.hd .r{color:#E53935}
.cap{position:absolute;z-index:6;left:60px;right:60px;top:1560px;text-align:center;font-family:"Inter";font-weight:800;font-size:58px;line-height:1.12;letter-spacing:-1px;text-shadow:0 4px 18px rgba(0,0,0,.85)}
.cap .k{color:#CBEF4B}.cap .r{color:#E53935}
#flash{position:absolute;inset:0;z-index:8;background:#fff;opacity:0}
#foot{position:absolute;z-index:9;top:1800px;left:0;right:0;text-align:center;font-family:"Mono";font-weight:600;font-size:20px;letter-spacing:3px;color:rgba(255,255,255,.7)}
.gfx{position:absolute;z-index:5;left:0;right:0;top:420px;height:1100px;display:flex;flex-direction:column;align-items:center;justify-content:center}
.badge{position:absolute;bottom:60px;background:rgba(14,14,14,.88);border:3px solid #CBEF4B;font-family:"Inter";font-weight:700;font-size:34px;padding:14px 26px;border-radius:16px}.badge b{color:#CBEF4B}
.stamp span{display:inline-block;border:9px solid #E53935;color:#E53935;background:rgba(14,14,14,.85);font-weight:800;font-size:92px;letter-spacing:2px;padding:8px 34px;border-radius:18px;transform:rotate(-6deg)}
.stamp.o span{border-color:#FF8A3D;color:#FF8A3D;font-size:72px}
.label.sm span{font-size:50px;line-height:1.2;text-align:center}
.label span{white-space:nowrap;display:inline-block;background:#CBEF4B;color:#141414;font-family:"Mono";font-weight:800;font-size:58px;letter-spacing:6px;padding:16px 34px;border:4px solid #141414;border-radius:14px;box-shadow:10px 10px 0 #141414,0 0 50px rgba(203,239,75,.5)}
.big{font-weight:800;font-size:210px;letter-spacing:-6px;color:#CBEF4B;text-shadow:0 6px 40px rgba(0,0,0,.9);line-height:1}
.big small{font-size:80px;letter-spacing:-1px}.big.blue{color:#3D7BFF}.big.red{color:#E53935}
.sub{font-family:"Inter";font-weight:700;font-size:44px;background:rgba(14,14,14,.8);padding:8px 22px;border-radius:12px}
.bits{display:flex;gap:80px}.bit{width:260px;height:260px;border-radius:40px;border:6px solid #F2EFE6;background:rgba(14,14,14,.85);font-family:"Mono";font-weight:800;font-size:170px;display:flex;align-items:center;justify-content:center}
.bit.on{background:#CBEF4B;color:#141414;border-color:#141414;box-shadow:12px 12px 0 #141414,0 0 60px rgba(203,239,75,.6)}
.digits{width:900px;font-family:"Mono";font-weight:700;font-size:44px;line-height:1.3;word-break:break-all;text-align:center;color:#F2EFE6;background:rgba(14,14,14,.82);padding:24px;border-radius:20px;margin-bottom:24px}
.waves{width:900px;height:360px;background:rgba(14,14,14,.82);border-radius:24px}
.ans{display:flex;flex-direction:column;gap:22px}.ans .row{font-family:"Inter";font-weight:800;font-size:56px;padding:18px 40px;border-radius:16px;background:rgba(14,14,14,.88);border:4px solid #E53935;color:#E53935;text-align:center}
.ans .ok{border-color:#141414;background:#CBEF4B;color:#141414;box-shadow:10px 10px 0 #141414}
.check{width:300px;height:300px;border-radius:50%;background:#CBEF4B;color:#141414;font-size:220px;font-weight:800;display:flex;align-items:center;justify-content:center;border:6px solid #141414;box-shadow:14px 14px 0 #141414}
.eq{font-family:"Mono";font-weight:800;font-size:110px;background:rgba(14,14,14,.85);padding:20px 40px;border-radius:24px}.eq span{color:#CBEF4B}
.bars{width:960px;background:rgba(14,14,14,.88);border-radius:24px;padding:30px 34px}.bars .row{display:flex;align-items:center;gap:18px;margin:16px 0;font-weight:800;font-size:40px}
.bars .lab{width:180px}.bars .bar{height:56px;border-radius:10px;transform-origin:0 50%}.bars .v{font-family:"Mono";font-size:38px}
.bars .n{font-family:"Inter";font-weight:600;font-size:24px;color:rgba(255,255,255,.65);margin-top:12px;text-align:center}
.cta span{display:inline-block;background:#CBEF4B;color:#141414;font-weight:800;font-size:78px;padding:20px 52px;border-radius:60px;border:4px solid #141414;box-shadow:0 0 50px rgba(203,239,75,.6)}
.handle{margin-top:36px;background:#141414;color:#CBEF4B;font-family:"Mono";font-weight:800;font-size:46px;letter-spacing:3px;padding:14px 34px;border-radius:40px}
'''
OUT = f'''<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script><style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{T}" data-width="1080" data-height="1920">
<video id="bg" class="clip" data-start="0" data-duration="{T}" src="assets/bg.mp4" muted></video>
<audio id="mix" class="clip" data-start="0" data-duration="{T}" src="assets/mix.wav"></audio>
{heads}{gr}{chr(10).join(caps)}
<div id="flash" class="clip" data-start="0" data-duration="{T}"></div>
<div id="frame" class="clip" data-start="0" data-duration="{T}"></div>
<div id="tag" class="clip" data-start="0" data-duration="{T}"><span class="d"></span>OBOLARI ACADEMY<span class="c">· TECNOLOGIA</span></div>
<div id="foot" class="clip" data-start="0" data-duration="{T}">@OBOLARI_ACADEMY · CONTEÚDO EDUCATIVO</div>
</div><script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
tl.set("#flash",{{opacity:0}},0);
{chr(10).join(js)}
window.__timelines["main"]=tl;tl.seek(0);
</script></body></html>'''
open('hf/index.html','w').write(OUT)
print(len(groups),'grupos de legenda,',len(H),'títulos,',len(G),'gráficos')
