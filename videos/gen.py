import json,re,html,sys,os
d=sys.argv[1]
W=json.load(open(f'{d}/in/vwords.json')); T=90.0
SPEC=json.load(open(f'{d}/spec.json'))
rep=SPEC.get('rep',{})
words=[]
for w in W:
    t=rep.get(w['w'],w['w'])
    if t=='': continue
    words.append({'w':t,'s':w['s']})
groups=[];cur=[]
for w in words:
    cur.append(w)
    if len(cur)==3 or re.search(r'[,.?!:]$',w['w']): groups.append(cur);cur=[]
if cur: groups.append(cur)
KEY=set(SPEC['key'])
caps=[];js=[]
for gi,g in enumerate(groups):
    a=g[0]['s']; b=groups[gi+1][0]['s'] if gi+1<len(groups) else T-0.1
    spans=''.join(f'<span class="{"k" if w["w"].strip(".,?!:") in KEY else ""}" id="c{gi}_{j}">{html.escape(w["w"])}</span> ' for j,w in enumerate(g))
    caps.append(f'<div id="cg{gi}" class="clip cap" data-start="{a:.2f}" data-duration="{b-a:.2f}">{spans}</div>')
    for j,w in enumerate(g): js.append(f'tl.fromTo("#c{gi}_{j}",{{opacity:0.25,y:8}},{{opacity:1,y:0,duration:0.12}},{w["s"]:.2f});')
def blk(id,a,b,inner,cls='hd'): return f'<div id="{id}" class="clip {cls}" data-start="{a}" data-duration="{round(b-a,2)}">{inner}</div>'
HD=''.join(blk(h['id'],h['a'],h['b'],h['html']) for h in SPEC['hd'])
OV=''.join(f'<div id="{o["id"]}" class="clip ov" data-start="{o["a"]}" data-duration="{round(o["b"]-o["a"],2)}" style="top:{o.get("top",1060)}px">{o["html"]}</div>' for o in SPEC['ov'])
ST=''.join(f'<div id="{s["id"]}" class="clip stamp" data-start="{s["a"]}" data-duration="{round(s["b"]-s["a"],2)}"><span>{s["t"]}</span></div>' for s in SPEC['stamp'])
CSS='''
@font-face{font-family:"Bric";src:url("../assets/fonts/BricolageGrotesque-Bold.ttf");font-weight:700}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:transparent}
#root{position:relative;width:1080px;height:1920px;font-family:"Bric",sans-serif;color:#fff;overflow:hidden}
#tsh{position:absolute;left:0;top:0;width:1080px;height:440px;z-index:3;background:linear-gradient(rgba(14,14,14,.82),rgba(14,14,14,.5))}
#bsh{position:absolute;left:0;top:1480px;width:1080px;height:440px;z-index:3;background:linear-gradient(rgba(14,14,14,0),rgba(14,14,14,.78) 30%)}
#frame{position:absolute;inset:26px;z-index:9;border:4px solid #CBEF4B;border-radius:34px;box-shadow:0 0 0 40px #0E0E0E}
#tag{position:absolute;z-index:9;top:78px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:14px;font-weight:700;font-size:25px;letter-spacing:7px}
#tag .d{width:17px;height:17px;border-radius:50%;background:#CBEF4B;box-shadow:0 0 14px #CBEF4B}#tag .c{color:#CBEF4B}
.hd{position:absolute;z-index:6;left:40px;right:40px;top:155px;height:265px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.hd .s{font-weight:700;font-size:40px;color:#F2EFE6;margin-top:10px}
.hd .m{font-weight:700;font-size:82px;line-height:1.02;letter-spacing:-2px}
.hd .m span,.hd .s span{color:#CBEF4B}
.cap{position:absolute;z-index:6;left:60px;right:60px;top:1565px;text-align:center;font-weight:700;font-size:58px;line-height:1.1;letter-spacing:-1px;text-shadow:0 4px 18px rgba(0,0,0,.85)}
.cap .k{color:#CBEF4B}
.ov{position:absolute;z-index:5;left:60px;right:60px;text-align:center}
.chips{display:flex;flex-direction:column;gap:16px;align-items:center}
.pill{display:inline-block;background:rgba(14,14,14,.88);border:3px solid #CBEF4B;font-weight:700;font-size:44px;padding:12px 28px;border-radius:18px;box-shadow:6px 6px 0 rgba(0,0,0,.55)}
.pill b{color:#CBEF4B} .pill.v{border-color:#3D7BFF} .pill.v b{color:#7FB0FF}
.pill.r{border-color:#E53935} .pill.r b{color:#FF8A80}
.row{display:flex;gap:14px;justify-content:center;flex-wrap:wrap}
.big{font-weight:700;font-size:150px;line-height:1;text-shadow:0 10px 40px rgba(0,0,0,.6)}
.beads{display:flex;flex-wrap:wrap;justify-content:center;gap:9px;background:rgba(14,14,14,.82);padding:18px;border-radius:22px;max-width:820px;margin:0 auto}
.beads i{display:block;width:52px;height:52px;border-radius:50%;background:#CBEF4B;box-shadow:inset -6px -6px 0 rgba(0,0,0,.25)}
.zip{display:flex;justify-content:center;align-items:center;gap:0;background:rgba(14,14,14,.86);padding:20px 26px;border-radius:22px;max-width:860px;margin:0 auto}
.zip i{display:block;width:26px;height:56px;margin:0 3px;border-radius:5px;background:#CBEF4B}
.zip i.b{background:#3D7BFF} .zip i.x{background:#E53935}
.stamp{position:absolute;z-index:7;left:0;right:0;top:860px;text-align:center}
.stamp span{display:inline-block;background:#CBEF4B;color:#141414;font-weight:700;font-size:104px;padding:8px 40px;border-radius:24px;transform:rotate(-4deg);box-shadow:0 20px 60px rgba(0,0,0,.6)}
#flash{position:absolute;inset:0;z-index:8;background:#fff;opacity:0}
#cta{position:absolute;z-index:6;left:0;right:0;top:1230px;text-align:center}
#cta span{display:inline-block;background:#CBEF4B;color:#141414;font-weight:700;font-size:62px;padding:18px 44px;border-radius:60px;box-shadow:0 0 50px rgba(203,239,75,.6)}
#foot{position:absolute;z-index:9;top:1808px;left:0;right:0;text-align:center;font-weight:700;font-size:19px;letter-spacing:2px;color:rgba(255,255,255,.8)}
'''
H=f'''<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script><style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{T}" data-width="1080" data-height="1920">
<div id="tsh" class="clip" data-start="0" data-duration="{T}"></div><div id="bsh" class="clip" data-start="0" data-duration="{T}"></div>
{HD}{OV}{ST}
<div id="cta" class="clip" data-start="{SPEC['cta_at']}" data-duration="{round(T-SPEC['cta_at'],2)}"><span>{SPEC['cta']}</span></div>
{chr(10).join(caps)}
<div id="flash" class="clip" data-start="0" data-duration="{T}"></div>
<div id="frame" class="clip" data-start="0" data-duration="{T}"></div>
<div id="tag" class="clip" data-start="0" data-duration="{T}"><span class="d"></span>OBOLARI ACADEMY<span class="c">· {SPEC['serie']}</span></div>
<div id="foot" class="clip" data-start="0" data-duration="{T}">@OBOLARI_ACADEMY · CONTEÚDO EDUCATIVO · NÃO É RECOMENDAÇÃO MÉDICA NEM SUGESTÃO DE USO</div>
</div><script>
const tl=gsap.timeline({{paused:true}});
tl.set("#flash",{{opacity:0}},0);
'''
for h in SPEC['hd']:
    H+=f'tl.fromTo("#{h["id"]} .m",{{y:28,opacity:0,scale:1.12}},{{opacity:1,y:0,scale:1,duration:0.3,ease:"power3.out"}},{h["a"]});\n'
    H+=f'tl.fromTo("#{h["id"]} .s",{{opacity:0}},{{opacity:1,duration:0.3}},{h["a"]+0.25});\n'
S=json.load(open(f'{d}/scenes.json'))
NOFLASH=set(SPEC.get('noflash',[]))
for s_ in S[1:]:
    if s_[0] not in NOFLASH: H+=f'tl.fromTo("#flash",{{opacity:0.18}},{{opacity:0,duration:0.16}},{s_[0]});\n'
for sel,t in SPEC['slide']: H+=f'tl.fromTo("{sel}",{{opacity:0,x:190}},{{opacity:1,x:0,duration:0.32,ease:"back.out(1.8)"}},{t});\n'
for sel,t in SPEC['pop']: H+=f'tl.fromTo("{sel}",{{opacity:0,scale:0.35}},{{opacity:1,scale:1,duration:0.3,ease:"back.out(2.2)"}},{t});\n'
for s in SPEC['stamp']:
    H+=f'tl.fromTo("#flash",{{opacity:0.72}},{{opacity:0,duration:0.3}},{s["a"]});\n'
    H+=f'tl.fromTo("#{s["id"]} span",{{scale:3,opacity:0}},{{scale:1,opacity:1,duration:0.25,ease:"power3.in"}},{s["a"]+0.04});\n'
for c in SPEC.get('count',[]):
    H+=f'tl.set("{c["sel"]}",{{textContent:{c["a0"]},opacity:1,scale:1}},0);\n'
    H+=f'tl.fromTo("{c["sel"]}",{{textContent:{c["a0"]}}},{{textContent:{c["a1"]},duration:{c["dur"]},ease:"power2.out",snap:{{textContent:1}},immediateRender:false}},{c["t"]});\n'
    H+=f'tl.fromTo("{c["sel"]}",{{scale:2.2,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"power4.out",immediateRender:false}},{c["t"]});\n'
for g in SPEC.get('seq',[]):
    for i in range(g['n']):
        H+=f'tl.fromTo("{g["sel"]}{i}",{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:0.16,ease:"back.out(3)"}},{round(g["t"]+i*g["step"],2)});\n'
H+=f'tl.fromTo("#cta span",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.4,ease:"back.out(2.2)"}},{SPEC["cta_at"]});\n'
H+='\n'.join(js)
H+='''
window.__tl=tl;tl.seek(0);
</script></body></html>'''
os.makedirs(f'{d}/hf',exist_ok=True)
open(f'{d}/hf/index.html','w',encoding='utf-8').write(H)
print(d,'html ok · grupos de legenda:',len(groups))
