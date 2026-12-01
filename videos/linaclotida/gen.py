import json,re,html,sys,importlib.util,os
name=sys.argv[1]; K=1.03
spec=importlib.util.spec_from_file_location('c',f'/tmp/w/{name}/cfg.py'); C=importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
W=json.load(open(f'/tmp/w/a/{name}_w2.json')); T=C.T
def s(t): return round(t/K,2)
words=[];skip=set()
for i,w in enumerate(W):
    if i in skip: continue
    t=w['w']; n=W[i+1]['w'] if i+1<len(W) else ''
    for (a,b),r in C.JOIN.items():
        if t==a and n==b: t=r; skip.add(i+1)
    t=C.REP.get(t,t)
    if t: words.append({'w':t,'s':w['s']})
groups=[];cur=[]
for w in words:
    cur.append(w)
    if len(cur)==3 or re.search(r'[,.?!:…]$',w['w']): groups.append(cur);cur=[]
if cur: groups.append(cur)
caps=[];js=[]
for gi,g in enumerate(groups):
    a=g[0]['s']; b=groups[gi+1][0]['s'] if gi+1<len(groups) else T-0.05
    spans=''.join(f'<span class="{"k" if re.sub(r"[,.?!:…]","",w["w"]).lower() in C.KEY else ""}" id="c{gi}_{j}">{html.escape(w["w"])}</span> ' for j,w in enumerate(g))
    caps.append(f'<div id="cg{gi}" class="clip cap" data-start="{a:.2f}" data-duration="{max(0.1,b-a):.2f}">{spans}</div>')
    for j,w in enumerate(g): js.append(f'tl.fromTo("#c{gi}_{j}",{{opacity:0.3,scale:0.9}},{{opacity:1,scale:1,duration:0.1}},{w["s"]:.2f});')
el=[];anim=[]
for k,(a,b,inner,kind,top) in enumerate(C.EL):
    a,b=s(a),s(min(b,T*K)); i=f'e{k}'
    st=f'top:{top}px' if top is not None else ''
    if kind=='hd': el.append(f'<div id="{i}" class="clip hd" data-start="{a}" data-duration="{round(b-a,2)}">{inner}</div>'); anim.append(f'tl.fromTo("#{i}",{{y:40,opacity:0,scale:1.15}},{{y:0,opacity:1,scale:1,duration:0.35,ease:"power3.out"}},{a});')
    elif kind=='pill': el.append(f'<div id="{i}" class="clip ov" data-start="{a}" data-duration="{round(b-a,2)}" style="{st}">{inner}</div>'); anim.append(f'tl.fromTo("#{i}",{{opacity:0,x:220}},{{opacity:1,x:0,duration:0.35,ease:"back.out(1.8)"}},{a});')
    elif kind=='pop': el.append(f'<div id="{i}" class="clip ov" data-start="{a}" data-duration="{round(b-a,2)}" style="{st}">{inner}</div>'); anim.append(f'tl.fromTo("#{i}",{{opacity:0,scale:2.2}},{{opacity:1,scale:1,duration:0.35,ease:"power4.out"}},{a});tl.fromTo("#flash",{{opacity:0.6}},{{opacity:0,duration:0.3}},{a});')
    elif kind=='drop': el.append(f'<div id="{i}" class="clip ov" data-start="{a}" data-duration="{round(b-a,2)}" style="{st}">{inner}</div>'); anim.append(f'tl.fromTo("#{i}",{{opacity:1,y:-1400,rotation:-12}},{{y:0,rotation:0,duration:0.5,ease:"bounce.out"}},{a});')
    elif kind=='stamp': el.append(f'<div id="{i}" class="clip stamp" data-start="{a}" data-duration="{round(b-a,2)}"><span>{inner}</span></div>'); anim.append(f'tl.fromTo("#{i} span",{{scale:3,opacity:0}},{{scale:1,opacity:1,duration:0.25,ease:"power3.in"}},{a+0.05});tl.fromTo("#flash",{{opacity:0.8}},{{opacity:0,duration:0.3}},{a});tl.fromTo("#bg",{{filter:"grayscale(0) brightness(1)"}},{{filter:"grayscale(1) brightness(0.55)",duration:0.12}},{a});tl.to("#bg",{{filter:"grayscale(0) brightness(1)",duration:0.2}},{b});tl.fromTo("#bg",{{x:0}},{{x:-26,duration:0.05,yoyo:true,repeat:5}},{a});')
for (sel,a,to,dur) in C.COUNT:
    anim.append(f'tl.fromTo("{sel}",{{textContent:0}},{{textContent:{to},duration:{dur},ease:"power2.out",snap:{{textContent:1}}}},{s(a)});')
S=json.load(open(f'/tmp/w/{name}/scenes_s.json'))
for sc in S[1:]: anim.append(f'tl.fromTo("#flash",{{opacity:0.25}},{{opacity:0,duration:0.16}},{sc[0]});')
for t in C.PUNCH: anim.append(f'tl.fromTo("#bg",{{scale:1.09}},{{scale:1,duration:0.35,ease:"power2.out"}},{s(t)});')
H=f'''<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script><style>
@font-face{{font-family:"Bric";src:url("assets/b1.ttf");font-weight:700}}
@font-face{{font-family:"Bric";src:url("assets/b2.ttf");font-weight:800}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:#0E0E0E}}
#root{{position:relative;width:1080px;height:1920px;font-family:"Bric",sans-serif;color:#fff;overflow:hidden}}
#bg{{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:1}}
#shade{{position:absolute;left:0;top:420px;width:1080px;height:1100px;z-index:2;background:linear-gradient(rgba(0,0,0,0) 55%,rgba(0,0,0,.6) 100%)}}
#tsh{{position:absolute;left:0;top:0;width:1080px;height:430px;z-index:3;background:rgba(0,0,0,.55)}} #bsh{{position:absolute;left:0;top:1520px;width:1080px;height:400px;z-index:3;background:rgba(0,0,0,.6)}}
#frame{{position:absolute;inset:26px;z-index:9;border:4px solid #CBEF4B;border-radius:34px;box-shadow:0 0 0 40px #0E0E0E}}
#tag{{position:absolute;z-index:9;top:80px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:16px;font-weight:700;font-size:26px;letter-spacing:8px}}
#tag .d{{width:18px;height:18px;border-radius:50%;background:#CBEF4B;box-shadow:0 0 14px #CBEF4B}}#tag .c{{color:#CBEF4B}}
.hd{{position:absolute;z-index:6;left:40px;right:40px;top:150px;height:260px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
.hd .s{{font-weight:700;font-size:42px;color:#F2EFE6}}
.hd .m{{font-weight:800;font-size:80px;line-height:1.02;letter-spacing:-2px}}
.hd span{{color:#CBEF4B}}
.cap{{position:absolute;z-index:6;left:60px;right:60px;top:1555px;text-align:center;font-weight:800;font-size:60px;line-height:1.1;letter-spacing:-1px;text-shadow:0 4px 18px rgba(0,0,0,.8)}}
.cap span{{display:inline-block}} .cap .k{{color:#CBEF4B}}
.ov{{position:absolute;z-index:5;left:50px;right:50px;top:1200px;text-align:center}}
.pill{{display:inline-block;background:rgba(14,14,14,.86);border:3px solid #CBEF4B;font-weight:800;font-size:44px;padding:12px 28px;border-radius:18px;margin:6px 0}}
.pill b{{color:#CBEF4B}} .pill.v{{border-color:#B388FF}} .pill.v b{{color:#B388FF}}
.big{{font-weight:800;font-size:160px;line-height:1;text-shadow:0 10px 40px rgba(0,0,0,.7)}} .big b{{color:#CBEF4B}}
.beads{{display:flex;flex-wrap:wrap;justify-content:center;gap:12px;background:rgba(14,14,14,.82);padding:18px;border-radius:22px;max-width:820px;margin:0 auto}} .beads i{{display:flex;align-items:center;justify-content:center;width:72px;height:72px;border-radius:50%;box-shadow:inset -6px -6px 0 rgba(0,0,0,.2);font-style:normal;font-weight:800;font-size:28px;color:#141414}}
.stamp{{position:absolute;z-index:7;left:0;right:0;top:820px;text-align:center}}
.stamp span{{display:inline-block;background:#CBEF4B;color:#141414;font-weight:800;font-size:140px;padding:6px 40px;border-radius:24px;transform:rotate(-4deg);box-shadow:0 20px 60px rgba(0,0,0,.6)}}
#flash{{position:absolute;inset:0;z-index:8;background:#fff;opacity:0}}
#foot{{position:absolute;z-index:9;top:1800px;left:0;right:0;text-align:center;font-weight:700;font-size:20px;letter-spacing:2px;color:rgba(255,255,255,.75)}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{T}" data-width="1080" data-height="1920">
<video id="bg" class="clip" data-start="0" data-duration="{T}" src="assets/bg.mp4" muted></video>
<div id="shade" class="clip" data-start="0" data-duration="{T}"></div>
<div id="tsh" class="clip" data-start="0" data-duration="{T}"></div><div id="bsh" class="clip" data-start="0" data-duration="{T}"></div>
{chr(10).join(el)}
{chr(10).join(caps)}
<div id="flash" class="clip" data-start="0" data-duration="{T}"></div>
<div id="frame" class="clip" data-start="0" data-duration="{T}"></div>
<div id="tag" class="clip" data-start="0" data-duration="{T}"><span class="d"></span>OBOLARI ACADEMY<span class="c">· PEPTÍDEOS · {C.SERIE}</span></div>
<div id="foot" class="clip" data-start="0" data-duration="{T}">@OBOLARI_ACADEMY · CONTEÚDO EDUCATIVO · NÃO É RECOMENDAÇÃO MÉDICA</div>
</div><script>
const tl=gsap.timeline({{paused:true}});
tl.set("#flash",{{opacity:0}},0);
tl.fromTo("#flash",{{opacity:0.6}},{{opacity:0,duration:0.3}},0);
{chr(10).join(anim)}
{chr(10).join(js)}
window.__timelines=window.__timelines||{{}};window.__timelines["main"]=tl;tl.seek(0);
</script></body></html>'''
os.makedirs(f'/tmp/w/{name}/hf/assets',exist_ok=True)
open(f'/tmp/w/{name}/hf/index.html','w').write(H); print('ok',len(groups),len(el))
