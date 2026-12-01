import json,re,html,random
random.seed(7)
W=json.load(open('vwords.json')); T=86.0
rep={'Puração':'Coração','guia':'GUIA','socorro,':'socorro,'}
words=[]
for i,w in enumerate(W):
    t=rep.get(w['w'],w['w'])
    if w['w']=='pronto': t='pronto-'
    if w['w']=='Em' and i+1<len(W) and W[i+1]['w']=='dormir': t='Quem'
    if w['w']=='a' and i>0 and W[i-1]['w']=='dormir': t='dormia'
    if w['w']=='dormir' and i>0 and W[i-1]['w']=='Em': continue
    if w['w']=='mando': t='mando o'
    if w['w']=='guia' and i>0 and W[i-1]['w']=='mando': t='guia'
    words.append({'w':t,'s':w['s']})
groups=[];cur=[]
for w in words:
    cur.append(w)
    if len(cur)==3 or re.search(r'[,.?!:]$',w['w']): groups.append(cur);cur=[]
if cur: groups.append(cur)
KEY={'29','normal,','normal.','braço','mexia.','falar','embaçada.','AVC,','anos.','ilustrativa,','Coração','pergunta','noite?','4','5','horas,','menos.','treinar.','Espera,','importa?','sono,','cair.','descanso','vasos.','pouco,','alta','cérebro.','2023,','3','vezes','AVC.','medo.','respeito','treino.','8','7','9','braço','rosto','caído','fala','enrolada,','visão','turva?','SAMU','192','minuto','orgulha','GUIA'}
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
#flash{{position:absolute;inset:0;z-index:8;background:#fff;opacity:0}}
#cta{{position:absolute;z-index:6;left:0;right:0;top:1230px;text-align:center}}
#cta span{{display:inline-block;background:#CBEF4B;color:#141414;font-weight:800;font-size:70px;padding:18px 46px;border-radius:60px;box-shadow:0 0 50px rgba(203,239,75,.6)}}
#foot{{position:absolute;z-index:9;top:1800px;left:0;right:0;text-align:center;font-weight:700;font-size:20px;letter-spacing:2px;color:rgba(255,255,255,.75)}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{T}" data-width="1080" data-height="1920">
<video id="bg" class="clip" data-start="0" data-duration="{T}" src="assets/bg.mp4" muted></video>
<div id="shade" class="clip" data-start="0" data-duration="{T}"></div>
<div id="tsh" class="clip" data-start="0" data-duration="{T}"></div><div id="bsh" class="clip" data-start="0" data-duration="{T}"></div>
{hd('h0',0,8.1,'<div class="m"><span style="font-size:150px">29</span> anos.<br>Saudável. 💪</div>')}
<div id="o0" class="clip ov" data-start="1.3" data-duration="6.8" style="top:1020px"><div class="chips"><span class="pill" id="o0a">🚭 sem cigarro · sem álcool</span><span class="pill" id="o0b">🏋️ academia <b>3× por semana</b></span><span class="pill" id="o0c">✅ pressão, colesterol e peso <b>normais</b></span></div></div>
{hd('h1',8.1,19.5,'<div class="m">Até que,<br><span>numa manhã…</span></div>')}
<div id="o1" class="clip ov" data-start="9.6" data-duration="6.9" style="top:1060px"><div class="chips"><span class="pill v" id="o1a">💪 braço direito <b>não se mexia</b></span><span class="pill v" id="o1b">🗣️ <b>dificuldade</b> para falar</span><span class="pill v" id="o1c">👁️ visão <b>embaçada</b></span></div></div>
<div id="stamp2" class="clip" data-start="16.9" data-duration="2.6"><span>AVC <b>AOS 29</b></span></div>
<div id="o1d" class="clip ov" data-start="19.5" data-duration="3.8" style="top:1180px"><span class="pill">📖 história <b>ilustrativa</b>, mas acontece mais do que se imagina</span></div>
{hd('h2',19.5,30.9,'<div class="m">Os exames<br>vieram <span>normais</span></div>')}
<div id="o2" class="clip ov" data-start="24.9" data-duration="3.0"><div class="chips" style="flex-direction:row;flex-wrap:wrap;justify-content:center;gap:12px"><span class="chip" id="o2a">❤️ coração ✅</span><span class="chip" id="o2b">🩸 sangue ✅</span><span class="chip" id="o2c">🧬 genética ✅</span></div></div>
<div id="o2d" class="clip ov" data-start="28.2" data-duration="2.7"><span class="pill">🩺 até que o neurologista <b>perguntou…</b></span></div>
{hd('h3',30.9,36.6,'<div class="m">“Quantas horas você<br><span>dorme por noite</span>?”</div>')}
<div id="o3" class="clip ov" data-start="32.7" data-duration="3.9" style="top:1100px"><div class="big"><span style="color:#FF6B5E">4–5</span> h</div><span class="pill">“às vezes menos. <b>acordo cedo para treinar</b>”</span></div>
<div id="stamp" class="clip" data-start="36.6" data-duration="1.6"><span>ESPERA…</span></div>
{hd('h4',38.2,49.4,'<div class="m">O sono é o<br><span>descanso dos vasos</span></div>')}
<div id="o4" class="clip ov" data-start="38.3" data-duration="11.1" style="top:1060px"><div class="chips"><span class="pill" id="o4a">😴 dormindo: a pressão <b>costuma cair</b> 📉</span><span class="pill v" id="o4b">⏰ dormindo pouco: pressão <b>alta por mais tempo</b></span><span class="pill v" id="o4c">🧠 com os anos: pesa nos <b>vasos do cérebro</b></span></div></div>
{hd('h5',49.4,59.1,'<div class="m">O estudo<br><span>INTERSTROKE</span> 📊</div><div class="s">Neurology, 2023 · milhares de pessoas</div>')}
<div id="o5" class="clip ov" data-start="54.4" data-duration="4.7" style="top:1060px"><span class="pill">dormir <b>menos de 5 h</b></span><div class="big" style="margin-top:10px">~<span id="n3" style="color:#FF6B5E">1</span>×</div><span class="pill">mais chance de <b>AVC</b></span></div>
{hd('h6',59.1,71.9,'<div class="m">Não é para<br>ter <span>medo</span></div><div class="s">é para respeitar o sono como o treino</div>')}
<div id="o6" class="clip ov" data-start="63.4" data-duration="8.5" style="top:1080px"><div class="big"><span style="color:#CBEF4B">7–9</span> h</div><span class="pill">❤️ o sono é <b>1 dos 8 pilares</b> do coração (AHA)</span></div>
{hd('h7',71.9,80.2,'<div class="m">Guarde estes<br><span>sinais</span> 🚨</div>')}
<div id="o7" class="clip ov" data-start="72.8" data-duration="7.4" style="top:1020px"><div class="chips"><span class="pill v" id="o7a">🙃 rosto ou braço <b>caído de repente</b></span><span class="pill v" id="o7b">🗣️ fala <b>enrolada</b></span><span class="pill v" id="o7c">👁️ visão <b>turva</b></span><span class="chip" id="o7d" style="font-size:56px;border-color:#E53935">📞 SAMU <b style="color:#FF6B5E">192</b> na hora</span></div></div>
{hd('h8',80.2,T,'<div class="m">Manda pra quem<br><span>dorme pouco</span> 📤</div><div class="s">e se orgulha disso</div>')}
<div id="cta" class="clip" data-start="82.7" data-duration="{round(T-82.7,2)}"><span>Comenta GUIA 📩</span></div>
{chr(10).join(caps)}
<div id="flash" class="clip" data-start="0" data-duration="{T}"></div>
<div id="frame" class="clip" data-start="0" data-duration="{T}"></div>
<div id="tag" class="clip" data-start="0" data-duration="{T}"><span class="d"></span>OBOLARI ACADEMY<span class="c">· SONO</span></div>
<div id="foot" class="clip" data-start="0" data-duration="{T}">@OBOLARI_ACADEMY · CONTEÚDO EDUCATIVO · NÃO É RECOMENDAÇÃO MÉDICA</div>
</div><script>
const tl=gsap.timeline({{paused:true}});
tl.set("#flash",{{opacity:0}},0);
tl.fromTo("#h0 .m",{{scale:1.6,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"power4.out"}},0.0);
tl.fromTo("#flash",{{opacity:0.5}},{{opacity:0,duration:0.25}},0.0);
'''
HS=[('#h1',8.1),('#h2',19.5),('#h3',30.9),('#h4',38.2),('#h5',49.4),('#h6',59.1),('#h7',71.9),('#h8',80.2)]
for h,t in HS:
    H+=f'tl.fromTo("{h}",{{y:30,opacity:0}},{{y:0,opacity:1,duration:0.3,ease:"power3.out"}},{t});\n'
S=json.load(open('scenes.json'))
for s_ in S[1:]:
    if s_[0] not in (36.6,): H+=f'tl.fromTo("#flash",{{opacity:0.2}},{{opacity:0,duration:0.16}},{s_[0]});\n'
SL=[('#o0a',1.3),('#o0b',3.1),('#o0c',5.1),('#o1a',9.6),('#o1b',11.6),('#o1c',13.2),('#o1d',19.5),('#o2d',28.2),('#o4a',38.3),('#o4b',42.4),('#o4c',46.8),('#o7a',72.8),('#o7b',74.8),('#o7c',75.6)]
for i,t in SL: H+=f'tl.fromTo("{i}",{{opacity:0,x:200}},{{opacity:1,x:0,duration:0.32,ease:"back.out(1.8)"}},{t});\n'
for i,t in [('#o2a',24.9),('#o2b',25.8),('#o2c',26.7)]:
    H+=f'tl.fromTo("{i}",{{opacity:0,y:-260}},{{opacity:1,y:0,duration:0.45,ease:"bounce.out"}},{t});\n'
H+='''tl.fromTo("#flash",{opacity:0.6},{opacity:0,duration:0.25},0);
tl.fromTo("#h0 .m",{scale:1.6,opacity:0},{scale:1,opacity:1,duration:0.3,ease:"power4.out"},0.0);
tl.fromTo("#h1 .m span",{opacity:0},{opacity:1,duration:0.4},8.4);
tl.fromTo("#stamp2 span",{scale:3,opacity:0,rotation:-15},{scale:1,opacity:1,rotation:-5,duration:0.3,ease:"power3.in"},16.95);
tl.fromTo("#bg",{filter:"grayscale(0) brightness(1)"},{filter:"grayscale(1) brightness(0.55)",duration:0.2},16.9);
tl.to("#bg",{filter:"grayscale(0) brightness(1)",duration:0.3},19.4);
tl.fromTo("#bg",{x:0},{x:-30,duration:0.05,yoyo:true,repeat:5},17.0);
tl.fromTo("#flash",{opacity:0.8},{opacity:0,duration:0.3},17.0);
tl.fromTo("#o3 .big",{scale:2.4,opacity:0},{scale:1,opacity:1,duration:0.3,ease:"power4.out"},32.7);
tl.fromTo("#bg",{x:0},{x:-30,duration:0.05,yoyo:true,repeat:5},36.6);
tl.fromTo("#bg",{filter:"grayscale(0) brightness(1)"},{filter:"grayscale(1) brightness(0.6)",duration:0.15},36.6);
tl.to("#bg",{filter:"grayscale(0) brightness(1)",duration:0.2},38.1);
tl.fromTo("#flash",{opacity:0.8},{opacity:0,duration:0.3},36.6);
tl.fromTo("#stamp span",{scale:3,opacity:0},{scale:1,opacity:1,duration:0.25,ease:"power3.in"},36.65);
tl.fromTo("#o5",{opacity:0},{opacity:1,duration:0.2},54.4);
tl.fromTo("#n3",{textContent:1},{textContent:3,duration:1.4,ease:"power2.out",snap:{textContent:1}},56.0);
tl.fromTo("#o5 .big",{scale:1},{scale:1.15,duration:0.25,yoyo:true,repeat:1},57.4);
tl.fromTo("#o6 .big",{scale:2.2,opacity:0},{scale:1,opacity:1,duration:0.3,ease:"power4.out"},68.4);
tl.fromTo("#o6 .pill",{opacity:0,y:20},{opacity:1,y:0,duration:0.3},64.9);
tl.fromTo("#o7d",{scale:0,opacity:0},{scale:1,opacity:1,duration:0.35,ease:"back.out(3)"},76.6);
tl.to("#o7d",{scale:1.08,duration:0.3,yoyo:true,repeat:5,ease:"sine.inOut"},77.0);
tl.fromTo("#cta span",{scale:0.6,opacity:0},{scale:1,opacity:1,duration:0.4,ease:"back.out(2.2)"},82.7);
'''+'\n'.join(js)+'''
window.__timelines["main"]=tl;tl.seek(0);
</script></body></html>'''
open('hf/index.html','w').write(H);print('ok',len(groups))
