import json,re,html
src=open('../epi_hf/gen.py').read()
CSS=src[src.index('<style>')+7:src.index('</style>')].replace('{{','{').replace('}}','}')
CSS+='.pp{display:inline-block;font-size:50px;margin:0 3px;opacity:.35;filter:grayscale(1)} .pp.on{opacity:1;filter:none} .bal{display:inline-block;font-size:120px;margin:0 18px}'
W=json.load(open('vwords.json')); T=80.6
rep={'copinha.':'copinho.','à':'a','Salve':'Salva','remédio,':'o remédio,'}
words=[]
for w in W:
    t=w['w']
    if t.startswith('-514'): words[-1]['w']+=t; continue
    if t=='em' and words and words[-1]['w']=='não' and words[-2]['w']=='teste,': continue
    words.append({'w':rep.get(t,t),'s':w['s']})
groups=[];cur=[]
for w in words:
    cur.append(w)
    if len(cur)==3 or re.search(r'[,.?!:]$',w['w']): groups.append(cur);cur=[]
if cur: groups.append(cur)
KEY={'menor.','desmontar','CBL-514.','CBL-514','peptídeo.','peptídeo,','Taiwan.','balões.','apoptose.','7','10','150','placebo,','ninguém','aprovado','FDA,','Anvisa.','3','2027.','alerta.','ciência','teste,','tratamento.','copinho.','pequena,','sozinha.','3.','Salva'}
caps=[];js=[]
for gi,g in enumerate(groups):
    a=g[0]['s']; b=groups[gi+1][0]['s'] if gi+1<len(groups) else T-0.05
    spans=''.join(f'<span class="{"k" if w["w"] in KEY else ""}" id="c{gi}_{j}">{html.escape(w["w"])}</span> ' for j,w in enumerate(g))
    caps.append(f'<div id="cg{gi}" class="clip cap" data-start="{a:.2f}" data-duration="{b-a:.2f}">{spans}</div>')
    for j,w in enumerate(g): js.append(f'tl.fromTo("#c{gi}_{j}",{{opacity:0.25,y:8}},{{opacity:1,y:0,duration:0.12}},{w["s"]:.2f});')
def hd(id,a,b,inner): return f'<div id="{id}" class="clip hd" data-start="{a}" data-duration="{round(b-a,2)}">{inner}</div>'
def holo(id,a,b,inner): return f'<div id="{id}" class="clip holo" data-start="{a}" data-duration="{round(b-a,2)}"><div class="hin">{inner}</div><div class="scan"></div><i class="cn a"></i><i class="cn b"></i><i class="cn c"></i><i class="cn d"></i></div>'
BRL=[('01',19.0,21.3),('02',31.1,33.3),('03',44.3,46.9),('05',52.3,54.5),('04',56.7,59.6),('06',64.7,67.3)]
BR='\n'.join(f'<div id="br{n}" class="clip br" data-start="{a}" data-duration="{round(b-a,2)}"><img src="assets/img/{n}.jpg"/><div class="g"></div></div>' for n,a,b in BRL)
HS=[('#h0',0.0),('#h1',6.28),('#h2',9.46),('#h3',17.68),('#h4',25.98),('#h5',36.56),('#h6',50.54),('#h7',63.04),('#h8',70.82),('#h9',77.88)]
HD=[hd('h0',0,6.28,'<div class="m">Não <span>encolhe.</span></div><div class="s">desmonta a célula de gordura 🧬</div>'),
 hd('h1',6.28,9.46,'<div class="m"><span>CBL-514</span></div><div class="s">em estudo clínico</div>'),
 hd('h2',9.46,17.68,'<div class="m">Não é <span>peptídeo</span></div><div class="s">molécula pequena · Taiwan</div>'),
 hd('h3',17.68,25.98,'<div class="m">Gordura = <span>balões</span> 🎈</div><div class="s">esvaziam, mas continuam lá</div>'),
 hd('h4',25.98,36.56,'<div class="m">O sinal: <span>apoptose</span></div><div class="s">a célula se desmonta sozinha</div>'),
 hd('h5',36.56,50.54,'<div class="m">E <span>funciona?</span></div><div class="s">estudo de fase 2 · publicado em 2025</div>'),
 hd('h6',50.54,63.04,'<div class="m">Pé no <span>chão</span></div><div class="s">ainda é ciência em teste</div>'),
 hd('h7',63.04,70.82,'<div class="m"><span>Alerta</span> ⚠️</div><div class="s">vendido por aí ≠ remédio dos estudos</div>'),
 hd('h8',70.82,77.88,'<div class="m"><span>Resumindo</span></div>'),
 hd('h9',77.88,T,'<div class="m">Salva pra <span>fase 3</span> 🔖</div>')]
HO=[holo('H0',0.3,6.2,'<div><span class="card no" id="o1">❌ ENCOLHER A CÉLULA</span></div><div><span class="card ok" id="o2">✅ DESMONTAR A CÉLULA</span></div>'),
 holo('H1',6.28,9.46,'<div class="ring" id="r1" style="left:250px;top:-40px;width:360px;height:360px"></div><div class="hl" style="font-size:110px" id="cbl">CBL-514</div><div class="hs" id="cb2" style="margin-top:8px">FASE 3 EM ANDAMENTO</div>'),
 holo('H2',9.46,17.68,'<div><span class="card no" id="p1">PEPTÍDEO</span><span class="card ok" id="p2">MOLÉCULA PEQUENA</span></div><div class="hs" id="p3" style="margin-top:12px">🇹🇼 CRIADA POR UMA EMPRESA DE TAIWAN</div>'),
 holo('H3',21.3,25.98,'<div><span class="bal" id="b0">🎈</span><span class="bal" id="b1">🎈</span><span class="bal" id="b2">🎈</span></div><div class="hs" id="b3" style="margin-top:6px">ESVAZIAM · MAS CONTINUAM LÁ</div>'),
 holo('H4',25.98,31.1,'<div class="hl" style="font-size:56px" id="s1">📡 SINAL</div><div class="hs" id="s2" style="margin-top:14px">→ SÓ A CÉLULA DE GORDURA DAQUELE LUGAR</div>'),
 holo('H4b',33.3,36.56,'<div class="ring" id="r4" style="left:250px;top:-40px;width:360px;height:360px"></div><div class="hs" id="a1">PROCESSO NATURAL DO CORPO</div><div class="hl" style="font-size:84px;margin-top:10px" id="a2">APOPTOSE</div>'),
 holo('H5',36.56,44.3,'<div class="hs" id="e1">FASE 2 · 76 PESSOAS · 2025</div><div style="margin-top:18px" id="ppl">'+''.join(f'<span class="pp" id="pp{i}">👤</span>' for i in range(10))+'</div><div class="hl" style="font-size:56px;margin-top:14px" id="e2">~7 EM CADA 10</div>'),
 holo('H5b',46.9,50.54,'<div class="hs" id="q1">≥ 150 mL ≈ UM COPINHO 🥛</div><div><span class="card ok" id="q2">REMÉDIO: ~7 EM 10</span></div><div><span class="card no" id="q3">PLACEBO: NINGUÉM</span></div>'),
 holo('H6',54.5,56.7,'<div><span class="card no" id="f1">FDA ❌</span><span class="card no" id="f2">ANVISA ❌</span></div><div class="hs" id="f3" style="margin-top:10px">NENHUM PAÍS APROVOU</div>'),
 holo('H6b',59.6,63.04,'<div class="ring" id="r6" style="left:260px;top:-30px;width:340px;height:340px"></div><div class="hl" style="font-size:120px" id="y27">2027</div><div class="hs" id="y2">PREVISÃO DOS RESULTADOS · FASE 3</div>'),
 holo('H7',67.3,70.82,'<div><span class="card no" id="w1">⚠️ ORIGEM DESCONHECIDA</span></div><div class="hs" id="w2" style="margin-top:12px">NÃO DÁ PRA SABER O QUE TEM DENTRO</div>'),
 holo('H8',70.82,77.88,'<div><span class="card ok" id="z1" style="font-size:34px">💡 IDEIA PROMISSORA</span></div><div><span class="card" id="z2" style="font-size:34px">🔬 CIÊNCIA EM TESTE</span></div><div><span class="card no" id="z3" style="font-size:34px">NÃO É TRATAMENTO</span></div>')]
H=f'''<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script><style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{T}" data-width="1080" data-height="1920">
<div id="cam"><video id="bg" class="clip" data-start="0" data-duration="{T}" src="assets/bg.mp4" muted></video></div>
<div id="tsh" class="clip" data-start="0" data-duration="{T}"></div><div id="bsh" class="clip" data-start="0" data-duration="{T}"></div>
{chr(10).join(HD)}
{chr(10).join(HO)}
{BR}
<div id="st1" class="clip stamp" data-start="52.98" data-duration="1.5" style="top:1080px"><span>NÃO <b>APROVADO</b> · EM NENHUM PAÍS</span></div>
<div id="st2" class="clip stamp" data-start="57.78" data-duration="1.82" style="top:1080px"><span>FASE 3 <b>EM ANDAMENTO</b></span></div>
<div id="cta" class="clip" data-start="77.88" data-duration="{round(T-77.88,2)}"><span>Salva + segue 🔖</span></div>
{chr(10).join(caps)}
<div id="flash" class="clip" data-start="0" data-duration="{T}"></div>
<div id="frame" class="clip" data-start="0" data-duration="{T}"></div>
<div id="tag" class="clip" data-start="0" data-duration="{T}"><span class="d"></span>OBOLARI ACADEMY<span class="c">· CIÊNCIA</span></div>
<div id="foot" class="clip" data-start="0" data-duration="{T}">@OBOLARI_ACADEMY · CONTEÚDO EDUCATIVO · NÃO É RECOMENDAÇÃO MÉDICA</div>
</div><script>
const tl=gsap.timeline({{paused:true}});
tl.set("#flash",{{opacity:0}},0);
'''
for h,t in HS: H+=f'tl.fromTo("{h} .m",{{y:30,opacity:0,scale:1.15}},{{y:0,opacity:1,scale:1,duration:0.3,ease:"power3.out"}},{t});\n'
HOT=[('#H0',0.3),('#H1',6.28),('#H2',9.46),('#H3',21.3),('#H4',25.98),('#H4b',33.3),('#H5',36.56),('#H5b',46.9),('#H6',54.5),('#H6b',59.6),('#H7',67.3),('#H8',70.82)]
for h,t in HOT:
    H+=f'tl.fromTo("{h} .hin",{{opacity:0,scaleY:0.04}},{{opacity:1,scaleY:1,duration:0.28,ease:"expo.out"}},{t});\n'
    H+=f'tl.fromTo("{h} .hin",{{opacity:0.35}},{{opacity:1,duration:0.05,repeat:4,yoyo:true,immediateRender:false}},{t+0.3});\n'
    H+=f'tl.fromTo("{h} .scan",{{y:-20}},{{y:20,duration:1.2,repeat:2,yoyo:true,ease:"none"}},{t});\n'
    H+=f'tl.fromTo("#flash",{{opacity:0.2}},{{opacity:0,duration:0.18,immediateRender:false}},{t});\n'
for r,t,d in [('#r1',6.28,3.1),('#r4',33.3,3.2),('#r6',59.6,3.4)]:
    H+=f'tl.fromTo("{r}",{{rotation:0}},{{rotation:200,duration:{d},ease:"none"}},{t});\n'
def pop(sel,t,dx=0): return f'tl.fromTo("{sel}",{{opacity:0,scale:0.3{",x:"+str(dx) if dx else ""}}},{{opacity:1,scale:1{",x:0" if dx else ""},duration:0.3,ease:"back.out(2.2)"}},{t});\n'
def fade(sel,t): return f'tl.fromTo("{sel}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.3}},{t});\n'
def shake(sel,t): return f'tl.fromTo("{sel}",{{x:0}},{{x:-12,duration:0.05,yoyo:true,repeat:5,immediateRender:false}},{t});\n'
def stamp(n,t): return f'tl.fromTo("#flash",{{opacity:0.35}},{{opacity:0,duration:0.25,immediateRender:false}},{t});\ntl.fromTo("#{n} span",{{scale:3,opacity:0}},{{scale:1,opacity:1,duration:0.25,ease:"power3.in"}},{t});\n'
H+=pop('#o1',1.28,-150)+shake('#o1',2.46)+pop('#o2',4.94,150)
H+=pop('#cbl',6.72)+fade('#cb2',7.9)
H+=pop('#p1',12.18,-150)+shake('#p1',13.34)+pop('#p2',14.68,150)+fade('#p3',16.36)
H+=''.join(pop(f'#b{i}',21.4+i*0.1) for i in range(3))
H+='tl.to(["#b0","#b1","#b2"],{scale:0.45,duration:0.5,ease:"power2.in"},22.36);\n'+fade('#b3',23.84)
H+='tl.to(["#b0","#b1","#b2"],{scale:1,duration:0.5,ease:"back.out(2)"},25.06);\n'
H+=pop('#s1',26.4)+fade('#s2',29.7)
H+=fade('#a1',33.62)+pop('#a2',35.36)
H+=fade('#e1',38.68)+''.join(pop(f'#pp{i}',39.72+i*0.05) for i in range(10))
H+=''.join(f'tl.fromTo("#pp{i}",{{opacity:0.35,filter:"grayscale(1)"}},{{opacity:1,filter:"grayscale(0)",scale:1.15,duration:0.15,immediateRender:false}},{round(41.56+i*0.08,2)});\n' for i in range(7))
H+=pop('#e2',42.26)
H+=fade('#q1',46.96)+pop('#q2',47.6,-150)+pop('#q3',49.44,150)
H+=stamp('st1',52.98)
H+=pop('#f1',54.94,-120)+pop('#f2',55.9,120)+fade('#f3',56.1)
H+=stamp('st2',57.78)
H+=pop('#y27',61.72)+fade('#y2',60.1)
H+=pop('#w1',67.42)+shake('#w1',67.9)+fade('#w2',69.26)
H+=pop('#z1',71.88,-150)+pop('#z2',75.12,150)+pop('#z3',76.84,-150)
for n,a,b in BRL:
    H+=f'tl.fromTo("#br{n} img",{{scale:1.3,opacity:0,filter:"blur(12px)"}},{{scale:1.12,opacity:1,filter:"blur(0px)",duration:0.28,ease:"power3.out"}},{a});\n'
    H+=f'tl.to("#br{n} img",{{scale:1.0,duration:{round(b-a-0.28,2)},ease:"none"}},{a+0.28});\n'
    H+=f'tl.fromTo("#flash",{{opacity:0.25}},{{opacity:0,duration:0.15,immediateRender:false}},{a});\n'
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
H+='''tl.fromTo("#cta span",{scale:0.6,opacity:0},{scale:1,opacity:1,duration:0.4,ease:"back.out(2.2)"},78.0);
tl.to("#cta span",{scale:1.06,duration:0.45,yoyo:true,repeat:2,ease:"sine.inOut"},78.5);
'''+'\n'.join(js)+'''
window.__timelines["main"]=tl;tl.seek(0);
</script></body></html>'''
open('hf/index.html','w').write(H);print('ok',len(groups))
