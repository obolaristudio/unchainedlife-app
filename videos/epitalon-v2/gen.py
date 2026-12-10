import json,re,html
W=json.load(open('vwords.json')); T=104.9
rep={'rejuvenece,':'rejuvenesce,','diante':'anti-aging','-aiding,':None,'-aiding.':None}
words=[]
for i,w in enumerate(W):
    t=w['w']
    if t in ('-aiding,','-aiding.'):
        words[-1]['w']+=t[-1]; continue
    t=rep.get(t,t)
    words.append({'w':t,'s':w['s']})
groups=[];cur=[]
for w in words:
    cur.append(w)
    if len(cur)==3 or re.search(r'[,.?!:]$',w['w']): groups.append(cur);cur=[]
if cur: groups.append(cur)
KEY={'40','4','Epitalon.','Epitalon','tetrapeptídeo','80','Khavinson.','Khavinson?','Khavinson','gerontologista','bioreguladores.','Cartalax,','Cardiogen,','Vesugen,','duas','telomerase.','telomerase','telômeros,','telômeros','pontinhas','cromossomos.','encurtam','envelhecem.','melatonina','pineal,','circadiano.','sono','bagunçado,','Rússia','Rússia.','não','farmácias','peptídeos'}
caps=[];js=[]
for gi,g in enumerate(groups):
    a=g[0]['s']; b=groups[gi+1][0]['s'] if gi+1<len(groups) else T-0.05
    spans=''.join(f'<span class="{"k" if w["w"] in KEY else ""}" id="c{gi}_{j}">{html.escape(w["w"])}</span> ' for j,w in enumerate(g))
    caps.append(f'<div id="cg{gi}" class="clip cap" data-start="{a:.2f}" data-duration="{b-a:.2f}">{spans}</div>')
    for j,w in enumerate(g): js.append(f'tl.fromTo("#c{gi}_{j}",{{opacity:0.25,y:8}},{{opacity:1,y:0,duration:0.12}},{w["s"]:.2f});')
def hd(id,a,b,inner): return f'<div id="{id}" class="clip hd" data-start="{a}" data-duration="{round(b-a,2)}">{inner}</div>'
def holo(id,a,b,inner): return f'<div id="{id}" class="clip holo" data-start="{a}" data-duration="{round(b-a,2)}"><div class="hin">{inner}</div><div class="scan"></div><i class="cn a"></i><i class="cn b"></i><i class="cn c"></i><i class="cn d"></i></div>'
CHROMO='<path d="M60 20 C110 90 110 150 60 220"/><path d="M160 20 C110 90 110 150 160 220"/><path d="M85 120 L135 120"/>'
BRL=[('01',2.2,4.4),('02',9.2,11.7),('03',16.0,18.6),('04',44.6,46.9),('05',51.3,53.9),('06',62.2,65.2),('07',69.0,72.0),('08',73.6,76.6),('09',94.0,96.6)]
BR='\n'.join(f'<div id="br{n}" class="clip br" data-start="{a}" data-duration="{round(b-a,2)}"><img src="assets/img/{n}.jpg"/><div class="g"></div></div>' for n,a,b in BRL)
H=f'''<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script><style>
@font-face{{font-family:"Bric";src:url("assets/fonts/B800.woff2");font-weight:800}}
@font-face{{font-family:"Bric";src:url("assets/fonts/B700.woff2");font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:#0E0E0E}}
#root{{position:relative;width:1080px;height:1920px;font-family:"Bric",sans-serif;color:#fff;overflow:hidden;background:#0E0E0E}}
#cam{{position:absolute;left:0;top:250px;width:1080px;height:1920px;z-index:1;transform-origin:50% 26%}} #bg{{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}}
.br{{position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:5;overflow:hidden;background:#0E0E0E}} .br img{{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}} .br .g{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,14,14,.95) 0,rgba(14,14,14,0) 420px,rgba(14,14,14,0) 1380px,rgba(0,0,0,.85) 1600px)}}
#tsh{{position:absolute;left:0;top:0;width:1080px;height:470px;z-index:3;background:linear-gradient(180deg,#0E0E0E 0,#0E0E0E 250px,rgba(14,14,14,0) 470px)}}
#bsh{{position:absolute;left:0;top:1480px;width:1080px;height:440px;z-index:3;background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.75) 90px)}}
#frame{{position:absolute;inset:26px;z-index:9;border:4px solid #CBEF4B;border-radius:34px;box-shadow:0 0 0 40px #0E0E0E}}
#tag{{position:absolute;z-index:9;top:74px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:16px;font-weight:700;font-size:26px;letter-spacing:8px}}
#tag .d{{width:18px;height:18px;border-radius:50%;background:#CBEF4B;box-shadow:0 0 14px #CBEF4B}}#tag .c{{color:#CBEF4B}}
.hd{{position:absolute;z-index:6;left:40px;right:40px;top:125px;height:230px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
.hd .s{{font-weight:700;font-size:38px;color:#F2EFE6;margin-top:8px}}
.hd .m{{font-weight:800;font-size:74px;line-height:1;letter-spacing:-2px}}
.hd .m span,.hd .s span{{color:#CBEF4B}}
.cap{{position:absolute;z-index:6;left:60px;right:60px;top:1575px;text-align:center;font-weight:800;font-size:60px;line-height:1.1;letter-spacing:-1px;text-shadow:0 4px 18px rgba(0,0,0,.8)}}
.cap .k{{color:#CBEF4B}}
.holo{{position:absolute;z-index:5;left:110px;width:860px;top:1205px;height:340px;border:2px solid rgba(95,246,255,.75);border-radius:22px;background:radial-gradient(ellipse at 50% 100%,rgba(95,246,255,.28),rgba(0,16,26,.88) 70%);box-shadow:0 0 40px rgba(95,246,255,.45),inset 0 0 50px rgba(95,246,255,.25);overflow:hidden}}
.hin{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#F0FEFF;text-shadow:0 0 10px #5FF6FF,0 0 24px rgba(95,246,255,.5);padding:0 36px;text-align:center}}
.scan{{position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(95,246,255,.05) 0 2px,rgba(0,0,0,0) 2px 6px);pointer-events:none}}
.cn{{position:absolute;width:30px;height:30px;border-color:#5FF6FF;border-style:solid}} .cn.a{{left:12px;top:12px;border-width:4px 0 0 4px}} .cn.b{{right:12px;top:12px;border-width:4px 4px 0 0}} .cn.c{{left:12px;bottom:12px;border-width:0 0 4px 4px}} .cn.d{{right:12px;bottom:12px;border-width:0 4px 4px 0}}
.holo svg{{overflow:visible}} .holo svg path{{fill:none;stroke:#5FF6FF;stroke-width:8;stroke-linecap:round;filter:drop-shadow(0 0 6px #5FF6FF)}}
.hl{{font-weight:800;font-size:44px;letter-spacing:4px}} .hs{{font-weight:800;font-size:30px;letter-spacing:2px}}
.ring{{position:absolute;border:3px dashed rgba(95,246,255,.7);border-radius:50%}}
.card{{display:inline-flex;align-items:center;gap:12px;font-weight:800;font-size:38px;padding:12px 22px;border:3px solid #5FF6FF;border-radius:16px;background:rgba(0,30,40,.7);margin:8px}}
.card.no{{border-color:#FF5A5A;color:#FFD0D0;text-shadow:0 0 12px #FF5A5A}}
.card.ok{{border-color:#CBEF4B;color:#F4FFD0;text-shadow:0 0 12px #CBEF4B}}
.bead{{display:inline-flex;align-items:center;justify-content:center;width:150px;height:150px;border-radius:50%;border:4px solid #5FF6FF;background:rgba(0,30,40,.7);font-weight:800;font-size:44px;margin:0 10px;box-shadow:0 0 24px rgba(95,246,255,.6)}}
.bead{{flex-direction:column}} .bead small{{display:block;font-size:17px;letter-spacing:0;font-weight:700;margin-top:2px}}
.cap2{{position:absolute;width:44px;height:26px;border-radius:8px;background:#CBEF4B;box-shadow:0 0 18px #CBEF4B}}
.clk{{display:inline-flex;flex-direction:column;align-items:center;margin:0 18px;font-weight:800}}
.clk b{{font-size:72px}} .clk span{{font-size:30px;letter-spacing:2px}}
.stamp{{position:absolute;z-index:7;left:0;right:0;text-align:center}} .stamp span{{display:inline-block;border:7px solid #E53935;color:#fff;background:rgba(14,14,14,.92);font-weight:800;font-size:50px;padding:10px 28px;border-radius:20px;transform:rotate(-4deg)}} .stamp b{{color:#E53935}}
#flash{{position:absolute;inset:0;z-index:8;background:#BFFBFF;opacity:0}}
#cta{{position:absolute;z-index:6;left:0;right:0;top:1290px;text-align:center}}
#cta span{{display:inline-block;background:#CBEF4B;color:#141414;font-weight:800;font-size:66px;padding:18px 44px;border-radius:60px;box-shadow:0 0 50px rgba(203,239,75,.6)}}
#foot{{position:absolute;z-index:9;top:1800px;left:0;right:0;text-align:center;font-weight:700;font-size:20px;letter-spacing:2px;color:rgba(255,255,255,.75)}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{T}" data-width="1080" data-height="1920">
<div id="cam"><video id="bg" class="clip" data-start="0" data-duration="{T}" src="assets/bg.mp4" muted></video></div>
<div id="tsh" class="clip" data-start="0" data-duration="{T}"></div><div id="bsh" class="clip" data-start="0" data-duration="{T}"></div>
{hd('h0',0,6.88,'<div class="m"><span>40 anos</span> de pesquisa</div><div class="s">contra o envelhecimento 🧬</div>')}
{hd('h1',6.88,15.5,'<div class="m"><span>EPITALON</span></div><div class="s">um tetrapeptídeo · 4 aminoácidos</div>')}
{hd('h2',15.5,28.36,'<div class="m">Vladimir <span>Khavinson</span></div><div class="s">gerontologista russo · anos 80</div>')}
{hd('h3',28.36,37.04,'<div class="m">A família dos<br><span>biorreguladores</span></div>')}
{hd('h4',37.04,42.72,'<div class="m">O que ele <span>faz?</span></div><div class="s">2 funções estudadas</div>')}
{hd('h5',42.72,53.96,'<div class="m"><span>Telômeros</span> 🧬</div><div class="s">as pontinhas dos cromossomos</div>')}
{hd('h6',53.96,66.14,'<div class="m">O que se <span>diz</span></div><div class="s">e o que a ciência mostra até agora</div>')}
{hd('h7',66.14,73.58,'<div class="m">Função 2: <span>melatonina</span> 🌙</div><div class="s">glândula pineal · relógio biológico</div>')}
{hd('h8',73.58,85.22,'<div class="m">Sono <span>bagunçado?</span> 😵‍💫</div>')}
{hd('h9',85.22,92.88,'<div class="m">Onde ele <span>está hoje</span></div>')}
{hd('h10',92.88,100.76,'<div class="m">E o <span>futuro?</span></div>')}
{hd('h11',100.76,T,'<div class="m">Quer mais sobre<br><span>peptídeos?</span></div>')}
{holo('H0',0.3,5.2,'<div class="ring" id="r0" style="left:250px;top:-40px;width:360px;height:360px"></div><div class="hl" style="font-size:120px"><span id="n40">0</span></div><div class="hs" id="t0">ANOS DE PESQUISA</div>')}
{holo('H0b',5.2,8.4,'<div><span class="bead" id="b0">1</span><span class="bead" id="b1">2</span><span class="bead" id="b2">3</span><span class="bead" id="b3">4</span></div><div class="hs" style="margin-top:16px">AMINOÁCIDOS</div>')}
{holo('H1',8.4,15.5,'<div><span class="bead" id="g0">GLU<small>glutamato</small></span><span class="bead" id="g1">ASP<small>aspartato</small></span><span class="bead" id="g2">ALA<small>alanina</small></span><span class="bead" id="g3">GLY<small>glicina</small></span></div><div class="hs" id="t1" style="margin-top:18px">TETRA = 4 · PEPTÍDEO = cadeia de aminoácidos</div>')}
{holo('H2',15.5,28.36,'<div class="ring" id="r2" style="left:240px;top:-50px;width:380px;height:380px"></div><div class="hl" style="font-size:90px" id="y80">1980s</div><div class="hs" id="p1" style="margin-top:12px">🇷🇺 GERONTOLOGISTA · estuda o envelhecimento</div><div class="hs" id="p2" style="margin-top:10px">FOCO: PEPTÍDEOS BIORREGULADORES</div>')}
{holo('H3',28.36,37.04,'<div><span class="card" id="k1">CARTALAX</span><span class="card" id="k2">CARDIOGEN</span></div><div><span class="card" id="k3">VESUGEN</span><span class="card ok" id="k4">EPITALON</span></div><div class="hs" id="k5" style="margin-top:8px">MESMO CRIADOR</div>')}
{holo('H4',37.04,42.72,'<div><span class="card ok" id="f1">1 · TELOMERASE</span></div><div><span class="card" id="f2">2 · ???</span></div>')}
{holo('H5',42.72,53.96,f'<div style="display:flex;align-items:center;gap:60px"><div style="position:relative;width:220px;height:240px"><svg id="chr" width="220" height="240" viewBox="0 0 220 240">{CHROMO}</svg><i class="cap2" id="cp0" style="left:38px;top:-6px"></i><i class="cap2" id="cp1" style="left:138px;top:-6px"></i><i class="cap2" id="cp2" style="left:38px;top:220px"></i><i class="cap2" id="cp3" style="left:138px;top:220px"></i></div><div style="text-align:left"><div class="hs" id="tl1">🟩 TELÔMERO = PONTINHA</div><div class="hs" id="tl2" style="margin-top:14px">⏳ ENCURTA COM A IDADE</div><div class="hs" id="tl3" style="margin-top:14px">🧫 A CÉLULA PARA DE SE DIVIDIR</div></div></div>')}
{holo('H6',53.96,66.14,'<div><span class="card ok" id="e1">🧪 CÉLULAS E ANIMAIS: SINAIS</span></div><div><span class="card no" id="e2">👤 HUMANOS: POUCOS ESTUDOS</span></div><div class="hs" id="e3" style="margin-top:10px">uso clínico só na Rússia e vizinhos</div>')}
{holo('H7',66.14,73.58,'<div class="ring" id="r7" style="left:280px;top:20px;width:300px;height:300px"></div><div class="hl" style="font-size:110px" id="moon">🌙</div><div class="hs" id="m1" style="margin-top:6px">MELATONINA · CICLO CIRCADIANO</div>')}
{holo('H8',73.58,85.22,'<div><span class="clk" id="c1"><b>🕚</b><span>23H</span></span><span class="clk" id="c2"><b>🕑</b><span>2H</span></span><span class="clk" id="c3"><b>🕧</b><span>0H30</span></span></div><div class="hs" id="c4" style="margin-top:16px">CADA DIA UM HORÁRIO</div>')}
{holo('H9',85.22,92.88,'<div><span class="card no" id="a1" style="font-size:32px">🌎 VÁRIOS PAÍSES: NÃO APROVADO</span></div><div><span class="card" id="a2">🇷🇺 RÚSSIA: EM USO HÁ ANOS</span></div>')}
{holo('H10',92.88,100.76,'<div class="hl" style="font-size:52px" id="fu1">🔬 PESQUISA EM ANDAMENTO</div><div class="hs" id="fu2" style="margin-top:16px">faltam estudos grandes em humanos</div>')}
{BR}
<div id="st1" class="clip stamp" data-start="55.2" data-duration="3.6" style="top:1080px"><span>DADOS <b>INICIAIS</b> · LABORATÓRIO</span></div>
<div id="st2" class="clip stamp" data-start="82.1" data-duration="3.0" style="top:1080px"><span>NÃO É <b>PROMESSA</b> DE RESULTADO</span></div>
<div id="cta" class="clip" data-start="100.76" data-duration="{round(T-100.76,2)}"><span>Segue + comenta 👇</span></div>
{chr(10).join(caps)}
<div id="flash" class="clip" data-start="0" data-duration="{T}"></div>
<div id="frame" class="clip" data-start="0" data-duration="{T}"></div>
<div id="tag" class="clip" data-start="0" data-duration="{T}"><span class="d"></span>OBOLARI ACADEMY<span class="c">· PEPTÍDEOS</span></div>
<div id="foot" class="clip" data-start="0" data-duration="{T}">@OBOLARI_ACADEMY · CONTEÚDO EDUCATIVO · NÃO É RECOMENDAÇÃO MÉDICA</div>
</div><script>
const tl=gsap.timeline({{paused:true}});
tl.set("#flash",{{opacity:0}},0);
'''
HS=[('#h0',0.0),('#h1',6.88),('#h2',15.5),('#h3',28.36),('#h4',37.04),('#h5',42.72),('#h6',53.96),('#h7',66.14),('#h8',73.58),('#h9',85.22),('#h10',92.88),('#h11',100.76)]
for h,t in HS: H+=f'tl.fromTo("{h} .m",{{y:30,opacity:0,scale:1.15}},{{y:0,opacity:1,scale:1,duration:0.3,ease:"power3.out"}},{t});\n'
HO=[('#H0',0.3),('#H0b',5.2),('#H1',8.4),('#H2',15.5),('#H3',28.36),('#H4',37.04),('#H5',42.72),('#H6',53.96),('#H7',66.14),('#H8',73.58),('#H9',85.22),('#H10',92.88)]
for h,t in HO:
    H+=f'tl.fromTo("{h} .hin",{{opacity:0,scaleY:0.04}},{{opacity:1,scaleY:1,duration:0.28,ease:"expo.out"}},{t});\n'
    H+=f'tl.fromTo("{h} .hin",{{opacity:0.35}},{{opacity:1,duration:0.05,repeat:4,yoyo:true,immediateRender:false}},{t+0.3});\n'
    H+=f'tl.fromTo("{h} .scan",{{y:-20}},{{y:20,duration:1.2,repeat:3,yoyo:true,ease:"none"}},{t});\n'
    H+=f'tl.fromTo("#flash",{{opacity:0.2}},{{opacity:0,duration:0.18,immediateRender:false}},{t});\n'
for r,t,d in [('#r0',0.3,4.9),('#r2',15.5,12.8),('#r7',66.14,7.4)]:
    H+=f'tl.fromTo("{r}",{{rotation:0}},{{rotation:200,duration:{d},ease:"none"}},{t});\n'
def pop(sel,t,dx=0): return f'tl.fromTo("{sel}",{{opacity:0,scale:0.3{",x:"+str(dx) if dx else ""}}},{{opacity:1,scale:1{",x:0" if dx else ""},duration:0.3,ease:"back.out(2.2)"}},{t});\n'
def fade(sel,t): return f'tl.fromTo("{sel}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.3}},{t});\n'
H+='tl.fromTo("#n40",{textContent:0},{textContent:40,duration:0.9,ease:"power2.out",snap:{textContent:1}},1.2);\n'
H+='tl.fromTo("#H0 .hl",{scale:1},{scale:1.2,duration:0.18,yoyo:true,repeat:1},2.1);\n'+fade('#t0',2.3)
for i in range(4): H+=pop(f'#b{i}',5.32+i*0.12)
for i,t in enumerate([11.86,12.86,13.72,14.5]): H+=pop(f'#g{i}',t)
H+=fade('#t1',9.4)
H+=pop('#y80',16.6)+fade('#p1',20.5)+fade('#p2',26.8)
H+=pop('#k1',31.1,-120)+pop('#k2',31.88,120)+pop('#k3',32.74,-120)+pop('#k4',34.0,120)+fade('#k5',34.96)
H+=pop('#f1',41.4,-150)+pop('#f2',41.9,150)
H+='tl.fromTo("#chr path",{strokeDasharray:400,strokeDashoffset:400},{strokeDashoffset:0,duration:1.0,stagger:0.1},43.0);\n'
H+=''.join(pop(f'#cp{i}',47.0+i*0.08) for i in range(4))
H+=fade('#tl1',47.0)+fade('#tl2',49.06)+fade('#tl3',50.6)
H+='tl.to(["#cp0","#cp1","#cp2","#cp3"],{scaleY:0.25,scaleX:0.5,opacity:0.6,duration:0.8,ease:"power2.in"},49.6);\n'
H+=pop('#e1',55.22,-150)+pop('#e2',57.2,150)+fade('#e3',59.8)
H+='tl.fromTo("#e2",{x:0},{x:-12,duration:0.05,yoyo:true,repeat:5,immediateRender:false},57.6);\n'
H+='tl.fromTo("#flash",{opacity:0.35},{opacity:0,duration:0.25,immediateRender:false},55.2);\ntl.fromTo("#st1 span",{scale:3,opacity:0},{scale:1,opacity:1,duration:0.25,ease:"power3.in"},55.22);\n'
H+=pop('#moon',66.9)+fade('#m1',67.5)
H+=pop('#c1',76.8)+pop('#c2',77.3)+pop('#c3',77.8)+fade('#c4',79.12)
H+='tl.fromTo(["#c1","#c2","#c3"],{rotation:0},{rotation:8,duration:0.08,yoyo:true,repeat:7,immediateRender:false},79.4);\n'
H+='tl.fromTo("#flash",{opacity:0.35},{opacity:0,duration:0.25,immediateRender:false},82.1);\ntl.fromTo("#st2 span",{scale:3,opacity:0},{scale:1,opacity:1,duration:0.25,ease:"power3.in"},82.12);\n'
H+=pop('#a1',88.14,-150)+pop('#a2',89.9,150)
H+=pop('#fu1',93.2)+fade('#fu2',96.8)

# B-roll motion
for n,a,b in BRL:
    H+=f'tl.fromTo("#br{n} img",{{scale:1.3,opacity:0,filter:"blur(12px)"}},{{scale:1.12,opacity:1,filter:"blur(0px)",duration:0.28,ease:"power3.out"}},{a});\n'
    H+=f'tl.to("#br{n} img",{{scale:1.0,duration:{round(b-a-0.28,2)},ease:"none"}},{a+0.28});\n'
    H+=f'tl.fromTo("#flash",{{opacity:0.25}},{{opacity:0,duration:0.15,immediateRender:false}},{a});\n'
# camera: punch-in on sentence starts, zoom-out on section starts
sec=[t for _,t in HS]
starts=[words[0]['s']]+[words[i]['s'] for i in range(1,len(words)) if re.search(r'[.?!]$',words[i-1]['w'])]
lv=[1.0,1.14,1.06,1.2]
ev=sorted(set([(round(t,2),'s') for t in sec]+[(round(t,2),'p') for t in starts if all(abs(t-x)>0.4 for x in sec)]))
k=0
for i,(t,kind) in enumerate(ev):
    nxt=ev[i+1][0] if i+1<len(ev) else T
    if kind=='s':
        H+=f'tl.fromTo("#cam",{{scale:1.28}},{{scale:1.0,duration:0.5,ease:"power3.out",immediateRender:false}},{t});\n'
        H+=f'tl.to("#cam",{{scale:1.05,duration:{round(max(nxt-t-0.5,0.1),2)},ease:"none"}},{t+0.5});\n'; k=0
    else:
        k=(k+1)%len(lv); z=lv[k] if lv[k]>1 else 1.1
        H+=f'tl.set("#cam",{{scale:{z}}},{t});\n'
        H+=f'tl.to("#cam",{{scale:{round(z+0.04,2)},duration:{round(max(nxt-t,0.1),2)},ease:"none"}},{t});\n'
H+='tl.set("#cam",{scale:1.0},0);\n'
H+='''tl.fromTo("#cta span",{scale:0.6,opacity:0},{scale:1,opacity:1,duration:0.4,ease:"back.out(2.2)"},100.9);
tl.to("#cta span",{scale:1.06,duration:0.45,yoyo:true,repeat:3,ease:"sine.inOut"},101.4);
'''+'\n'.join(js)+'''
window.__timelines["main"]=tl;tl.seek(0);
</script></body></html>'''
open('hf/index.html','w').write(H);print('ok',len(groups))
