import json,re,html
W=json.load(open('vwords.json')); T=67.7
rep={'peptídio':'peptídeo','hipotalamo,':'hipotálamo,','Albolari':'Obolari','hipófise,':'hipófise,'}
words=[]
skip=False
for i,w in enumerate(W):
    t=rep.get(w['w'],w['w'])
    if t=='a' and i+1<len(W) and W[i+1]['w']=='guia': continue
    if t=='guia' and i>0 and W[i-1]['w']=='a': t='GUIA'
    if t=='mando': t='mando o'
    words.append({'w':t,'s':w['s']})
groups=[];cur=[]
for w in words:
    cur.append(w)
    if len(cur)==3 or re.search(r'[,.?!:]$',w['w']): groups.append(cur);cur=[]
if cur: groups.append(cur)
KEY={'sozinho,','cérebro','Tesamorelina,','Tesamorelina','correntinha?','correntinha','aminoácido.','44','elos,','elos','laboratório','mensageiro','hipotálamo,','bilhete','hipófise,','ervilha.','crescimento.','cópia','hormônio.','ritmo','Unidos,','aprovado','específico.','HIV','poucos.','comprovada.','Obolari','ciência','GUIA','cérebro.','dele.'}
caps=[];js=[]
for gi,g in enumerate(groups):
    a=g[0]['s']; b=groups[gi+1][0]['s'] if gi+1<len(groups) else T-0.05
    spans=''.join(f'<span class="{"k" if w["w"] in KEY else ""}" id="c{gi}_{j}">{html.escape(w["w"])}</span> ' for j,w in enumerate(g))
    caps.append(f'<div id="cg{gi}" class="clip cap" data-start="{a:.2f}" data-duration="{b-a:.2f}">{spans}</div>')
    for j,w in enumerate(g): js.append(f'tl.fromTo("#c{gi}_{j}",{{opacity:0.25,y:8}},{{opacity:1,y:0,duration:0.12}},{w["s"]:.2f});')
def hd(id,a,b,inner): return f'<div id="{id}" class="clip hd" data-start="{a}" data-duration="{round(b-a,2)}">{inner}</div>'
def holo(id,a,b,inner,extra=''): return f'<div id="{id}" class="clip holo" data-start="{a}" data-duration="{round(b-a,2)}"{extra}><div class="hin">{inner}</div><div class="scan"></div><i class="cn a"></i><i class="cn b"></i><i class="cn c"></i><i class="cn d"></i></div>'
BRAIN='<path d="M150 62 C95 58 62 104 72 146 C42 168 50 228 100 238 C110 280 178 290 200 258 C222 290 290 280 300 238 C350 228 358 168 328 146 C338 104 305 58 250 62 C230 40 170 40 150 62 Z"/><path d="M200 50 L200 258"/><path d="M120 110 C140 125 120 150 140 165"/><path d="M280 110 C260 125 280 150 260 165"/><path d="M100 190 C130 180 150 205 175 195"/><path d="M300 190 C270 180 250 205 225 195"/><path d="M160 85 C175 100 165 120 185 128"/><path d="M240 85 C225 100 235 120 215 128"/>'
links=''.join((f'<ellipse id="lk{i}" cx="{40+i*56}" cy="60" rx="34" ry="19"/>' if i%2==0 else f'<rect id="lk{i}" x="{40+i*56-34}" y="54" width="68" height="12" rx="6"/>') for i,_ in enumerate(range(15)))
pulse='0,150 60,150 80,40 100,150 190,150 210,60 230,150 330,150 350,30 370,150 460,150 480,70 500,150 600,150 620,45 640,150 720,150'
H=f'''<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script><style>
@font-face{{font-family:"Bric";src:url("assets/fonts/B800.woff2");font-weight:800}}
@font-face{{font-family:"Bric";src:url("assets/fonts/B700.woff2");font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:#0E0E0E}}
#root{{position:relative;width:1080px;height:1920px;font-family:"Bric",sans-serif;color:#fff;overflow:hidden}}
#bg{{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:1}}
#tsh{{position:absolute;left:0;top:0;width:1080px;height:430px;z-index:3;background:rgba(0,0,0,.55)}} #bsh{{position:absolute;left:0;top:1520px;width:1080px;height:400px;z-index:3;background:rgba(0,0,0,.6)}}
#frame{{position:absolute;inset:26px;z-index:9;border:4px solid #CBEF4B;border-radius:34px;box-shadow:0 0 0 40px #0E0E0E}}
#tag{{position:absolute;z-index:9;top:80px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:16px;font-weight:700;font-size:26px;letter-spacing:8px}}
#tag .d{{width:18px;height:18px;border-radius:50%;background:#CBEF4B;box-shadow:0 0 14px #CBEF4B}}#tag .c{{color:#CBEF4B}}
.hd{{position:absolute;z-index:6;left:40px;right:40px;top:150px;height:260px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
.hd .s{{font-weight:700;font-size:40px;color:#F2EFE6;margin-top:8px}}
.hd .m{{font-weight:800;font-size:78px;line-height:1;letter-spacing:-2px}}
.hd .m span,.hd .s span{{color:#CBEF4B}}
.cap{{position:absolute;z-index:6;left:60px;right:60px;top:1560px;text-align:center;font-weight:800;font-size:60px;line-height:1.1;letter-spacing:-1px;text-shadow:0 4px 18px rgba(0,0,0,.8)}}
.cap .k{{color:#CBEF4B}}
.holo{{position:absolute;z-index:5;left:90px;width:900px;top:1060px;height:440px;border:2px solid rgba(95,246,255,.75);border-radius:22px;background:radial-gradient(ellipse at 50% 100%,rgba(95,246,255,.30),rgba(0,16,26,.88) 70%);box-shadow:0 0 40px rgba(95,246,255,.45),inset 0 0 50px rgba(95,246,255,.25);overflow:hidden}}
.hin{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#F0FEFF;text-shadow:0 0 10px #5FF6FF,0 0 24px rgba(95,246,255,.5);padding:0 40px;text-align:center}}
.scan{{position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(95,246,255,.05) 0 2px,rgba(0,0,0,0) 2px 6px);pointer-events:none}}
.cn{{position:absolute;width:34px;height:34px;border-color:#5FF6FF;border-style:solid}} .cn.a{{left:12px;top:12px;border-width:4px 0 0 4px}} .cn.b{{right:12px;top:12px;border-width:4px 4px 0 0}} .cn.c{{left:12px;bottom:12px;border-width:0 0 4px 4px}} .cn.d{{right:12px;bottom:12px;border-width:0 4px 4px 0}}
.holo svg{{overflow:visible}} .holo svg *{{fill:none;stroke:#5FF6FF;stroke-width:5;stroke-linecap:round;filter:drop-shadow(0 0 6px #5FF6FF)}}
.hl{{font-weight:800;font-size:44px;letter-spacing:4px}} .hs{{font-weight:800;font-size:34px;letter-spacing:2px}}
.ring{{position:absolute;border:3px dashed rgba(95,246,255,.7);border-radius:50%}}
.node{{position:absolute;font-weight:800;font-size:26px;letter-spacing:3px;padding:6px 14px;border:2px solid #5FF6FF;border-radius:10px;background:rgba(0,30,40,.7)}}
.dot{{position:absolute;width:30px;height:30px;border-radius:50%;background:#5FF6FF;box-shadow:0 0 25px #5FF6FF,0 0 60px #5FF6FF}}
.env{{position:absolute;font-size:64px;filter:drop-shadow(0 0 16px #5FF6FF)}}
.card{{display:inline-flex;align-items:center;gap:14px;font-weight:800;font-size:44px;padding:14px 26px;border:3px solid #5FF6FF;border-radius:16px;background:rgba(0,30,40,.7);margin:10px}}
.card.no{{border-color:#FF5A5A;color:#FFD0D0;text-shadow:0 0 12px #FF5A5A}}
.bar{{height:46px;border-radius:12px;background:linear-gradient(90deg,#5FF6FF,#BFFBFF);box-shadow:0 0 24px #5FF6FF}} .bar.am{{background:linear-gradient(90deg,#FFB340,#FFE08A);box-shadow:0 0 24px #FFB340}}
.brow{{width:740px;text-align:left;margin:10px 0}} .brow .lb{{font-weight:800;font-size:30px;letter-spacing:2px;margin-bottom:8px}}
#stampN{{position:absolute;z-index:7;left:0;right:0;top:900px;text-align:center}} #stampN span{{display:inline-block;border:8px solid #E53935;color:#fff;background:rgba(14,14,14,.9);font-weight:800;font-size:64px;padding:10px 30px;border-radius:20px;transform:rotate(-5deg)}} #stampN b{{color:#E53935}}
#flash{{position:absolute;inset:0;z-index:8;background:#BFFBFF;opacity:0}}
#cta{{position:absolute;z-index:6;left:0;right:0;top:1230px;text-align:center}}
#cta span{{display:inline-block;background:#CBEF4B;color:#141414;font-weight:800;font-size:70px;padding:18px 46px;border-radius:60px;box-shadow:0 0 50px rgba(203,239,75,.6)}}
#foot{{position:absolute;z-index:9;top:1800px;left:0;right:0;text-align:center;font-weight:700;font-size:20px;letter-spacing:2px;color:rgba(255,255,255,.75)}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{T}" data-width="1080" data-height="1920">
<video id="bg" class="clip" data-start="0" data-duration="{T}" src="assets/bg.mp4" muted></video>
<div id="tsh" class="clip" data-start="0" data-duration="{T}"></div><div id="bsh" class="clip" data-start="0" data-duration="{T}"></div>
{hd('h0',0,5.8,'<div class="m">Esse peptídeo<br><span>não age sozinho</span></div><div class="s">ele manda recado pro seu cérebro 🧠</div>')}
{hd('h1',5.8,10.3,'<div class="m"><span>TESAMORELINA</span></div><div class="s">explicada em 1 minuto ⏱️</div>')}
{hd('h2',10.3,20.0,'<div class="m">Uma <span>correntinha</span><br>de 44 elos</div><div class="s">cada elo = 1 aminoácido</div>')}
{hd('h3',20.0,30.6,'<div class="m">O <span>bilhete</span> do cérebro ✉️</div><div class="s">hipotálamo → hipófise</div>')}
{hd('h4',30.6,37.4,'<div class="m">É o <span>bilhete</span>,<br>não o hormônio</div>')}
{hd('h5',37.4,46.4,'<div class="m">Aprovada nos <span>EUA</span> 🇺🇸</div><div class="s">para um uso bem específico</div>')}
{hd('h6',46.4,52.3,'<div class="m">Fora desse grupo:<br><span>poucos estudos</span></div>')}
{hd('h7',52.3,57.9,'<div class="m"><span>Resumindo</span> 📝</div>')}
{hd('h8',57.9,63.5,'<div class="m">Um peptídeo<br><span>por vez</span></div><div class="s">o que a ciência sabe e o que falta saber</div>')}
{hd('h9',63.5,T,'<div class="m">Quer o <span>guia</span><br>gratuito? 📩</div>')}
{holo('H1',0.9,5.8,f'<svg id="brain1" width="400" height="300" viewBox="0 0 400 300">{BRAIN}</svg><div class="env" id="env1" style="left:40px;top:330px">✉️</div><div class="ring" id="r1" style="left:270px;top:20px;width:360px;height:360px"></div>')}
{holo('H2',5.8,10.3,'<div class="ring" id="r2a" style="left:200px;top:-80px;width:500px;height:500px"></div><div class="ring" id="r2b" style="left:280px;top:0px;width:340px;height:340px"></div><div class="hl" style="font-size:84px" id="t2">TESAMORELINA</div><div class="hs" id="t2s">PEPTÍDEO · MENSAGEIRO</div>')}
{holo('H3',10.3,20.0,f'<svg width="820" height="120" viewBox="0 0 820 120">{links}</svg><div class="hl" style="font-size:96px;margin-top:6px"><span id="n44">0</span> ELOS</div><div class="hs" id="lab3">🧪 feita em laboratório · imita um mensageiro natural</div>')}
{holo('H4',20.0,30.6,f'<svg width="330" height="250" viewBox="0 0 400 300" style="position:absolute;left:285px;top:20px">{BRAIN}</svg><div class="dot" id="dA" style="left:435px;top:150px"></div><div class="node" id="nA" style="left:520px;top:120px">HIPOTÁLAMO</div><div class="dot" id="dB" style="left:440px;top:330px;width:22px;height:22px"></div><div class="node" id="nB" style="left:520px;top:310px">HIPÓFISE · 🟢 ervilha</div><div class="env" id="env4" style="left:410px;top:140px;font-size:48px">✉️</div><div class="node" id="msg4" style="left:60px;top:200px;font-size:30px;width:330px;text-align:center;letter-spacing:1px">“LIBERA O HORMÔNIO<br>DO CRESCIMENTO”</div>')}
{holo('H5',30.6,34.1,'<div><span class="card" id="k1">✉️ CÓPIA DO BILHETE ✔</span></div><div><span class="card no" id="k2">⚗️ O HORMÔNIO ✖</span></div>')}
{holo('H5b',34.1,37.4,f'<div class="hs" style="margin-bottom:8px">LIBERAÇÃO NATURAL · EM PULSOS</div><svg width="720" height="190" viewBox="0 0 720 190"><polyline id="pl" points="{pulse}" style="stroke-dasharray:2200;stroke-dashoffset:2200"/><path d="M0 170 L720 170" style="stroke-width:2;opacity:.5"/></svg><div class="hs">no ritmo do seu corpo</div>')}
{holo('H6',37.4,46.4,'<div class="ring" id="r6" style="left:300px;top:20px;width:300px;height:300px"></div><div class="hl" style="font-size:110px" id="us">🇺🇸</div><div class="hs" id="u1" style="margin-top:14px">MEDICAMENTO APROVADO · USO ESPECÍFICO</div><div class="hs" id="u2" style="margin-top:12px;font-size:30px">gordura dentro da barriga<br>em pessoas com HIV e essa alteração</div>')}
{holo('H7',46.4,52.3,'<div class="hs" style="margin-bottom:6px">EVIDÊNCIA CIENTÍFICA</div><div class="brow"><div class="lb">USO APROVADO</div><div class="bar" id="b1" style="width:700px"></div></div><div class="brow"><div class="lb">OUTROS USOS</div><div class="bar am" id="b2" style="width:150px"></div></div>')}
{holo('H8',52.3,57.9,'<div style="display:flex;align-items:center;gap:26px;font-size:80px" class="hl"><span id="s1">🔗<small style="font-size:40px">44</small></span><span id="a1">→</span><span id="s2">✉️</span><span id="a2">→</span><span id="s3">🧠</span></div><div class="hs" id="s4" style="margin-top:20px">44 ELOS QUE ENTREGAM UM BILHETE AO CÉREBRO</div>')}
{holo('H9',57.9,63.5,'<div class="ring" id="r9" style="left:250px;top:-30px;width:400px;height:400px"></div><div class="hl" style="font-size:56px">OBOLARI ACADEMY</div><div class="hs" id="q1" style="margin-top:20px">✔ o que a ciência já sabe</div><div class="hs" id="q2" style="margin-top:10px">? o que ainda falta saber</div>')}
<div id="stampN" class="clip" data-start="49.1" data-duration="3.2"><span>INTERNET <b>≠</b> COMPROVADO</span></div>
<div id="cta" class="clip" data-start="63.5" data-duration="{round(T-63.5,2)}"><span>Comenta GUIA 📩</span></div>
{chr(10).join(caps)}
<div id="flash" class="clip" data-start="0" data-duration="{T}"></div>
<div id="frame" class="clip" data-start="0" data-duration="{T}"></div>
<div id="tag" class="clip" data-start="0" data-duration="{T}"><span class="d"></span>OBOLARI ACADEMY<span class="c">· PEPTÍDEOS</span></div>
<div id="foot" class="clip" data-start="0" data-duration="{T}">@OBOLARI_ACADEMY · CONTEÚDO EDUCATIVO · NÃO É RECOMENDAÇÃO MÉDICA</div>
</div><script>
const tl=gsap.timeline({{paused:true}});
tl.set("#flash",{{opacity:0}},0);
'''
HS=[('#h0',0.0),('#h1',5.8),('#h2',10.3),('#h3',20.0),('#h4',30.6),('#h5',37.4),('#h6',46.4),('#h7',52.3),('#h8',57.9),('#h9',63.5)]
for h,t in HS: H+=f'tl.fromTo("{h} .m",{{y:30,opacity:0,scale:1.15}},{{y:0,opacity:1,scale:1,duration:0.3,ease:"power3.out"}},{t});\n'
HO=[('#H1',0.9),('#H2',5.8),('#H3',10.3),('#H4',20.0),('#H5',30.6),('#H5b',34.1),('#H6',37.4),('#H7',46.4),('#H8',52.3),('#H9',57.9)]
for h,t in HO:
    H+=f'tl.fromTo("{h} .hin",{{opacity:0,scaleY:0.04}},{{opacity:1,scaleY:1,duration:0.28,ease:"expo.out"}},{t});\n'
    H+=f'tl.fromTo("{h} .hin",{{opacity:0.35}},{{opacity:1,duration:0.05,repeat:4,yoyo:true,immediateRender:false}},{t+0.3});\n'
    H+=f'tl.fromTo("{h} .scan",{{y:-20}},{{y:20,duration:1.2,repeat:3,yoyo:true,ease:"none"}},{t});\n'
    H+=f'tl.fromTo("#flash",{{opacity:0.22}},{{opacity:0,duration:0.18,immediateRender:false}},{t});\n'
for r,t,d in [('#r1',0.9,4.9),('#r2a',5.8,4.5),('#r2b',5.8,4.5),('#r6',37.4,9.0),('#r9',57.9,5.6)]:
    H+=f'tl.fromTo("{r}",{{rotation:0}},{{rotation:{-140 if r=="#r2b" else 160},duration:{d},ease:"none"}},{t});\n'
H+='''tl.fromTo("#brain1 path",{strokeDasharray:900,strokeDashoffset:900},{strokeDashoffset:0,duration:1.4,stagger:0.08,ease:"power2.out"},1.0);
tl.fromTo("#env1",{x:0,y:0,opacity:0},{opacity:1,duration:0.1},3.4);
tl.to("#env1",{x:370,y:-200,scale:0.4,duration:0.9,ease:"power2.in"},3.6);
tl.to("#env1",{opacity:0,duration:0.1},4.5);
tl.fromTo("#brain1",{scale:1},{scale:1.12,duration:0.18,yoyo:true,repeat:1},4.55);
tl.fromTo("#t2",{scale:1.6,opacity:0},{scale:1,opacity:1,duration:0.5,ease:"power3.out"},6.2);
tl.fromTo("#t2s",{opacity:0},{opacity:1,duration:0.3},7.7);
'''
for i in range(15): H+=f'tl.fromTo("#lk{i}",{{opacity:0,scale:0.2,transformOrigin:"50% 50%"}},{{opacity:1,scale:1,duration:0.15,ease:"back.out(3)"}},{10.6+i*0.1:.2f});\n'
H+='''tl.fromTo("#n44",{textContent:0},{textContent:44,duration:0.9,ease:"power2.out",snap:{textContent:1}},14.9);
tl.fromTo("#H3 .hl",{scale:1},{scale:1.18,duration:0.2,yoyo:true,repeat:1},15.8);
tl.fromTo("#lab3",{opacity:0,y:20},{opacity:1,y:0,duration:0.3},16.4);
tl.fromTo("#H4 svg path",{strokeDasharray:900,strokeDashoffset:900},{strokeDashoffset:0,duration:1.2,stagger:0.06},20.2);
tl.fromTo(["#dA","#dB","#nA","#nB","#env4","#msg4"],{opacity:0},{opacity:0,duration:0.01},20.0);
tl.to(["#dA","#nA"],{opacity:1,duration:0.2},22.8);
tl.fromTo("#dA",{scale:1},{scale:1.6,duration:0.3,yoyo:true,repeat:3},22.8);
tl.to("#env4",{opacity:1,duration:0.1},23.8);
tl.fromTo("#env4",{x:0,y:0},{x:20,y:180,duration:0.9,ease:"power1.inOut"},23.9);
tl.to(["#dB","#nB"],{opacity:1,duration:0.2},24.7);
tl.fromTo("#dB",{scale:1},{scale:1.8,duration:0.25,yoyo:true,repeat:5},24.7);
tl.fromTo("#msg4",{opacity:0,x:-40},{opacity:1,x:0,duration:0.35,ease:"back.out(2)"},27.6);
tl.fromTo("#k1",{opacity:0,x:-200},{opacity:1,x:0,duration:0.32,ease:"back.out(1.8)"},31.6);
tl.fromTo("#k2",{opacity:0,x:200},{opacity:1,x:0,duration:0.32,ease:"back.out(1.8)"},32.9);
tl.fromTo("#k2",{x:0},{x:-14,duration:0.05,yoyo:true,repeat:5,immediateRender:false},33.3);
tl.fromTo("#pl",{strokeDashoffset:2200},{strokeDashoffset:0,duration:2.6,ease:"none"},34.3);
tl.fromTo("#us",{scale:0.3,opacity:0},{scale:1,opacity:1,duration:0.4,ease:"back.out(2)"},37.6);
tl.fromTo("#u1",{opacity:0,y:20},{opacity:1,y:0,duration:0.3},39.1);
tl.fromTo("#u2",{opacity:0,y:20},{opacity:1,y:0,duration:0.3},41.2);
tl.fromTo("#b1",{scaleX:0,transformOrigin:"0% 50%"},{scaleX:1,duration:0.9,ease:"power2.out"},46.8);
tl.fromTo("#b2",{scaleX:0,transformOrigin:"0% 50%"},{scaleX:1,duration:0.6,ease:"power2.out"},47.6);
tl.fromTo("#flash",{opacity:0.4},{opacity:0,duration:0.25,immediateRender:false},49.1);
tl.fromTo("#stampN span",{scale:3,opacity:0},{scale:1,opacity:1,duration:0.25,ease:"power3.in"},49.12);
tl.fromTo("#s1",{opacity:0,scale:0.3},{opacity:1,scale:1,duration:0.3,ease:"back.out(2)"},53.6);
tl.fromTo("#a1",{opacity:0},{opacity:1,duration:0.2},55.9);
tl.fromTo("#s2",{opacity:0,scale:0.3},{opacity:1,scale:1,duration:0.3,ease:"back.out(2)"},56.2);
tl.fromTo("#a2",{opacity:0},{opacity:1,duration:0.2},56.8);
tl.fromTo("#s3",{opacity:0,scale:0.3},{opacity:1,scale:1,duration:0.3,ease:"back.out(2)"},57.0);
tl.fromTo("#s4",{opacity:0},{opacity:1,duration:0.3},54.0);
tl.fromTo("#q1",{opacity:0,x:-60},{opacity:1,x:0,duration:0.3},61.0);
tl.fromTo("#q2",{opacity:0,x:-60},{opacity:1,x:0,duration:0.3},62.2);
tl.fromTo("#cta span",{scale:0.6,opacity:0},{scale:1,opacity:1,duration:0.4,ease:"back.out(2.2)"},63.5);
tl.to("#cta span",{scale:1.06,duration:0.45,yoyo:true,repeat:3,ease:"sine.inOut"},64.0);
'''+'\n'.join(js)+'''
window.__timelines["main"]=tl;tl.seek(0);
</script></body></html>'''
open('hf/index.html','w').write(H);print('ok',len(groups))
