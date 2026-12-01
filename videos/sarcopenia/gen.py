import json,re,html,random
random.seed(7)
W=json.load(open('vwords.json')); T=67.2
rep={'não':'Não','guia,':'GUIA,','Albolari':'Obolari','academia.':'academia.'}
words=[]
for i,w in enumerate(W):
    t=rep.get(w['w'],w['w']) if i==0 or w['w']!='não' else w['w']
    if i==0: t='Não'
    if w['w']=='mando': t='mando o'
    if w['w']=='adiando': t='adiando o'
    words.append({'w':t,'s':w['s']})
groups=[];cur=[]
for w in words:
    cur.append(w)
    if len(cur)==3 or re.search(r'[,.?!:]$',w['w']): groups.append(cur);cur=[]
if cur: groups.append(cur)
KEY={'musculação?','opções.','andador,','tombo,','vaso,','osteoporose.','sarcopenia,','músculo','30,','década.','60,','acelera.','articulações,','ossos','chão,','cadeira','boa.','1990,','Boston','90','8','triplicou.','bengala.','tarde,','idade.','elástico,','leve,','agachar','profissional.','80','hoje.','GUIA,'}
caps=[];js=[]
for gi,g in enumerate(groups):
    a=g[0]['s']; b=groups[gi+1][0]['s'] if gi+1<len(groups) else T-0.1
    spans=''.join(f'<span class="{"k" if w["w"] in KEY else ""}" id="c{gi}_{j}">{html.escape(w["w"])}</span> ' for j,w in enumerate(g))
    caps.append(f'<div id="cg{gi}" class="clip cap" data-start="{a:.2f}" data-duration="{b-a:.2f}">{spans}</div>')
    for j,w in enumerate(g): js.append(f'tl.fromTo("#c{gi}_{j}",{{opacity:0.25,y:8}},{{opacity:1,y:0,duration:0.12}},{w["s"]:.2f});')
beads=''.join(f'<i id="bd{i}" style="background:{c}"></i>' for i,c in enumerate(['#E53935','#F4C430','#CBEF4B','#4FC3F7','#B388FF']*3))
for i in range(0): js.append(f'tl.fromTo("#bd{i}",{{scale:0}},{{scale:1,duration:0.18,ease:"back.out(3)"}},{15.4+i*0.16:.2f});')
def hd(id,a,b,inner): return f'<div id="{id}" class="clip hd" data-start="{a}" data-duration="{round(b-a,2)}">{inner}</div>'
rain=""
H=f'''<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script><style>
@font-face{{font-family:"Bric";src:url("assets/fonts/Bricolage-800.ttf");font-weight:800}}
@font-face{{font-family:"Bric";src:url("assets/fonts/Bricolage-700.ttf");font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:#0E0E0E}}
#root{{position:relative;width:1080px;height:1920px;font-family:"Bric",sans-serif;color:#fff;overflow:hidden}}
#stage{{position:absolute;inset:0;z-index:1}}
#bg{{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:1}}
#shade{{position:absolute;left:0;top:420px;width:1080px;height:1100px;z-index:2;background:linear-gradient(rgba(0,0,0,0) 55%,rgba(0,0,0,.6) 100%)}}
#tsh{{position:absolute;left:0;top:0;width:1080px;height:430px;z-index:3;background:rgba(0,0,0,.55)}} #bsh{{position:absolute;left:0;top:1520px;width:1080px;height:400px;z-index:3;background:rgba(0,0,0,.6)}}
#frame{{position:absolute;inset:26px;z-index:9;border:4px solid #CBEF4B;border-radius:34px;box-shadow:0 0 0 40px #0E0E0E}}
#tag{{position:absolute;z-index:9;top:80px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:16px;font-weight:700;font-size:26px;letter-spacing:8px}}
#tag .d{{width:18px;height:18px;border-radius:50%;background:#CBEF4B;box-shadow:0 0 14px #CBEF4B}}#tag .c{{color:#CBEF4B}}
.hd{{position:absolute;z-index:6;left:40px;right:40px;top:150px;height:260px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
.hd .s{{font-weight:700;font-size:42px;color:#F2EFE6}}
.hd .m{{font-weight:800;font-size:80px;line-height:1;letter-spacing:-2px}}
.hd .m span,.hd .s span{{color:#CBEF4B}}
.cap{{position:absolute;z-index:6;left:60px;right:60px;top:1555px;text-align:center;font-weight:800;font-size:60px;line-height:1.1;letter-spacing:-1px;text-shadow:0 4px 18px rgba(0,0,0,.8)}}
.cap .k{{color:#CBEF4B}}
.ov{{position:absolute;z-index:5;left:60px;right:60px;top:1200px;text-align:center}}
.pill{{display:inline-block;background:rgba(14,14,14,.86);border:3px solid #CBEF4B;font-weight:800;font-size:44px;padding:12px 28px;border-radius:18px}}
.pill b{{color:#CBEF4B}} .pill.v{{border-color:#B388FF}} .pill.v b{{color:#B388FF}}
.big{{font-weight:800;font-size:150px;line-height:1;text-shadow:0 10px 40px rgba(0,0,0,.6)}}
.chips{{display:flex;flex-direction:column;gap:16px;align-items:center}}
.chip{{display:inline-block;background:rgba(14,14,14,.88);border:3px solid #CBEF4B;font-weight:800;font-size:46px;padding:10px 26px;border-radius:16px}}
.arr{{font-weight:800;font-size:60px;color:#CBEF4B}} .beads{{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;background:rgba(14,14,14,.82);padding:18px;border-radius:22px;max-width:760px;margin:0 auto}} .beads i{{display:block;width:62px;height:62px;border-radius:50%;box-shadow:inset -6px -6px 0 rgba(0,0,0,.2)}}
#stamp,#stamp2{{position:absolute;z-index:7;left:0;right:0;top:820px;text-align:center}} #stamp2 span{{display:inline-block;border:8px solid #E53935;color:#fff;background:rgba(14,14,14,.88);font-weight:800;font-size:70px;padding:10px 30px;border-radius:20px;transform:rotate(-5deg)}} #stamp2 b{{color:#E53935}}
#stamp span{{display:inline-block;background:#CBEF4B;color:#141414;font-weight:800;font-size:130px;padding:6px 40px;border-radius:24px;transform:rotate(-4deg);box-shadow:0 20px 60px rgba(0,0,0,.6)}}
.tem{{position:absolute;z-index:7;left:0;right:0;top:760px;text-align:center}} .tem span{{display:inline-block;background:#E53935;color:#fff;font-weight:800;font-size:120px;line-height:1;padding:18px 44px;border-radius:20px;transform:rotate(-3deg);box-shadow:0 20px 60px rgba(0,0,0,.6);letter-spacing:-2px}} .tem i{{font-style:normal;color:#141414;background:#fff;padding:0 16px;border-radius:12px;margin-right:12px}}
#flash{{position:absolute;inset:0;z-index:8;background:#fff;opacity:0}}
#cta{{position:absolute;z-index:6;left:0;right:0;top:1230px;text-align:center}}
#cta span{{display:inline-block;background:#CBEF4B;color:#141414;font-weight:800;font-size:70px;padding:18px 46px;border-radius:60px;box-shadow:0 0 50px rgba(203,239,75,.6)}}
#foot{{position:absolute;z-index:9;top:1800px;left:0;right:0;text-align:center;font-weight:700;font-size:20px;letter-spacing:2px;color:rgba(255,255,255,.75)}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{T}" data-width="1080" data-height="1920">
<video id="bg" class="clip" data-start="0" data-duration="{T}" src="assets/bg.mp4" muted></video>
<div id="shade" class="clip" data-start="0" data-duration="{T}"></div>
<div id="tsh" class="clip" data-start="0" data-duration="{T}"></div><div id="bsh" class="clip" data-start="0" data-duration="{T}"></div>
{hd('h0',0,3.4,'<div class="m">Não gosta de<br><span>musculação</span>? 🏋️</div><div class="s">tudo bem… tem outras opções</div>')}
<div id="t1" class="clip tem" data-start="3.4" data-duration="1.0"><span><i>TEM.</i> ANDADOR.</span></div>
<div id="t2" class="clip tem" data-start="4.4" data-duration="1.0"><span><i>TEM.</i> TOMBO.</span></div>
<div id="t3" class="clip tem" data-start="5.4" data-duration="2.6"><span><i>TEM.</i> AJUDA<br>PRA SENTAR<br>NO VASO.</span></div>
<div id="t4" class="clip tem" data-start="8.0" data-duration="1.2"><span><i>TEM.</i> OSTEO-<br>POROSE.</span></div>
{hd('h1',9.2,21.1,'<div class="m">Isso tem nome:<br><span>sarcopenia</span></div><div class="s">a perda de músculo com a idade</div>')}
<div id="o1" class="clip ov" data-start="14.5" data-duration="6.6" style="top:1100px"><div class="chips"><span class="pill" id="o1a">📉 depois dos <b>30</b>: perde devagar, a cada década</span><span class="pill v" id="o1b">⏩ depois dos <b>60</b>: a perda <b>acelera</b></span></div></div>
{hd('h2',21.1,29.2,'<div class="m">Músculo não é<br>só <span>estética</span></div>')}
<div id="o2" class="clip ov" data-start="23.7" data-duration="5.5" style="top:1060px"><div class="chips"><span class="pill" id="o2a">🦴 segura <b>articulações</b> e protege <b>ossos</b></span><span class="pill" id="o2b">🪑 te levanta do <b>chão, da cadeira e do vaso</b></span></div></div>
<div id="stamp" class="clip" data-start="29.2" data-duration="1.4"><span>A PARTE BOA:</span></div>
{hd('h3',30.6,44.4,'<div class="m">Boston, <span>1990</span> 🔬</div><div class="s">idosos de 90 anos numa casa de repouso</div>')}
<div id="o3" class="clip ov" data-start="33.9" data-duration="4.8"><span class="pill">🏋️ treino de força por <b>8 semanas</b></span></div>
<div id="o3b" class="clip ov" data-start="38.7" data-duration="5.7" style="top:1080px"><div class="big">força <span id="nx" style="color:#CBEF4B">1</span>×</div><span class="pill" id="o3c">🦯 alguns <b>deixaram a bengala</b></span></div>
{hd('h4',44.4,57.1,'<div class="m"><span>Nunca</span> é tarde</div><div class="s">o músculo responde em qualquer idade</div>')}
<div id="o4" class="clip ov" data-start="48.5" data-duration="8.6"><div class="chips" style="flex-direction:row;flex-wrap:wrap;justify-content:center;gap:12px"><span class="chip" id="o4a">🎗️ elástico</span><span class="chip" id="o4b">🏋️ peso leve</span><span class="chip" id="o4c">🪑 agachar na cadeira</span></div><div style="margin-top:14px" id="o4d"><span class="pill">👨‍🏫 com <b>orientação profissional</b></span></div></div>
{hd('h5',57.1,61.2,'<div class="m">O corpo dos <span>80</span><br>começa hoje</div>')}
{hd('h6',61.2,T,'<div class="m">Manda pra quem<br><span>adia o treino</span> 📤</div>')}
<div id="cta" class="clip" data-start="63.7" data-duration="{round(T-63.7,2)}"><span>Comenta GUIA 📩</span></div>
{chr(10).join(caps)}
<div id="flash" class="clip" data-start="0" data-duration="{T}"></div>
<div id="frame" class="clip" data-start="0" data-duration="{T}"></div>
<div id="tag" class="clip" data-start="0" data-duration="{T}"><span class="d"></span>OBOLARI ACADEMY<span class="c">· LONGEVIDADE</span></div>
<div id="foot" class="clip" data-start="0" data-duration="{T}">@OBOLARI_ACADEMY · CONTEÚDO EDUCATIVO · NÃO É RECOMENDAÇÃO MÉDICA</div>
</div><script>
const tl=gsap.timeline({{paused:true}});
tl.set("#flash",{{opacity:0}},0);
tl.fromTo("#h0 .m",{{scale:1.6,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"power4.out"}},0.0);
tl.fromTo("#flash",{{opacity:0.5}},{{opacity:0,duration:0.25}},0.0);
'''
HS=[('#h1',9.2),('#h2',21.1),('#h3',30.6),('#h4',44.4),('#h5',57.1),('#h6',61.2)]
for h,t in HS:
    H+=f'tl.fromTo("{h}",{{y:30,opacity:0}},{{y:0,opacity:1,duration:0.3,ease:"power3.out"}},{t});\n'
S=json.load(open('scenes.json'))
for s_ in S[1:]:
    if s_[0] not in (3.4,4.4,5.4,8.0,29.2): H+=f'tl.fromTo("#flash",{{opacity:0.2}},{{opacity:0,duration:0.16}},{s_[0]});\n'
for i,t in [('#t1',3.4),('#t2',4.4),('#t3',5.4),('#t4',8.0)]:
    H+=f'tl.fromTo("{i} span",{{scale:2.8,opacity:0,rotation:-12}},{{scale:1,opacity:1,rotation:-3,duration:0.22,ease:"power3.in"}},{t});\n'
    H+=f'tl.fromTo("#bg",{{x:0}},{{x:-24,duration:0.04,yoyo:true,repeat:3}},{t+0.2});\n'
    H+=f'tl.fromTo("#flash",{{opacity:0.5}},{{opacity:0,duration:0.2}},{t});\n'
H+='tl.fromTo("#bg",{filter:"grayscale(0) brightness(1)"},{filter:"grayscale(1) brightness(0.55)",duration:0.15},3.4);\ntl.to("#bg",{filter:"grayscale(0) brightness(1)",duration:0.3},9.1);\n'
SL=[('#o1a',14.5),('#o1b',18.6),('#o2a',23.7),('#o2b',26.5),('#o3',33.9),('#o3c',42.3),('#o4d',53.4)]
for i,t in SL: H+=f'tl.fromTo("{i}",{{opacity:0,x:200}},{{opacity:1,x:0,duration:0.32,ease:"back.out(1.8)"}},{t});\n'
for i,t in [('#o4a',50.7),('#o4b',51.3),('#o4c',52.1)]:
    H+=f'tl.fromTo("{i}",{{opacity:0,y:-260}},{{opacity:1,y:0,duration:0.45,ease:"bounce.out"}},{t});\n'
H+='''tl.fromTo("#flash",{opacity:0.6},{opacity:0,duration:0.25},0);
tl.fromTo("#h0 .m",{scale:1.5,opacity:0},{scale:1,opacity:1,duration:0.3,ease:"power4.out"},0.0);
tl.fromTo("#h0 .s",{opacity:0},{opacity:1,duration:0.3},1.4);
tl.fromTo("#h1 .m span",{scale:2.2},{scale:1,duration:0.35,ease:"back.out(2)"},11.6);
tl.fromTo("#flash",{opacity:0.7},{opacity:0,duration:0.3},29.2);
tl.fromTo("#stamp span",{scale:3,opacity:0},{scale:1,opacity:1,duration:0.25,ease:"power3.in"},29.25);
tl.fromTo("#o3b",{opacity:0},{opacity:1,duration:0.2},38.7);
tl.fromTo("#nx",{textContent:1},{textContent:3,duration:2.2,ease:"power2.out",snap:{textContent:1}},39.4);
tl.fromTo("#o3b .big",{scale:1},{scale:1.15,duration:0.25,yoyo:true,repeat:1},41.1);
tl.fromTo("#h5 .m span",{scale:2.4},{scale:1,duration:0.35,ease:"back.out(2)"},58.2);
tl.fromTo("#cta span",{scale:0.6,opacity:0},{scale:1,opacity:1,duration:0.4,ease:"back.out(2.2)"},63.7);
tl.to("#cta span",{scale:1.06,duration:0.45,yoyo:true,repeat:2,ease:"sine.inOut"},64.2);
'''+'\n'.join(js)+'''
window.__timelines["main"]=tl;tl.seek(0);
</script></body></html>'''
open('hf/index.html','w').write(H);print('ok',len(groups))
