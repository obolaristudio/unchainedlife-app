import json,re,html,difflib,bisect
OLD=json.load(open('old_words.json')); W=json.load(open('vwords.json'))
T=round(json.load(open('dur.json'))['d']-0.05,2)
# map times from the old (1.15x vertical) timeline to this one via matched words
norm=lambda x:re.sub(r'[^\w]','',x.lower())
sm=difflib.SequenceMatcher(None,[norm(w['w']) for w in OLD],[norm(w['w']) for w in W],autojunk=False)
A=[(0.0,0.0)]
for a,b,n in sm.get_matching_blocks():
    for k in range(n): A.append((OLD[a+k]['s'],W[b+k]['s']))
A.sort(); xs=[p[0] for p in A]
def M(t):
    i=bisect.bisect_right(xs,t)-1
    if i>=len(A)-1:
        x0,y0=A[-1]; return round(min(y0+(t-x0)*1.15,T-0.1),2)
    (x0,y0),(x1,y1)=A[i],A[i+1]
    return round(y0+(t-x0)*((y1-y0)/(x1-x0) if x1>x0 else 1),2)
words=[]
for w in W:
    t=w['w']
    if t in ('-aiding,','-aiding.','-aging,','-aging.','aiding,','aiding.','-ading,','-ading.') and words: words[-1]['w']='anti-aging'+t[-1]; continue
    t={'rejuvenece,':'rejuvenesce,','diante':'anti-aging','anti':'anti-aging','velecemos,':'envelhecemos,'}.get(t,t)
    words.append({'w':t,'s':w['s']})
groups=[];cur=[]
for w in words:
    cur.append(w)
    if len(cur)==4 or re.search(r'[,.?!:]$',w['w']): groups.append(cur);cur=[]
if cur: groups.append(cur)
KEY={'40','4','Epitalon.','Epitalon','tetrapeptídeo','80','Khavinson.','Khavinson?','Khavinson','gerontologista','bioreguladores.','Cartalax,','Cardiogen,','Vesugen,','duas','telomerase.','telomerase','telômeros,','telômeros','pontinhas','cromossomos.','encurtam','envelhecem.','melatonina','pineal,','circadiano.','sono','bagunçado,','Rússia','Rússia.','não','farmácias','peptídeos'}
caps=[];js=[]
for gi,g in enumerate(groups):
    a=g[0]['s']; b=groups[gi+1][0]['s'] if gi+1<len(groups) else T-0.05
    spans=''.join(f'<span class="{"k" if w["w"] in KEY else ""}" id="c{gi}_{j}">{html.escape(w["w"])}</span> ' for j,w in enumerate(g))
    caps.append(f'<div id="cg{gi}" class="clip cap" data-start="{a:.2f}" data-duration="{b-a:.2f}">{spans}</div>')
    for j,w in enumerate(g): js.append(f'tl.fromTo("#c{gi}_{j}",{{opacity:0.3,y:6}},{{opacity:1,y:0,duration:0.12}},{w["s"]:.2f});')
def hd(id,a,b,inner): a,b=M(a),M(b); return f'<div id="{id}" class="clip hd" data-start="{a}" data-duration="{round(b-a,2)}">{inner}</div>'
def holo(id,a,b,inner): a,b=M(a),M(b); return f'<div id="{id}" class="clip holo" data-start="{a}" data-duration="{round(b-a,2)}"><div class="hin">{inner}</div><div class="scan"></div><i class="cn a"></i><i class="cn b"></i><i class="cn c"></i><i class="cn d"></i></div>'
CHROMO='<path d="M60 20 C110 90 110 150 60 220"/><path d="M160 20 C110 90 110 150 160 220"/><path d="M85 120 L135 120"/>'
BRL=[('01',2.2,4.4),('02',9.2,11.7),('03',16.0,18.6),('04',44.6,46.9),('05',51.3,53.9),('06',62.2,65.2),('07',69.0,72.0),('08',73.6,76.6),('09',94.0,96.6)]
BRL=[(n,M(a),M(b)) for n,a,b in BRL]
BR='\n'.join(f'<div id="br{n}" class="clip br" data-start="{a}" data-duration="{round(b-a,2)}"><img class="bl" src="assets/img/{n}.jpg"/><div class="dim"></div><div class="cd"><img src="assets/img/{n}.jpg"/></div></div>' for n,a,b in BRL)
H=f'''<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1920, height=1080"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script><style>
@font-face{{font-family:"Bric";src:url("assets/fonts/B800.woff2");font-weight:800}}
@font-face{{font-family:"Bric";src:url("assets/fonts/B700.woff2");font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1920px;height:1080px;overflow:hidden;background:#0E0E0E}}
#root{{position:relative;width:1920px;height:1080px;font-family:"Bric",sans-serif;color:#fff;overflow:hidden;background:#0E0E0E}}
#cam{{position:absolute;left:0;top:0;width:1920px;height:1080px;z-index:1;transform-origin:50% 38%}} #bg{{position:absolute;left:0;top:0;width:1920px;height:1080px;object-fit:cover}}
#lsh{{position:absolute;left:0;top:0;width:900px;height:1080px;z-index:3;background:linear-gradient(90deg,rgba(14,14,14,.82) 0,rgba(14,14,14,.55) 420px,rgba(14,14,14,0) 820px)}}
#bsh{{position:absolute;left:0;top:780px;width:1920px;height:300px;z-index:3;background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.78) 140px)}}
#frame{{position:absolute;inset:16px;z-index:9;border:3px solid #CBEF4B;border-radius:26px;box-shadow:0 0 0 30px #0E0E0E}}
#tag{{position:absolute;z-index:9;top:46px;left:70px;display:flex;align-items:center;gap:12px;font-weight:700;font-size:22px;letter-spacing:6px}}
#tag .d{{width:14px;height:14px;border-radius:50%;background:#CBEF4B;box-shadow:0 0 12px #CBEF4B}}#tag .c{{color:#CBEF4B}}
.hd{{position:absolute;z-index:6;left:70px;width:640px;top:110px;height:260px;display:flex;flex-direction:column;justify-content:center;text-align:left}}
.hd .s{{font-weight:700;font-size:32px;color:#F2EFE6;margin-top:12px}}
.hd .m{{font-weight:800;font-size:66px;line-height:1.02;letter-spacing:-2px}}
.hd .m span,.hd .s span{{color:#CBEF4B}}
.cap{{position:absolute;z-index:6;left:260px;right:260px;top:905px;text-align:center;font-weight:800;font-size:52px;line-height:1.1;letter-spacing:-1px;text-shadow:0 4px 18px rgba(0,0,0,.85)}}
.cap .k{{color:#CBEF4B}}
.holo{{position:absolute;z-index:4;left:1200px;width:650px;top:250px;height:440px;border:2px solid rgba(95,246,255,.75);border-radius:22px;background:radial-gradient(ellipse at 50% 100%,rgba(95,246,255,.28),rgba(0,16,26,.9) 70%);box-shadow:0 0 40px rgba(95,246,255,.45),inset 0 0 50px rgba(95,246,255,.25);overflow:hidden}}
.hin{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#F0FEFF;text-shadow:0 0 10px #5FF6FF,0 0 24px rgba(95,246,255,.5);padding:0 30px;text-align:center}}
.scan{{position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(95,246,255,.05) 0 2px,rgba(0,0,0,0) 2px 6px);pointer-events:none}}
.cn{{position:absolute;width:28px;height:28px;border-color:#5FF6FF;border-style:solid}} .cn.a{{left:12px;top:12px;border-width:4px 0 0 4px}} .cn.b{{right:12px;top:12px;border-width:4px 4px 0 0}} .cn.c{{left:12px;bottom:12px;border-width:0 0 4px 4px}} .cn.d{{right:12px;bottom:12px;border-width:0 4px 4px 0}}
.holo svg{{overflow:visible}} .holo svg path{{fill:none;stroke:#5FF6FF;stroke-width:8;stroke-linecap:round;filter:drop-shadow(0 0 6px #5FF6FF)}}
.hl{{font-weight:800;font-size:42px;letter-spacing:4px}} .hs{{font-weight:800;font-size:26px;letter-spacing:1.5px}}
.ring{{position:absolute;border:3px dashed rgba(95,246,255,.7);border-radius:50%}}
.card{{display:inline-flex;align-items:center;gap:10px;font-weight:800;font-size:30px;padding:10px 18px;border:3px solid #5FF6FF;border-radius:14px;background:rgba(0,30,40,.7);margin:7px}}
.card.no{{border-color:#FF5A5A;color:#FFD0D0;text-shadow:0 0 12px #FF5A5A}}
.card.ok{{border-color:#CBEF4B;color:#F4FFD0;text-shadow:0 0 12px #CBEF4B}}
.bead{{display:inline-flex;flex-direction:column;align-items:center;justify-content:center;width:120px;height:120px;border-radius:50%;border:4px solid #5FF6FF;background:rgba(0,30,40,.7);font-weight:800;font-size:38px;margin:0 8px;box-shadow:0 0 24px rgba(95,246,255,.6)}}
.bead small{{display:block;font-size:15px;font-weight:700;margin-top:2px}}
.cap2{{position:absolute;width:44px;height:26px;border-radius:8px;background:#CBEF4B;box-shadow:0 0 18px #CBEF4B}}
.clk{{display:inline-flex;flex-direction:column;align-items:center;margin:0 16px;font-weight:800}}
.clk b{{font-size:66px}} .clk span{{font-size:28px;letter-spacing:2px}}
.stamp{{position:absolute;z-index:7;left:0;right:0;top:770px;text-align:center}} .stamp span{{display:inline-block;border:6px solid #E53935;color:#fff;background:rgba(14,14,14,.92);font-weight:800;font-size:44px;padding:8px 26px;border-radius:18px;transform:rotate(-3deg)}} .stamp b{{color:#E53935}}
.br{{position:absolute;inset:0;z-index:5;overflow:hidden;background:#0E0E0E}} .br .bl{{position:absolute;left:-40px;top:-40px;width:2000px;height:1160px;object-fit:cover;filter:blur(36px) brightness(.55)}}
.br .dim{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(14,14,14,.85),rgba(14,14,14,.2) 45%,rgba(14,14,14,.2) 70%,rgba(14,14,14,.6))}}
.br .cd{{position:absolute;left:1010px;top:70px;width:470px;height:842px;border-radius:24px;overflow:hidden;border:3px solid rgba(203,239,75,.85);box-shadow:0 30px 80px rgba(0,0,0,.6),0 0 40px rgba(203,239,75,.25)}} .br .cd img{{width:100%;height:100%;object-fit:cover}}
#flash{{position:absolute;inset:0;z-index:8;background:#BFFBFF;opacity:0}}
#cta{{position:absolute;z-index:6;left:1200px;width:650px;top:420px;text-align:center}}
#cta span{{display:inline-block;background:#CBEF4B;color:#141414;font-weight:800;font-size:44px;line-height:1.1;padding:20px 34px;border-radius:40px;box-shadow:0 0 50px rgba(203,239,75,.6)}}
#foot{{position:absolute;z-index:9;top:1022px;left:0;right:0;text-align:center;font-weight:700;font-size:17px;letter-spacing:2px;color:rgba(255,255,255,.7)}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{T}" data-width="1920" data-height="1080">
<div id="cam"><video id="bg" class="clip" data-start="0" data-duration="{T}" src="assets/bg.mp4" muted></video></div>
<div id="lsh" class="clip" data-start="0" data-duration="{T}"></div><div id="bsh" class="clip" data-start="0" data-duration="{T}"></div>
{hd('h0',0,6.88,'<div class="m"><span>40 anos</span><br>de pesquisa</div><div class="s">contra o envelhecimento 🧬</div>')}
{hd('h1',6.88,15.5,'<div class="m"><span>EPITALON</span></div><div class="s">um tetrapeptídeo · 4 aminoácidos</div>')}
{hd('h2',15.5,28.36,'<div class="m">Vladimir<br><span>Khavinson</span></div><div class="s">gerontologista russo · anos 80</div>')}
{hd('h3',28.36,37.04,'<div class="m">A família dos<br><span>biorreguladores</span></div>')}
{hd('h4',37.04,42.72,'<div class="m">O que ele<br><span>faz?</span></div><div class="s">2 funções estudadas</div>')}
{hd('h5',42.72,53.96,'<div class="m"><span>Telômeros</span> 🧬</div><div class="s">as pontinhas dos cromossomos</div>')}
{hd('h6',53.96,66.14,'<div class="m">O que se <span>diz</span></div><div class="s">e o que a ciência mostra até agora</div>')}
{hd('h7',66.14,73.58,'<div class="m">Função 2:<br><span>melatonina</span> 🌙</div><div class="s">glândula pineal · relógio biológico</div>')}
{hd('h8',73.58,85.22,'<div class="m">Sono<br><span>bagunçado?</span></div>')}
{hd('h9',85.22,92.88,'<div class="m">Onde ele<br><span>está hoje</span></div>')}
{hd('h10',92.88,100.76,'<div class="m">E o <span>futuro?</span></div>')}
{hd('h11',100.76,200,'<div class="m">Ficou com<br><span>dúvida?</span></div>')}
{holo('H0',0.3,5.2,'<div class="ring" id="r0" style="left:155px;top:40px;width:340px;height:340px"></div><div class="hl" style="font-size:120px"><span id="n40">0</span></div><div class="hs" id="t0">ANOS DE PESQUISA</div>')}
{holo('H0b',5.2,8.4,'<div><span class="bead" id="b0">1</span><span class="bead" id="b1">2</span><span class="bead" id="b2">3</span><span class="bead" id="b3">4</span></div><div class="hs" style="margin-top:16px">AMINOÁCIDOS</div>')}
{holo('H1',8.4,15.5,'<div><span class="bead" id="g0">GLU<small>glutamato</small></span><span class="bead" id="g1">ASP<small>aspartato</small></span><span class="bead" id="g2">ALA<small>alanina</small></span><span class="bead" id="g3">GLY<small>glicina</small></span></div><div class="hs" id="t1" style="margin-top:20px">TETRA = 4<br>PEPTÍDEO = cadeia de aminoácidos</div>')}
{holo('H2',15.5,28.36,'<div class="ring" id="r2" style="left:135px;top:20px;width:380px;height:380px"></div><div class="hl" style="font-size:90px" id="y80">1980s</div><div class="hs" id="p1" style="margin-top:12px">🇷🇺 GERONTOLOGISTA<br>estuda o envelhecimento</div><div class="hs" id="p2" style="margin-top:10px">FOCO: BIORREGULADORES</div>')}
{holo('H3',28.36,37.04,'<div><span class="card" id="k1">CARTALAX</span><span class="card" id="k2">CARDIOGEN</span></div><div><span class="card" id="k3">VESUGEN</span><span class="card ok" id="k4">EPITALON</span></div><div class="hs" id="k5" style="margin-top:8px">MESMO CRIADOR</div>')}
{holo('H4',37.04,42.72,'<div><span class="card ok" id="f1">1 · TELOMERASE</span></div><div><span class="card" id="f2">2 · ???</span></div>')}
{holo('H5',42.72,53.96,f'<div style="position:relative;width:220px;height:240px;transform:scale(.8)"><svg id="chr" width="220" height="240" viewBox="0 0 220 240">{CHROMO}</svg><i class="cap2" id="cp0" style="left:38px;top:-6px"></i><i class="cap2" id="cp1" style="left:138px;top:-6px"></i><i class="cap2" id="cp2" style="left:38px;top:220px"></i><i class="cap2" id="cp3" style="left:138px;top:220px"></i></div><div class="hs" id="tl1" style="margin-top:4px">🟩 TELÔMERO = PONTINHA</div><div class="hs" id="tl2" style="margin-top:10px">⏳ ENCURTA COM A IDADE</div><div class="hs" id="tl3" style="margin-top:10px">🧫 A CÉLULA PARA DE SE DIVIDIR</div>')}
{holo('H6',53.96,66.14,'<div><span class="card ok" id="e1">🧪 CÉLULAS E ANIMAIS: SINAIS</span></div><div><span class="card no" id="e2">👤 HUMANOS: POUCOS ESTUDOS</span></div><div class="hs" id="e3" style="margin-top:10px">uso clínico só na Rússia e vizinhos</div>')}
{holo('H7',66.14,73.58,'<div class="ring" id="r7" style="left:175px;top:50px;width:300px;height:300px"></div><div class="hl" style="font-size:110px" id="moon">🌙</div><div class="hs" id="m1" style="margin-top:6px">MELATONINA<br>CICLO CIRCADIANO</div>')}
{holo('H8',73.58,85.22,'<div><span class="clk" id="c1"><b>🕚</b><span>23H</span></span><span class="clk" id="c2"><b>🕑</b><span>2H</span></span><span class="clk" id="c3"><b>🕧</b><span>0H30</span></span></div><div class="hs" id="c4" style="margin-top:16px">CADA DIA UM HORÁRIO</div>')}
{holo('H9',85.22,92.88,'<div><span class="card no" id="a1" style="font-size:27px">🌎 VÁRIOS PAÍSES: NÃO APROVADO</span></div><div><span class="card" id="a2" style="font-size:27px">🇷🇺 RÚSSIA: EM USO HÁ ANOS</span></div>')}
{holo('H10',92.88,100.76,'<div class="hl" style="font-size:40px" id="fu1">🔬 PESQUISA<br>EM ANDAMENTO</div><div class="hs" id="fu2" style="margin-top:16px">faltam estudos grandes<br>em humanos</div>')}
{BR}
<div id="st1" class="clip stamp" data-start="{M(55.2)}" data-duration="3.6"><span>DADOS <b>INICIAIS</b> · LABORATÓRIO</span></div>
<div id="st2" class="clip stamp" data-start="{M(82.1)}" data-duration="3.0"><span>NÃO É <b>PROMESSA</b> DE RESULTADO</span></div>
<div id="cta" class="clip" data-start="{M(100.76)}" data-duration="{round(T-M(100.76),2)}"><span>Deixe sua dúvida<br>nos comentários 👇</span></div>
{chr(10).join(caps)}
<div id="flash" class="clip" data-start="0" data-duration="{T}"></div>
<div id="frame" class="clip" data-start="0" data-duration="{T}"></div>
<div id="tag" class="clip" data-start="0" data-duration="{T}"><span class="d"></span>OBOLARI ACADEMY<span class="c">· PEPTÍDEOS</span></div>
<div id="foot" class="clip" data-start="0" data-duration="{T}">OBOLARI ACADEMY · CONTEÚDO EDUCATIVO · NÃO É RECOMENDAÇÃO MÉDICA</div>
</div><script>
const tl=gsap.timeline({{paused:true}});
tl.set("#flash",{{opacity:0}},0);
'''
HS=[('#h0',0.0),('#h1',6.88),('#h2',15.5),('#h3',28.36),('#h4',37.04),('#h5',42.72),('#h6',53.96),('#h7',66.14),('#h8',73.58),('#h9',85.22),('#h10',92.88),('#h11',100.76)]
HS=[(h,M(t)) for h,t in HS]
for h,t in HS: H+=f'tl.fromTo("{h} .m",{{x:-40,opacity:0}},{{x:0,opacity:1,duration:0.35,ease:"power3.out"}},{t});\n'
HO=[('#H0',0.3),('#H0b',5.2),('#H1',8.4),('#H2',15.5),('#H3',28.36),('#H4',37.04),('#H5',42.72),('#H6',53.96),('#H7',66.14),('#H8',73.58),('#H9',85.22),('#H10',92.88)]
HO=[(h,M(t)) for h,t in HO]
for h,t in HO:
    H+=f'tl.fromTo("{h} .hin",{{opacity:0,scaleY:0.04}},{{opacity:1,scaleY:1,duration:0.28,ease:"expo.out"}},{t});\n'
    H+=f'tl.fromTo("{h} .hin",{{opacity:0.35}},{{opacity:1,duration:0.05,repeat:4,yoyo:true,immediateRender:false}},{round(t+0.3,2)});\n'
    H+=f'tl.fromTo("{h} .scan",{{y:-20}},{{y:20,duration:1.2,repeat:3,yoyo:true,ease:"none"}},{t});\n'
for r,a,b in [('#r0',0.3,5.2),('#r2',15.5,28.36),('#r7',66.14,73.58)]:
    H+=f'tl.fromTo("{r}",{{rotation:0}},{{rotation:200,duration:{round(M(b)-M(a),2)},ease:"none"}},{M(a)});\n'
def pop(sel,t,dx=0): return f'tl.fromTo("{sel}",{{opacity:0,scale:0.3{",x:"+str(dx) if dx else ""}}},{{opacity:1,scale:1{",x:0" if dx else ""},duration:0.3,ease:"back.out(2.2)"}},{M(t)});\n'
def fade(sel,t): return f'tl.fromTo("{sel}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.3}},{M(t)});\n'
H+=f'tl.fromTo("#n40",{{textContent:0}},{{textContent:40,duration:0.9,ease:"power2.out",snap:{{textContent:1}}}},{M(1.2)});\n'
H+=f'tl.fromTo("#H0 .hl",{{scale:1}},{{scale:1.2,duration:0.18,yoyo:true,repeat:1}},{M(2.1)});\n'+fade('#t0',2.3)
for i in range(4): H+=pop(f'#b{i}',5.32+i*0.12)
for i,t in enumerate([11.86,12.86,13.72,14.5]): H+=pop(f'#g{i}',t)
H+=fade('#t1',9.4)
H+=pop('#y80',16.6)+fade('#p1',20.5)+fade('#p2',26.8)
H+=pop('#k1',31.1,-120)+pop('#k2',31.88,120)+pop('#k3',32.74,-120)+pop('#k4',34.0,120)+fade('#k5',34.96)
H+=pop('#f1',41.4,-150)+pop('#f2',41.9,150)
H+=f'tl.fromTo("#chr path",{{strokeDasharray:400,strokeDashoffset:400}},{{strokeDashoffset:0,duration:1.0,stagger:0.1}},{M(43.0)});\n'
H+=''.join(pop(f'#cp{i}',47.0+i*0.08) for i in range(4))
H+=fade('#tl1',47.0)+fade('#tl2',49.06)+fade('#tl3',50.6)
H+=f'tl.to(["#cp0","#cp1","#cp2","#cp3"],{{scaleY:0.25,scaleX:0.5,opacity:0.6,duration:0.8,ease:"power2.in"}},{M(49.6)});\n'
H+=pop('#e1',55.22,-150)+pop('#e2',57.2,150)+fade('#e3',59.8)
H+=f'tl.fromTo("#e2",{{x:0}},{{x:-12,duration:0.05,yoyo:true,repeat:5,immediateRender:false}},{M(57.6)});\n'
H+=f'tl.fromTo("#st1 span",{{scale:3,opacity:0}},{{scale:1,opacity:1,duration:0.25,ease:"power3.in"}},{M(55.22)});\n'
H+=pop('#moon',66.9)+fade('#m1',67.5)
H+=pop('#c1',76.8)+pop('#c2',77.3)+pop('#c3',77.8)+fade('#c4',79.12)
H+=f'tl.fromTo(["#c1","#c2","#c3"],{{rotation:0}},{{rotation:8,duration:0.08,yoyo:true,repeat:7,immediateRender:false}},{M(79.4)});\n'
H+=f'tl.fromTo("#st2 span",{{scale:3,opacity:0}},{{scale:1,opacity:1,duration:0.25,ease:"power3.in"}},{M(82.12)});\n'
H+=pop('#a1',88.14,-150)+pop('#a2',89.9,150)
H+=pop('#fu1',93.2)+fade('#fu2',96.8)
# flashes (single list, sorted, no overlaps)
FL=sorted(set([t for _,t in HO]+[a for _,a,_ in BRL]+[M(55.2),M(82.1)]))
last=-1
for t in FL:
    if t-last<0.3: continue
    H+=f'tl.fromTo("#flash",{{opacity:0.2}},{{opacity:0,duration:0.18,immediateRender:false}},{t});\n'; last=t
for n,a,b in BRL:
    H+=f'tl.fromTo("#br{n} .cd",{{scale:0.7,y:60,opacity:0,rotation:-4}},{{scale:1,y:0,opacity:1,rotation:0,duration:0.38,ease:"back.out(1.6)"}},{a});\n'
    H+=f'tl.fromTo("#br{n} .cd img",{{scale:1.12}},{{scale:1.0,duration:{round(b-a,2)},ease:"none"}},{a});\n'
    H+=f'tl.fromTo("#br{n} .bl",{{scale:1.0}},{{scale:1.08,duration:{round(b-a,2)},ease:"none"}},{a});\n'
# camera: punch-ins at sentence starts, zoom-out at section starts
sec=[t for _,t in HS]
starts=[words[0]['s']]+[words[i]['s'] for i in range(1,len(words)) if re.search(r'[.?!]$',words[i-1]['w'])]
lv=[1.0,1.12,1.05,1.18]
ev=sorted(set([(round(t,2),'s') for t in sec]+[(round(t,2),'p') for t in starts if all(abs(t-x)>0.4 for x in sec)]))
k=0
for i,(t,kind) in enumerate(ev):
    nxt=ev[i+1][0] if i+1<len(ev) else T
    if kind=='s':
        H+=f'tl.fromTo("#cam",{{scale:1.22}},{{scale:1.0,duration:0.5,ease:"power3.out",immediateRender:false}},{t});\n'
        H+=f'tl.to("#cam",{{scale:1.04,duration:{round(max(nxt-t-0.5,0.1),2)},ease:"none"}},{round(t+0.5,2)});\n'; k=0
    else:
        k=(k+1)%len(lv); z=lv[k] if lv[k]>1 else 1.08
        H+=f'tl.set("#cam",{{scale:{z}}},{t});\n'
        H+=f'tl.to("#cam",{{scale:{round(z+0.03,2)},duration:{round(max(nxt-t,0.1),2)},ease:"none"}},{t});\n'
cta=M(100.76)
H+=f'''tl.fromTo("#cta span",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.4,ease:"back.out(2.2)"}},{round(cta+0.15,2)});
tl.to("#cta span",{{scale:1.05,duration:0.45,yoyo:true,repeat:3,ease:"sine.inOut"}},{round(cta+0.6,2)});
'''+'\n'.join(js)+'''
window.__timelines["main"]=tl;tl.seek(0);
</script></body></html>'''
open('hf/index.html','w').write(H)
json.dump({'M':{str(t):M(t) for t in [0.3,2.2,5.2,6.88,9.2,15.5,16.0,28.36,31.1,37.04,42.72,44.6,51.3,53.96,55.2,57.2,57.6,62.2,66.14,69.0,73.58,73.6,76.8,82.1,85.22,88.14,89.9,92.88,94.0,93.2,99.4,100.76,100.9,1.2,5.32,11.86,12.86,13.72,14.5,31.88,32.74,34.0,41.4,41.9,47.0,77.3,77.8,49.6]},'T':T},open('map.json','w'))
print('ok',len(groups),'T',T)
