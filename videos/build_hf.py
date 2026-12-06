import json,re,html,os,sys
D=sys.argv[1]; os.chdir(D)
SPEC=json.load(open('spec.json'))
W=json.load(open('vwords.json'))
T=round(W[-1]['e']+0.9,2)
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
    spans=''.join(f'<span class="{"k" if re.sub(chr(39)+r"|[,.?!:%]","",w["w"]) in KEY else ""}" id="c{gi}_{j}">{html.escape(w["w"])}</span> ' for j,w in enumerate(g))
    caps.append(f'<div id="cg{gi}" class="clip cap" data-start="{a:.2f}" data-duration="{max(0.2,b-a):.2f}">{spans}</div>')
    for j,w in enumerate(g): js.append(f'tl.fromTo("#c{gi}_{j}",{{opacity:0.25,y:8}},{{opacity:1,y:0,duration:0.12}},{w["s"]:.2f});')
def hd(i,a,b,inner): return f'<div id="h{i}" class="clip hd" data-start="{a}" data-duration="{round(b-a,2)}">{inner}</div>'
HD=''.join(hd(i,a,b,inner) for i,(a,b,inner) in enumerate(SPEC['heads']))
OV=''.join(f'<div id="{o["id"]}" class="clip ov" data-start="{o["a"]}" data-duration="{round(o["b"]-o["a"],2)}" style="top:{o.get("top",1180)}px">{o["html"]}</div>' for o in SPEC['ovs'])
ST=''.join(f'<div id="{s["id"]}" class="clip {s.get("cls","stamp")}" data-start="{s["a"]}" data-duration="{round(s["b"]-s["a"],2)}"><span>{s["html"]}</span></div>' for s in SPEC['stamps'])
H=f'''<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script><style>
@font-face{{font-family:"Bric";src:url("assets/fonts/Bric-800.ttf");font-weight:800}}
@font-face{{font-family:"Bric";src:url("assets/fonts/Bric-400.ttf");font-weight:400}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:#0E0E0E}}
#root{{position:relative;width:1080px;height:1920px;font-family:"Bric",sans-serif;color:#fff;overflow:hidden}}
#bg{{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:1}}
#shade{{position:absolute;left:0;top:420px;width:1080px;height:1100px;z-index:2;background:linear-gradient(rgba(0,0,0,0) 52%,rgba(0,0,0,.62) 100%)}}
#tsh{{position:absolute;left:0;top:0;width:1080px;height:430px;z-index:3;background:rgba(14,14,14,.6)}}
#bsh{{position:absolute;left:0;top:1520px;width:1080px;height:400px;z-index:3;background:rgba(14,14,14,.66)}}
#frame{{position:absolute;inset:26px;z-index:9;border:4px solid #CBEF4B;border-radius:34px;box-shadow:0 0 0 40px #0E0E0E}}
#tag{{position:absolute;z-index:9;top:84px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:14px;font-weight:800;font-size:25px;letter-spacing:7px}}
#tag .d{{width:17px;height:17px;border-radius:50%;background:#CBEF4B;box-shadow:0 0 14px #CBEF4B}}#tag .c{{color:#CBEF4B}}
.hd{{position:absolute;z-index:6;left:44px;right:44px;top:152px;height:268px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
.hd .s{{font-weight:400;font-size:40px;color:#F2EFE6;margin-top:10px;line-height:1.2}}
.hd .m{{font-weight:800;font-size:78px;line-height:1.04;letter-spacing:-2px}}
.hd .m span,.hd .s span{{color:#CBEF4B}}
.cap{{position:absolute;z-index:6;left:58px;right:58px;top:1558px;text-align:center;font-weight:800;font-size:58px;line-height:1.1;letter-spacing:-1px;text-shadow:0 4px 18px rgba(0,0,0,.85)}}
.cap .k{{color:#CBEF4B}}
.ov{{position:absolute;z-index:5;left:56px;right:56px;text-align:center}}
.chips{{display:flex;flex-direction:column;gap:15px;align-items:center}}
.pill{{display:inline-block;background:rgba(14,14,14,.88);border:3px solid #CBEF4B;font-weight:800;font-size:42px;padding:12px 26px;border-radius:18px;box-shadow:8px 8px 0 rgba(0,0,0,.55)}}
.pill b{{color:#CBEF4B}} .pill.v{{border-color:#7B5CFF}} .pill.v b{{color:#7B5CFF}} .pill.r{{border-color:#E53935}} .pill.r b{{color:#E53935}}
.pill.z{{border-color:#3D7BFF}} .pill.z b{{color:#3D7BFF}}
.big{{font-weight:800;font-size:160px;line-height:1;text-shadow:0 10px 40px rgba(0,0,0,.65)}}
.flags{{display:flex;gap:18px;justify-content:center;align-items:stretch}}
.flag{{flex:1;background:rgba(14,14,14,.9);border:3px solid #fff;border-radius:18px;padding:16px 10px;box-shadow:8px 8px 0 rgba(0,0,0,.5)}}
.flag .t{{font-weight:800;font-size:36px;letter-spacing:1px}} .flag .u{{font-weight:400;font-size:32px;color:#CBEF4B;margin-top:6px}}
.beads{{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;background:rgba(14,14,14,.84);padding:16px;border-radius:22px;max-width:780px;margin:0 auto}}
.beads i{{display:block;width:58px;height:58px;border-radius:50%;box-shadow:inset -6px -6px 0 rgba(0,0,0,.22)}}
.stamp{{position:absolute;z-index:7;left:0;right:0;top:830px;text-align:center}}
.stamp span{{display:inline-block;background:#CBEF4B;color:#141414;font-weight:800;font-size:118px;padding:8px 38px;border-radius:24px;transform:rotate(-4deg);box-shadow:0 20px 60px rgba(0,0,0,.6)}}
.stampr{{position:absolute;z-index:7;left:0;right:0;top:830px;text-align:center}}
.stampr span{{display:inline-block;border:9px solid #E53935;color:#fff;background:rgba(14,14,14,.9);font-weight:800;font-size:82px;padding:12px 32px;border-radius:20px;transform:rotate(-5deg)}}
#flash{{position:absolute;inset:0;z-index:8;background:#fff;opacity:0}}
#cta{{position:absolute;z-index:6;left:0;right:0;top:1250px;text-align:center}}
#cta span{{display:inline-block;background:#CBEF4B;color:#141414;font-weight:800;font-size:64px;padding:16px 42px;border-radius:60px;box-shadow:0 0 50px rgba(203,239,75,.55)}}
#endp{{position:absolute;z-index:7;left:0;right:0;top:1300px;text-align:center}}
#endp span{{display:inline-block;background:#141414;color:#CBEF4B;border:3px solid #CBEF4B;font-weight:800;font-size:48px;padding:12px 32px;border-radius:50px}}
#foot{{position:absolute;z-index:9;top:1812px;left:0;right:0;text-align:center;font-weight:400;font-size:21px;letter-spacing:2px;color:rgba(255,255,255,.78)}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{T}" data-width="1080" data-height="1920" data-fps="30">
<video id="bg" class="clip" data-start="0" data-duration="{T}" src="assets/bg.mp4" muted></video>
<div id="shade" class="clip" data-start="0" data-duration="{T}"></div>
<div id="tsh" class="clip" data-start="0" data-duration="{T}"></div><div id="bsh" class="clip" data-start="0" data-duration="{T}"></div>
{HD}
{OV}
{ST}
{SPEC.get('extra','')}
<div id="cta" class="clip" data-start="{SPEC['cta'][0]}" data-duration="{round(SPEC['cta'][1]-SPEC['cta'][0],2)}"><span>{SPEC['ctatext']}</span></div>
<div id="endp" class="clip" data-start="{SPEC['endp'][0]}" data-duration="{round(SPEC['endp'][1]-SPEC['endp'][0],2)}"><span>@obolari_academy</span></div>
{chr(10).join(caps)}
<div id="flash" class="clip" data-start="0" data-duration="{T}"></div>
<div id="frame" class="clip" data-start="0" data-duration="{T}"></div>
<div id="tag" class="clip" data-start="0" data-duration="{T}"><span class="d"></span>OBOLARI ACADEMY<span class="c">· {SPEC['serie']}</span></div>
<div id="foot" class="clip" data-start="0" data-duration="{T}">@OBOLARI_ACADEMY · CONTEÚDO EDUCATIVO · NÃO É RECOMENDAÇÃO MÉDICA</div>
</div><script>
const tl=gsap.timeline({{paused:true}});
tl.set("#flash",{{opacity:0}},0);
tl.fromTo("#h0 .m",{{scale:1.55,opacity:0}},{{scale:1,opacity:1,duration:0.32,ease:"power4.out"}},0.0);
tl.fromTo("#h0 .s",{{opacity:0}},{{opacity:1,duration:0.3}},{SPEC['heads'][0][0]+1.5});
tl.fromTo("#flash",{{opacity:0.55}},{{opacity:0,duration:0.26}},0.0);
'''
for i,(a,b,_) in enumerate(SPEC['heads']):
    if i==0: continue
    H+=f'tl.fromTo("#h{i}",{{y:28,opacity:0}},{{y:0,opacity:1,duration:0.3,ease:"power3.out"}},{a});\n'
S=json.load(open('scenes.json'))
skip=set(round(x,2) for x in SPEC.get('noflash',[]))
for s_ in S[1:]:
    if round(s_[0],2) not in skip: H+=f'tl.fromTo("#flash",{{opacity:0.16}},{{opacity:0,duration:0.15}},{s_[0]});\n'
    H+=f'tl.fromTo("#bg",{{scale:1.1}},{{scale:1.0,duration:1.1,ease:"power2.out"}},{s_[0]});\n'
for o in SPEC['ovs']:
    H+=f'tl.fromTo("#{o["id"]}",{{opacity:0,x:180}},{{opacity:1,x:0,duration:0.32,ease:"back.out(1.7)"}},{o["a"]});\n'
for s in SPEC['stamps']:
    H+=f'tl.fromTo("#flash",{{opacity:0.65}},{{opacity:0,duration:0.28}},{s["a"]});\n'
    H+=f'tl.fromTo("#{s["id"]} span",{{scale:2.8,opacity:0}},{{scale:1,opacity:1,duration:0.24,ease:"power3.in"}},{s["a"]});\n'
    H+=f'tl.fromTo("#bg",{{x:0}},{{x:-22,duration:0.04,yoyo:true,repeat:3}},{s["a"]+0.2});\n'
H+=SPEC.get('js','')
H+=f'''
tl.fromTo("#cta span",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.4,ease:"back.out(2.2)"}},{SPEC['cta'][0]});
tl.to("#cta span",{{scale:1.06,duration:0.45,yoyo:true,repeat:2,ease:"sine.inOut"}},{SPEC['cta'][0]+0.5});
tl.fromTo("#endp span",{{scale:0.7,opacity:0}},{{scale:1,opacity:1,duration:0.35,ease:"back.out(2)"}},{SPEC['endp'][0]});
'''
H+='\n'.join(js)+'''
window.__timelines=window.__timelines||{};window.__timelines["main"]=tl;tl.seek(0);
</script></body></html>'''
os.makedirs('hf/assets',exist_ok=True)
open('hf/index.html','w').write(H)
print('ok groups',len(groups),'T',T)
