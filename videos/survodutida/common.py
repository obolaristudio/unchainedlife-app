import json,re,html
def words(d,merge,rep):
    W=json.load(open(f'{d}/words.json')); out=[];i=0
    while i<len(W):
        w=dict(W[i])
        while w['w'] in merge and i+1<len(W):
            nxt=W[i+1]['w']; w['w']=w['w']+('' if merge[w['w']]=='' else ' ')+nxt; i+=1
            if w['w'] not in merge: break
        w['w']=rep.get(w['w'],w['w']); out.append(w); i+=1
    return out
CSS='''@font-face{font-family:"IX";src:url("assets/Inter-ExtraBold.otf");font-weight:800}
@font-face{font-family:"IX";src:url("assets/Inter-Bold.otf");font-weight:700}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#0E0E0E}
#root{position:relative;width:1080px;height:1920px;font-family:"IX",sans-serif;color:#fff;overflow:hidden}
#bg{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:1}
#tsh{position:absolute;left:0;top:0;width:1080px;height:430px;z-index:3;background:rgba(0,0,0,.55)} #bsh{position:absolute;left:0;top:1520px;width:1080px;height:400px;z-index:3;background:rgba(0,0,0,.6)}
#frame{position:absolute;inset:26px;z-index:9;border:4px solid #CBEF4B;border-radius:34px;box-shadow:0 0 0 40px #0E0E0E}
#tag{position:absolute;z-index:9;top:80px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:16px;font-weight:700;font-size:24px;letter-spacing:6px}
#tag .d{width:16px;height:16px;border-radius:50%;background:#CBEF4B;box-shadow:0 0 14px #CBEF4B}#tag .c{color:#CBEF4B}
.hd{position:absolute;z-index:6;left:40px;right:40px;top:140px;height:270px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:8px}
.hd .s{font-weight:700;font-size:40px;color:#F2EFE6}
.hd .m{font-weight:800;font-size:78px;line-height:1.02;letter-spacing:-2px}
.hd .m span,.hd .s span{color:#CBEF4B}
.cap{position:absolute;z-index:6;left:60px;right:60px;top:1555px;text-align:center;font-weight:800;font-size:58px;line-height:1.12;letter-spacing:-1px}
.cap span{display:inline-block;background:#F2EFE6;color:#141414;border:3px solid #141414;padding:2px 12px;border-radius:12px;margin:3px}
.cap span.on{background:#CBEF4B}
.ov{position:absolute;z-index:5;left:60px;right:60px;top:1180px;text-align:center}
.pill{display:inline-block;background:rgba(14,14,14,.88);border:3px solid #CBEF4B;font-weight:800;font-size:44px;line-height:1.15;padding:12px 28px;border-radius:18px;box-shadow:8px 8px 0 #000}
.pill b{color:#CBEF4B} .pill.v{border-color:#B388FF} .pill.v b{color:#B388FF}
.big{font-weight:800;font-size:170px;line-height:1;color:#CBEF4B;text-shadow:0 10px 40px rgba(0,0,0,.7)}
.chips{display:flex;flex-direction:column;gap:16px;align-items:center}
.chip{display:inline-block;background:#F2EFE6;color:#141414;border:4px solid #141414;font-weight:800;font-size:42px;padding:10px 24px;border-radius:16px;box-shadow:8px 8px 0 #000}
.ring{position:relative;width:520px;height:520px;margin:0 auto}
.ring i{position:absolute;width:96px;height:96px;border-radius:50%;border:4px solid #141414;box-shadow:inset -8px -8px 0 rgba(0,0,0,.2)}
.ring b{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:120px;color:#fff;font-weight:800;text-shadow:0 6px 20px #000}
.bars{display:flex;gap:70px;justify-content:center;align-items:flex-end;height:560px;background:rgba(14,14,14,.85);border:4px solid #CBEF4B;border-radius:26px;padding:30px 40px;width:760px;margin:0 auto}
.bar{width:220px;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%}
.bar .f{width:100%;border:4px solid #141414;border-radius:14px 14px 0 0}
.bar .n{font-weight:800;font-size:76px;margin-bottom:10px}.bar .l{font-weight:700;font-size:32px;margin-top:12px;color:#F2EFE6}
#stamp{position:absolute;z-index:7;left:0;right:0;top:820px;text-align:center}
#stamp span{display:inline-block;background:#CBEF4B;color:#141414;font-weight:800;font-size:130px;padding:6px 40px;border-radius:24px;border:6px solid #141414;transform:rotate(-4deg);box-shadow:16px 16px 0 #000}
#flash{position:absolute;inset:0;z-index:8;background:#fff;opacity:0}
#cta{position:absolute;z-index:6;left:0;right:0;top:1330px;text-align:center}
#cta span{display:inline-block;background:#CBEF4B;color:#141414;font-weight:800;font-size:70px;padding:18px 46px;border-radius:60px;border:5px solid #141414}
#handle{position:absolute;z-index:6;left:0;right:0;top:1460px;text-align:center}
#handle span{display:inline-block;background:#141414;color:#CBEF4B;font-weight:700;font-size:30px;padding:8px 22px;border-radius:40px}
#foot{position:absolute;z-index:9;top:1810px;left:0;right:0;text-align:center;font-weight:700;font-size:20px;letter-spacing:2px;color:rgba(255,255,255,.75)}
'''
def build(d,T,tagc,W,KEY,body,anims,scene_starts,punch=(),stamp_t=None):
    groups=[];cur=[]
    for w in W:
        cur.append(w)
        if len(cur)==3 or re.search(r'[,.?!:]$',w['w']): groups.append(cur);cur=[]
    if cur: groups.append(cur)
    caps=[];js=[]
    for gi,g in enumerate(groups):
        a=g[0]['s']; b=groups[gi+1][0]['s'] if gi+1<len(groups) else T-0.1
        spans=''.join(f'<span id="c{gi}_{j}">{html.escape(w["w"])}</span>' for j,w in enumerate(g))
        caps.append(f'<div class="clip cap" data-start="{a:.2f}" data-duration="{b-a:.2f}">{spans}</div>')
        for j,w in enumerate(g):
            e=w.get('e',w['s']+0.3)
            js.append(f'tl.set("#c{gi}_{j}",{{className:"on"}},{w["s"]:.2f});tl.set("#c{gi}_{j}",{{className:""}},{max(e,w["s"]+0.12):.2f});')
            if w['w'].strip('.,?!:').lower() in KEY: js.append(f'tl.fromTo("#c{gi}_{j}",{{scale:1.35}},{{scale:1,duration:0.25,ease:"back.out(3)"}},{w["s"]:.2f});')
    for t in scene_starts[1:]:
        js.append(f'tl.fromTo("#flash",{{opacity:0.18}},{{opacity:0,duration:0.14}},{t});')
        js.append(f'tl.fromTo("#bg",{{scale:1.12,filter:"blur(6px)"}},{{scale:1,filter:"blur(0px)",duration:0.35,ease:"power3.out"}},{t});')
    for t in punch: js.append(f'tl.fromTo("#bg",{{scale:1.09}},{{scale:1,duration:0.3,ease:"power2.out"}},{t});')
    if stamp_t is not None:
        a,b=stamp_t
        js.append(f'tl.fromTo("#flash",{{opacity:0.8}},{{opacity:0,duration:0.3}},{a});tl.fromTo("#stamp span",{{scale:3,opacity:0}},{{scale:1,opacity:1,duration:0.25,ease:"power3.in"}},{a+0.05});tl.fromTo("#bg",{{x:0}},{{x:-28,duration:0.05,yoyo:true,repeat:5}},{a});tl.to("#bg",{{filter:"grayscale(1) brightness(0.6)",duration:0.1}},{a});tl.to("#bg",{{filter:"grayscale(0) brightness(1)",duration:0.2}},{b-0.1});')
        body+=f'<div id="stamp" class="clip" data-start="{a}" data-duration="{round(b-a,2)}"><span>ESPERA…</span></div>'
    H=f'''<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script><style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{T}" data-width="1080" data-height="1920">
<video id="bg" class="clip" data-start="0" data-duration="{T}" src="assets/bg.mp4" muted></video>
<div id="tsh" class="clip" data-start="0" data-duration="{T}"></div><div id="bsh" class="clip" data-start="0" data-duration="{T}"></div>
{body}
{chr(10).join(caps)}
<div id="flash" class="clip" data-start="0" data-duration="{T}"></div>
<div id="frame" class="clip" data-start="0" data-duration="{T}"></div>
<div id="tag" class="clip" data-start="0" data-duration="{T}"><span class="d"></span>OBOLARI ACADEMY<span class="c">· PEPTÍDEOS · {tagc}</span></div>
<div id="foot" class="clip" data-start="0" data-duration="{T}">CONTEÚDO EDUCATIVO · NÃO É RECOMENDAÇÃO MÉDICA NEM SUGESTÃO DE USO</div>
</div><script>
const tl=gsap.timeline({{paused:true}});
tl.set("#flash",{{opacity:0}},0);
{anims}
{chr(10).join(js)}
window.__timelines["main"]=tl;tl.seek(0);
</script></body></html>'''
    open(f'{d}/hf/index.html','w').write(H); print(d,'html ok',len(groups),'groups')
def hd(id,a,b,inner): return f'<div id="{id}" class="clip hd" data-start="{a}" data-duration="{round(b-a,2)}">{inner}</div>'
def ov(id,a,b,inner,top=None): 
    st=f' style="top:{top}px"' if top else ''
    return f'<div id="{id}" class="clip ov" data-start="{a}" data-duration="{round(b-a,2)}"{st}>{inner}</div>'
def slide(sel,t): return f'tl.fromTo("{sel}",{{opacity:0,x:220}},{{opacity:1,x:0,duration:0.32,ease:"back.out(1.8)"}},{t});\n'
def drop(sel,t): return f'tl.fromTo("{sel}",{{opacity:0,y:-300}},{{opacity:1,y:0,duration:0.5,ease:"bounce.out"}},{t});\n'
def popin(sel,t): return f'tl.fromTo("{sel}",{{scale:0.2,opacity:0}},{{scale:1,opacity:1,duration:0.35,ease:"back.out(2.4)"}},{t});\n'
def head(sel,t): return f'tl.fromTo("{sel}",{{y:40,opacity:0}},{{y:0,opacity:1,duration:0.3,ease:"power3.out"}},{t});\n'
