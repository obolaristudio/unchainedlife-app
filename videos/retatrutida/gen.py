import json,re,html
W=json.load(open('vwords.json')); T=84.5
rep={'peptídio':'peptídeo','tiresepatida':'tirzepatida','Albolária':'Obolari','GLP1,':'GLP-1,','GLP1':'GLP-1','atuarem':'atuar em'}
words=[{'w':rep.get(w['w'],w['w']),'s':w['s']} for w in W]
groups=[];cur=[]
for w in words:
    cur.append(w)
    if len(cur)==3 or re.search(r'[,.?!:]$',w['w']): groups.append(cur);cur=[]
if cur: groups.append(cur)
KEY={'três','retatrutida.','retatrutida','semagrutida','tirzepatida','um','dois,','três,','GLP-1,','GLP-1','GIP','glucagon.','glucagon','apetite,','saciedade','insulina','gasto','gordura','energia.','simultaneamente','fome,','triplo','promissores','colaterais,','náuseas,','vômitos,','cardíaca.','experimental,','FDA','ANVISA','Obolari','responsabilidade,'}
caps=[];js=[]
for gi,g in enumerate(groups):
    a=g[0]['s']; b=groups[gi+1][0]['s'] if gi+1<len(groups) else T-0.05
    spans=''.join(f'<span class="{"k" if w["w"] in KEY else ""}" id="c{gi}_{j}">{html.escape(w["w"])}</span> ' for j,w in enumerate(g))
    caps.append(f'<div id="cg{gi}" class="clip cap" data-start="{a:.2f}" data-duration="{b-a:.2f}">{spans}</div>')
    for j,w in enumerate(g): js.append(f'tl.fromTo("#c{gi}_{j}",{{opacity:0.25,y:8}},{{opacity:1,y:0,duration:0.12}},{w["s"]:.2f});')
def hd(id,a,b,inner): return f'<div id="{id}" class="clip hd" data-start="{a}" data-duration="{round(b-a,2)}">{inner}</div>'
def holo(id,a,b,inner,cls=''): return f'<div id="{id}" class="clip holo {cls}" data-start="{a}" data-duration="{round(b-a,2)}"><div class="hin">{inner}</div><div class="scan"></div><i class="cn a"></i><i class="cn b"></i><i class="cn c"></i><i class="cn d"></i></div>'
TRI='<svg id="{id}" width="420" height="330" viewBox="0 0 420 330" style="position:absolute;left:240px;top:40px"><path class="ln" d="M210 40 L60 290"/><path class="ln" d="M210 40 L360 290"/><path class="ln" d="M60 290 L360 290"/></svg>'
def nodes(p): return f'<div class="tn" id="{p}a" style="left:380px;top:20px">GLP-1</div><div class="tn" id="{p}b" style="left:200px;top:300px">GIP</div><div class="tn" id="{p}c" style="left:520px;top:300px">GLUCAGON</div>'
CSS=open('base.css').read().replace('top:1060px;height:440px','top:1130px;height:380px').replace('rgba(0,16,26,.88) 70%','rgba(0,14,22,.93) 70%')+'''
#cta{top:1400px !important}
.tn{position:absolute;font-weight:800;font-size:34px;letter-spacing:3px;padding:10px 18px;border:3px solid #5FF6FF;border-radius:14px;background:rgba(0,30,40,.9);box-shadow:0 0 24px rgba(95,246,255,.6)}
.row{display:flex;align-items:center;justify-content:space-between;width:740px;margin:10px 0;font-weight:800;font-size:40px}
.row .k3 i{display:inline-block;width:40px;height:40px;border-radius:50%;border:3px solid #5FF6FF;margin-left:12px}
.row .k3 i.on{background:#5FF6FF;box-shadow:0 0 20px #5FF6FF}
.row.top{color:#CBEF4B;text-shadow:0 0 14px rgba(203,239,75,.8)}
.ic{font-size:72px;margin-bottom:6px;filter:drop-shadow(0 0 14px #5FF6FF)}
.li{font-weight:800;font-size:38px;margin:6px 0}
.holo.am{border-color:rgba(255,179,64,.85);box-shadow:0 0 40px rgba(255,179,64,.45),inset 0 0 50px rgba(255,179,64,.2);background:radial-gradient(ellipse at 50% 100%,rgba(255,179,64,.25),rgba(26,14,0,.9) 70%)}
.holo.am .hin{color:#FFF4E0;text-shadow:0 0 10px #FFB340}.holo.am .cn{border-color:#FFB340}
.prog{width:700px;height:40px;border:3px solid #5FF6FF;border-radius:12px;margin:18px 0;overflow:hidden}.prog i{display:block;height:100%;width:100%;background:repeating-linear-gradient(45deg,#5FF6FF 0 18px,#2BB8C4 18px 36px);transform-origin:0 50%}
#stampX{position:absolute;z-index:7;left:0;right:0;top:880px;text-align:center}#stampX span{display:inline-block;border:8px solid #E53935;color:#fff;background:rgba(14,14,14,.9);font-weight:800;font-size:78px;padding:10px 34px;border-radius:20px;transform:rotate(-5deg)}
'''
H=f'''<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script><style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{T}" data-width="1080" data-height="1920">
<video id="bg" class="clip" data-start="0" data-duration="{T}" src="assets/bg.mp4" muted></video>
<div id="tsh" class="clip" data-start="0" data-duration="{T}"></div><div id="bsh" class="clip" data-start="0" data-duration="{T}"></div>
{hd('h0',0,7.8,'<div class="m">1 peptídeo,<br><span>3 hormônios</span> 🧬</div><div class="s">agindo ao mesmo tempo</div>')}
{hd('h1',7.8,17.9,'<div class="m"><span>Retatrutida</span></div><div class="s">a “tripla” ainda em estudo</div>')}
{hd('h2',17.9,35.6,'<div class="m">Na prática, o que<br><span>cada um faz</span>? 🔍</div>')}
{hd('h3',35.6,51.7,'<div class="m">Os <span>3 juntos</span></div><div class="s">é isso que a diferencia</div>')}
{hd('h4',51.7,57.1,'<div class="m">Estudos <span>promissores</span> 📊</div><div class="s">mas ainda em andamento</div>')}
{hd('h5',57.1,64.1,'<div class="m">Efeitos <span>colaterais</span> ⚠️</div>')}
{hd('h6',64.1,77.2,'<div class="m">Ainda é<br><span>experimental</span></div><div class="s">sem aprovação para uso</div>')}
{hd('h7',77.2,T,'<div class="m">Ciência com<br><span>responsabilidade</span></div>')}
{holo('H1',0.0,7.8,TRI.format(id='tri1')+nodes('n1'))}
{holo('H2',9.4,17.9,'<div class="row" id="r1"><span>Semaglutida</span><span class="k3"><i class="on"></i><i></i><i></i></span></div><div class="row" id="r2"><span>Tirzepatida</span><span class="k3"><i class="on"></i><i class="on"></i><i></i></span></div><div class="row top" id="r3"><span>Retatrutida</span><span class="k3"><i class="on"></i><i class="on"></i><i class="on"></i></span></div><div class="hs" id="r4" style="margin-top:14px">GLP-1 · GIP · GLUCAGON</div>')}
{holo('H3',19.7,25.3,'<div class="ic">🍽️</div><div class="hl">GLP-1</div><div class="li" id="g1">↓ apetite</div><div class="li" id="g2">↑ saciedade</div><div class="li" id="g3">estômago esvazia mais devagar</div>')}
{holo('H4',25.3,28.9,'<div class="ic">⚡</div><div class="hl">GIP</div><div class="li" id="p1">regula a insulina</div><div class="li" id="p2">metabolismo energético</div>')}
{holo('H5',28.9,35.6,'<div class="ic">🔥</div><div class="hl">GLUCAGON</div><div class="li" id="u1">↑ gasto de energia</div><div class="li" id="u2">gordura como combustível</div>')}
{holo('H6',35.6,44.6,TRI.format(id='tri2')+nodes('n2')+'<div class="hl" id="x3" style="font-size:90px;margin-top:120px">×3</div>')}
{holo('H7',44.6,51.7,'<div class="hl" style="font-size:66px" id="tm">TRIPLO MECANISMO</div><div class="hs" style="margin-top:16px" id="tm2">o que a diferencia de outros<br>medicamentos estudados para obesidade</div>')}
{holo('H8',51.7,57.1,'<div class="hl">ESTUDOS CLÍNICOS</div><div class="prog"><i id="pg"></i></div><div class="hs" id="pg2">peso corporal · parâmetros metabólicos</div><div class="hs" style="margin-top:8px;opacity:.85">em andamento</div>')}
{holo('H9',57.1,64.1,'<div class="li" id="e1">🤢 náuseas</div><div class="li" id="e2">🤮 vômitos</div><div class="li" id="e3">🌀 alterações intestinais</div><div class="li" id="e4">💓 ↑ frequência cardíaca</div>','am')}
{holo('H10',69.4,77.2,'<div class="row" id="f1" style="width:640px"><span>FDA 🇺🇸</span><span style="color:#FFB0B0">✖ não aprovada</span></div><div class="row" id="f2" style="width:640px"><span>ANVISA 🇧🇷</span><span style="color:#FFB0B0">✖ não aprovada</span></div><div class="hs" id="f3" style="margin-top:16px">segurança e eficácia ainda em avaliação</div>')}
<div id="stampX" class="clip" data-start="66.8" data-duration="2.6"><span>EXPERIMENTAL</span></div>
<div id="cta" class="clip" data-start="79.4" data-duration="{round(T-79.4,2)}"><span>Comenta GUIA 📩</span></div>
{chr(10).join(caps)}
<div id="flash" class="clip" data-start="0" data-duration="{T}"></div>
<div id="frame" class="clip" data-start="0" data-duration="{T}"></div>
<div id="tag" class="clip" data-start="0" data-duration="{T}"><span class="d"></span>OBOLARI ACADEMY<span class="c">· PEPTÍDEOS</span></div>
<div id="foot" class="clip" data-start="0" data-duration="{T}">CONTEÚDO EDUCATIVO · NÃO É RECOMENDAÇÃO DE USO · NÃO SE AUTOMEDIQUE</div>
</div><script>
const tl=gsap.timeline({{paused:true}});
tl.set("#flash",{{opacity:0}},0);
'''
HS=[('#h0',0.0),('#h1',7.8),('#h2',17.9),('#h3',35.6),('#h4',51.7),('#h5',57.1),('#h6',64.1),('#h7',77.2)]
for h,t in HS: H+=f'tl.fromTo("{h} .m",{{y:30,opacity:0,scale:1.15}},{{y:0,opacity:1,scale:1,duration:0.3,ease:"power3.out"}},{t});\n'
HO=[('#H1',0.0),('#H2',9.4),('#H3',19.7),('#H4',25.3),('#H5',28.9),('#H6',35.6),('#H7',44.6),('#H8',51.7),('#H9',57.1),('#H10',69.4)]
for h,t in HO:
    H+=f'tl.fromTo("{h} .hin",{{opacity:0,scaleY:0.04}},{{opacity:1,scaleY:1,duration:0.28,ease:"expo.out"}},{t});\n'
    H+=f'tl.fromTo("{h} .hin",{{opacity:0.35}},{{opacity:1,duration:0.05,repeat:4,yoyo:true,immediateRender:false}},{t+0.3});\n'
    H+=f'tl.fromTo("{h} .scan",{{y:-20}},{{y:20,duration:1.2,repeat:3,yoyo:true,ease:"none"}},{t});\n'
    if t>0: H+=f'tl.fromTo("#flash",{{opacity:0.22}},{{opacity:0,duration:0.18,immediateRender:false}},{t});\n'
H+='tl.fromTo("#flash",{opacity:0.5},{opacity:0,duration:0.3},0);\n'
for p,t in [('tri1',0.1),('tri2',35.7)]: H+=f'tl.fromTo("#{p} .ln",{{strokeDasharray:400,strokeDashoffset:400}},{{strokeDashoffset:0,duration:0.6,stagger:0.15}},{t});\n'
for p,ts in [('n1',(0.2,0.45,0.7)),('n2',(36.2,36.5,36.8))]:
    for s,t in zip('abc',ts): H+=f'tl.fromTo("#{p}{s}",{{opacity:0,scale:0.3}},{{opacity:1,scale:1,duration:0.25,ease:"back.out(2.5)"}},{t});\n'
for s,t in zip('abc',(15.3,16.3,17.1)): pass
H+='''tl.fromTo("#n1a,#n1b,#n1c",{scale:1},{scale:1.12,duration:0.2,yoyo:true,repeat:1,stagger:0.25,immediateRender:false},4.1);
tl.fromTo("#r1",{opacity:0,x:-120},{opacity:1,x:0,duration:0.3,ease:"back.out(1.8)"},10.0);
tl.fromTo("#r2",{opacity:0,x:-120},{opacity:1,x:0,duration:0.3,ease:"back.out(1.8)"},12.1);
tl.fromTo("#r3",{opacity:0,x:-120},{opacity:1,x:0,duration:0.3,ease:"back.out(1.8)"},13.8);
tl.fromTo("#r3",{scale:1},{scale:1.08,duration:0.18,yoyo:true,repeat:1,immediateRender:false},14.6);
tl.fromTo("#r4",{opacity:0},{opacity:1,duration:0.3},15.3);
tl.fromTo("#g1",{opacity:0,y:20},{opacity:1,y:0,duration:0.25},20.8);
tl.fromTo("#g2",{opacity:0,y:20},{opacity:1,y:0,duration:0.25},22.3);
tl.fromTo("#g3",{opacity:0,y:20},{opacity:1,y:0,duration:0.25},23.5);
tl.fromTo("#p1",{opacity:0,y:20},{opacity:1,y:0,duration:0.25},26.7);
tl.fromTo("#p2",{opacity:0,y:20},{opacity:1,y:0,duration:0.25},27.9);
tl.fromTo("#u1",{opacity:0,y:20},{opacity:1,y:0,duration:0.25},31.8);
tl.fromTo("#u2",{opacity:0,y:20},{opacity:1,y:0,duration:0.25},33.2);
tl.fromTo("#x3",{opacity:0,scale:3},{opacity:1,scale:1,duration:0.3,ease:"power3.in"},37.3);
tl.fromTo("#tm",{opacity:0,scale:1.5},{opacity:1,scale:1,duration:0.35,ease:"power3.out"},45.4);
tl.fromTo("#tm2",{opacity:0},{opacity:1,duration:0.3},47.1);
tl.fromTo("#pg",{scaleX:0},{scaleX:0.6,duration:1.6,ease:"power2.out"},52.0);
tl.fromTo("#pg2",{opacity:0},{opacity:1,duration:0.3},54.2);
tl.fromTo("#e1",{opacity:0,x:-80},{opacity:1,x:0,duration:0.25},60.1);
tl.fromTo("#e2",{opacity:0,x:-80},{opacity:1,x:0,duration:0.25},60.8);
tl.fromTo("#e3",{opacity:0,x:-80},{opacity:1,x:0,duration:0.25},61.5);
tl.fromTo("#e4",{opacity:0,x:-80},{opacity:1,x:0,duration:0.25},62.7);
tl.fromTo("#flash",{opacity:0.4},{opacity:0,duration:0.25,immediateRender:false},66.8);
tl.fromTo("#stampX span",{scale:3,opacity:0},{scale:1,opacity:1,duration:0.25,ease:"power3.in"},66.82);
tl.fromTo("#f1",{opacity:0,x:120},{opacity:1,x:0,duration:0.3,ease:"back.out(1.8)"},70.5);
tl.fromTo("#f2",{opacity:0,x:120},{opacity:1,x:0,duration:0.3,ease:"back.out(1.8)"},71.4);
tl.fromTo("#f3",{opacity:0},{opacity:1,duration:0.3},74.2);
tl.fromTo("#cta span",{scale:0.6,opacity:0},{scale:1,opacity:1,duration:0.4,ease:"back.out(2.2)"},79.4);
tl.to("#cta span",{scale:1.06,duration:0.45,yoyo:true,repeat:3,ease:"sine.inOut"},80.0);
'''+'\n'.join(js)+'''
window.__timelines["main"]=tl;tl.seek(0);
</script></body></html>'''
open('hf/index.html','w').write(H);print('ok',len(groups))
