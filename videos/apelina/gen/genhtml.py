import json,re,html,sys,importlib.util
d=sys.argv[1]
spec=importlib.util.spec_from_file_location('c',f'{d}/spec.py'); C=importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
W=json.load(open(f'{d}/vwords.json')); T=C.T
words=[]
for w in W:
    t=C.REP.get(w['w'],w['w'])
    if t=='' : 
        if words: words[-1]['w']+=w['w']
        continue
    words.append({'w':t,'s':w['s']})
for i,w in enumerate(words): w['w']=C.FIX.get(i,w['w'])
groups=[];cur=[]
for w in words:
    cur.append(w)
    if len(cur)==3 or re.search(r'[,.?!:]$',w['w']): groups.append(cur);cur=[]
if cur: groups.append(cur)
def isk(t): return re.sub(r'[,.?!:]','',t).lower() in C.KEY
caps=[];js=[]
for gi,g in enumerate(groups):
    a=g[0]['s']; b=groups[gi+1][0]['s'] if gi+1<len(groups) else T-0.1
    spans=''.join(f'<span class="{"k" if isk(w["w"]) else ""}" id="c{gi}_{j}">{html.escape(w["w"])}</span> ' for j,w in enumerate(g))
    caps.append(f'<div id="cg{gi}" class="clip cap" data-start="{a:.2f}" data-duration="{b-a:.2f}">{spans}</div>')
    for j,w in enumerate(g): js.append(f'tl.fromTo("#c{gi}_{j}",{{opacity:0.25,y:8}},{{opacity:1,y:0,duration:0.12}},{w["s"]:.2f});')
CSS=open('/tmp/claude-0/gen/style.css').read()
H=f'''<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script><style>
@font-face{{font-family:"Bric";src:url("assets/fonts/Bric.ttf");font-weight:700 800}}
{CSS}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{T}" data-width="1080" data-height="1920">
<video id="bg" class="clip" data-start="0" data-duration="{T}" src="assets/bg.mp4" muted></video>
<div id="shade" class="clip" data-start="0" data-duration="{T}"></div>
<div id="tsh" class="clip" data-start="0" data-duration="{T}"></div><div id="bsh" class="clip" data-start="0" data-duration="{T}"></div>
{C.BODY}
{chr(10).join(caps)}
<div id="flash" class="clip" data-start="0" data-duration="{T}"></div>
<div id="frame" class="clip" data-start="0" data-duration="{T}"></div>
<div id="tag" class="clip" data-start="0" data-duration="{T}"><span class="d"></span>OBOLARI ACADEMY<span class="c">· {C.SERIE}</span></div>
<div id="foot" class="clip" data-start="0" data-duration="{T}">@OBOLARI_ACADEMY · CONTEÚDO EDUCATIVO · NÃO É RECOMENDAÇÃO MÉDICA</div>
</div><script>
const tl=gsap.timeline({{paused:true}});
tl.set("#flash",{{opacity:0}},0);
'''
S=json.load(open(f'{d}/scenes.json'))
for s_ in S[1:]:
    if s_[0] not in C.NOFLASH: H+=f'tl.fromTo("#flash",{{opacity:0.22}},{{opacity:0,duration:0.16}},{s_[0]});\ntl.fromTo("#bg",{{scale:1.12,filter:"blur(6px)"}},{{scale:1,filter:"blur(0px)",duration:0.35,ease:"power3.out"}},{s_[0]});\n'
for h,t in C.HS: H+=f'tl.fromTo("{h}",{{y:30,opacity:0}},{{y:0,opacity:1,duration:0.3,ease:"power3.out"}},{t});\n'
for i,t in C.SL: H+=f'tl.fromTo("{i}",{{opacity:0,x:200}},{{opacity:1,x:0,duration:0.32,ease:"back.out(1.8)"}},{t});\n'
for t in C.PUNCH: H+=f'tl.fromTo("#bg",{{scale:1}},{{scale:1.09,duration:0.12,yoyo:true,repeat:1,ease:"power2.out"}},{t});\n'
H+=C.JS+'\n'+'\n'.join(js)+'''
window.__timelines["main"]=tl;tl.seek(0);
</script></body></html>'''
open(f'{d}/hf/index.html','w').write(H);print('ok',len(groups))
